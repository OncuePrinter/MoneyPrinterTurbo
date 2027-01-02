AR,FL_,WA_,DR,YE,EN=[S[k]['t'] for k in('arms','flow','wall','drop','yell','end')]; HAPPY=cq('end',2)-.1
RV=cq('end',2)-.08
HITS=[(.1,6),(AR+.3,5),(DR+.35,8),(RV,14)]
DROPS=[(RV-.5,RV)]
ENDY=1420
def draw(im,t):
    facts(im,t,[(AR,'Arms up like a boxer.|It saves room to breathe'),(FL_,'Never push back. Ride it,|then slip out sideways'),(WA_,'Keep away from walls.|They trap you'),(DR,'Leave anything you drop.|Staying up matters most'),(YE,'Save your breath, and|leave early if it is packed'),(EN,None)])
def beat(a,b,g=.5):
    t=a
    while t<b: add(fxb,boom()*1.0,t,g*.5); add(fxb,nz(.05,5000,10000)*np.exp(-np.linspace(0,6,int(.05*SR))),t+.25,g*.25); t+=.5
def sound3():
    cuts3(); amb('cheer',0,RV,.10); beat(0,AR,.35); [play('cloth1',.1+.9*i,.5,0,.3) for i in range(3)]; play('pant1',.8,.4,0,.9); cluck3(1.5,.4)
    beat(AR,cq('arms',2),.25); play('whoosh2',AR+.1,.5); play('pop2',AR+.33,.5); play('pant1',cq('arms',2)+.3,.45,0,1.2,.7)
    beat(FL_,WA_,.25); [play('cloth2',FL_+.3+.87*i,.4,0,.4) for i in range(3)]; steps3(cq('flow',2)+.1,cq('flow',2)+1.1,.15,.45); cluck3(cq('flow',1)+.4,.3)
    beat(WA_,DR,.18); play('thud1',WA_+.15,.8); play('thud3',cq('wall',1)+.2,.7); steps3(cq('wall',1),cq('wall',1)+.8,.14,.45)
    beat(DR,YE,.22); play('snap',DR+.35,.9); play('thud3',DR+.36,.6); play('boing',cq('drop',1),.4,0,.5); cluck3(cq('drop',2)+.5,.35)
    beat(YE,EN,.22); play('gasp',cq('yell',1),.45); steps3(cq('yell',2)+.55,EN,.15,.45)
    beat(EN,cq('end',1)+.6,.18); play('pant1',EN+.1,.45,0,.8); beat(RV,TOT-.3,.8); play('cheer2',RV,.9,0,TOT-RV if TOT-RV<2.5 else 2.5); squawk(RV+.1,1.0); cluck3(RV+.9,.7); squawk(RV+1.5,.8); play('flap',RV+.2,.5)
