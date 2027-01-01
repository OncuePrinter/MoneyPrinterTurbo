BA,FI_,UP,FO,WA,SY,EN=[S[k]['t'] for k in('back','fish','up','foot','wait','stay','end')]; HAPPY=EN
RN=cq('back',2); W1=cq('back',1,.45); W2=cq('stay',1); GO=cq('end',4)+.95; DROPS=[(cq('end',3),GO)]
HITS=[(RN,10),(W2+.3,12),(GO+.35,8)]
ENDY=300
def draw(im,t):
    facts(im,t,[(BA,'If the sea pulls back,|a giant wave is coming'),(FI_,'It can hit in minutes.|Leave everything'),(UP,'Go uphill, or high up|in a strong building'),(FO,'Go on foot. Roads jam|when everyone drives'),(WA,"Don't wait for anyone.|Meet at the top"),(SY,'The first wave is often|not the biggest'),(EN,None)],tabs=('FACT 1','FACT 2','FACT 3','FACT 4','FACT 5  •  JAPAN','FACT 6'))
def roar(a,b,g=.6): amb('rumble',a,b,g); amb('rapids',a,b,g*.8,2,.7,60,2500)
def sound3():
    cuts3(); amb('birds',0,W1,.14); amb('flow',0,BA,.25,2,.8); [play('splash3',.3+.5*i,.3,i%4,.3) for i in range(4)]; cluck3(.9,.5)
    play('gasp',BA+.05,.6); roar(W1,RN,.5); roar(RN,FI_,1.0); play('boom',RN,.5,0,1.0); steps3(RN,FI_,.15,.5,'run1',1.0); squawk(RN+.05,.8)
    roar(FI_,UP,.35); [play('splash3',FI_+.15+.22*i,.35,i%4,.25) for i in range(4)]; play('snap',cq('fish',1)+.25,.6,0,.15); play('pop1',cq('fish',1)+.1,.3); squawk(cq('fish',2)+.1,.7); roar(cq('fish',2),UP,.6)
    steps3(UP,cq('up',2),.16,.45,'walk1',1.1); cluck3(UP+.5,.4); play('whoosh2',cq('up',2)+.1,.6); play('whoosh1',cq('up',2)+.7,.5); play('bell1',cq('up',3)+.1,.3)
    steps3(FO,WA,.15,.4,'run1',1.1); [play('carhorn',FO+x,.35,0,.3,r) for x,r in((.1,.9),(.5,1.1),(.95,1.0),(1.3,.85))]; amb('engine',FO,WA,.2)
    steps3(WA,cq('wait',2),.10,.35,'run1',1.2); cheer3(cq('wait',2)+.1,.45); cluck3(WA+1.4,.4)
    amb('wind',SY,EN,.2); roar(W2-.1,EN,1.0); play('boom',W2+.5,.6,0,1.0); squawk(W2+.2,.7)
    amb('birds',EN,TOT,.12,3); cheer3(cq('end',1)+.05,.5); cluck3(cq('end',2)+.3,.5); play('boing',cq('end',3)+.1,.35,0,.5); play('whoosh3',GO,.9); play('thud1',GO+.33,.7); amb('runleaf',GO+.35,TOT,.5); squawk(GO+.3,.9); cheer3(GO+.5,.3)
