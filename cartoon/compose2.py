"""High-energy edit: white-bubble captions, punch zooms, shakes, beat. Retimes drawn frames to a new voice.
usage: compose2.py EPISODE_FX.py OUT.mp4   env OUT (frames f/, timing_old.json = timing frames were drawn to, voice.json + v2_*.wav = new voice)"""
import multiprocessing as mp,voicefx,json,os,subprocess,sys,importlib.util,numpy as np,soundfile as sf
from PIL import Image,ImageDraw,ImageFont,ImageEnhance
from scipy.signal import butter,sosfilt,resample_poly
R=os.path.expanduser('~/work/'); O=os.environ['OUT']+'/'; OF=30; W,H=1080,1920; SR=48000; TAIL=1.3
F=lambda n,s:ImageFont.truetype(f'{R}font/{n}.ttf',s); LIL,FRE='L','fredoka700'
old={n:(d,s) for n,d,s in json.load(open(O+'timing_old.json'))}; new=json.load(open(O+'voice.json'))
shots=[];g=0
for n,d,s in new:
    od,os_=old[n]; N=round((od+.12)*12); xo=[0]+[q[1] for q in os_[1:]]+[N/12]; xn=[0]+[q[1] for q in s[1:]]+[d+.03]
    shots.append(dict(n=n,t=g,d=d+.03,s=s,N=N,xo=xo,xn=xn)); g+=d+.03
END=g; TOT=g+TAIL; S={s['n']:s for s in shots}
def at(n,to): s=S[n]; return s['t']+float(np.interp(to,s['xo'],s['xn']))      # drawn time -> video time
def drawn(s,t): return float(np.interp(t-s['t'],s['xn'],s['xo']))
chunks=[]
for s in shots:
    for txt,a,b in s['s']:
        w=txt.split(); L=[len(x)+1.5+(1.5 if x[-1] in ',.!?' else 0) for x in w]; tt=a; ws=[]
        for x,l in zip(w,L): dt=(b-a-.04)*l/sum(L); ws.append((x,s['t']+tt,s['t']+tt+dt)); tt+=dt
        cur=[]
        for q in ws:
            if cur and (len(cur)>=3 or sum(len(z[0])+1 for z in cur)+len(q[0])>15): chunks.append(cur); cur=[]
            cur.append(q)
        if len(cur)==1 and len(cur[0][0])<5 and len(ws)>1: chunks[-1].extend(cur); cur=[]
        if cur: chunks.append(cur)
def popk(x,d=.16): return 1 if x>=d else max(.05,1+2.2*(x/d-1)**3+1.2*(x/d-1)**2)
Wt=(255,255,255);Or=(255,176,32);K=(20,18,30);Rd=(228,46,40);cache={}
def lab(txt,size,fill,sw=10,bg=None,rot=0,pad=26,font=LIL):
    key=(txt,size,fill,sw,bg,rot,font)
    if key not in cache:
        f=F(font,size); l,t,r,b=f.getbbox(txt,stroke_width=sw); im=Image.new('RGBA',(int(r-l+2*pad),int(b-t+2*pad))); d=ImageDraw.Draw(im)
        if bg: d.rounded_rectangle((2,2,im.width-3,im.height-3),30,fill=bg,outline=K,width=7)
        d.text((pad-l,pad-t),txt,font=f,fill=fill,stroke_width=sw if not bg else 0,stroke_fill=K); cache[key]=im.rotate(rot,expand=True,resample=3) if rot else im
    return cache[key]
def put(im,l,cx,cy,k=1,al=1):
    if k!=1: l=l.resize((max(1,int(l.width*k)),max(1,int(l.height*k))),2)
    if al<1: l=l.copy(); l.putalpha(l.getchannel('A').point(lambda v:int(v*al)))
    im.paste(l,(int(cx-l.width/2),int(cy-l.height/2)),l)
def cross(im,cx,cy,k):
    x=Image.new('RGBA',(620,620)); d=ImageDraw.Draw(x)
    for c,w in((K,104),((235,45,45),76)):
        for q in((80,80,540,540),(540,80,80,540)): d.line(q,fill=c,width=w)
    put(im,x,cx,cy,k)
def captions(im,t):
    for i,c in enumerate(chunks):
        end=chunks[i+1][0][1] if i+1<len(chunks) else END+.1
        if c[0][1]-.01<=t<min(end-.01,c[-1][2]+.3):
            sz=96; sp=40; ws=[z[0] for z in c]; f=F(FRE,sz); tot=sum(f.getlength(x) for x in ws)+sp*(len(ws)-1); 
            if tot>860: sz=int(96*860/tot); sp=int(sp*860/tot); f=F(FRE,sz); tot=sum(f.getlength(x) for x in ws)+sp*(len(ws)-1)
            b=Image.new('RGBA',(int(tot)+116,172)); d=ImageDraw.Draw(b); d.rounded_rectangle((0,0,b.width-1,171),58,fill=Wt); x=58
            for tx,a,e in c:
                l=f.getlength(tx); on=a<=t<e+.03 and not(any(a2<=t for _,a2,_2 in c if a2>a))
                if on: d.rounded_rectangle((x-18,18,x+l+18,154),38,fill=Rd)
                d.text((x,84),tx,font=f,fill=Wt if on else K,anchor='lm'); x+=l+sp
            put(im,b,W/2,1385,.8+.2*popk(t-c[0][1]+.03,.14)); return
