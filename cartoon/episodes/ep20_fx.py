S0=S['stall']['t']; BR=cq('stop',1)-.05; HIT=cq('why',1,.62); GH=cq('gate',0,.62)+.42; ST=cq('end',1); KV=cq('end',3)-.05; HAPPY=S['call']['t']; DROPS=[(cq('stall',1,.6),S['out']['t']),(S['stop']['t'],S['toward']['t']),(cq('why',1),S['call']['t']),(cq('end',2),KV)]
HITS=[(.33,14),(cq('stall',1),12),(BR,14),(HIT,26),(GH,20),(ST,12),(KV,18)]
def draw(im,t):
    big(im,t,.35,cq('stall',1),'CLUNK.',300,220,Wt); big(im,t,cq('stall',1),S['out']['t'],'UH OH!',300,230)
    big(im,t,S['out']['t'],cq('out',2,.42),'1. OUT!',300,230)
    if cq('out',2,.42)+.1<=t<S['stop']['t']: cross(im,W/2,330,popk(t-cq('out',2,.42)-.1))
    big(im,t,BR,S['toward']['t'],'1+ KM',300,250,(240,60,52)); note(im,t,BR+.1,S['toward']['t'],'Over half a mile to stop',460,60)
    big(im,t,S['toward']['t'],S['why']['t'],'2. TOWARD IT',300,150)
    big(im,t,S['why']['t'],cq('why',1),'I KNOW.',300,210,Wt); note(im,t,cq('why',1),HIT,'If you run the other way…',330,64); big(im,t,HIT,S['call']['t'],'SMASH!',300,225)
    big(im,t,S['call']['t'],S['gate']['t'],'3. CALL',300,220); note(im,t,cq('call',1),cq('call',2),'No sign? Call emergency services',460,54)
    big(im,t,S['gate']['t'],GH,'TRAPPED?',300,200,Wt); big(im,t,GH,S['end']['t'],'SNAP!',300,240)
def horn(t,d=.9,g=.8): x=sum(tn(f,d,.6,(1,.7,.5,.35)) for f in(311,370,440,554))*.3; add(fxb,x*np.minimum(1,np.linspace(0,20,len(x)))*np.minimum(1,np.linspace(12,0,len(x))),t,g)
def bells(a,b,g=.25):
    while a<b: add(fxb,tn(1245,.22,12,(1,.5,.6,.3)),a,g); a+=.27
def chug(a,b,dt=.16,g=.7):
    while a<b: add(fxb,nz(.09,120,1400)*np.exp(-np.linspace(0,5,int(.09*SR))),a,g); thud(a,.35*g); a+=dt
def squeal(t,d,g=.6): q=np.linspace(0,1,int(d*SR)); x=np.sin(2*np.pi*np.cumsum(2300+260*np.sin(q*50))/SR)*.5+nz(d,2500,7000)*.7; add(fxb,x*np.minimum(1,np.linspace(0,10,len(x)))*np.minimum(1,np.linspace(6,0,len(x))),t,g)
def steps(a,b,dt=.157,g=.5):
    while a<b: thud(a,g); a+=dt
def crash(t,g=1): add(fxb,nz(.6,200,8000)*np.exp(-np.linspace(0,6,int(.6*SR))),t,1.9*g); add(fxb,boom(),t,1.7*g); [clank(t+k*.13,.7*g) for k in range(5)]
def sound(m):
    add(fxb,nz(.35,80,600),0,.7); clank(.33,.7); slide(.35,260,70,.4,.6); bells(cq('stall',1)-.1,S['stop']['t'],.22); horn(cq('stall',1)+.2,1.1,.5)
    o=S['out']['t']; add(fxb,sweep(200,800,.2),o+.02,.8); thud(o+.7,.9); steps(o+.75,cq('out',2,.42)); add(fxb,buzz(),cq('out',2,.42)+.1,.8); [slide(cq('out',2,.42)+.1+k*.3,170,135,.2,.5) for k in range(3)]
    s=S['stop']['t']; chug(s,BR,.11,1.0); horn(s+.05,.9,.8); squeal(BR,S['toward']['t']-BR,.8); chug(BR,S['toward']['t'],.15,.5)
    w=S['toward']['t']; steps(w+.15,S['why']['t']); bells(w,S['why']['t'],.16); chug(w,S['why']['t'],.16,.4); slide(cq('toward',0,.42)-.2,500,1100,.18,.5)
    chug(cq('why',1),HIT,.09,1.0); horn(cq('why',1),HIT-cq('why',1)+.2,.8); crash(HIT,1.3); add(fxb,whoosh(.8,300,2600),HIT+.1,1.2); crash(HIT+.95,.4)
    c=cq('call',1); [add(fxb,tn(f,.10,9,(1,.2)),c+.12+k*.12,.5) for k,f in enumerate((1209,1336,1477,1336,1209,1477))]; [add(fxb,tn(440,.35,1.5,(1,))+tn(480,.35,1.5,(1,)),c+1.0+k*.55,.22) for k in range(2)]
    g=S['gate']['t']; bells(g,GH,.2); add(fxb,nz(.5,80,700),cq('gate',0,.62),1.0); slide(cq('gate',0,.62),90,260,.45,.7); add(fxb,nz(.08,800,8000)*np.exp(-np.linspace(0,5,int(.08*SR))),GH,2.2); [clank(GH+.05+k*.14,.35) for k in range(4)]; thud(GH,1.4)
    e=S['end']['t']; squeal(e,ST-e+.1,.7); psh=nz(.7,900,7000)*np.linspace(1,0,int(.7*SR)); add(fxb,psh,ST+.05,.7); thud(ST,1.0); yay(ST+.1,.3)
    horn(KV+.02,.28,.9); horn(KV+.38,.7,.9); cluck(KV+.15,.6); cluck(KV+1.1,.5); [add(fxb,tn(f,.3,7),KV+.5+i*.14,.25) for i,f in enumerate((659,784,880,784))]; finale()
