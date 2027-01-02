LV,VA,AS,HO,RO,EN=[S[k]['t'] for k in('lava','valley','ash','home','roof','end')]; HAPPY=EN
B2=cq('lava',1); MG=cq('ash',1); GG=cq('ash',3); CU=cq('home',1); FN=cq('home',2); CR=cq('roof',1,.78); RV=cq('end',3)-.08; Z=cq('end',3)+1.25
HITS=[(.1,20),(B2,10),(CR,20),(Z,14)]
DROPS=[(Z-.5,Z)]
ENDY=1420
def draw(im,t):
    facts(im,t,[(LV,'Lava is usually slow. Hot|gas clouds outrun a car'),(VA,'Avoid valleys and rivers.|Get to high ground'),(AS,'Ash is rock and glass.|Wear a mask and goggles'),(HO,'Stay inside. Close windows|and turn off the fans'),(RO,'Wet ash is heavy. It|can bring a roof down'),(EN,None)])
def sound3():
    cuts3(); add(fxb,boom()*1.0,.02,1.3); play('boom',.02,.9,0,1.6); amb('rumble',0,LV,.5); squawk(.9,.5); cluck3(1.6,.35)
    amb('bubbles',LV,B2,.3); amb('rumble',LV,B2,.2); amb('engine',B2,VA,.35,0,1.3); amb('rumble',B2,VA,.7); amb('fire',B2,VA,.3); squawk(B2+.4,.9); squawk(B2+1.5,.7)
    amb('flow',VA,AS,.12); amb('rumble',VA,AS,.4); steps3(cq('valley',2)-.25,cq('valley',2)+.55,.11,.5); play('pant1',cq('valley',2)+.7,.45,0,.8)
    amb('wind',AS,HO,.12); play('bell1',MG+.05,.5); [play('snap',MG+.1+.13*i,.3,0,.12,1.5+.05*i) for i in range(7)]; play('pop2',GG+.15,.8); cluck3(GG+.6,.4)
    amb('bees',HO,FN+.5,.06); play('cloth2',CU+.05,.9); play('thud3',CU+.4,.5); play('snap',FN+.35,1.0); add(fxb,sweep(300,90,.6),FN+.35,.15); cluck3(FN+.8,.4)
    amb('wind',RO,EN,.14); amb('rattle',CR-.5,CR,.3); play('woodcrack',CR-.35,.8); play('woodbreak',CR,1.0); play('thud1',CR+.25,1.2); play('crash',CR+.1,.6,0,1.0); squawk(CR+.1,.9)
    amb('birds',EN,RV,.10); play('gasp',cq('end',1),.3); amb('bubbles',RV,TOT,.5); play('boing',RV+.05,.45,0,.5); cluck3(RV+.7,.6); play('sizzle',Z,1.0,0,.9); squawk(Z+.02,1.2); play('flap',Z+.1,.9); squawk(Z+.6,.9)
