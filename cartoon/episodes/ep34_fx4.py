HE,CO_,OU_,GE,AL,EN=[S[k]['t'] for k in('head','co','out','gen','alarm','end')]; HAPPY=EN
GO=cq('out',1); G2,G3=cq('gen',1,.52),cq('gen',1,.74); BP=cq('alarm',1); Z=cq('end',3)+1.35
HITS=[(.1,6),(GO,10),(BP,10),(Z+.2,12)]
DROPS=[(Z-.5,Z)]
ENDY=1420
def draw(im,t):
    facts(im,t,[(HE,'Headache and dizzy?|And the whole house too?'),(CO_,'You cannot smell it, and|it can just feel like the flu'),(OU_,'Get outside first.|Then call for help'),(GE,'Never run these indoors,|not even in a garage'),(AL,'Put an alarm near|every bedroom'),(EN,None)])
    if GE+.5<=t<AL and not any(0<=t-a<.3 for a in(G2,G3)): cross(im,W*.40,790,.55*popk(min(x for x in(t-GE-.5,t-G2-.3,t-G3-.3) if x>=0)))
def sound3():
    cuts3(); amb('bees',0,CO_,.05); amb('hiss',0,HE,.07); cluck3(.3,.45); play('boing',cq('air',1)+.1,.3,0,.5); squawk(1.4,.4)
    play('pant1',HE+.2,.35,0,.8,.8); play('boing',cq('head',1),.35,0,.5); steps3(cq('head',2),cq('head',2)+.35,.14,.4); play('bell1',cq('head',2)+.35,.3); cluck3(cq('head',1)+.5,.35)
    play('pop1',CO_+.06,.5); [play('pop1',cq('co',1)+.05*i,.3,0,.15,1+.06*i) for i in range(7)]; squawk(cq('co',1)+.2,.5); play('pant1',cq('co',2)+.3,.35,0,1.0,.7); play('cloth1',cq('co',2)+.02,.5)
    play('door',GO-.05,.9); steps3(GO,GO+.75,.11,.55); steps3(GO+.25,GO+1.05,.08,.35,'walk1',1.5); play('pant1',GO+.9,.5,0,.8); amb('wind',OU_,GE,.06); play('pop2',cq('out',2)+.05,.5)
    amb('rattle',GE,G2,.35); play('pop1',GE+.03,.5); play('pop1',G2,.5); amb('fire',G2,G3,.35); play('pop1',G3,.5); amb('rattle',G3,AL,.22,0,.7)
    play('pop1',AL+.1,.5); [(add(fxb,tn(2900,.16,3,(1,.2,.1)),BP+.285*i,.20)) for i in range(int((EN-BP)/.285))]; squawk(BP+.1,.8)
    amb('wind',EN,TOT,.05); cluck3(EN+.5,.4); play('boing',cq('end',1),.45,0,.5); cluck3(cq('end',2)+.35,.5); add(fxb,sweep(900,260,.3),Z,.35); play('thud1',Z+.2,.9); play('clank' if 0 else 'snap',Z+.22,.7); play('boing',Z+1.15,.5,0,.5); squawk(Z+1.2,.9)
