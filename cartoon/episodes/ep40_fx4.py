LO,DO_,SH_,ST2_,NE,EN=[S[k]['t'] for k in('low','door','shut','stuck','never','end')]; HAPPY=EN
HT=cq('door',1); SL_=cq('shut',2)+.33; CK=cq('end',2); Z=cq('end',3)+1.35
HITS=[(.1,8),(SL_,14),(CK,8)]
DROPS=[(CK-.5,CK)]
ENDY=1420
def draw(im,t):
    facts(im,t,[(LO,'Smoke rises. Crawl,|the good air is low'),(DO_,'Touch the door first.|Hot? Do not open it'),(SH_,'Close doors behind you.|It slows the fire'),(ST2_,'Trapped? Block the gap|and wave at a window'),(NE,'Once you are out,|never go back in'),(EN,None)])
    if cq('door',2)-.05<=t<SH_: cross(im,W*.66,820,.5*popk(t-cq('door',2)+.05))
    if cq('never',2)-.1<=t<EN: cross(im,W*.17,930,.42*popk(t-cq('never',2)+.1))
def sound3():
    cuts3(); amb('fire',0,LO,.5); play('pant1',.8,.35,0,.8); squawk(1.4,.5); cluck3(.4,.35)
    amb('fire',LO,DO_,.35); play('cloth2',LO+.15,.8); play('thud2',LO+.35,.6); t=cq('low',3)-.1
    while t<DO_: play('walk1',t,.35,0,.3); play('cloth1',t,.25,0,.3); t+=.33
    amb('fire',DO_,SL_,.28); play('thud3',DO_+.4,.5); play('sizzle',HT,.8,0,.7); play('boing',HT+.12,.45,0,.5); squawk(HT+.3,.6)
    steps3(SH_,SH_+.9,.13,.45); amb('fire',SH_+.0,SL_,.35); play('door',SL_-.18,.7); play('thud2',SL_,1.1); cluck3(SL_+.35,.5)
    amb('fire',SL_,NE,.06); amb('hiss',ST2_,cq('stuck',2)+.4,.12); play('thud3',cq('stuck',1)+.05,.5); play('cloth2',cq('stuck',2)+.25,.9); play('thud3',cq('stuck',2)+.45,.5); [play('cloth1',cq('stuck',3)+.45*i,.35,0,.3) for i in range(3)]; squawk(cq('stuck',3)+.3,.5)
    amb('fire',NE,EN,.30); play('boing',cq('never',1),.3,0,.5); cluck3(cq('never',3)+.2,.5)
    amb('fire',EN,TOT,.22); cheer3(EN+.05,.45); play('gasp',cq('end',1),.3); play('pop1',CK+.1,.4); play('boing',cq('end',3)+.05,.45,0,.5); amb('sizzle2',CK,TOT,.12); cluck3(cq('end',3)+.9,.5); squawk(Z+.1,.5); cluck3(Z+.7,.6)
