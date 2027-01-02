OFF,LT,WY,BK,BE,FT,EN=[S[k]['t'] for k in('off','light','why','brake','belt','foot','end')]; HAPPY=EN
LO=cq('light',0,.72); CR=cq('why',0,.78); BO_=BK+.5; PK=cq('brake',2)+.45; WU=cq('belt',1); KB=cq('end',3); Z=cq('end',4)+1.15
HITS=[(.1,5),(CR,18),(KB,8),(Z,8)]
DROPS=[(Z-.5,Z)]
ENDY=1420
def draw(im,t):
    facts(im,t,[(OFF,'Pull completely off the|road, as far as you can'),(LT,'Turn off every light,|or drivers will follow you'),(BK,'Foot off the brake pedal.|Use the parking brake'),(BE,'Seatbelt on, windows|up, and wait it out'),(FT,'Outside? Cover your nose|and mouth, and get low'),(EN,None)])
def sound3():
    cuts3(); amb('engine',0,OFF,.22); amb('wind',0,OFF,.25); amb('rumble',0,LT,.25); cluck3(.6,.4); squawk(1.5,.5)
    amb('engine',OFF,cq('off',1)+.9,.25); play('tires',cq('off',1)-.05,.5,0,.9); play('mud',cq('off',1)+.5,.3); amb('wind',OFF,WY,.30); squawk(cq('off',2)+.2,.5)
    play('snap',LO,1.0); play('pop1',cq('light',1)+.1,.35); cluck3(cq('light',2)+.4,.4)
    amb('wind',WY,BK,.30); amb('engine',WY+.2,CR,.35,0,1.2); play('carhorn',CR-.55,.5,0,.5); play('crash',CR,1.0,0,1.2); squawk(CR+.08,1.0); play('hiss',CR+.3,.3,0,.8)
    amb('wind',BK,BE,.10); play('snap',BO_,.9); play('pop1',BO_+.03,.4); amb('rattle',PK-.2,PK,.35,0,1.6); play('thud3',PK,.9); cluck3(PK+.25,.4)
    amb('wind',BE,FT,.42); play('snap',BE+.6,1.0); add(fxb,sweep(300,520,.35),WU,.18); play('thud3',WU+.35,.5); squawk(WU+.6,.5)
    amb('wind',FT,EN,.5); play('cloth1',cq('foot',1),.6); play('pant1',cq('foot',1)+.3,.3,0,.8); cluck3(FT+.5,.3)
    amb('birds',EN,TOT,.10); cheer3(cq('end',1)-.05,.45); play('boing',KB,.5,0,.5); amb('drips',KB,Z,.05); play('gasp',cq('end',4)-.05,.3); play('mud',Z-.05,.7,0,.5,1.3); squawk(Z,.9); play('flap',Z+.1,.6); cluck3(Z+.9,.5)
