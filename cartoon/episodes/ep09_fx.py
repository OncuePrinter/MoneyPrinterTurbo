HAPPY=S['end']['t']; DROPS=[(cq('small',1),cq('small',2)),(cq('end',2),cq('end',4))]
HITS=[(cq('small',2),20),(cq('under',1),12),(cq('race',0,.3),14),(cq('side',0,.4),10),(cq('spot',1),14),(cq('end',4),16)]
def draw(im,t):
    big(im,t,-.1,cq('small',1),'LOOK BACK!',300,160); big(im,t,cq('small',2),S['under']['t'],'RIP CURRENT',300,150,(240,60,52))
    if cq('under',0,.3)<=t<cq('under',1): cross(im,W/2,1050,popk(t-cq('under',0,.3),.12)*.55)
    big(im,t,cq('under',1),S['race']['t'],'OUT, NOT UNDER',300,125)
    if cq('race',0,.35)<=t<cq('race',1): cross(im,W/2,880,popk(t-cq('race',0,.35),.12)*.75)
    note(im,t,cq('race',1),cq('race',2),'Up to 2.4 m/s  =  8 ft/s',330,72); big(im,t,cq('race',2),S['float']['t'],'TIRED = DANGER',300,125,(240,60,52))
    big(im,t,S['float']['t'],S['side']['t'],'1. FLOAT',300,190); big(im,t,S['side']['t'],S['in']['t'],'2. SIDEWAYS',300,160); big(im,t,S['in']['t'],S['wave']['t'],'3. SWIM IN',300,175)
    big(im,t,cq('wave',1),S['spot']['t'],'HELP!',300,210,(240,60,52),-5); note(im,t,S['spot']['t'],cq('spot',1),'Waves here... but not here?',330,66); big(im,t,cq('spot',1),S['end']['t'],"IT'S A TRAP!",300,160,(240,60,52))
    big(im,t,cq('end',2),cq('end',4),'KEVIN??',300,190)
def sound(m):
    bed(250,1600,[(0,TOT,.45)],.40); rg=np.random.default_rng(5); t=.5
    while t<TOT: x=nz(1.6,300,3500)*np.hanning(int(1.6*SR)); add(fxb,x,t,.45); t+=rg.uniform(1.7,2.6)
    add(fxb,boom(),0,1.4); splash(.05,.7); cluck(.4,.3); slide(cq('small',1),700,300,.9,.45); add(fxb,boom(),cq('small',2),1.6); add(fxb,buzz(),cq('small',2),.8); splash(cq('small',2),.9)
    add(fxb,buzz(),cq('under',0,.3),.7); add(fxb,whoosh(.8,200,2200),cq('under',1),1.3)
    t=S['race']['t']
    while t<cq('race',2): splash(t,.5); t+=.24
    add(fxb,buzz(),cq('race',0,.35),.9); [add(fxb,whoosh(.45,300,2600),cq('race',1)+k*.5,.8) for k in range(4)]; slide(cq('race',2)+.1,380,140,1.0,.6); [add(fxb,whoosh(.4,300,1400),cq('race',2)+.3+k*.6,.6) for k in range(3)]
    splash(S['float']['t']+.35,1.0); [add(fxb,tn(f,.8,3),cq('float',1)+i*.14,.28) for i,f in enumerate((523,659,784))]
    t=S['side']['t']
    while t<S['in']['t']-.1: splash(t,.42); t+=.27
    t=cq('in',1)
    while t<S['wave']['t']-.1: splash(t,.55); t+=.27
    add(fxb,whoosh(.9,200,2500),cq('in',1),1.1); splash(S['wave']['t'],.6); slide(cq('wave',1),600,900,.2,.4); slide(cq('wave',1)+.5,600,900,.2,.4); [add(fxb,tn(196,.05,20,(1,.8,.6)),cq('wave',1)+k*.08,.22) for k in range(14)]
    add(fxb,tn(880,.3,6),S['spot']['t']+.3,.3); add(fxb,boom(),cq('spot',1),1.5); add(fxb,buzz(),cq('spot',1,.5),.7); yay(cq('end',1)); slide(cq('end',2),600,300,.3,.5); splash(cq('end',4)-.1,.8); x=tn(392,.3,3,(1,.7,.5,.3)); add(fxb,x,cq('end',4,.9),.45); add(fxb,x,cq('end',4,.9)+.35,.45); cluck(cq('end',4,1)+.25,.45); finale()
