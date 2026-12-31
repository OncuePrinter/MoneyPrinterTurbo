HAPPY=S['climb']['t']; DROPS=[(cq('jump',0),cq('jump',1)),(cq('room',1,.8),END)]; SP=S['splash']['t']+.45
HITS=[(cq('ship',1),14),(cq('jump',0,.4),14),(SP,22),(cq('door',0,.5),12),(cq('climb',0,.3),10),(END,12)]
def draw(im,t):
    if t<cq('ship',1): big(im,t,-.1,99,'TITANIC.',300,190,Wt); big(im,t,-.03,99,'NO LIFEBOATS.',480,125)
    if cq('jump',0,.3)<=t<cq('jump',1): cross(im,W/2,560,popk(t-cq('jump',0,.3),.12)*.8)
    note(im,t,cq('jump',1),S['wait']['t'],'17 m  /  58 ft down',1130)
    note(im,t,cq('splash',1),cq('splash',2),'-2°C  /  28°F',330,76); note(im,t,cq('splash',2),S['door']['t'],'Breathe out. Slow.',330,76)
    if cq('door',1)<=t<S['climb']['t']: note(im,t,cq('door',1),S['climb']['t'],'10:00',330,120)
    big(im,t,cq('room',0,.35),cq('room',1),'2 SEATS!',330,150)
def sound(m):
    bed(300,1800,[(0,S['splash']['t'],.25),(S['splash']['t'],TOT,.45)],.30); add(fxb,boom(),0,1.4); cluck(.4,.3)
    x=tn(116,1.6,1.1,(1,.8,.6,.5)); add(fxb,x,cq('ship',1),.9); add(fxb,boom(),cq('ship',2),1); 
    for i in range(3): thud(S['coats']['t']+.5+i*.4,.9)
    slide(S['coats']['t']+.8,300,900,.15); cluck(cq('coats',1,.4),.25); add(fxb,buzz(),cq('jump',0,.35),1); slide(cq('jump',1),1200,150,1.1,.4); add(fxb,boom(),cq('jump',1)+1.1,1)
    slide(S['wait']['t'],70,130,1.3,.9); riser(S['splash']['t']+.4,.9,.4); splash(SP,1.6); add(fxb,boom(),SP,1.2); splash(SP+.15,.8); cluck(SP+.3,.4)
    for i in range(3): add(fxb,whoosh(.5,300,1800),cq('splash',2,.3)+i*.7,.5)
    clank(cq('door',0,.5),.3); thud(cq('door',0,.5),1.2); 
    for k in range(5): add(fxb,tn(1900,.03,90),cq('door',1)+k*.3,.4)
    splash(S['climb']['t']+.1,.8); thud(S['climb']['t']+.6,1.1); splash(S['room']['t']+cq('room',1)-S['room']['t'],1.0); slide(cq('room',1,.7),700,250,.5,.4); cluck(cq('room',1,1)+.05,.4); finale()
