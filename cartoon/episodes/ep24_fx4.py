HAPPY=cq('end',1); LO=S['loo']['t']; BG=S['bags']['t']; SH_=S['shoes']['t']; ST=S['stick']['t']; AT=S['attic']['t']; EN=S['end']['t']
GE=cq('loo',1,.30); PL=cq('loo',2)+.80; FALL=cq('stick',1)+.42; OT=cq('attic',1,.62); n_=EN-OT; C1=OT+.14*n_; C2=OT+.38*n_; GV=cq('end',1,.45); PP=cq('end',3,.45); DROPS=[(cq('end',2),PP)]
NK=cq('shoes',1,.52)
HITS=[(GE,18),(PL,14),(FALL,14),(C1,12),(C2,20),(PP,10)]+[(cq('bags',2)+.2+.1*i,4) for i in range(6)]
FACTS=1; ENDY=1400
def draw(im,t):
    opener(im,t,LO)
    facts(im,t,[(LO,'Flood water can come up|your toilet. Block it first'),(BG,'No sandbags? Double garbage|bags, half full of water'),(SH_,'Must walk in it? Wear sneakers,|not rubber boots'),(ST,'Poke ahead with a stick.|Manholes can be open'),(AT,'Going up to the attic?|Take an axe'),(EN,None),(PP-.05,'Toasters open roofs','NOT A FACT')],
        tabs=('FACT 1  •  AUSTRALIA','FACT 2  •  JAPAN','FACT 3  •  JAPAN','FACT 4  •  JAPAN','FACT 5  •  NEW ORLEANS'))
    if SH_+.1<=t<cq('shoes',1): cross(im,W/2,610,.5*popk(t-SH_-.1))
def sound3():
    cuts3(); amb('rapids',0,LO,.5,2); amb('flow',0,BG,.14,5); squawk(.1,.6); play('splash1',.05,.6); play('splash3',1.1,.35,5,.5)
    cluck3(LO+.3,.4); amb('bubbles',LO+.6,GE,.5,2); play('splash1',GE-.04,1.1); amb('rapids',GE,PL,.75,6); squawk(GE+.05,.8); squawk(GE+.6,.6,1); play('thud2',PL,1.0); play('splash2',PL+.03,.6); cluck3(PL+.35,.4)
    amb('flow',BG,cq('bags',2),.10,4); cluck3(BG+.3,.45); b=cq('bags',1); c=cq('bags',2); N=c-b; play('flutter',b+.03,.5); amb('flow',b+.22*N,b+.66*N,.55,2); play('bubbles',b+.3*N,.4,1,1.0); play('cloth1',b+.72*N,.5)
    [(play('thud1',c+.20+.10*i,.55),play('splash3',c+.21+.10*i,.18,i%5,.3)) for i in range(6)]; squawk(c+.80,.5)
    amb('rain',SH_,NK,.5); amb('rapids',SH_,NK,.45,10); amb('wind',SH_,NK,.16); steps3(cq('shoes',1)+.05,NK,.34,.35,'splash3',1.2)
    play('thud1',NK+.10,.6); play('thud1',NK+.42,.4); play('bell',NK+.05,.4,0,.5); k=cq('shoes',2); amb('flow',k,ST,.6,7); play('bubbles',k+.1,.5,0,1.2); squawk(k+.5,.55); play('splash2',k+.75,.5)
    amb('rain',ST,AT,.5,3); amb('wind',ST,AT,.16); steps3(ST+.08,FALL,.34,.3,'splash3',1.2); [play('thud3',ST+.24+.48*i,.35,0,.2,1.4) for i in range(3)]; squawk(FALL-.02,.9); play('splash1',FALL+.08,1.1); play('bubbles',FALL+.25,.7,1,.9); play('splash2',FALL+.66,.6); squawk(FALL+.78,.6,1)
    amb('rain',AT,OT,.22,lo=100,hi=2500); amb('bubbles',AT,OT,.4,3); squawk(AT+.2,.5); play('whoosh2',cq('attic',1,.44)-.05,.6); play('thud2',cq('attic',1,.44)+.02,.3)
    amb('rain',OT,EN,.5,6); amb('wind',OT,EN,.16); [(play('woodcrack',q,1.1,0,.5),play('woodbreak',q,g)) for q,g in((C1,.7),(C2,1.3))]; play('boom',C2,.5,0,.8); play('whoosh1',C2+.1,.5); cluck3(C2+.45,.5)
    amb('rain',EN,TOT,.22,2,lo=100,hi=2500); amb('bubbles',EN,TOT,.35,5); amb('rumble',EN,TOT,.18); cluck3(GV-.25,.5); play('whoosh3',GV-.05,.5); play('pop2',GV+.22,.6); play('bell',PP-.02,.7,0,.5); play('pop1',PP,.7,2); squawk(PP+.25,.6); end3()
