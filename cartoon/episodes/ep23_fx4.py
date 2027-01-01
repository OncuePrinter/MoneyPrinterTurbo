HAPPY=cq('end',1); SH=cq('power',1)+.24; FALL=cq('wade',1,.60); LOO=cq('up',2); POP=cq('end',3,.15); DROPS=[(cq('end',2),POP)]
HITS=[(SH,16),(FALL,14),(POP,8)]
def draw(im,t):
    if S['power']['t']+.5<=t<cq('power',1): cross(im,W/2,560,.5*popk(t-S['power']['t']-.5))
    opener(im,t,S['power']['t'])
    facts(im,t,[(S['power']['t'],"Standing in water?|Don't touch switches"),(cq('wade',0),'Fast water 15 cm (6 in) deep|can knock you down'),(S['up']['t'],'Go UP. Bring your phone,|medicine and clean water'),(cq('up',2),'Flood water can|contain sewage'),(S['attic']['t'],'Never hide in a|closed attic'),(S['roof']['t'],'Trapped? Get on the roof|and signal for help'),(cq('end',1)-.05,None),(POP,'Save the toaster','NOT A FACT')])
def sound3():
    r=S['power']['t']; w=S['wade']['t']; u=S['up']['t']; a=S['attic']['t']; f=S['roof']['t']; e=S['end']['t']
    cuts3(); amb('rapids',0,r,.5,2); amb('flow',0,a,.16,5); squawk(.1,.6); play('splash1',.05,.6); play('splash3',1.1,.35,5,.5); [play('splash3',r+.4+k*.7,.3,k+4,.5) for k in range(4)]
    cluck3(r+.25,.4); squawk(r+1.1,.5,1); play('door',SH-.25,.4); play('splash1',SH-.05,.8); [add(fxb,np.tanh(3*(tn(100,.16,3,(1,.8,.7,.5))+nz(.16,2000,9000)*.5)),SH+k*.24,.45) for k in range(6)]
    amb('rain',w,u,.55); amb('rapids',w,u,.7,10); amb('wind',w,u,.18); steps3(w+.1,FALL,.34,.35,'splash3',1.2); play('splash1',FALL,1.1); play('splash2',FALL+.25,.8); squawk(FALL+.1,.5)
    steps3(u+.05,LOO,.35,.5,'walk1',1.05); [play('pop2',cq('up',1)+k*.33*(LOO-cq('up',1)),.5) for k in range(3)]; play('bubbles',LOO+.1,.5,1,1.2); play('splash3',LOO+.3,.4,5,.6); cluck3(LOO+.6,.5)
    amb('rain',a,f,.22,lo=100,hi=2500); amb('bubbles',a,f,.45,3); amb('rumble',a,f,.25); [play('drips',a+.3+k*.5,.3,k) for k in range(6)]; squawk(a+1.5,.45)
    amb('rain',f,TOT,.50,6); amb('wind',f,TOT,.16); play('thunder2',f+.05,.7); play('flutter',cq('roof',2),.5); play('flutter',cq('roof',2)+.6,.45); play('horn2',cq('roof',2)+.9,.16,0,.9,1.3); amb('engine',f+1.5,TOT,.10,hi=900)
    cluck3(cq('end',2)+.1,.5); play('bell',POP-.02,.6,0,.5); play('pop1',POP,.6,2); squawk(POP+.25,.6); play('crunch',POP+1.0,.5); end3()
ENDY=1420
FACTS=1
