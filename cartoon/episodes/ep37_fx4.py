PE,SE,PI,HO,DE,EN=[S[k]['t'] for k in('pee','sea','pick','hot','dead','end')]; HAPPY=HO
FW=cq('sea',1); FR=cq('sea',2)+.55; BH=cq('pick',1); Z1=cq('dead',1)+.95; Z2=cq('end',3)+1.0
HITS=[(.08,8),(FR,10),(Z1,12),(Z2,14)]
DROPS=[(Z2-.5,Z2)]
ENDY=1420
def draw(im,t):
    facts(im,t,[(PE,'Peeing on it is a myth,|and can make it worse'),(SE,'Rinse with sea water.|Fresh water sets it off'),(PI,'Lift the strings off|with tweezers'),(HO,'Soak it in hot water|for 30 minutes'),(DE,'Dead jellyfish|can still sting'),(EN,None)])
    if cq('pee',1)-.2<=t<SE: cross(im,W*.66,1010,.5*popk(t-cq('pee',1)+.2))
    if FR+.2<=t<PI: cross(im,W*.52,800,.5*popk(t-FR-.2))
    if BH+.45<=t<HO: cross(im,W*.76,760,.45*popk(t-BH-.45))
def sea(a,b,g=.16): amb('rapids',a,b,g,0,.6,None,1400)
def sound3():
    cuts3(); sea(0,SE); play('sizzle',.05,.7,0,.6); play('pop2',.06,.8); steps3(.2,PE,.35,.35); cluck3(1.0,.4); squawk(.5,.35)
    steps3(PE,PE+.35,.09,.35,'walk1',1.5); cluck3(PE+.5,.5); amb('drips',PE+.4,SE,.2); play('boing',cq('pee',1),.4,0,.5)
    play('splash2',SE+.35,.6); amb('flow',SE+.35,FW,.3); amb('flow',FW+.35,PI,.22,1,1.3); [play('snap',FR+.05*i,.5,0,.2,1.3+.05*i) for i in range(9)]; play('sizzle',FR,.5,0,.8); squawk(FR+.1,.8)
    play('pop1',PI+.45,.5); play('rip1',PI+.5,.35,0,.9,1.2); play('pop2',PI+1.4,.5); play('whoosh2',BH,.4); cluck3(BH+.6,.45)
    sea(HO,DE); play('splash1',HO+.02,.6); amb('bubbles',HO,DE,.22); [play('pop1',cq('hot',1)+.5+.12*i,.22,0,.08,1.6) for i in range(13)]; play('bell',cq('hot',1)+2.1,.5); play('pant1',cq('hot',2)+.1,.5,0,.9,.7); cluck3(cq('hot',2)+.6,.4)
    sea(DE,TOT); [play('mud',DE+.45+.9*i,.35,0,.3,1.4) for i in range(3)]; play('sizzle',Z1,.9,0,.5); play('snap',Z1,.8); squawk(Z1+.05,1.0); play('flap',Z1+.1,.7)
    cheer3(EN+.05,.4); cluck3(cq('end',1)+.5,.45); play('boing',cq('end',2),.4,0,.5); play('pop1',cq('end',3)-.1,.6); play('sizzle',Z2,.9,0,.6); play('snap',Z2,.8); squawk(Z2+.03,1.1); play('boing',Z2+.05,.5,0,.6); play('flap',Z2+.1,.9); squawk(Z2+.7,.8); play('thud1',Z2+.92,.8)
