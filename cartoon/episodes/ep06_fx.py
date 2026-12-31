HAPPY=S['end']['t']; DROPS=[(cq('door',0),cq('door',1)),(cq('end',1),cq('end',3))]; T0=cq('sink',2); T1=S['swim']['t']; SM=cq('smash',1)+.55
HITS=[(cq('sink',1),16),(cq('door',0,.3),14),(cq('phone',0,.4),10),(cq('belt',1)+.35,12),(cq('window',1),10),(SM,26),(cq('out',1),10),(cq('out',2),10),(cq('end',3),20),(END,12)]
def draw(im,t):
    big(im,t,-.1,cq('sink',1),'60 SECONDS.',310,165)
    if T0<=t<T1:
        m=max(0,60*(1-(t-T0)/(T1-T0-.6))); red=m<15 and int(t*5)%2; put(im,lab(f'0:{int(min(59,m)):02d}',116,Wt,bg=(200,40,36) if m<15 else (30,40,70)),210,285,.55+.45*popk(t-T0,.25))
    if cq('door',0,.3)<=t<cq('door',1): cross(im,430,760,popk(t-cq('door',0,.3),.12)*.8)
    big(im,t,cq('belt',0),S['window']['t'],'1. BELTS',480,150); big(im,t,cq('window',0),S['smash']['t'],'2. WINDOWS',480,150); note(im,t,cq('smash',1),cq('smash',2),'Side window. Corner.',480,70); big(im,t,cq('smash',2),S['out']['t'],'NOT THE FRONT!',480,115,(240,60,52)); big(im,t,cq('out',0),S['swim']['t'],'3. OUT!',480,170)
    note(im,t,cq('swim',1),S['end']['t'],'Call your emergency number',330)
def sound(m):
    bed(250,1400,[(0,S['end']['t'],.45)],.40); add(fxb,boom(),0,1.4); splash(0,.9); cluck(.4,.35); rg=np.random.default_rng(2); t=cq('sink',1); i=0
    while t<S['swim']['t']: f=rg.uniform(180,420); slide(t,f,f*rg.uniform(1.5,2.2),rg.uniform(.04,.09),.45); t+=rg.uniform(.12,.35)
    t=T0
    while t<T1-.5: add(fxb,tn(2100 if i%2 else 1700,.03,90),t,.4); t+=.5-.3*(t-T0)/(T1-T0); i+=1
    add(fxb,buzz(),cq('door',0,.3),.9); [thud(cq('door',0)+.15+k*.31,1.0) for k in range(4)]; splash(cq('door',1,.75),1.0); add(fxb,buzz(),cq('phone',0,.4),.6); slide(cq('phone',1),500,1500,.3,.5)
    add(fxb,tn(1500,.05,60),cq('belt',1)+.35,1.4); add(fxb,whoosh(.25),cq('belt',1)+.38,.9); slide(cq('window',1),260,420,.9,.6); splash(cq('window',1)+.9,.5)
    thud(SM,1.6); x=nz(.6,3000,12000)*np.exp(-np.linspace(0,6,int(.6*SR))); add(fxb,x,SM,1.5); [add(fxb,tn(f,.4,9),SM+.03*k,.35) for k,f in enumerate((2637,3136,3520,2794,3951))]; add(fxb,buzz(),cq('smash',2),.8)
    add(fxb,whoosh(.4),cq('out',1),1); cluck(cq('out',1)+.2,.4); splash(cq('out',1)+.6,1.1); add(fxb,whoosh(.4),cq('out',2),1); splash(cq('out',2)+.5,1.2)
    [splash(S['swim']['t']+.2+k*.4,.5) for k in range(4)]; yay(S['end']['t']); add(fxb,boom(),cq('end',2),.8); add(fxb,boom(),cq('end',3),1.4); [add(fxb,tn(f,.4,3,(1,.6,.5,.3)),cq('end',2,.6),.35) for f in(392,494)]; cluck(cq('end',3)+.1,.5); finale()
