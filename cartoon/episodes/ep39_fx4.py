TE,CR,FR,HO,SE,EN=[S[k]['t'] for k in('temp','crack','front','horn','see','end')]; HAPPY=EN
B=cq('horn',1); KQ=cq('end',2); Z=cq('end',3)+1.55
HITS=[(.1,5),(B,10),(KQ,6)]
DROPS=[(Z-.5,Z)]
ENDY=1420
def draw(im,t):
    facts(im,t,[(TE,'About 11°C (20°F) hotter|in just ten minutes'),(CR,'Opening the window a bit|barely cools the car'),(FR,'Climb to the front doors.|They open from inside'),(HO,'The horn works even when|the car is turned off'),(SE,'See a kid in a hot car?|Call for help right away'),(EN,None)])
    if cq('crack',1)<=t<FR: cross(im,W*.80,1180,.5*popk(t-cq('crack',1)))
def sound3():
    cuts3(); amb('birds',0,TE,.08); [play('thud3',.1+.33*i,.55) for i in range(6)]; play('pant1',.9,.35,0,.9); cluck3(1.7,.35)
    amb('sizzle',TE+.3,CR,.18); add(fxb,sweep(220,760,1.9),TE+.25,.14); play('hiss',TE+2.0,.4,0,.6); play('flap',TE+1.3,.4); cluck3(TE+1.5,.4)
    add(fxb,sweep(520,300,.4),CR+.15,.16); play('boing',cq('crack',1),.4,0,.5)
    play('cloth1',FR+.35,.7); play('thud3',FR+1.1,.7); [play('snap',cq('front',2)+.15*i,.4,0,.1) for i in range(5)]; cluck3(cq('front',1)+.5,.3)
    t=B
    while t<SE-.3: play('carhorn',t,.55,0,.45); t+=.75
    squawk(B+.1,1.0); play('flap',B+.1,.7)
    amb('birds',SE,TOT,.10); [play('thud3',SE+.2+.4*i,.3) for i in range(7)]; play('pop2',cq('see',1),.5); cluck3(cq('see',2)+.4,.4)
    cheer3(EN+.05,.3); play('pant1',cq('end',0),.5,0,.9,.8); amb('sizzle2',KQ-.05,TOT,.35); play('boing',cq('end',3)+.05,.45,0,.5); cluck3(KQ+.4,.5); play('whoosh2',Z,.4); play('mud',Z+.5,.5,0,.3,1.5); play('pop2',Z+.5,.5); cluck3(Z+.8,.6)