def cq(n,i,f=0): s=S[n]; z=s['s'][i]; return s['t']+z[1]+f*(z[2]-z[1])                     # video time of a spoken moment
def note(im,t,a,b,txt,y=330,sz=58):
    if a<=t<b: put(im,lab(txt,sz,Wt,bg=(30,40,70)),W/2,y,popk(t-a))
def big(im,t,a,b,txt,y=360,sz=210,col=Or,rot=0,x=W/2):
    if a<=t<b: put(im,lab(txt,sz,col,sw=max(10,sz//11),rot=rot),x,y,popk(t-a+.03))
def bed(lo,hi,L,g=.35,base=.04):
    w=nz(TOT+.1,lo,hi)[:n]; lv=np.full(len(w),base)
    for a,b,q in L: lv[int(a*SR):int(b*SR)]=q
    fxb[:len(w)]+=w*np.convolve(lv,np.ones(4800)/4800,'same')*g
def splash(t,g=1): x=nz(.7,300,5000)*np.exp(-np.linspace(0,6,int(.7*SR))); add(fxb,x,t,g); add(fxb,sweep(300,90,.25),t,g*.7)
def thud(t,g=1): add(fxb,sweep(150,55,.16),t,g); add(fxb,nz(.06,300,1800),t,.35*g)
def clank(t,g=.6): add(fxb,tn(620,.5,8,(1,.7,.8,.5)),t,g*.6); add(fxb,nz(.05,2000,8000),t,g*.6)
def slide(t,a,b,d,g=.5): add(fxb,sweep(a,b,d),t,g)
def yay(t,g=.32): [add(fxb,tn(f,.7,5),t+i*.07,g) for i,f in enumerate((523,659,784,1047))]
def finale(): yay(END,.45); add(fxb,boom(),END,1)
sp=importlib.util.spec_from_file_location('fx',sys.argv[1]); fx=importlib.util.module_from_spec(sp); fx.__dict__.update({k:v for k,v in globals().items() if k[:2]!='__'}); sp.loader.exec_module(fx)
KEYW=[a for c in chunks for w,a,b in c if len(w.strip('.,!?'))>1 and w.strip('.,!?').isupper()]      # words in CAPS get a thump and a kick
fx.HITS+= [(a,9) for a in KEYW if all(abs(a-h[0])>.25 for h in fx.HITS)]
SENT=[s['t']+q[1] for s in shots for q in s['s']]; CUTS=[s['t'] for s in shots]
def camera(b,t):
    i=max([k for k,x in enumerate(SENT) if x<=t+1e-6] or [0]); a=t-SENT[i]; z=[1.0,1.09,1.04][i%3]+.018*a
    c=t-max(x for x in CUTS if x<=t+1e-6); z+=.14*max(0,1-c/.16)**2     # snap in on every cut
    dx=dy=0
    for (h,amp) in fx.HITS:
        q=t-h
        if 0<=q<.4: dx+=amp*np.sin(q*95)*(1-q/.4); dy+=amp*np.cos(q*80)*(1-q/.4); z+=.05*(1-q/.4)
    w,h=b.width/z,b.height/z; cx=min(max(b.width/2+dx,w/2),b.width-w/2); cy=min(max(b.height*.52+dy,h/2),b.height-h/2)
    return b.resize((W,H),3,box=(max(0,cx-w/2),max(0,cy-h/2),min(b.width,cx+w/2),min(b.height,cy+h/2)))
# ---------- sound
n=int(TOT*SR)+1; vo=np.zeros(n); fxb=np.zeros(n); mu=np.zeros(n); rng=np.random.default_rng(1)
def add(b,x,t,g=1): i=max(0,int(t*SR)); x=x[:max(0,n-i)]; b[i:i+len(x)]+=x*g
def tn(f,d,dec=8,h=(1,.3,.1)): q=np.arange(int(d*SR))/SR; return sum(a*np.sin(2*np.pi*f*(j+1)*q) for j,a in enumerate(h))*np.exp(-dec*q)
def nz(d,lo,hi): return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),rng.standard_normal(int(d*SR)))
def whoosh(d=.3,lo=400,hi=4000): x=nz(d,lo,hi); return x*np.sin(np.linspace(0,np.pi,len(x)))**2*1.6
def sweep(a,b,d): q=np.linspace(0,1,int(d*SR)); f=a*(b/a)**q; return np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*np.clip(q*1.02,0,1))**.5
def boom(): return sweep(140,38,.45)*np.exp(-np.linspace(0,4,int(.45*SR)))
def buzz(): return tn(110,.45,7,(1,.8,.6,.5))+.7*tn(104,.45,7,(1,.8,.6,.5))
def ding(): return np.concatenate([tn(1568,.07,9),tn(2093,.5,8)])
def cluck(t,g=.3):
    for i,(a,b,d) in enumerate([(620,480,.06),(640,500,.06),(520,900,.2)]): add(fxb,sweep(a,b,d)+.4*sweep(2*a,2*b,d),t+i*.09,g)
