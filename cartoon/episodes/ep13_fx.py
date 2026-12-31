FA=cq('fall',1,.55); KI=cq('kick',1); WA=cq('warm',0,.62); PL=cq('end',3)+.30; R1=cq('roll',1); HAPPY=WA; DROPS=[(FA,WA),(PL,END)]
HITS=[(FA,24),(cq('turn',2),10),(PL,22)]+[(KI+k/3,8) for k in range(5)]
def draw(im,t):
    big(im,t,-.1,cq('fall',1),'THIN ICE.',300,190,Wt); big(im,t,FA,S['breathe']['t'],'SPLASH!',300,220)
    big(im,t,S['breathe']['t'],cq('breathe',1),'GASP!',300,220,(130,215,255)); big(im,t,cq('breathe',1),cq('breathe',2),'1. FLOAT',300,195); note(im,t,cq('breathe',2),S['turn']['t'],'The shock passes in about a minute',330,54)
    big(im,t,S['turn']['t'],cq('turn',1),'2. TURN',300,200); note(im,t,cq('turn',1),S['kick']['t'],'Strongest ice: where you came from',330,54)
    big(im,t,S['kick']['t'],S['roll']['t'],'3. KICK!',300,210)
    big(im,t,S['roll']['t'],R1,'OUT!',300,220); 
    if R1<=t<cq('roll',2): cross(im,W/2,330,popk(t-R1)); 
    big(im,t,cq('roll',2),S['warm']['t'],'4. ROLL',300,210)
    big(im,t,S['warm']['t'],S['check']['t'],'5. WARM UP',300,165)
    big(im,t,S['check']['t'],cq('check',1),'CHECK IT',300,190,Wt); big(im,t,cq('check',1),S['end']['t'],'10 CM',300,240); note(im,t,cq('check',2),S['end']['t'],'4 inches of clear, solid ice',460,60)
    big(im,t,cq('end',2),cq('end',3),'A SAW?!',300,210,(240,60,52))
def ice(t,g=1): add(fxb,nz(.05,1500,9000)*np.exp(-np.linspace(0,7,int(.05*SR))),t,1.3*g); add(fxb,sweep(900,240,.09),t,.5*g)
def sawing(a,b,g=.5):
    while a<b: add(fxb,whoosh(.13,900,5200),a,g); a+=.135
def bub(t,g=.4): slide(t,300,700,.10,g)
def sound(m):
    add(fxb,nz(DUR if 'DUR' in globals() else 25,200,900)*.035,0,1); [ice(.40+k*.11,.8) for k in range(6)]; ice(FA,1.6); splash(FA+.08,1.5); add(fxb,boom(),FA,1.4); slide(FA,900,250,.3,.5)
    [add(fxb,whoosh(.16,700,3800),S['breathe']['t']+.05+k*.30,.9) for k in range(4)]; [add(fxb,whoosh(.55,300,1500),cq('breathe',2)+k*.6,.5) for k in range(2)]; [bub(cq('breathe',1)+k*.33,.25) for k in range(4)]
    splash(S['turn']['t']+.2,.6); slide(cq('turn',1),500,1000,.18,.5); add(fxb,ding(),cq('turn',2),.4)
    t=KI
    while t<S['roll']['t']-.1: splash(t,.45); t+=.30
    slide(KI+.4,200,520,.8,.4); thud(S['roll']['t']+.02,.8); add(fxb,buzz(),R1,.7); [ice(R1+.35+k*.10,.8) for k in range(6)]; [thud(cq('roll',2)+k*.34,.45) for k in range(5)]
    [add(fxb,nz(.03,1800,7000),S['warm']['t']+k*.17+.05*(k%3),.5) for k in range(14)]; add(fxb,whoosh(.4,300,2200),WA,1.1); [add(fxb,tn(f,.7,4),WA+.1+i*.09,.22) for i,f in enumerate((523,659,784))]
    [thud(S['check']['t']+.35+k*.35,.5) for k in range(3)]; slide(cq('check',1)-.05,400,900,.16,.5); add(fxb,ding(),cq('check',1)+.1,.5); [bub(cq('check',1)+.5+k*.4,.2) for k in range(5)]
    sawing(S['end']['t']+.03,PL-.05,.55); riser(PL,.6,.4); ice(PL,1.6); slide(PL,900,160,.35,.7); splash(PL+.15,1.5); add(fxb,boom(),PL+.1,1.2); cluck(PL+.75,.5); finale()
