"""Captions, price counter, sound and final encode."""
import json,os,subprocess,sys,numpy as np,soundfile as sf
from PIL import Image,ImageDraw,ImageFont,ImageEnhance
from scipy.signal import butter,sosfilt,resample_poly
R=os.environ.get('WORK',os.path.expanduser('~/work'))+'/'; O=R+'out/'; FPS=12; OF=24; W,H=1080,1920; SR=48000
tim=json.load(open(O+'timing.json')); F=lambda s:ImageFont.truetype(R+'font/L.ttf',s)
shots=[];t0=0
for n,d,s in tim:
    N=round((d+.12)*FPS); shots.append(dict(n=n,t=t0,N=N,s=s)); t0+=N/FPS
END=t0; t0+=1.5  # hold the last frame under the channel name
TOT=t0; ST={s['n']:s['t'] for s in shots}
# word timings: split each sentence by letter count
chunks=[]
for s in shots:
    for txt,a,b in s['s']:
        w=txt.split(); L=[len(x)+1.5+(2 if x[-1] in ',.' else 0) for x in w]; tt=a; ws=[]
        for x,l in zip(w,L): dt=(b-a-.06)*l/sum(L); ws.append((x,s['t']+tt,s['t']+tt+dt)); tt+=dt
        cur=[]
        for q in ws:
            if cur and sum(len(z[0])+1 for z in cur)+len(q[0])>20: chunks.append(cur); cur=[]
            cur.append(q)
            if q[0][-1] in ',' and len(cur)>1: chunks.append(cur); cur=[]
        if len(cur)==1 and len(cur[0][0])<5 and len(ws)>1: chunks[-1].extend(cur); cur=[]
        if cur: chunks.append(cur)
PRICE=[(ST['ext']+2.9,100,None),(ST['door']+2.2,100,'FREE'),(ST['window']+1.7,88,'-$12'),(ST['tent']+1.98,48,'-$40'),(ST['alarm']+3.86,23,'-$25')]
def popk(x,d=.18): return 1 if x>=d else max(.05,1+2.2*(x/d-1)**3+1.2*(x/d-1)**2)
def label(txt,size,fill,stroke=(20,18,30),sw=10,bg=None,rot=0,pad=26):
    f=F(size); l,t,r,b=f.getbbox(txt,stroke_width=sw); im=Image.new('RGBA',(r-l+2*pad,b-t+2*pad)); d=ImageDraw.Draw(im)
    if bg: d.rounded_rectangle((2,2,im.width-3,im.height-3),30,fill=bg,outline=stroke,width=7)
    d.text((pad-l,pad-t),txt,font=f,fill=fill,stroke_width=sw if not bg else 0,stroke_fill=stroke); return im.rotate(rot,expand=True,resample=Image.BICUBIC) if rot else im
def put(im,l,cx,cy,k=1,al=1):
    if k!=1: l=l.resize((max(1,int(l.width*k)),max(1,int(l.height*k))),Image.BICUBIC)
    if al<1: l=l.copy(); l.putalpha(l.getchannel('A').point(lambda v:int(v*al)))
    im.paste(l,(int(cx-l.width/2),int(cy-l.height/2)),l)
Wt=(255,255,255);Or=(255,176,32);cache={}
def lab(*a,**k):
    key=(a,tuple(k.items()))
    if key not in cache: cache[key]=label(*a,**k)
    return cache[key]
