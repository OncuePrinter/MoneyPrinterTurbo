GA_,LI,PH_,OU_,CA_,EN=[S[k]['t'] for k in('gas','light','phone','out','call','end')]; HAPPY=CA_
B2=cq('gas',1); PR=cq('gas',2); BM=cq('light',2,.80); Z=cq('end',4)+1.25
HITS=[(.1,6),(BM,26),(Z+.28,14)]
DROPS=[(Z-.5,Z)]
ENDY=1420
def draw(im,t):
    facts(im,t,[(GA_,'The rotten egg smell is|added so you notice a leak'),(LI,"Don't flip any switch.|One spark can light it"),(PH_,'No flames and no phones|until you are outside'),(OU_,'Everybody out. Leave|the door open behind you'),(CA_,'Call from far away, and|stay out until it is safe'),(EN,None)])
    if PH_+.35<=t<OU_:
        q=cq('phone',1)
        if t<q: cross(im,W*.40,760,.6*popk(t-PH_-.35))
        else: cross(im,W*.45,760,.6*popk(t-q-.3))
def sound3():
    cuts3(); amb('hiss',0,B2,.10); cluck3(.25,.5); play('pant1',.45,.35,0,.8,1.3); play('boing',cq('smell',1)+.1,.3,0,.5); cluck3(cq('smell',1)+.5,.35)
    amb('hiss',B2,LI,.16); play('pop1',PR-.2,.5); amb('bubbles',PR,PR+1.1,.25); play('boing',PR+.4,.4,0,.5); squawk(PR+.6,.7)
    amb('hiss',LI,BM,.16); play('snap',cq('light',1)+.35,.9); play('snap',LI+.5,.7); add(fxb,boom(),BM,1.3); play('woodcrack',BM,1.0); squawk(BM+.08,.8); play('pant1',BM+.9,.3,0,.5)
    play('pop1',PH_+.02,.4); amb('fire',PH_,cq('phone',1),.25); play('pop1',cq('phone',1),.5); amb('bees',cq('phone',1)+.1,OU_,.06)
    play('door',OU_+.05,.9); steps3(OU_+.2,OU_+1.5,.13,.5); steps3(OU_+.5,OU_+1.8,.09,.35,'walk1',1.5); squawk(OU_+.7,.6); play('thud3',OU_+1.8,.5); cluck3(cq('out',2)+.3,.4); amb('wind',OU_,BM+99 if 0 else TOT,.05)
    play('pop2',cq('call',1),.5); play('bell1',cq('call',1)+.2,.35); steps3(cq('call',2)+.02,cq('call',2)+.5,.08,.4,'walk1',1.5); play('gasp',cq('call',2)+.5,.25,0,.5); cluck3(cq('call',2)+.7,.5)
    cheer3(EN+.05,.45); play('pant1',cq('end',1)+.2,.35,0,.8,1.3); play('boing',cq('end',2)-.05,.45,0,.5); cluck3(cq('end',3),.5); cluck3(Z-.35,.6); play('whoosh1',Z,.5); play('pop2',Z+.27,1.1,0,.3,.7); play('thud3',Z+.28,.9); squawk(Z+.5,.8); play('flutter',Z+.2,.5)
