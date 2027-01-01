RD,BK,TH,DG,FN,EN=[S[k]['t'] for k in('red','back','throw','dodge','fence','end')]; HAPPY=EN
J=cq('dodge',1)+.10; BR=cq('end',4)+.95; DROPS=[(cq('end',3),BR)]; LAND=cq('fence',1)+.10; BG=cq('throw',1); JK=cq('throw',2)
HITS=[(.05,8),(J+.2,14),(LAND,16),(BR,26),(TH+.0,10)]
ENDY=1420
def draw(im,t):
    facts(im,t,[(RD,"Bulls can't see red.|Movement makes them charge"),(BK,'Back away slowly.|Never turn your back'),(TH,'Throw your bag or jacket.|It can distract him'),(DG,'Jump aside at the last second.|Bulls turn slowly'),(FN,"Get over a fence. If you|fall, get up fast"),(EN,None)])
def gal(a,b,g=.5,dt=.16): steps3(a,b,dt,g,'thud1',.9)
def snortf(t,g=.5): play('pant2',t,g,0,.45,.6)
def sound3():
    cuts3(); amb('birds',0,TOT,.10,3); amb('wind',0,TOT,.07)
    play('growl1',.1,.6,0,1.2,.55); [snortf(x,.5) for x in(.35,1.2)]; [play('thud3',x,.5,0,.2,.8) for x in(.25,.73,1.2,1.7)]; squawk(.9,.5); steps3(.1,RD,.12,.2,'flutter',1)
    c=cq('red',2); cluck3(RD+.5,.4); play('flutter',cq('red',1)+.33,.5); amb('rumble',c,BK,.25); [(play('cloth1',c+.1+.42*i,.5),play('thud3',c+.25+.42*i,.5,0,.2,.8)) for i in range(4)]; play('growl1',c+.1,.6,0,1.2,.55); snortf(c+.6)
    steps3(BK+.1,TH-.5,.5,.35,'run1',1); play('cloth1',BK+.3,.4); cluck3(cq('back',2)+.1,.5); play('boing',cq('back',2)+.75,.35,0,.5); play('whoosh4',cq('back',2)+.72,.3)
    gal(TH,cq('throw',3),.45); amb('rumble',TH,DG,.35); [(play('whoosh2',x-.02,.6),play('thud2',x+.55,.45)) for x in(BG,JK)]; d=cq('throw',3); play('growl1',d+.05,.7,0,1.2,.6); [play('cloth2',d+.2+.45*i,.6) for i in range(3)]; snortf(d+.5); [play('thud3',d+.3+.45*i,.5) for i in range(3)]
    gal(DG,cq('dodge',1)+.9,.7,.13); amb('rumble',DG,J+.7,.6); play('whoosh1',J+.05,1.0); play('whoosh3',J+.25,.8); play('thud2',J+.42,.6); squawk(J+.1,.7); b=cq('dodge',2); steps3(b,cq('dodge',3),.17,.4,'run1',1.1); cluck3(b+.3,.5); k=cq('dodge',3); play('tires',k+.05,.35,0,1.0,.8); [play('thud1',k+.1+.13*i,.45,i%3) for i in range(7)]; play('bell1',k+.75,.25)
    play('woodcrack',FN+.15,.4,0,.3); play('whoosh2',FN+.45,.5); squawk(FN+.3,.6); gal(FN,LAND+.1,.35); play('thud2',LAND,1.1); play('fall1',LAND,.5); steps3(cq('fence',2),EN,.17,.4,'run1',1.1)
    snortf(EN+.3,.35); cluck3(EN+.9,.5); k=cq('end',3); play('growl1',k+.05,.8,0,1.2,.55); [play('cloth1',k+.05+.4*i,.5) for i in range(4)]; [play('thud3',k+.1+.45*i,.5,0,.2,.8) for i in range(2)]; gal(BR-.25,BR+.8,.8,.12); play('woodbreak',BR,1.4); play('crash',BR,.5); play('boom',BR,.7,0,.9); squawk(BR+.25,.8); cluck3(BR+.9,.6)
