CR,LW,TB,HE,SH_,EN=[S[k]['t'] for k in('car','low','tub','helm','shoe','end')]; HAPPY=EN
BRG=cq('car',1); BL=cq('car',2)-.05; JT=TB+.1+(cq('tub',1)-TB)*.55; MT=cq('tub',1)+.55; BK=cq('helm',2)+.45; GL=cq('shoe',1); DP=cq('end',5)+.95; DROPS=[(cq('end',4),DP)]
HITS=[(.0,20),(BL,16),(MT,18),(BK,16),(DP+.36,22),(SH_+.15,8)]
ENDY=300
def draw(im,t):
    if t<CR-.04: q=.06*max(0,1-t/.3)+.012*abs(np.sin(t*14)); put(im,lab('TORNADO!',144,(255,214,40),sw=18,font='mnt900',rot=3),W/2+5*np.sin(t*41),330,1+q)
    facts(im,t,[(CR,'A bridge is a wind tunnel.|Never hide under one'),(LW,'Go to the lowest floor, in a|middle room with no windows'),(TB,'Lie in the bathtub with|a mattress on top'),(HE,'Flying debris is the killer.|Wear a bike helmet'),(SH_,'Keep your shoes on. The|floor will be full of glass'),(EN,None)])
    for a,b in((CR+.55,BRG),(BL+.5,LW)):
        if a<=t<b: cross(im,W/2,600,.5*popk(t-a))
def storm3(a,b,g=.6): amb('wind',a,b,g,2,.8); amb('rumble',a,b,g*.8); amb('rapids',a,b,g*.25,3,.6,60,900)
def sound3():
    play('boom',0,.8,0,1.0); play('woodcrack',.05,.9); play('woodcrack',.9,.6); squawk(.05,.8); cuts3(); storm3(0,CR,.8); squawk(.9,.5); play('woodcrack',1.6,.4); storm3(CR,BRG,.9); amb('engine',CR,BRG,.35); play('tires',CR,.4,0,.7); storm3(BRG,BL,.7); storm3(BL,LW,1.5); play('whoosh1',BL-.1,1.1); squawk(BL+.05,.9); amb('flutter',BL,LW,.3)
    storm3(LW,TB,.5); steps3(LW+.5,cq('low',2)+.5,.13,.35,'walk1',1.2); cluck3(LW+.9,.4); play('bell1',cq('low',2)+.3,.3); play('bell1',cq('low',2)+.9,.35)
    storm3(TB,HE,.5); play('whoosh3',TB+.1,.5); play('thud2',JT,.8); play('thud1',JT+.2,.5); squawk(TB+.35,.5); play('whoosh2',MT-.2,.6); play('thud1',MT,1.2); play('cloth1',MT+.02,.9)
    storm3(HE,SH_,.6); play('bone',cq('helm',1)+.25,.8); play('bell',cq('helm',1)+.38,.35,0,.4); c=cq('helm',2); storm3(c-.1,SH_,.9); [play('whoosh4',c+.1+.3*i,.4) for i in range(4)]; play('bone',BK,1.3); play('bell',BK+.02,.5,0,.5); cluck3(BK+.3,.5); play('growl1',c+.5,.35,0,.8,1.4)
    play('thud1',SH_+.08,.6); play('thud1',SH_+.35,.4); amb('wind',GL,EN,.15); [play('crunch',GL+.15+.35*i,.6,i%4,.2,1.3) for i in range(6)]; [play('bell',GL+.17+.35*i,.07,0,.2,1.9) for i in range(6)]
    storm3(EN,TOT,.18); play('whoosh3',EN+.15,.5); play('thud2',EN+.45,.5); play('boing',cq('end',3),.35,0,.5); amb('flutter',cq('end',3)+.5,DP,.2); cluck3(cq('end',4)+.3,.5); add(fxb,sweep(1200,300,.4),DP,.3); squawk(DP,.9); play('thud1',DP+.37,1.2); play('crash',DP+.37,.4); cluck3(DP+1.0,.5)
