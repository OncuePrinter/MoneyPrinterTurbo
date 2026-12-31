HAPPY=S['end']['t']; Z=cq('end',3,1)+.05; TH=cq('tree',1)+.45*(cq('tree',1,1)-cq('tree',1)); CB=cq('car',2); DROPS=[(cq('hair',2),S['tree']['t']),(cq('end',2),Z+.42)]
HITS=[(cq('hair',2)+.3,16),(cq('tree',1),26),(TH,24),(cq('ground',1),22),(CB+.05,26),(cq('wait',1)+.25,10),(Z,30)]
def zapp(t,g=1): add(fxb,nz(.5,700,9000)*np.exp(-np.linspace(0,9,int(.5*SR))),t,1.5*g); add(fxb,boom(),t,1.7*g); x=nz(1.5,60,320)*np.exp(-np.linspace(0,4,int(1.5*SR))); add(fxb,x,t+.05,1.6*g)
def crackle(a,b,g=.6):
    r_=np.random.default_rng(int(a*10)); t=a
    while t<b: add(fxb,tn(r_.uniform(90,130),.05,20,(1,.9,.8,.7)),t,g); add(fxb,nz(.02,2500,10000),t,g); t+=r_.uniform(.03,.07)
def draw(im,t):
    big(im,t,-.1,cq('hair',1),'HAIR UP?',300,190); note(im,t,cq('hair',1),cq('hair',2),'Static in the air = strike coming',330,60)
    if cq('tree',0,.3)<=t<cq('tree',1): cross(im,W/2,560,popk(t-cq('tree',0,.3),.12)*.8)
    big(im,t,TH,S['ground']['t'],'IT JUMPS!',300,190,rot=4)
    if cq('ground',0,.3)<=t<cq('ground',1): cross(im,W/2,640,popk(t-cq('ground',0,.3),.12)*.7)
    big(im,t,cq('run',1),cq('run',1,.52),'BUILDING',300,180); big(im,t,cq('run',1,.52),S['car']['t'],'METAL ROOF CAR',300,115)
    if cq('car',1,.25)<=t<CB: cross(im,W/2,1000,popk(t-cq('car',1,.25),.12)*.75)
    note(im,t,CB+.5,S['touch']['t'],'It flows around the outside',330,66); big(im,t,cq('touch',0),cq('touch',0,.48),'WINDOWS UP',300,140); big(im,t,cq('touch',0,.48),S['wait']['t'],"DON'T TOUCH",300,150,(240,60,52))
    if S['wait']['t']<=t<cq('wait',1): m=30*(1-min(1,(t-S['wait']['t'])/(cq('wait',1)-S['wait']['t']-.2))); put(im,lab(f'{int(m):02d}:00',170,Wt,bg=(30,40,70)),W/2,330,popk(t-S['wait']['t']))
    note(im,t,cq('wait',1),S['end']['t'],'Up to 16 km  /  10 miles away',330,66)
    big(im,t,Z,Z+.42,'ZAP!',330,300,(255,240,120),-6)
    for h in(cq('tree',1),TH,cq('ground',1),CB+.05,Z):
        if 0<=t-h<.10: im.paste(Image.blend(im,Image.new('RGB',im.size,(235,242,255)),.65*(1-(t-h)/.10)))
def sound(m):
    bed(1500,7000,[(S['tree']['t'],TOT,.28)],.40); bed(60,240,[(0,TOT,.5)],.45); add(fxb,boom(),0,1.4); cluck(.4,.35); crackle(cq('hair',1)-.2,cq('hair',2),.25); slide(cq('hair',1)-.1,300,1100,.35,.5); zapp(cq('hair',2)+.3,.6); zapp(cq('hair',2)+.9,.45)
    add(fxb,buzz(),cq('tree',0,.3),.8); zapp(cq('tree',1)); zapp(TH,.7); crackle(TH,S['ground']['t']-.05,.6); add(fxb,buzz(),cq('ground',0,.3),.7); zapp(cq('ground',1),.9); crackle(cq('ground',1)+.2,S['run']['t']-.05,.5); cluck(cq('ground',1)+.4,.45)
    t=S['run']['t']
    while t<S['car']['t']: add(fxb,nz(.06,300,2200),t,.6); t+=.185
    zapp(cq('run',1)+.5,.35); add(fxb,buzz(),cq('car',1,.25),.8); clank(CB,.5); zapp(CB+.05); crackle(CB+.15,CB+1.7,.45); slide(CB+.15,1400,120,.9,.4)
    slide(S['touch']['t']+.2,260,420,.7,.6); add(fxb,buzz(),cq('touch',0,.6),.8)
    for k in range(6): add(fxb,tn(1900,.03,90),S['wait']['t']+k*.38,.45)
    zapp(cq('wait',1)+.25,.4); zapp(cq('wait',1)+.8,.3); [add(fxb,tn(f,.5,4),S['end']['t']+.1*i,.25) for i,f in enumerate((523,659))]; slide(cq('end',2),700,350,.25,.5); riser(Z,.8,.5); zapp(Z,1.3); crackle(Z,Z+.42,.7)
    [add(fxb,nz(.9,2500,8000)*np.linspace(1,0,int(.9*SR))**2,Z+.45,.35)]; cluck(Z+.85,.5); finale()
