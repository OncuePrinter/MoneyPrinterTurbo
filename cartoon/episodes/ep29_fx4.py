ST_,BL,RE,TR,YE,EN=[S[k]['t'] for k in('still','bluff','real','tree','yell','end')]; HAPPY=EN
EA=cq('still',2); CH=cq('real',1)-.1; GR=cq('end',4)+.75; DROPS=[(cq('end',3),GR)]; BK_=cq('yell',2)
HITS=[(CH+.2*i,7) for i in range(6)]+[(GR+.1,16),(YE+.05,12)]
ENDY=1420
def draw(im,t):
    facts(im,t,[(ST_,"Don't run. Elephants hit|40 km/h (25 mph)"),(BL,'Ears wide open: it is|probably just a bluff'),(RE,'Ears back and trunk|curled: a real charge'),(TR,'Put something big|between you and it'),(YE,'Shout loudly. It may|back off'),(EN,None)])
def trump(t,g=.8,r=1.0): play('horn1',t,g,0,.9,r*1.15); play('growl1',t,g*.5,0,.9,1.2)
def stomp(a,b,g=.8,dt=.24): steps3(a,b,dt,g,'thud1',.62); amb('rumble',a,b,g*.5)
def sound3():
    cuts3(); amb('wind',0,TOT,.08); amb('birds2',0,TOT,.07,2); stomp(0,EA,.7); trump(.25,.6); squawk(.9,.5); play('tires',ST_+.3,.3,0,.3,1.3); cluck3(ST_+1.0,.5); steps3(ST_+.8,ST_+1.9,.07,.25,'run1',1.3); [play('whoosh4',EA+x,.35) for x in(.1,.55,1.0,1.4)]
    trump(BL+.05,.9); stomp(BL,cq('bluff',1),.4,.3); [play('cloth2',BL+.2+.45*i,.45) for i in range(6)]; cluck3(cq('bluff',1)+.4,.5); play('boing',cq('bluff',1)+.1,.3,0,.5)
    play('whoosh2',RE+.05,.5); play('growl1',RE+.2,.7,0,1.2,.5); play('heart',RE+.6,.8,0,1.0); stomp(CH,TR,1.1,.18); trump(CH+.15,1.0,.85); squawk(CH+.3,.8)
    stomp(TR,cq('tree',1),.7); steps3(TR,cq('tree',1),.15,.4,'run1',1.1); [play('thud2',cq('tree',i),.7) for i in(1,2,3)]; play('growl1',cq('tree',2)+.1,.4,0,.8,.6); cluck3(TR+1.0,.4)
    play('whoosh1',YE,.6); [play('horn1',YE+.1+.5*i,.3,0,.25,1.9) for i in range(3)]; squawk(YE+.3,.8); squawk(YE+.9,.7,1); stomp(BK_,EN,.5,.3); trump(BK_+.1,.5,1.25)
    play('pant1',EN,.35,0,.5); trump(cq('end',2)+.3,.35,2.0); cluck3(cq('end',2)+.7,.4); trump(cq('end',3)+.2,.4,2.0); play('whoosh3',GR,.9); play('pop2',GR+.08,.7); trump(GR+.15,.8); squawk(GR+.2,1.0); squawk(GR+.75,.8,1)