def overlay(im,t):
    if t<2.75:
        k=popk(t+.09); put(im,lab('20 BELOW.',170,Wt,sw=16),W/2,360,k); put(im,lab('NO POWER.',170,Or,sw=16),W/2,535,popk(t-.05) if t>.05 else .05); put(im,lab('-20°C  /  -4°F',64,Wt,bg=(30,40,70)),W/2,690,popk(t-.15) if t>.15 else .05)
    if t>=PRICE[0][0]:
        p=[x for x in PRICE if t>=x[0]][-1]; a=t-p[0]
        put(im,lab(f'${p[1]}',112,Wt,bg=(24,128,84)),W/2 if t<ST['open'] else 205,(430 if t<ST['open'] else 285),.55+.45*popk(a,.25))
        if p[2] and a<1.5: put(im,lab(p[2],120,Or,sw=13,rot=6),W/2+130,470-60*min(1,a*2),popk(a),1 if a<1.2 else max(0,(1.5-a)/.3))
    b=t-ST['bbq']
    if 1.86<=b<2.75:
        x=Image.new('RGBA',(620,620)); d=ImageDraw.Draw(x)
        for c,w in(((20,18,30),104),((235,45,45),76)):
            for q in((80,80,540,540),(540,80,80,540)): d.line(q,fill=c,width=w)
        put(im,x,770,990,popk(b-1.86,.15)*.85)
    w=t-ST['tent']
    if 3.3<w<6.4: put(im,lab('Still too cold? Go to a warm shelter.',52,Wt,bg=(30,40,70)),W/2,450,popk(w-3.3))
    for i,c in enumerate(chunks):
        end=chunks[i+1][0][1] if i+1<len(chunks) else TOT
        if c[0][1]-.02<=t<min(end-.02,c[-1][2]+.35):
            f=F(88); ws=[z[0] for z in c]; sp=22; wd=[f.getlength(x) for x in ws]; tot=sum(wd)+sp*(len(ws)-1); k=min(1,960/tot); f=F(int(88*k)); wd=[f.getlength(x) for x in ws]; tot=sum(wd)+sp*(len(ws)-1)
            d=ImageDraw.Draw(im); x=W/2-tot/2; y=1330
            for (tx,a,b2),wl in zip(c,wd):
                on=a<=t<b2; d.text((x,y-(8 if on else 0)),tx,font=f,fill=Or if on else Wt,stroke_width=11,stroke_fill=(20,18,30)); x+=wl+sp
    if t>=END: put(im,lab("DON'T PANIC,",130,Wt,sw=16),W/2,1270,popk(t-END+.02)); put(im,lab('KEVIN',200,Or,sw=18),W/2,1430,popk(t-END-.1) if t-END>.1 else .05)
    return im
