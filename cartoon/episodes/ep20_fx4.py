BR=cq('stop',1)-.05; HIT=cq('why',1,.62); GH=cq('gate',0,.62)+.42; ST=cq('end',1); KV=cq('end',3)-.05; HAPPY=S['call']['t']; DROPS=[(HIT,S['call']['t']),(cq('end',2),KV)]
HITS=[(BR,12),(HIT,24),(GH,18),(ST,8),(KV,10)]
def draw(im,t):
    opener(im,t,S['out']['t'])
    if cq('out',2,.42)+.1<=t<S['stop']['t']: cross(im,W/2,560,.45*popk(t-cq('out',2,.42)-.1))
    facts(im,t,[(S['out']['t'],"Everybody out. Leave your|things. Don't push the car"),(S['stop']['t'],'A train can need over|1 km (half a mile) to stop'),(S['toward']['t'],'Run away from the tracks,|toward the train'),(S['why']['t'],'Run the other way and|wreckage flies at you'),(S['call']['t'],'Call the number on the|sign, or emergency services'),(S['gate']['t'],'Trapped by the gate?|Drive through. It breaks'),(S['end']['t'],None),(KV,'Chickens can drive trains','NOT A FACT')])
def horn3(t,d=1.2,g=.5,rate=1): play('horn2',t,g,0,d,rate)
def sound3():
    amb('wind',0,HAPPY,.05,lo=200); cuts3(); o=S['out']['t']; s=S['stop']['t']; w=S['toward']['t']; c=S['call']['t']; g=S['gate']['t']; e=S['end']['t']; y=S['why']['t']
    amb('bell1',0,s,.16); amb('train1',0,o,.40,8,lo=40,hi=3000); horn3(.15,1.0,.55); horn3(1.55,1.1,.75); squawk(.1,.55); squawk(1.0,.6,1); play('hiss',0,.3,2,1.5)
    play('door',o+.02,.6); play('fall2',o+.66,.7); steps3(o+.75,cq('out',2,.42),.16,.5); play('thud2',cq('out',2,.42)+.1,.5); [play('squeak',cq('out',2,.42)+.2+k*.3,.3,k) for k in range(0)]; cluck3(cq('out',2,.7),.4)
    amb('train1',s,w,.7,14,lo=40,hi=6000); horn3(s+.05,1.0,.7); play('tires',BR,.7,0,1.2); play('tires',BR+1.0,.5,0,1.0,.9)
    steps3(w+.1,y,.157,.5); amb('bell1',w,cq('why',1),.14); amb('train1',w,cq('why',1),.3,8,lo=40,hi=2500); squawk(w+.3,.4)
    amb('train1',cq('why',1),HIT,.75,14,lo=40,hi=6000); horn3(cq('why',1),1.3,.8); play('crash',HIT,1.5,0,.9); play('boom',HIT,1.1,0,1.2); play('whoosh2',HIT+.15,.7); play('woodbreak',HIT+.1,.5); play('thud3',HIT+.95,.6)
    [play('finger',cq('call',1)+.12+k*.13,.35,k,.06,1.5) for k in range(6)]; cluck3(c+.1,.3)
    amb('bell1',g,GH,.15); play('engine',cq('gate',0,.62)-.1,.55,0,1.0,1.25); play('woodcrack',GH-.02,1.2,0,.5); play('woodbreak',GH,1.1); play('woodcrack',GH+.35,.5,2); play('thud1',GH,.7)
    play('tires',e,.6,0,1.2); play('hiss',ST+.05,.6,3,1.1); cheer3(ST+.1,.35); horn3(KV+.02,.5,.6,1.25); horn3(KV+.65,1.0,.6,1.25); squawk(KV+.15,.6); squawk(KV+1.1,.5,1); end3()
ENDY=1330

FACTS=1
