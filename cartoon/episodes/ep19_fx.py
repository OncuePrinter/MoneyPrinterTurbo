KK=cq('hive',1)+.10; SW=cq('swat',1); CD=cq('car',0,.80); SC=cq('sting',0,.55); BB=cq('end',4)+.42; HAPPY=S['car']['t']; DROPS=[(KK,S['water']['t']),(cq('end',3),BB)]
HITS=[(KK,24),(SW,16),(CD,16),(SC,10),(cq('end',4),12),(BB,24)]
def draw(im,t):
    big(im,t,-.1,KK,'GOOOAL?',300,195,Wt); big(im,t,KK,S['run']['t'],'OOPS.',300,230)
    big(im,t,S['run']['t'],cq('run',1),'1. RUN!',300,225)
    if cq('run',1)<=t<S['water']['t']: big(im,cq('run',1)+1,cq('run',1),S['water']['t'],'%d M'%min(400,int((t-cq('run',1))/max(.1,(S['water']['t']-cq('run',1)-.4))*400)),300,260); note(im,t,cq('run',1),S['water']['t'],'400 m = a quarter mile',470,60)
    w=S['water']['t']
    if w+.12<=t<cq('water',1): cross(im,W/2,330,popk(t-w-.12))
    big(im,t,cq('water',1),S['swat']['t'],'HELLO.',300,220,Wt)
    if S['swat']['t']+.12<=t<SW: cross(im,W/2,330,popk(t-S['swat']['t']-.12))
    big(im,t,SW,S['cover']['t'],'ALARM!',300,220,(240,60,52))
    big(im,t,S['cover']['t'],S['car']['t'],'2. COVER',300,205); big(im,t,S['car']['t'],S['sting']['t'],'3. INSIDE!',300,190)
    big(im,t,S['sting']['t'],S['doc']['t'],'4. SCRAPE',300,195); note(im,t,SC,S['doc']['t'],'A bank card works great',460,62)
    big(im,t,S['doc']['t'],cq('doc',0,.98),'15+ STINGS',300,165,(240,60,52)); 
    big(im,t,S['end']['t'],cq('end',2),'SAFE!',300,230); big(im,t,cq('end',3),cq('end',4),'BZZ?',300,230,Wt); big(im,t,BB,END,'BZZZZZ!',300,225,(240,60,52))
def buzzb(t,d,g=.35,n=5): 
    q=np.arange(int(d*SR))/SR; x=sum(np.sign(np.sin(2*np.pi*(196+17*k)*q+6*np.sin(2*np.pi*(3+k*.7)*q)))*(.6+.4*np.sin(2*np.pi*(2.1+k*.6)*q+k)) for k in range(n))/n; from scipy.signal import butter as B_,sosfilt as sf_; x=sf_(B_(2,[180,2600],'band',fs=SR,output='sos'),x); add(fxb,x*np.minimum(1,np.linspace(0,8,len(x)))*np.minimum(1,np.linspace(8,0,len(x))),t,g)
def sound(m):
    buzzb(0,KK+.1,.18,2); [thud(.15+k*.26,.4) for k in range(int(KK/.26)-1)]; thud(KK,1.7); add(fxb,boom(),KK,1.3); slide(KK+.02,300,1300,.45,.5); thud(KK+.62,.9); buzzb(KK+.25,S['water']['t']-KK-.2,.75)
    r=S['run']['t']; [thud(r+k*.157,.5) for k in range(int((S['water']['t']-r)/.157))]; add(fxb,ding(),S['water']['t']-.35,.4)
    w=S['water']['t']; add(fxb,buzz(),w+.12,.7); splash(w+.22,1.5); buzzb(w+.35,S['swat']['t']-w-.3,.5); [slide(w+.5+k*.21,280,600,.08,.3) for k in range(6)]; splash(cq('water',1)+.05,.6); slide(cq('water',1)+.15,300,800,.2,.4); splash(cq('water',1)+.95,.5)
    s=S['swat']['t']; add(fxb,buzz(),s+.13,.6); [add(fxb,whoosh(.13,600,3500),s+k*.18,.8) for k in range(int((SW-s)/.18))]; thud(SW,1.3); add(fxb,nz(.06,900,6000),SW,1.0); [add(fxb,tn(880 if k%2 else 660,.16,4,(1,.6,.4)),SW+.18+k*.19,.45) for k in range(int((S['cover']['t']-SW-.2)/.19))]; buzzb(cq('swat',1,.45),S['cover']['t']-cq('swat',1,.45)+.1,.8)
    c=S['cover']['t']; buzzb(c,S['car']['t']-c,.6); add(fxb,whoosh(.3,500,3200),c+.25,1.0); thud(c+1.0,1.1); slide(c+1.0,500,250,.15,.4)
    a=S['car']['t']; buzzb(a,CD-a,.7); thud(CD,1.6); clank(CD,.5); buzzb(CD+.05,S['sting']['t']-CD,.18); [add(fxb,tn(1400,.03,50),CD+.1+k*.13,.3) for k in range(int((S['sting']['t']-CD-.1)/.13))]
    [thud(S['sting']['t']+.05+k*.57/2,.3) for k in range(int((SC-S['sting']['t'])/.285))]; add(fxb,nz(.18,2500,9000),SC-.05,1.1); slide(SC+.06,900,2000,.2,.5); add(fxb,nz(.2,2500,9000),SC+.75,.7)
    d=S['doc']['t']; [slide(d+k*.12,500+70*k,760+70*k,.07,.35) for k in range(7)]; [thud(cq('doc',1)+k*.19,.5) for k in range(int((S['end']['t']-cq('doc',1))/.19))]
    [add(fxb,tn(f,.5,5),S['end']['t']+.05+i*.1,.28) for i,f in enumerate((523,659,784))]; buzzb(cq('end',3)-.05,BB-cq('end',3)+.1,.3,2); add(fxb,boom(),BB,1.4); buzzb(BB,END-BB+.6,1.1); [thud(BB+.1+k*.15,.8) for k in range(int((END-BB)/.15))]; cluck(BB+.3,.6); finale()
