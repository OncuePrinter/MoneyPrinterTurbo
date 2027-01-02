TP,RI,BA,MI,DE,BB,EN=[S[k]['t'] for k in('top','rinse','back','milk','dent','baby','end')]; HAPPY=MI
NO=cq('rinse',2); IN=BA+.55; PL=cq('milk',1)+.18+.24; UP=cq('baby',2)+.05; G=cq('end',4)-.12
HITS=[(.42,16),(IN,10),(G,12)]
DROPS=[(G-.5,G)]
ENDY=1420
def draw(im,t):
    facts(im,t,[(TP,'Hold the white part.|Never touch the root'),(RI,'Rinse it quickly.|Never scrub it'),(BA,'Push it back in and|bite gently on a cloth'),(MI,'If you cannot, keep it|in milk, not water'),(DE,'Reach a dentist|within 30 minutes'),(BB,'Never put a baby|tooth back in'),(EN,None)])
    if NO+.3<=t<BA: cross(im,W*.44,800,.6*popk(t-NO-.3))
    if cq('milk',2)<=t<cq('milk',3)-.02: cross(im,W*.40,800,.55*popk(t-cq('milk',2)))
def sound3():
    cuts3(); amb('wind',0,TP,.05); play('whoosh1',.02,.6); play('hit1' if 0 else 'snap',.12,1.0); play('thud2',.42,1.0); play('pop2',.44,.9); play('gasp',.5,.25,0,.8); squawk(.6,.5)
    play('pop1',TP+.15,.5); play('pop1',TP+.52,.5); play('bell1',cq('top',1)+.1,.4); cluck3(cq('top',2)+.3,.35)
    play('splash2',cq('rinse',1)+.02,.5); amb('bubbles',cq('rinse',1),NO,.25); amb('rattle',NO,cq('rinse',3)+.2,.25,0,1.8); squawk(NO+.1,.7); [play('pop1',cq('rinse',3)+.06*i,.35,0,.15,1.3) for i in range(7)]
    play('whoosh2',BA+.05,.4); play('pop2',IN,1.0); play('bell1',cq('back',1),.5); cheer3(cq('back',1)+.1,.3); play('thud3',cq('back',2)+.25,.7); cluck3(cq('back',1)+.4,.4)
    play('pop1',MI,.4); play('splash2',PL,.9); play('boing',cq('milk',2)+.05,.4,0,.5); play('bell1',cq('milk',3)+.1,.5); cluck3(cq('milk',3)+.5,.4)
    [play('snap',DE+.2+.12*i,.45,0,.08,1.6) for i in range(13)]; play('bell',DE+1.7,.6)
    play('pop1',BB+.05,.5); play('bell1',UP+.5,.5); play('gasp',UP,.2,0,.5); cluck3(UP+.6,.4); amb('wind',EN,TOT,.05)
    cheer3(EN+.05,.45); cluck3(cq('end',2)+.4,.5); play('pop2',G,1.1,0,.3,.7); play('boing',G+.1,.6,0,.6); play('bell1',G+.3,.5); squawk(G+.15,.6); cluck3(cq('end',5)+1.2,.5)
