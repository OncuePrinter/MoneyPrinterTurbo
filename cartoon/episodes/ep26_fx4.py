BR,TE,SP_,IC,IN,EN=[S[k]['t'] for k in('breath','ten','spit','ice','in','end')]; HAPPY=IN
PO=cq('breath',2,.80); OU=cq('breath',3); MAN=cq('spit',2); C1=cq('ice',1); PR=cq('end',3)+.30; DROPS=[(PR-.5,PR)]
HITS=[(.1,8),(PO,24),(MAN+1.2,12),(C1+.12,14),(PR+.05,26)]
ENDY=330
def draw(im,t):
    facts(im,t,[(BR,'Never hold your breath.|The air inside you expands'),(TE,'You pass out in|10 to 15 seconds'),(SP_,'With no air pressure,|spit boils on your tongue'),(IC,"You don't explode|or freeze right away"),(IN,'Back inside in a minute?|You can survive'),(EN,None)])
    if TE+.4<=t<SP_: n=max(0,10-int((t-TE-.4)/(SP_-TE-.4)*10.99)); big(im,t,TE+.4,SP_,str(n),1180,210,Wt if n>3 else Rd,x=250)
    big(im,t,MAN+.45,IC,'1966',500,130)
    for a,b in((IC+.55,C1),(C1+.45,cq('ice',2))):
        if a<=t<b: cross(im,W/2,560,.5*popk(t-a))
def hum(a,b,g=.16): amb('rumble',a,b,g,lo=40,hi=300)
def sound3():
    cuts3(); hum(0,TOT); play('whoosh1',.02,.9,0,1.0,.7); amb('wind',0,1.1,.5,2); squawk(.4,.5); play('door',.0,.5); play('heart',1.3,.5,0,.9)
    play('gasp',BR+.02,.9); cluck3(BR+.6,.4); b=cq('breath',1); add(fxb,sweep(160,520,PO-b),b,.35); play('finger',b+.4,.5,0,.8); play('finger',b+1.4,.6,1,.8); play('pop3',PO,1.4); play('boom',PO,.5,0,.8); squawk(PO+.05,.9); amb('wind',OU+.25,TE,.9,3,lo=500,hi=6000); squawk(OU+.55,.5)
    [play('pop1',TE+.4+(SP_-TE-.4)*i/11,.45,0,.1,1.5) for i in range(11)]; play('heart',TE+.1,.9,0,1.2); play('heart',TE+1.5,.9,0,1.2); amb('fire',TE,SP_,.12,2,lo=800,hi=7000)
    amb('sizzle2',SP_,MAN,.55); amb('bubbles',SP_,MAN,.5,1,1.4); cluck3(SP_+1.5,.4); play('pop2',MAN+.15,.9); amb('wind',MAN+.2,IC,.7,1,lo=700,hi=7000); play('fall2',MAN+1.35,.9); play('thud1',MAN+1.35,.8); squawk(MAN+.4,.6); play('bell',MAN+.45,.3,0,.4)
    play('finger',IC+.25,.6,0,.6); play('boing',IC+.1,.3,0,.5); play('thud2',C1+.12,1.0); play('snap',C1+.14,.6); [play('bone',C1+x,.5,0,.15,1.4) for x in(.62,.9,1.2)]; c=cq('ice',2); [play('crunch',c+.1+.35*i,.4,i%3,.2) for i in range(3)]
    play('gasp',IN+.2,.4); amb('wind',IN,EN,.15,4); cluck3(IN+.9,.5); play('thud3',IN+2.0,.7); play('door',EN-.25,.9)
    play('pant1',EN,.5,0,.7); cluck3(cq('end',1)+.3,.4); [play('bell1',cq('end',1)+.5+.4*i,.15,0,.2) for i in range(2)]; play('boing',cq('end',2)-.1,.4,0,.5); d=PR; play('snap',d-.03,1.0); play('bell',d,.6,0,.4); play('boom',d+.05,1.0,0,1.0); amb('wind',d,TOT,1.6,5,lo=200,hi=6000); amb('rapids',d,TOT,.5,2,lo=200,hi=4000); squawk(d+.15,1.0); squawk(d+.6,.7,1)