def riser(t,d=.8,g=.35): x=nz(d,800,7000)*np.linspace(0,1,int(d*SR))**2; add(fxb,x,t-d,g); add(fxb,sweep(200,900,d)*np.linspace(0,1,int(d*SR))**2,t-d,g*.5)
def audio():
    for s in shots:
        x,sr=sf.read(O+f"v2_{s['n']}.wav"); add(vo,resample_poly(x,SR,sr),s['t'])
    for c in CUTS[1:]: add(fxb,whoosh(.26),c-.12,.55)
    for a in KEYW: add(fxb,boom(),a,1.3); add(fxb,nz(.09,1500,7000)*np.exp(-np.linspace(0,6,int(.09*SR))),a,.5)
    fx.__dict__.update({k:v for k,v in globals().items() if k[:2]!='__'}); fx.sound(None)
    bt=60/132/2; hard=lambda t:any(a<=t<b for a,b in fx.DROPS); i=0       # eighth notes at 132 bpm
    A=[57,57,60,64,62,60,57,60,53,53,57,60,59,57,55,56]; B=[60,64,67,72,71,67,64,67,65,69,72,77,74,71,67,71]
    while i*bt<TOT:
        t=i*bt; q=i%16; m=(B if t>=fx.HAPPY else A)[q]
        if not hard(t):
            add(mu,tn(440*2**((m+12-69)/12),.28,11,(1,.5,.35,.2)),t,.16)
            if q%2==0: add(mu,np.tanh(2*tn(440*2**(((B if t>=fx.HAPPY else A)[q//8*8]-24-69)/12),.24,7,(1,.6,.3))),t,.24)
            if q%4==0: add(mu,sweep(150,45,.16),t,.75)
            if q%8==4: add(mu,nz(.13,900,7000)*np.exp(-np.linspace(0,6,int(.13*SR))),t,.42); add(mu,tn(190,.1,25),t,.3)
            add(mu,nz(.035,6000,14000)*np.linspace(1,0,int(.035*SR)),t,.13 if q%2 else .07)
        i+=1
    v=voicefx.voice(vo,SR); e=voicefx.env(v,SR,.12); talk=np.clip(e/.03,0,1); from scipy.ndimage import maximum_filter1d,uniform_filter1d
    talk=uniform_filter1d(maximum_filter1d(talk,int(.35*SR)),int(.2*SR))                   # stays down through short gaps, no pumping
    mu2=voicefx.peq(voicefx.peq(mu,SR,1500,-7,.5),SR,300,-3,.7); k=float(os.environ.get('MUSIC','1'))
    x=v+k*(fxb*.17*(1-.6*talk)+mu2*.13*(1-.62*talk)); vo[:]=v
    for i in range(3):
        y=voicefx.limit(x,SR); sf.write(O+'mix2.wav',np.stack([y,y],1),SR,subtype='FLOAT'); x=x*10**((-14.2-voicefx.lufs(O+'mix2.wav'))/20)
    y=voicefx.limit(x,SR); sf.write(O+'mix2.wav',np.stack([y,y],1),SR)
last=[None,None]
def frame(k):
    t=k/OF; s=[q for q in shots if q['t']<=t+1e-6][-1]; f=min(s['N']-1,int(drawn(s,min(t,END-.001))*12)); q=f"{O}f/{s['n']}/{f:04d}.png"
    if q!=last[0]: last[:]=q,ImageEnhance.Contrast(ImageEnhance.Color(Image.open(q).convert('RGB')).enhance(1.25)).enhance(1.06)
    im=camera(last[1],t); fx.draw(im,t)
    if t<END: captions(im,t)
    else: put(im,lab("DON'T PANIC,",130,Wt,sw=16),W/2,1270,popk(t-END+.02)); put(im,lab('KEVIN',200,Or,sw=18),W/2,1430,popk(t-END-.1) if t-END>.1 else .05)
    return im.tobytes()
if __name__=='__main__':
    audio()
    if sys.argv[2]=='audio': sys.exit()
    p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(OF),'-i','-','-i',O+'mix2.wav','-c:v','libx264','-crf','20','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-b:a','256k','-movflags','+faststart','-shortest',sys.argv[2]],stdin=subprocess.PIPE)
    with mp.get_context('fork').Pool(4) as P:
        for x in P.imap(frame,range(int(TOT*OF)),8): p.stdin.write(x)
    p.stdin.close(); p.wait(); print('done',round(TOT,1))
