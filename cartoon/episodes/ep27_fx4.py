ST,SE,HO,JU,HP,EN=[S[k]['t'] for k in('stay','walk1','honk','jump','hop','end')]; HAPPY=EN
F0=cq('walk1',0,.78); JP=cq('jump',1,.72); ZP=cq('end',3)+.95; DROPS=[(ZP-.6,ZP)]; PE=cq('honk',2)
HITS=[(.5,22),(F0,20),(JP+.48,12),(ZP,26)]
ENDY=1420
def draw(im,t):
    facts(im,t,[(ST,'Stay in the car. Power goes|around you, into the ground'),(SE,'Never touch the car and|the ground at the same time'),(HO,'Keep everybody|10 m (33 ft) away'),(JU,'Only leave if it burns.|Jump clear, feet together'),(HP,'Shuffle, feet together.|The ground is live too'),(cq('end',1),'Birds touch only the wire,|so they are fine')],end=ZP)
    if F0+.25<=t<HO: cross(im,W/2,610,.5*popk(t-F0-.25))
def elec(a,b,g=.4): amb('sizzle',a,b,g,1,1.3,900,9000); add(fxb,(tn(100,b-a,0,(1,.6,.5,.4,.3))*.5)*np.clip(np.minimum(np.linspace(0,8,int((b-a)*SR)),np.linspace(8,0,int((b-a)*SR))),0,1),a,g*.22)
def zapp(t,g=1): play('whip',t,g,0,.4,1.2); play('snap',t+.03,g); play('thunder2',t,.5*g,0,.9,1.5)
def sound3():
    cuts3(); amb('wind',0,TOT,.12); play('whoosh3',.15,.7); play('thud1',.5,1.2); play('crash',.5,.5); zapp(.52,1.1); elec(.5,ST,.6); squawk(.55,.8); play('snap',1.3,.5); play('snap',1.9,.5)
    elec(ST,SE,.35); cluck3(ST+1.1,.4); play('bell1',cq('stay',1),.15); amb('rumble',SE,HO,.15); elec(SE,F0,.2); play('door',SE+.1,.6); play('thud3',F0-.25,.6); zapp(F0,1.3); elec(F0,HO,.9); squawk(F0+.3,.5); play('bone',F0+.5,.6); play('rattle',F0+.1,.5,0,.9)
    [play('carhorn',HO+x,.8,0,.28) for x in(.05,.38)]; elec(HO,PE,.15); play('bell',cq('honk',1)+.05,.35,0,.5); steps3(PE,PE+.7,.10,.35,'run1',1.1); elec(PE,JU,.25); play('gasp',PE+.2,.5)
    amb('fire',JU,HP,.7); play('boom',JU+.05,.5,0,.8); squawk(JU+.3,.6); play('whoosh2',JP-.02,.9); play('thud2',JP+.48,1.0); elec(JU,HP,.15)
    steps3(HP+.1,cq('hop',0,.5),.12,.4,'run1',1.1); elec(HP,EN,.22); steps3(cq('hop',1),EN,.19,.28,'cloth1',1.4); amb('fire',HP,EN,.2); cluck3(HP+1.9,.35)
    cluck3(cq('end',1)+.3,.5); amb('birds',EN,ZP,.16,3); play('boing',cq('end',2),.3,0,.4); zapp(ZP,1.4); elec(ZP,ZP+.55,1.2); squawk(ZP+.05,1.0); play('pop2',ZP+.56,.6); amb('sizzle2',ZP+.55,TOT,.3); cluck3(ZP+1.15,.5)
