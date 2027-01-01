TE=cq('log',1,.42); RN=cq('run',1); BI=S['bite']['t']; NB=cq('eyes',2)+.55; SP_=S['spin']['t']; CC=cq('end',2); HAPPY=S['safe']['t']; DROPS=[(cq('end',1,.8),CC)]
HITS=[(TE,14),(BI,14),(NB,12),(cq('safe',1)+.15,8),(CC,8)]
def draw(im,t):
    opener(im,t,S['run']['t'])
    if cq('run',3)<=t<BI: cross(im,W/2,560,.45*popk(t-cq('run',3)))
    facts(im,t,[(S['run']['t'],'Run in a straight line.|Zigzag is a myth'),(S['bite']['t'],'If it bites, fight back.|Hit the eyes, then the nose'),(S['spin']['t'],'If it spins,|spin with it'),(S['go']['t'],'When it lets go, get far|from the water'),(S['safe']['t'],'Stay 5 meters (16 feet)|back from the edge'),(S['end']['t'],'Never feed them. They|learn to come to people'),(cq('end',2),'Crocodiles want to be friends','NOT A FACT')])
def grr(t,g=.6,d=1.2,rate=.55): play('growl2',t,g,2,d*1.0,rate)
def snapj(t,g=.7): play('bone',t,g,0,.3,.9); play('thud2',t,g*.7)
def sound3():
    r=S['run']['t']; e=S['eyes']['t']; g=S['go']['t']; f=S['safe']['t']; z=S['end']['t']; b=cq('end',1)
    cuts3(); amb('birds2',0,TE,.10,lo=300); amb('flow',0,r,.16,3); cluck3(.08,.5); cluck3(.55,.4,2); play('splash1',TE,1.0); grr(TE,.9,1.0); squawk(TE+.05,.6); play('thud1',TE+.4,.4)
    steps3(r,BI,.157,.5,'mud'); [snapj(r+.35+k*.70,.5) for k in range(int((BI-r-.3)/.70))]; squawk(r+.5,.45); grr(r+1.2,.5)
    snapj(BI,1.1); play('splash1',BI+.05,.9); amb('rapids',BI,g+.4,.45,4); grr(BI+.15,.8,1.2); [play('fall2',cq('bite',2)+.05+k*.157,.6,0,None,1+.05*(k%3)) for k in range(4)]; squawk(BI+.7,.45)
    [(play('fall2',e+.17+k*.483,.8),play('splash3',e+.2+k*.483,.25,k%3)) for k in range(int((cq('eyes',2)-e-.1)/.483))]; grr(e+.5,.5); play('thud3',NB,1.1); play('fall1',NB,.5); grr(NB+.1,.7,.9,.7)
    [play('whoosh2',SP_+k*.37,.5,0,.35,1.3) for k in range(int((g-SP_)/.37))]; [play('splash2',SP_+k*.37+.1,.6) for k in range(int((g-SP_)/.37))]; squawk(SP_+.6,.5)
    play('splash1',g+.3,.8); steps3(g+1.1,cq('go',1),.19,.5,'mud'); [play('pant2',cq('go',1)+.1,.35,0,.9,.8)]; snapj(cq('go',1)+.3,.5)
    amb('birds2',f,TOT,.10,lo=300); amb('flow',f,TOT,.14,8); play('pop2',f+.35,.5); play('bubbles',cq('safe',1),.45,0,.5); play('splash3',cq('safe',1)+.15,.35,1,.5)
    [(play('whoosh3',b+k*.257,.25,0,.25,1.5),snapj(b+.12+k*.257,.45)) for k in range(int((CC-b-.1)/.257))]; [cluck3(b+.2+k*.7,.4,k) for k in range(2)]
    play('door',CC+.40,.3); grr(CC+.7,.7,1.2); squawk(CC+1.0,.55); end3()
ENDY=1440

FACTS=1
