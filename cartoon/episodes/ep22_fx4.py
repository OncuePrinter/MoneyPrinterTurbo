FW=cq('fire',1,.45); TH=cq('water',1,.40); W2,W3=cq('why',0,.32),cq('why',0,.60); OFF=cq('heat',0,.5)+.12; CL=cq('lid',0,.62); RE=cq('wait',1,.48); DS=cq('big',1,.36)+.08; OH=cq('end',3); EGQ=cq('end',4); HAPPY=S['end']['t']; DROPS=[(OH,END)]
HITS=[(TH,18),(W3,14),(CL,6),(RE,14),(DS,10),(EGQ,6)]
def draw(im,t):
    opener(im,t,S['water']['t'])
    if S['water']['t']+.12<=t<TH: cross(im,W/2,560,.45*popk(t-S['water']['t']-.12))
    facts(im,t,[(S['water']['t'],'Water on burning oil|makes a fireball'),(S['why']['t'],'Water sinks, turns to steam|and throws the oil out'),(S['heat']['t'],'Turn off the heat and|slide a lid on'),(S['wait']['t'],'Leave the lid on until|the pan is cool'),(S['big']['t'],'Too big? Get out, shut the|door, call for help'),(S['end']['t'],None),(cq('end',5),'Kevin forgives you','NOT A FACT')])
def fire(a,b,g=.5): amb('fire',a,b,g,(a*1.7)%5); amb('rapids',a,b,g*.35,(a*3)%20,.5,60,700)
def boomf(t,g=1): play('boom',t,g,0,1.1,1.1); play('whoosh1',t-.03,g*.9,0,.9,.7)
def sound3():
    u=S['water']['t']; w=S['why']['t']; h=S['heat']['t']; l=S['lid']['t']; a=S['wait']['t']; b=S['big']['t']; c=cq('big',1); e=S['end']['t']; cuts3()
    fire(0,w,.7); amb('sizzle',0,TH,.25); squawk(.1,.6); squawk(FW+.1,.5,1); play('whoosh1',FW-.05,.5); play('splash2',TH-.25,.8); boomf(TH,1.3); squawk(TH+.3,.6)
    fire(w,W3,.35); play('bubbles',w+.1,.7,1,1.0); amb('sizzle',W2,W3+.2,.6); boomf(W3,1.3); fire(W3,h,.8); [play('fall2',W3+.3+k*.13,.3) for k in range(4)]
    fire(h,OFF,.5); play('finger',OFF,.8,2); play('pop3',OFF+.02,.7); fire(OFF,CL,.45); play('door',CL,.5); play('bell',CL,.25,0,.3,.7); play('thud2',CL,.5); amb('sizzle2',CL+.05,CL+.9,.3,1.4); cluck3(CL+.3,.4)
    [play('finger',a+.05+k*.2,.3,k,.06,1.3) for k in range(int((cq('wait',1)-a)/.2))]; play('door',cq('wait',1)+.2,.2); boomf(RE,1.0); fire(RE,b,.8); squawk(RE+.25,.6); play('door',min(RE+.75,b-.1),.5)
    fire(b,c,1.0); steps3(c,DS,.17,.5); play('door',DS,1.2); amb('birds2',c,e,.10,lo=300); fire(c,e,.15); [play('pop3',cq('big',1,.66)+k*.11,.4,0,None,1.5) for k in range(3)]; cluck3(DS+.5,.4)
    play('pant2',e,.4,0,.8,.8); play('door',cq('end',2)+.12,.3); amb('sizzle2',cq('end',2)+.2,OH,.35,1.4); cluck3(OH+.05,.6,0); cluck3(EGQ+.3,.5,2); cluck3(cq('end',5)+.35,.6,1); end3()
ENDY=1420

FACTS=1