def audio():
    n=int(TOT*SR)+1; vo=np.zeros(n); fx=np.zeros(n); mu=np.zeros(n); rng=np.random.default_rng(1)
    def add(b,x,t,g=1): i=int(t*SR); x=x[:max(0,n-i)]; b[i:i+len(x)]+=x*g
    def tn(f,d,dec=8,h=(1,.3,.1)): q=np.arange(int(d*SR))/SR; return sum(a*np.sin(2*np.pi*f*(j+1)*q) for j,a in enumerate(h))*np.exp(-dec*q)
    def nz(d,lo,hi): return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),rng.standard_normal(int(d*SR)))
    def whoosh(d=.45,lo=300,hi=2500): x=nz(d,lo,hi); return x*np.sin(np.linspace(0,np.pi,len(x)))**2*1.6
    def sweep(a,b,d): q=np.linspace(0,1,int(d*SR)); f=a*(b/a)**q; return np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*np.clip(q*1.02,0,1))**.5
    for s in shots:
        x,sr=sf.read(O+f"v_{s['n']}.wav"); add(vo,resample_poly(x,SR,sr),s['t'])
    wind=nz(TOT+.1,150,700)[:n]; q=np.arange(len(wind))/SR; env=.35+.25*np.sin(q*.9)+.15*np.sin(q*2.3); lv=np.full(len(wind),.12)
    for a,b,g in((0,ST['open'],.9),(ST['dark']+.8,ST['oneroom'],.8),(ST['click'],ST['morning'],.8)): lv[int(a*SR):int(b*SR)]=g
    lv=np.convolve(lv,np.ones(SR//4)/(SR//4),'same'); fx[:len(wind)]+=wind*env*lv*.35
    add(fx,whoosh(.8),ST['open']); add(fx,sweep(900,120,.9),ST['dark']+1.0,.18)
    for d in(.0,.12): add(fx,tn(1100,.05,60),ST['oneroom']+1.2+d*.5,.3)
    add(fx,tn(95,.3,18),ST['door']+.55,.9); add(fx,nz(.08,200,3000)*np.linspace(1,0,int(.08*SR)),ST['door']+.55,.6); add(fx,whoosh(.35),ST['door']+1.35)
    add(fx,whoosh(.5,1500,7000),ST['window']+.35); 
    for k in range(4): add(fx,nz(.09,2000,8000),ST['window']+1.1+k*.13,.25)
    add(fx,whoosh(.35),ST['tent']+.3); add(fx,sweep(180,720,.18),ST['tent']+.4,.5)
    def cluck(t,g=.16):
        for i,(a,b,d) in enumerate([(620,480,.07),(640,500,.07),(520,900,.22)]): add(fx,sweep(a,b,d)+.4*sweep(2*a,2*b,d),t+i*.11,g)
    cluck(ST['open']+1.55); cluck(ST['egg']+2.75,.14); cluck(ST['tent']+5.75,.1)
    for k in range(5): add(fx,nz(.05,800,3000),ST['bbq']+.1+k*.09,.2)
    add(fx,tn(110,.5,7,(1,.8,.6,.5)),ST['bbq']+1.86,.55); add(fx,tn(104,.5,7,(1,.8,.6,.5)),ST['bbq']+1.86,.4)
    q=np.arange(int(3.6*SR))/SR; add(fx,np.sin(2*np.pi*(330*q+4*np.sin(q*5)))*np.sin(np.pi*q/3.6),ST['bbq']+2.9,.07)
    for k in range(3): add(fx,np.sin(2*np.pi*3100*np.arange(int(.09*SR))/SR),ST['alarm']+.45+k*.18,.10)
    for k in range(6):
        if k*.75+.55<4.3: add(fx,sweep(700,1500,.06),ST['tap']+k*.75+.6,.35)
    add(fx,tn(1500,.04,80),ST['click']+.1,.8); add(fx,sweep(400,50,.7),ST['click']+.15,.3)
    for i,f in enumerate((784,988,1175)): add(fx,tn(f,.8,5),ST['egg']+.2+i*.07,.16)
    add(fx,sweep(300,900,.12),ST['egg']+3.0,.5)
    for t,_,l in PRICE[1:]: add(fx,tn(1568,.5,9),t,.14); add(fx,tn(2093,.6,8),t+.07,.14)
    for i,f in enumerate((523,659,784,1047)): add(fx,tn(f,.9,4),END+i*.09,.3)
    # original plucked tune, sneaky then warm
    bt=.30; i=0; A=[57,64,60,64,57,65,60,65,56,64,59,64,57,64,60,69]; B=[60,67,64,67,65,72,69,72,67,74,71,74,60,67,64,72]
    while i*bt<TOT:
        t=i*bt; s=B if t>ST['morning'] else A; m=s[i%16]; quiet=ST['bbq']+1.86<t<ST['alarm']+.2 or ST['click']<t<ST['morning'] or t>ST['kevin']
        if not quiet:
            add(mu,tn(440*2**((m-69)/12),.6,7,(1,.5,.25,.12)),t,.16)
            if i%4==0: add(mu,tn(440*2**((s[i%16//4*4]-81)/12),.5,6),t,.34)
            if i%2: add(mu,nz(.03,5000,12000)*np.linspace(1,0,int(.03*SR)),t,.10)
        i+=1
    vo/=np.sqrt(np.mean(vo[abs(vo)>.01]**2)); vo*=.14
    x=vo+fx*.30+mu*.30; x=np.tanh(x*1.15); x/=abs(x).max()/.9; sf.write(O+'mix.wav',np.stack([x,x],1),SR)
if __name__=='__main__':
    out=sys.argv[1]; audio()
    p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(OF),'-i','-','-i',O+'mix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=9','-c:v','libx264','-crf','19','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-b:a','160k','-movflags','+faststart','-shortest',out],stdin=subprocess.PIPE)
    k=0
    for s in shots:
        for f in range(s['N']):
            q=f"{O}f/{s['n']}/{f:04d}.png"
            if not os.path.exists(q): print('missing',q); continue
            b=Image.open(q).convert('RGB').resize((W,H),Image.LANCZOS); b=ImageEnhance.Color(b).enhance(1.18); b=ImageEnhance.Contrast(b).enhance(1.05)
            for h in range(2): p.stdin.write(overlay(b.copy(),s['t']+f/FPS+h/OF).tobytes())
    for h in range(int(1.5*OF)): p.stdin.write(overlay(b.copy(),END+h/OF).tobytes())
    p.stdin.close(); p.wait(); print('done',TOT)
