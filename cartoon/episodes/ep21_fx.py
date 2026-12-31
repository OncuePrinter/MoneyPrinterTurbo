BT=cq('bite',1)+.42; NK=cq('end',2,.55)+.42; AV=cq('hosp',2); WR=cq('tie',1); HAPPY=S['hosp']['t']; DROPS=[(BT,S['away']['t']),(cq('end',2)+.2,END)]
HITS=[(BT,24),(cq('suck',1)+.6,10),(WR+.1,16),(AV,14),(cq('end',2)+.3,16),(NK,20)]
def draw(im,t):
    big(im,t,-.1,cq('bite',1),'SSSSS...',300,210,Wt); big(im,t,BT,S['away']['t'],'CHOMP!',300,220,(240,60,52))
    big(im,t,S['away']['t'],cq('away',1),'1. BACK UP',300,175)
    if cq('away',1)+.1<=t<cq('away',2): cross(im,W/2,330,popk(t-cq('away',1)-.1))
    big(im,t,cq('away',2),S['suck']['t'],'COLOR? SIZE?',300,150)
    if S['suck']['t']+.15<=t<cq('suck',1): cross(im,W/2,330,popk(t-S['suck']['t']-.15))
    big(im,t,cq('suck',1),S['tie']['t'],'YUCK.',300,240,(140,235,90))
    for a,b in((S['tie']['t'],cq('tie',0,.36)),(cq('tie',0,.36),cq('tie',0,.68)),(cq('tie',0,.68),WR)):
        if a+.18<=t<b: cross(im,W/2,300,popk(t-a-.18))
    big(im,t,WR,S['ring']['t'],'WORSE!',300,220,(240,60,52))
    big(im,t,S['ring']['t'],cq('ring',1),'2. RINGS OFF',300,150); big(im,t,cq('ring',1),S['still']['t'],'IT SWELLS',300,180)
    big(im,t,S['still']['t'],cq('still',1),'3. STAY STILL',300,150)
    if cq('still',1)+.1<=t<S['hosp']['t']: cross(im,W/2,330,popk(t-cq('still',1)-.1))
    big(im,t,S['hosp']['t'],cq('hosp',1),'4. HOSPITAL',300,165); big(im,t,AV,S['end']['t'],'ANTIVENOM',300,175)
    big(im,t,cq('end',1),cq('end',2),'LONG. GREEN.',300,150,Wt); big(im,t,cq('end',2)+.25,END,'KEVIN!!!',300,225,(240,60,52))
def hiss(t,d=.5,g=.6): x=nz(d,3500,11000); add(fxb,x*np.minimum(1,np.linspace(0,6,len(x)))*np.minimum(1,np.linspace(3,0,len(x))),t,g)
def rattle(t,d,g=.4): [add(fxb,nz(.018,3000,10000),t+k*.045,g) for k in range(int(d/.045))]
def sound(m):
    hiss(.15,.6); rattle(.2,BT-.3,.35); add(fxb,whoosh(.12,800,4500),BT-.10,1.2); thud(BT,1.6); add(fxb,nz(.05,1500,9000),BT,1.2); slide(BT+.05,600,1500,.35,.55); [thud(BT+.35+k*.17,.5) for k in range(5)]
    a=S['away']['t']; [thud(a+.05+k*.2,.5) for k in range(4)]; hiss(cq('away',1),.5,.5); add(fxb,buzz(),cq('away',1)+.1,.6); [slide(cq('away',2)+.2+k*.13,700,500,.07,.25) for k in range(6)]; add(fxb,ding(),cq('away',2)+.1,.4)
    s=S['suck']['t']; add(fxb,buzz(),s+.15,.6); [slide(s+.35+k*.32,300,900,.16,.5) for k in range(3)]; slide(cq('suck',1)+.1,500,130,1.0,.55); [slide(cq('suck',1)+.9+k*.3,220,110,.16,.6) for k in range(3)]
    for t in(S['tie']['t'],cq('tie',0,.36),cq('tie',0,.68)): add(fxb,whoosh(.15,600,3500),t,.9); thud(t+.18,.9); add(fxb,buzz(),t+.2,.5)
    slide(WR+.05,120,420,.7,.7); add(fxb,boom(),WR+.1,1.0)
    r=cq('ring',0,.42); slide(r,900,2100,.25,.4); add(fxb,ding(),r+.36,.5); slide(cq('ring',1)+.05,130,460,.8,.65)
    [add(fxb,tn(660,.10,20),S['still']['t']+.1+k*.55,.25) for k in range(2)]; add(fxb,buzz(),cq('still',1)+.1,.6); [thud(cq('still',1)+k*.196,.6) for k in range(int((S['hosp']['t']-cq('still',1))/.196))]
    h=S['hosp']['t']; [thud(h+k*.17,.4) for k in range(int((cq('hosp',1)-h)/.17))]; [add(fxb,tn(880 if k%2 else 660,.2,3,(1,.4)),h+k*.24,.28) for k in range(4)]; add(fxb,whoosh(.3,400,2600),cq('hosp',1),.8); [add(fxb,tn(f,.6,4),AV+i*.08,.35) for i,f in enumerate((523,659,784,1047))]
    e=cq('end',2); [add(fxb,tn(1000,.05,40),S['end']['t']+.3+k*.6,.2) for k in range(4)]; riser(e+.3,.5,.4); hiss(e+.28,.9,.9); add(fxb,boom(),e+.3,1.2); rattle(e+.5,.8,.4); cluck(NK,.9); cluck(NK+.35,.7); [thud(NK+k*.16,.6) for k in range(6)]; finale()
