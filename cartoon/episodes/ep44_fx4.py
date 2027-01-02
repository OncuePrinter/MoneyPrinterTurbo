TW,CT,PL_,CM,LD,EN=[S[k]['t'] for k in('two','cut','pull','comp','land','end')]; HAPPY=LD
BG=cq('two',1); SPR_=cq('two',2); SN=cq('cut',0,.72); OP=PL_+.32; LC=cq('comp',1); AL=cq('comp',2); PO=cq('comp',3); TD=cq('land',3)-.05; RV=cq('end',2)-.08; Z=cq('end',3)+1.15
HITS=[(.1,5),(OP,14),(TD,14),(Z+.35,8)]
DROPS=[(RV-.5,RV)]
ENDY=1420
def draw(im,t):
    facts(im,t,[(TW,'Every skydiver has a|second, spare parachute'),(CT,'Cut the bad one loose|first, or they tangle'),(PL_,'Then pull the spare|while you are still high'),(CM,'A tiny computer can|open the spare for you'),(LD,'Feet together, knees|bent, and roll'),(EN,None)])
def sound3():
    cuts3(); amb('wind',0,BG,.55); amb('flap',0,BG,.18); play('gasp',.2,.5); squawk(1.1,.5); cluck3(TW+.5,.4)
    play('pop2',BG,.6); play('bell1',SPR_+.05,.6); cluck3(SPR_+.6,.4)
    amb('wind',CT,OP,.5); amb('flap',CT,SN,.2); play('snap',SN,1.1); play('whoosh3',SN+.05,.7); cluck3(cq('cut',1)+.7,.35)
    play('snap',OP-.1,.6); play('cloth2',OP,1.1); play('thud1',OP+.12,.9); play('whoosh2',OP,.6); amb('wind',OP,CM,.16); cheer3(OP+.5,.3); play('flap',PL_+.7,.35)
    amb('wind',CM,LC,.5); add(fxb,sweep(900,420,LC-CM),CM,.10); play('pop1',LC,.5); [add(fxb,tn(1760,.07,6,(1,.2,.1)),LC+.15+.3*i,.16) for i in range(int((AL-LC)/.3))]; [add(fxb,tn(2600,.10,4,(1,.2,.1)),AL+.17*i,.22) for i in range(int((PO-AL)/.17))]; play('pop2',PO,.9); play('cloth2',PO+.03,.7); squawk(AL+.3,.5)
    amb('wind',LD,TD,.20); play('flap',LD+.2,.4); play('thud1',TD,1.1); play('cloth1',TD+.2,.7); play('thud3',TD+.45,.6); cheer3(TD+.75,.4)
    amb('birds',EN,TOT,.10); cheer3(EN+.05,.45); play('gasp',cq('end',1)+.3,.3); play('boing',RV+.05,.5,0,.5); play('cloth1',RV+.1,.5); cluck3(cq('end',3)+.6,.5); play('whoosh2',Z,.5); play('cloth2',Z+.33,.8); squawk(Z+.37,.8); cluck3(Z+1.0,.5)
