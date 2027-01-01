BI,RA,BX,TE,SH_,EN=[S[k]['t'] for k in('bite','rab','box','test','shot','end')]; HAPPY=TE
MG=cq('bite',1)+.42*(RA-cq('bite',1)); NE=cq('shot',1,.55); DP=cq('end',5)+.95; DROPS=[(cq('end',4),DP)]; BXD=cq('box',2)+.44; OK_=cq('test',1)
HITS=[(.1,8),(BX+.37,12),(BXD,12),(NE,8),(DP+.42,16)]
ENDY=1420
def draw(im,t):
    facts(im,t,[(BI,'Bat bites can be too|small to see or feel'),(RA,'Rabies is deadly once|you feel sick'),(BX,'Gloves, box, cardboard.|Keep the bat inside'),(TE,'Call a health line. They|can test the bat'),(SH_,'Shots work, if you|get them fast'),(EN,None)])
    if BI+.5<=t<cq('bite',1): cross(im,W/2,560,.5*popk(t-BI-.5))
def flutter(a,b,g=.4): steps3(a,b,.09,g,'flutter',1.3)
def eek(t,g=.25): [add(fxb,sweep(3800,5200,.05),t+.07*i,g) for i in range(3)]
def sound3():
    cuts3(); amb('wind',0,BI,.08); flutter(0,BI,.5); eek(.3); eek(1.5); squawk(1.0,.5); play('cloth1',.05,.5)
    flutter(BI,cq('bite',1),.3); cluck3(BI+.5,.35); flutter(cq('bite',1),cq('bite',1)+1.5,.25); play('pop1',cq('bite',1)+.45,.35); play('bell1',MG+.3,.45); cluck3(MG+.5,.4)
    play('growl1',RA+.1,.5,0,1.0,1.7); [play('pop2',RA+.45+.05*i,.3,0,.15,1.3) for i in range(6)]; play('heart',cq('rab',1),.9,0,1.2); amb('bees',cq('rab',1),BX,.05)
    play('door',BX+.25,.8); play('thud1',BX+.36,.9); play('cloth2',cq('box',1)+.05,.7); play('thud3',cq('box',1)+.12,.6); play('whoosh2',BXD-.2,.5); play('thud2',BXD,1.0); eek(BXD+.1,.3); amb('rattle',BXD+.1,TE,.25); play('cloth1',cq('box',2,.55),.8,1,.5); cluck3(BXD+.5,.4)
    play('pop1',TE+.05,.4); play('pop1',TE+.3,.4); amb('bubbles',TE+.9,OK_,.15); play('bell',OK_+.02,.7); cheer3(OK_+.1,.35); cluck3(OK_+.4,.4)
    play('heart',SH_+.2,.7,0,1.0); play('finger',NE,.5,0,.4); squawk(NE+.03,.9); c=cq('shot',2); [play('pop1',c+.12*i,.4,0,.1,1+.1*i) for i in range(4)]; play('bell1',c+.5,.4)
    play('pant1',EN,.4,0,.5); amb('wind',EN,TOT,.06); play('boing',cq('end',3)+.1,.35,0,.5); eek(cq('end',3)+.3,.2); cluck3(cq('end',4)+.3,.5); flutter(cq('end',5)+.1,DP+.4,.5); add(fxb,sweep(1100,350,.4),DP,.3); squawk(DP,.9); play('thud1',DP+.42,1.1); play('boing',DP+.44,.5,0,.5); cluck3(DP+1.0,.5)
