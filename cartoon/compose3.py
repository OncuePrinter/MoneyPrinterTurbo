"""High-energy edit: white-bubble captions, punch zooms, shakes, beat. Retimes drawn frames to a new voice.
usage: compose2.py EPISODE_FX.py OUT.mp4   env OUT (frames f/, timing_old.json = timing frames were drawn to, voice.json + v2_*.wav = new voice)"""
import multiprocessing as mp,voicefx,score,real,json,os,subprocess,sys,importlib.util,numpy as np,soundfile as sf
from PIL import Image,ImageDraw,ImageFont,ImageEnhance
from scipy.signal import butter,sosfilt,resample_poly
R=os.path.expanduser('~/work/'); O=os.environ['OUT']+'/'; OF=24; W,H=1080,1920; SR=48000; TAIL=1.3
_fc={}
def F(n,s):
    if (n,s) not in _fc:
        f=ImageFont.truetype(f"{R}font/{'mont' if n[:3]=='mnt' else n}.ttf",s)
        if n[:3]=='mnt': f.set_variation_by_axes([int(n[3:])])
        _fc[n,s]=f
    return _fc[n,s]
LIL,FRE='L','mnt800'      # LIL: channel title only, FRE: everything people read
new=json.load(open(O+'voice.json')); FD=os.environ.get('FD','h')
shots=[];g=0; f0=0
for n,d,s in new:      # one drawn picture per video frame: every shot is a whole number of frames
    N=round(d*OF)+1; x=[0]+[q[1] for q in s[1:]]+[N/OF]; shots.append(dict(n=n,t=f0/OF,d=N/OF,s=s,N=N,xo=x,xn=x,f0=f0)); f0+=N
g=f0/OF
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
            sz=84; sp=34; ws=[z[0] for z in c]; f=F(FRE,sz); tot=sum(f.getlength(x) for x in ws)+sp*(len(ws)-1); 
            if tot>860: sz=int(84*860/tot); sp=int(sp*860/tot); f=F(FRE,sz); tot=sum(f.getlength(x) for x in ws)+sp*(len(ws)-1)
            b=Image.new('RGBA',(int(tot)+116,172)); d=ImageDraw.Draw(b); d.rounded_rectangle((0,0,b.width-1,171),58,fill=Wt); x=58
            for tx,a,e in c:
                l=f.getlength(tx); on=a<=t<e+.03 and not(any(a2<=t for _,a2,_2 in c if a2>a))
                if on: d.rounded_rectangle((x-18,18,x+l+18,154),38,fill=Rd)
                d.text((x,84),tx,font=f,fill=Wt if on else K,anchor='lm'); x+=l+sp
            put(im,b,W/2,1452,.8+.2*popk(t-c[0][1]+.03,.14)); return
def cq(n,i,f=0): s=S[n]; z=s['s'][i]; return s['t']+z[1]+f*(z[2]-z[1])                     # video time of a spoken moment
def note(im,t,a,b,txt,y=250,sz=54):
    if a<=t<b: put(im,lab(txt,int(sz*.8),Wt,bg=(18,22,38),font='mnt700'),W/2,y,popk(t-a))
