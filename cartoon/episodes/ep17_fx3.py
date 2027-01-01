AV=.16; C1=cq('side',1); PK=cq('pocket',1); FZ=S['stuck']['t']; DG=cq('time',1); BK=cq('end',2)+.32; HAPPY=DG; DROPS=[(cq('end',1,.5),BK)]
HITS=[(AV,12),(C1,8),(S['swim']['t'],14),(BK-.3,12),(BK,18)]
def draw(im,t):
    note(im,t,C1+.1,cq('side',2),'130 km/h  (80 mph)',230,60); big(im,t,cq('side',2),S['swim']['t'],'SIDEWAYS',230,130)
    note(im,t,PK,cq('pocket',2),'Air pocket',230,64); note(im,t,cq('pocket',2),FZ,'One arm up',230,64)
    if S['time']['t']<=t<DG: s_=int((t-S['time']['t'])*100); big(im,S['time']['t']+1,S['time']['t'],DG,'%d:%02d'%((600-s_)//60,(600-s_)%60),240,150,Wt)
    note(im,t,DG,S['yell']['t'],'A beacon tells friends where to dig',230,52); big(im,t,cq('yell',1),S['end']['t'],'MYTH!',230,140,(240,60,52))
def sound3():
    sw=S['swim']['t']; p=S['pocket']['t']; T_=S['time']['t']; y=S['yell']['t']; e=S['end']['t']
    cuts3(); amb('wind',0,FZ,.18,5); play('woodcrack',AV-.05,.9,0,.5); play('boom',AV,1.0,0,2.0); amb('rumble',AV,p+.8,.8,3); amb('rapids',AV,p+.4,.35,lo=60,hi=1800,rate=.6); squawk(AV+.2,.6); squawk(1.6,.5,1)
    steps3(S['side']['t'],C1,.16,.5,'mud'); play('carhorn',C1+.35,.35,0,.5); amb('engine',C1,cq('side',2),.5,2,1.3); squawk(C1+.7,.5); steps3(cq('side',2),sw,.157,.5,'mud')
    play('splash1',sw,.9,rate=.7); play('thud2',sw,.9); [play('cloth2',cq('swim',1)+k*.27,.5) for k in range(5)]; [play('whoosh3',cq('swim',1)+k*.54,.3,0,.5) for k in range(3)]
    play('cloth1',PK,.5); play('whoosh1',cq('pocket',2),.5); [play('crunch',FZ+.05+k*.16,.5,0,None,.8) for k in range(5)]; play('thud2',FZ+.45,.8); amb('wind',FZ,T_,.10,hi=500); [play('heart',FZ+1.5+k*.85,.7,k) for k in range(3)]; [play('pant2',cq('stuck',2)+k*.9,.25,0,.8,.7) for k in range(2)]
    steps3(T_+.1,DG,.25,.45,'mud',1.2); [play('thud1',T_+.1+k*.5,.3) for k in range(5)]; play('splash3',DG,.5,5,.5); cheer3(DG+.1,.6); squawk(DG+.3,.45); play('bell1',cq('time',1,.8),.35,0,.5,1.5)
    play('horn2',y+.05,.35,0,1.2,1.7); cluck3(cq('yell',1)+.2,.5)
    [play('fall2',cq('end',1)-.05+k*.46,.7) for k in range(3)]; cluck3(cq('end',1),.5); [play('woodcrack',cq('end',1)+.45+k*.2,.5,k,.3) for k in range(3)]; amb('rumble',cq('end',2)-.3,BK+.3,.9,3); play('boom',BK-.25,1.0,0,1.5); play('splash1',BK,.9,rate=.7); play('thud2',BK+.1,.8); squawk(BK+.9,.5); end3()
