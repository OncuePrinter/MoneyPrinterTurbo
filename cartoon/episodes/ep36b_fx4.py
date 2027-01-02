PU,WH,BT_,WT,WD_,EN=[S[k]['t'] for k in('pull','why','breath','water','wood','end')]; HAPPY=WT
SN=cq('pull',1); IC_=cq('why',0,.5)+.1; FR=cq('water',2)+1.05; KV=cq('end',2)
HITS=[(.0,20),(.1,6),(IC_+.3,8),(FR,14),(KV,8)]
DROPS=[(KV-.5,KV)]
ENDY=1420
def draw(im,t):
    if t<PU-.04: q=.06*max(0,1-t/.3)+.012*abs(np.sin(t*14)); put(im,lab('TONGUE STUCK!',96,(255,214,40),sw=18,font='mnt900',rot=3),W/2+5*np.sin(t*41),330,1+q)
    facts(im,t,[(PU,'Do not pull. Pulling|can tear your tongue'),(WH,'Metal drains heat fast, so|spit freezes like glue'),(BT_,'Breathe slow, warm air|right onto it'),(WT,'Warm water, never hot.|Then wiggle it loose'),(WD_,'Wood drains heat slowly,|so it will not grab you'),(EN,None)])
    if SN-.1<=t<WH: cross(im,W*.52,960,.5*popk(t-SN+.1))
def stretch(t,g=.3,up=1): add(fxb,sweep(180,520,.35) if up else sweep(520,160,.3),t,g)
def sound3():
    play('pop2',0,1.0); stretch(0,.55); squawk(.1,.6); cuts3(); amb('wind',0,WH,.14); amb('wind',BT_,WD_,.10); amb('wind',EN,TOT,.10); play('pop2',.05,.8); [stretch(.35+.70*i,.22,i%2==0) for i in range(3)]; cluck3(.7,.5)
    stretch(PU+.15,.45); amb('rattle',SN,WH,.18,0,1.5); stretch(SN+.3,.35,0); squawk(SN+.2,.7)
    amb('bubbles',WH,IC_,.15); [play('woodcrack',IC_+.14*i,.45,0,.25,1.4+.1*i) for i in range(4)]; play('thud3',cq('why',1),.6); cluck3(cq('why',1)+.2,.4)
    [play('pant1',BT_+.35+1.5*i,.55,0,.9,.75) for i in range(2)]; play('bell1',cq('breath',1)+.2,.25)
    play('pop1',WT+.15,.5); play('splash2',cq('water',2)+.1,.6); amb('bubbles',cq('water',2)+.1,FR,.25); play('pop2',FR,1.1); play('boing',FR+.02,.4,0,.5); cheer3(FR+.1,.5); cluck3(FR+.3,.5)
    amb('bees',WD_,cq('wood',1),.04); play('thud2',cq('wood',1),.8); play('bell1',cq('wood',1)+.5,.45); cluck3(cq('wood',1)+.8,.4)
    cheer3(EN+.05,.4); cluck3(cq('end',1)+.5,.4); squawk(KV,.9); play('flutter',KV+.1,.8); stretch(KV+.2,.35); stretch(cq('end',3)+.3,.3,0); squawk(cq('end',3)+.7,.7); play('flutter',cq('end',3)+.5,.7)