def big(im,t,a,b,txt,y=250,sz=140,col=Or,rot=0,x=W/2):
    if a<=t<b: put(im,lab(txt,sz,col,sw=max(10,sz//11),rot=rot,font=FRE),x,y,popk(t-a+.03))
def fcard(tab,txt,col=Or,w=0):
    """Fact label: yellow tab with the number, dark plate with the fact in plain words (one or two lines)."""
    key=('fc',tab,txt,col)
    if key in cache: return cache[key]
    L=txt.split('|'); sz=50; f=F(FRE,44)
    while max(F('mnt700',sz).getlength(x) for x in L)>890: sz-=1
    g=F('mnt700',sz); tw=f.getlength(tab)+60; w=int(max(tw+70,max(g.getlength(x) for x in L)+96)); h=52+66*len(L)+22
    im=Image.new('RGBA',(w*2,(h+60)*2)); d=ImageDraw.Draw(im); D=(18,22,38)
    d.rounded_rectangle((0,116,2*w-1,2*(58+h)-1),52,fill=(*D,242)); d.rounded_rectangle((w-tw,0,w+tw,152),38,fill=col); im=im.resize((w,h+60),1); d=ImageDraw.Draw(im)
    d.text((w/2,38),tab,font=f,fill=D,anchor='mm')
    for i,x in enumerate(L): d.text((w/2,122+66*i),x,font=g,fill=Wt,anchor='mm')
    cache[key]=im; return im
def facts(im,t,L,y=150,end=None,tabs=None):
    """L: [(time,text)] or (time,text,'NOT A FACT'); each stays until the next one. text None clears. y = top edge"""
    k=0
    for i,q in enumerate(L):
        a,txt=q[:2]; joke=len(q)>2; k+=0 if (joke or txt is None) else 1
        b=L[i+1][0] if i+1<len(L) else (end or END)
        if txt and a<=t<b:
            if joke: continue
            c=fcard((tabs[k-1] if tabs else f'FACT {k}'),txt); assert c.width<=1010,(txt,c.width); put(im,c,W/2,y+c.height/2,popk(t-a+.02,.2))
def opener(*a): pass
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
    KX=b.width/540
    i=max([k for k,x in enumerate(SENT) if x<=t+1e-6] or [0]); a=t-SENT[i]; z=1.01+.012*min(a,3)
    c=t-max(x for x in CUTS if x<=t+1e-6); z+=.05*max(0,1-c/.20)**2     # snap in on every cut
    dx=dy=0
    for (h,amp) in fx.HITS:
        q=t-h
        if 0<=q<.4: dx+=KX*.5*amp*np.sin(q*80)*(1-q/.4); dy+=KX*.5*amp*np.cos(q*67)*(1-q/.4); z+=.022*(1-q/.4)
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
smp,loop=real.smp,real.loop
def play(name,t,g=1,i=0,d=None,rate=1): add(fxb,smp(name,i,d,rate),t,g)
def amb(name,a,b,g=.3,start=0,rate=1,lo=None,hi=None): add(fxb,loop(name,b-a,start,rate,lo,hi),a,g)
def steps3(a,b,dt,g=.35,name='walk1',rate=1):
    k=0
    while a<b: play(name,a,g*(1 if k%2 else .8),k%5,.16,rate*(1+.04*((k*7)%5-2))); a+=dt; k+=1
def cluck3(t,g=.5,i=0): play('hen1',t,g,i,.5,1.05)
def squawk(t,g=.6,i=0,rate=1.15): play('hen1',t,g,3+i,.6,rate*1.1)
def cheer3(t,g=.5): play('cheer2',t,g,0,2)
def cuts3(names=('whoosh1','whoosh3','whoosh2'),g=.28): [play(names[i%len(names)],c-.16,g,0,.5,1.25) for i,c in enumerate(CUTS[1:])]
def end3(): play('thud3',END,.7); squawk(END+.55,.5)
def audio():
    for s in shots:
        x,sr=sf.read(O+f"v2_{s['n']}.wav"); add(vo,resample_poly(x,SR,sr),s['t'])
    fx.__dict__.update({k:v for k,v in globals().items() if k[:2]!='__'}); fx.sound3()
    score.make(O+'music3.wav',TOT,fx.HAPPY,fx.DROPS,int(os.environ.get('E','1')),END); x,_=sf.read(O+'music3.wav'); x=x.mean(1)[:n]; mu[:len(x)]+=x/(np.sqrt((x**2).mean())+1e-9)*.9
    v=voicefx.voice(vo,SR); e=voicefx.env(v,SR,.12); talk=np.clip(e/.03,0,1); from scipy.ndimage import maximum_filter1d,uniform_filter1d
    talk=uniform_filter1d(maximum_filter1d(talk,int(.35*SR)),int(.2*SR))                   # stays down through short gaps, no pumping
    mu2=voicefx.peq(mu,SR,1800,-5,.5); k=float(os.environ.get('MUSIC','1'))
    x=v+k*(fxb*.22*(1-.55*talk)+mu2*.075*(1-.55*talk)); vo[:]=v
    for i in range(3):
        y=voicefx.limit(x,SR); sf.write(O+'mix2.wav',np.stack([y,y],1),SR,subtype='FLOAT'); x=x*10**((-14.2-voicefx.lufs(O+'mix2.wav'))/20)
    y=voicefx.limit(x,SR); sf.write(O+'mix2.wav',np.stack([y,y],1),SR)
last=[None,None]
def frame(k):
    t=k/OF; s=[q for q in shots if q['f0']<=k][-1]; f=k-s['f0']; q=f"{O}{FD}/{s['n']}/{f:04d}.png"
    while not os.path.exists(q) and f>0: f-=1; q=f"{O}{FD}/{s['n']}/{f:04d}.png"
    if q!=last[0]: last[:]=q,ImageEnhance.Contrast(ImageEnhance.Color(Image.open(q).convert('RGB')).enhance(1.22)).enhance(1.10)
    im=camera(last[1],t); fx.draw(im,t)
    if t<END: captions(im,t)
    else: put(im,lab("DON'T PANIC,",130,Wt,sw=16),W/2,getattr(fx,'ENDY',250),popk(t-END+.02)); put(im,lab('KEVIN',200,Or,sw=18),W/2,getattr(fx,'ENDY',250)+160,popk(t-END-.1) if t-END>.1 else .05)
    return im.tobytes()
if __name__=='__main__':
    if not (os.environ.get('KEEP') and os.path.exists(O+'mix2.wav')): audio()   # KEEP=1: picture change only, sound stays as it was
    if sys.argv[2]=='audio': sys.exit()
    p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(OF),'-i','-','-i',O+'mix2.wav','-c:v','libx264','-crf','20','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-b:a','256k','-movflags','+faststart','-shortest',sys.argv[2]],stdin=subprocess.PIPE)
    with mp.get_context('fork').Pool(4) as P:
        for x in P.imap(frame,range(int(TOT*OF)),8): p.stdin.write(x)
    p.stdin.close(); p.wait(); print('done',round(TOT,1))
