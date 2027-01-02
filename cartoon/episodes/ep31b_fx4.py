DO,TA,BE,LI,PI_,EN=[S[k]['t'] for k in('door','table','bed','lift','pipe','end')]; HAPPY=EN
BNK=cq('door',2)-.13; P0=cq('lift',1,.45); DG=cq('lift',2); AG=cq('end',4)+.95+.45; DROPS=[(cq('end',4),AG)]
HITS=[(.0,20),(.1,16),(.7,12),(BNK,18),(AG,14),(AG+.4,10)]+[(x,9) for x in(TA+.1,BE+.1,LI+.1)]
ENDY=330
def draw(im,t):
    if t<DO-.04: q=.06*max(0,1-t/.3)+.012*abs(np.sin(t*14)); put(im,lab('EARTHQUAKE!',107,(255,214,40),sw=18,font='mnt900',rot=3),W/2+5*np.sin(t*41),330,1+q)
    facts(im,t,[(DO,'Stay inside. A doorway|is not safer, that is a myth'),(TA,'Get under a table, hold|its leg, move with it'),(BE,'In bed? Stay there, with a|pillow over your head'),(LI,'Press every button. Get out|at the first stop'),(PI_,"Trapped? Bang on a pipe.|Shouting fills you with dust"),(EN,None)],tabs=('FACT 1','FACT 2','FACT 3','FACT 4  •  JAPAN','FACT 5'))
    if TA-.95<=t<TA: cross(im,W/2,560,.5*popk(t-TA+.95))
def quake(a,b,g=.8): amb('rumble',a,b,g,1); amb('rattle',a,b,g*.35); amb('thunder2',a,b,g*.12,1,.6)
def wash(a,b,g=.5): amb('rumble',a,b,g*.5,3,1.6,80,900); amb('bubbles',a,b,g*.4,2,.8); [play('thud1',a+.17*i,g*.35,i%3,.12,1.5) for i in range(int((b-a)/.17))]
def sound3():
    play('crash',0,.7); play('boom',0,.9,0,1.0); squawk(.05,.7); cuts3(g=.2); quake(0,LI,.9); play('boom',.02,.7,0,1.0); [play('bell',.3+.37*i,.2,0,.25,1.5+.1*(i%3)) for i in range(4)]; squawk(.5,.6); cluck3(1.3,.4); play('woodcrack',1.0,.4)
    steps3(DO,DO+.6,.14,.4,'run1',1.1); [play('bell',DO+.25+.2*i,.25,0,.2,2.0) for i in range(4)]; play('door',cq('door',1)+.05,.6); play('thud2',BNK,1.2); play('bone',BNK+.02,.7); play('boing',BNK+.1,.35,0,.5)
    steps3(TA,TA+.5,.14,.4,'run1',1.1); [play('thud1',TA+.5+.4*i,.45,i%3) for i in range(6)]; squawk(TA+.6,.5); play('woodcrack',cq('table',2)+.3,.5)
    [play('woodcrack',BE+.3+.5*i,.25,0,.2,1.3) for i in range(3)]; play('cloth1',cq('bed',2)+.2,.8); squawk(BE+.5,.5)
    quake(LI,DG,.5); [play('pop1',P0+(DG-P0)*i/12,.5,0,.1,1.2+.06*i) for i in range(11)]; cluck3(P0+.4,.5); play('bell1',DG,.6); play('bell1',DG+.18,.5,0,None,1.2); play('whoosh2',DG+.05,.5); steps3(DG+.25,PI_,.15,.4,'run1',1.1)
    play('fall1',PI_,.5); play('drips',PI_+.3,.3); play('pant2',cq('pipe',1)+.3,.5,0,.5); play('pant2',cq('pipe',2)+.35,.6,0,.5,1.2); d=cq('pipe',3); [play('bell',d+.1+.42*i,.55,0,.35,1.25) for i in range(4)]; cluck3(d+.6,.35)
    wash(EN+.2,AG-.45,.7); play('pant1',EN,.4,0,.5); cluck3(EN+.9,.4); play('boing',cq('end',3),.3,0,.4); play('pop1',AG-.35,.6); cluck3(AG-.25,.4); play('boom',AG,.7,0,.9); wash(AG,TOT,1.4); play('rattle',AG,.8,0,1.0); squawk(AG+.1,1.0); amb('splash1',AG,TOT,.3)
