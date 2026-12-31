CK=cq('choke',1,.52); CO=cq('why',1,.93); PO=S['pop']['t']; ME=cq('end',2,1)+.37; HAPPY=PO; DROPS=[(CK,S['cough']['t']),(cq('why',1,.6),PO+.1),(cq('end',1),ME)]
HITS=[(CK,22),(cq('push',1),16),(CO,20),(PO+.03,20),(cq('end',2),14),(ME,16)]+[(cq('push',0,.45)+.13+k/1.9,9) for k in range(3)]+[(cq('chair',1,.62)+.15+k/1.7,14) for k in range(2)]
def draw(im,t):
    big(im,t,-.1,CK,'YUM.',300,230,Wt); big(im,t,CK,S['cough']['t'],'CHOKING!',300,190,(240,60,52))
    big(im,t,cq('cough',1),S['call']['t'],'COUGH!',300,220)
    big(im,t,S['call']['t'],cq('call',2),'NO AIR?',300,200,(240,60,52)); big(im,t,cq('call',2),cq('call',3),'1. CALL',300,200); note(im,t,cq('call',3),S['fist']['t'],"Don't hang up!",330,96)
    big(im,t,S['fist']['t'],S['push']['t'],'2. FIST',300,200); big(im,t,S['push']['t'],S['chair']['t'],'3. IN + UP',300,185); note(im,t,S['push']['t'],S['chair']['t'],'Again and again until it pops out',455,56)
    big(im,t,S['chair']['t'],S['why']['t'],'4. CHAIR',300,190)
    if cq('why',0)<=t<CO: big(im,t,cq('why',0),CO,'WHY?',300,190,Wt)
    big(im,t,CO,PO,'POP!',300,260); big(im,t,PO,cq('pop',1),'POP!',300,280,rot=-6); note(im,t,cq('pop',2),S['end']['t'],'Hard pushes can hurt your insides',330,60)
    big(im,t,S['end']['t'],cq('end',1),'ALL ALONE.',300,170,Wt)
def pop_(t,g=1): add(fxb,sweep(180,900,.05),t,1.6*g); add(fxb,nz(.05,800,7000)*np.exp(-np.linspace(0,6,int(.05*SR))),t,1.4*g); add(fxb,boom(),t,1.0*g)
def cough(t,g=1): x=nz(.20,350,2600)*np.exp(-np.linspace(0,6,int(.20*SR))); add(fxb,x,t,1.5*g); add(fxb,sweep(260,150,.14),t,.5*g)
def grunt(t,g=1): thud(t,1.1*g); slide(t,180,320,.13,.45*g)
def crunch(t,g=.35): [add(fxb,nz(.03,2500,9000),t+k*.05,g) for k in range(3)]
def sound(m):
    add(fxb,boom(),0,1.2); clank(.35,.3); slide(cq('choke',1)+.1,700,180,.35,.6); add(fxb,buzz(),CK,.9); add(fxb,boom(),CK,1.4); [slide(CK+.2+k*.25,330,300,.10,.35) for k in range(4)]
    t=S['cough']['t']+.40
    while t<S['call']['t']-.1: cough(t,.7 if t<cq('cough',1) else 1.2); t+=1/3
    add(fxb,buzz(),S['call']['t']+.1,.6); [add(fxb,tn(f,.09,10,(1,.2)),cq('call',2)+.05+k*.12,.5) for k,f in enumerate((1209,1336,1477))]; [add(fxb,tn(440,.35,1.5,(1,.0,.0))+tn(480,.35,1.5,(1,.0,.0)),cq('call',2)+.5+k*.6,.22) for k in range(2)]; clank(cq('call',3),.3); slide(cq('call',3)+.9,900,1300,.12,.3)
    thud(S['fist']['t']+.35,.7); thud(cq('fist',1)+.4,.9); slide(cq('fist',1)+.4,900,500,.15,.4); [grunt(cq('push',0,.45)+.13+k/1.9) for k in range(4) if cq('push',0,.45)+.13+k/1.9<S['chair']['t']-.05]
    add(fxb,nz(.3,300,1600)*np.hanning(int(.3*SR)),S['chair']['t']+.1,.5); [grunt(cq('chair',1,.62)+.15+k/1.7,1.3) for k in range(2)]; [add(fxb,whoosh(.25,400,2600),cq('why',1)+.17+k/1.5,.9) for k in range(2)]; [add(fxb,nz(.03,300,1500),cq('why',1,.6)+k*.05,.5) for k in range(int((CO-cq('why',1,.6))/.05))]; riser(CO,.7,.5)
    pop_(CO,1.2); x=nz(.7,3000,12000)*np.linspace(1,0,int(.7*SR)); add(fxb,x,CO+.03,.5); pop_(PO,1.4); slide(PO+.05,500,1600,.35,.5); add(fxb,whoosh(.7,300,2500),cq('pop',1),1.0); [add(fxb,tn(f,.7,4),cq('pop',1)+i*.09,.25) for i,f in enumerate((523,659,784))]; [add(fxb,nz(.05,300,2200),cq('pop',2)+k*.24,.5) for k in range(5)]
    [add(fxb,tn(f,.5,5),S['end']['t']+.1+i*.12,.25) for i,f in enumerate((659,784))]; crunch(cq('end',1)+.05,.6); crunch(cq('end',1)+.35,.6); slide(cq('end',1)+.1,500,320,.3,.4); [crunch(cq('end',2)+k*.29,.7) for k in range(3)]; slide(ME-.45,1500,500,.42,.5); thud(ME,1.2); cluck(ME+.1,.5); finale()
