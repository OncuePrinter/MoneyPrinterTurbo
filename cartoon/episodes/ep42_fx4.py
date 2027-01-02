SY,SH_,SRT,WT,SG,EN=[S[k]['t'] for k in('stay','shade','shirt','water','sign','end')]; HAPPY=EN
BU=cq('shade',2); CU=BU+.95; DK=cq('water',1); MI=cq('sign',2); RV=cq('end',3)-.08
HITS=[(.1,6),(BU,6),(RV,12)]
DROPS=[(RV-.5,RV)]
ENDY=1420
def draw(im,t):
    facts(im,t,[(SY,'Stay with the car. It is|easier to spot than you'),(SH_,'Rest in its shade, up|off the burning sand'),(SRT,'Stay covered. Bare skin|dries you out faster'),(WT,'Drink when you are|thirsty. Do not save it'),(SG,'Big sign, hood up, and|flash a mirror at the sky'),(EN,None)])
def heli(a,b,g): amb('flap',a,b,g,0,1.5)
def sound3():
    cuts3(); amb('wind',0,TOT,.07); play('engine',0,.5,0,.5); play('hiss',.15,.6,0,1.4); play('thud2',.28,.6); squawk(1.1,.4); cluck3(1.9,.4)
    steps3(SY,cq('stay',1)-.1,.17,.4); play('boing',cq('stay',1)-.1,.35,0,.5); heli(cq('stay',2),SH_,.35)
    play('thud3',SH_+.55,.5); play('sizzle',BU,.9,0,1.0); squawk(BU+.1,.8); [play('boing',BU+.35*i,.3,0,.4) for i in range(3)]; play('thud3',CU,.8); play('pant1',CU+.35,.35,0,.8,.8)
    play('cloth1',SRT+.1,.6); amb('sizzle2',cq('shirt',1),WT,.15); cluck3(cq('shirt',1)+.6,.4)
    play('pop2',DK-.02,.7); [play('pop1',DK+.25+.22*i,.4,0,.15,.7) for i in range(5)]; cluck3(cq('water',3)+.6,.4)
    [play('pop1',SG+.15+.06*i,.28,0,.08,1+.03*i) for i in range(14)]; play('thud3',cq('sign',1)+.1,.7); play('bell1',MI+.05,.6); cluck3(MI+.5,.35)
    heli(EN,RV,.4); cheer3(EN+.05,.45); cheer3(cq('end',1),.3); play('boing',RV+.05,.5,0,.6); play('splash2',RV+.05,.8); squawk(RV+.35,.5); play('thud3',RV+.45,.6); amb('bubbles',RV,TOT,.2); cluck3(RV+1.3,.6)
