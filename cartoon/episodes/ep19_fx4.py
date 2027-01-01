KK=.30; SW=cq('swat',1); CD=cq('car',0,.80); SC=cq('sting',0,.55); BB=cq('end',4)+.42; HAPPY=S['car']['t']; DROPS=[(cq('end',3),BB)]
HITS=[(KK,14),(SW,8),(CD,10),(BB,14)]
def draw(im,t):
    w=S['water']['t']
    opener(im,t,S['run']['t'])
    if w+.12<=t<cq('water',1): cross(im,W/2,560,.45*popk(t-w-.12))
    if S['swat']['t']+.12<=t<SW: cross(im,W/2,560,.45*popk(t-S['swat']['t']-.12))
    facts(im,t,[(S['run']['t'],'Angry bees can chase you|400 m (a quarter mile)'),(S['water']['t'],"Don't jump in water.|They wait above you"),(S['swat']['t'],'A squashed bee gives off|a smell that calls more'),(S['cover']['t'],'Cover your head and face.|Then get indoors'),(S['sting']['t'],'Scrape stingers out fast.|They keep pumping venom'),(S['doc']['t'],'Trouble breathing or 15+|stings? Go to a hospital'),(S['end']['t'],None),(cq('end',4),'A beehive makes a good hat','NOT A FACT')])
def bz(a,b,g=.4,lo=None): amb('bees',a,b,g,(a*3)%20,1.0,lo or 150,4500); amb('bee1',a,b,g*.3,(a*5)%25)
def sound3():
    r=S['run']['t']; w=S['water']['t']; s=S['swat']['t']; c=S['cover']['t']; a=S['car']['t']; st=S['sting']['t']; d=S['doc']['t']; e=S['end']['t']
    cuts3(); amb('birds2',0,KK,.15,lo=300); amb('birds2',d,cq('end',3),.10,lo=300); play('thud2',KK,1.0); play('woodcrack',KK,.5); play('whoosh2',KK+.05,.5); play('thud3',KK+.62,.6); squawk(KK+.15,.6); bz(KK+.2,w,.75)
    steps3(r,w,.157,.5,'mud'); squawk(r+.5,.45); play('splash1',w+.2,1.1); bz(w+.1,s,.45); amb('bubbles',w+.4,cq('water',1),.55,3); play('splash2',cq('water',1)+.05,.7); play('splash2',cq('water',1)+.95,.6)
    bz(s,c,.3); [play('whoosh3',s+k*.2,.35,0,.25,1.5) for k in range(int((SW-s)/.2))]; play('fall2',SW,.9); play('crunch',SW,.3); bz(cq('swat',1,.45),a,.7); play('cloth1',c+.2,.8); play('cloth2',c+.5,.6); play('thud1',c+1.0,.35); cluck3(c+1.1,.45)
    bz(a,CD,.8); play('door',CD,1.1); bz(CD+.03,st,.22,80); [play('pop3',CD+.15+k*.17,.25) for k in range(5)]; squawk(a+.3,.45)
    play('rip1',SC-.03,.35,rate=1.3); play('pop1',SC+.08,.5,2); play('rip1',SC+.75,.3,rate=1.4); [play('pop2',d+.05+k*.17,.3,0,None,1+.06*k) for k in range(6)]; steps3(cq('doc',1),e,.21,.4); cluck3(d+1.0,.4)
    play('pant2',e+.05,.4,0,.9,.8); cluck3(cq('end',2)+.9,.45); bz(cq('end',3)-.05,BB,.3); bz(BB,TOT,1.1); squawk(BB+.2,.6); steps3(BB+.1,END,.16,.4); end3()
ENDY=1400

FACTS=1
