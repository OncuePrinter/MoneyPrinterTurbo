HAPPY=S['roll']['t']; DROPS=[(cq('sink',0),cq('sink',1)),(cq('end',0),END)]; NO=cq('sink',1); CAR=cq('car',1); TI=cq('tide',1)
HITS=[(cq('step',1),14),(NO,20),(CAR+.2,20),(TI,12),(cq('lean',1),8),(cq('wiggle',1,.8),14),(cq('end',1),12),(END,12)]
def draw(im,t):
    big(im,t,-.1,cq('step',1),'QUICKSAND.',320,170)
    if cq('sink',0)<=t<NO: big(im,t,cq('sink',0,.3),NO,'?!',380,260,rot=-8)
    big(im,t,NO,cq('sink',2),'NO!',360,250,(240,60,52),-6); big(im,t,cq('float',1),S['car']['t'],'YOU FLOAT!',330,150)
    big(im,t,CAR+.25,S['tide']['t'],'1 FOOT = 1 CAR',300,115); note(im,t,TI,S['lean']['t'],'Call for help early!',330,70)
    big(im,t,cq('lean',1,.4),S['wiggle']['t'],'LEAN BACK',330,150); big(im,t,cq('wiggle',0,.15),cq('wiggle',1),'SLOWLY!',330,150); big(im,t,cq('roll',1),S['end']['t'],'FREE!',330,220)
def sound(m):
    bed(400,2500,[(0,S['tide']['t'],.12),(S['tide']['t'],S['lean']['t'],.6),(S['lean']['t'],TOT,.12)],.35); add(fxb,boom(),0,1.4); cluck(.4,.3)
    rg=np.random.default_rng(3)
    for a,b in((cq('step',1),cq('sink',1)),(cq('car',0),CAR),(S['wiggle']['t'],S['roll']['t'])):
        t=a
        while t<b: f=rg.uniform(90,220); slide(t,f,f*rg.uniform(1.5,2.4),rg.uniform(.07,.16),.6); t+=rg.uniform(.15,.4)
    slide(cq('sink',0),400,90,1.0,.5); add(fxb,buzz(),NO,.8); add(fxb,boom(),NO,1.3); slide(NO+.05,200,900,.25,.7)
    for i in range(2): slide(cq('float',1)+i*.35,1300,1700,.12,.5); slide(cq('float',1)+.13+i*.35,1700,1200,.12,.5)
    slide(CAR-.1,1500,200,.35,.5); clank(CAR+.2,1); add(fxb,boom(),CAR+.2,1.4); [add(fxb,tn(f,.35,3,(1,.6,.5,.3)),CAR+.7,.35) for f in(392,494)]
    riser(TI,.8,.4); splash(TI,1.1); splash(TI+.9,.8); thud(cq('lean',1),1.1); slide(cq('lean',1,.45),500,200,.4,.5); splash(cq('lean',1,.6),.5)
    add(fxb,tn(180,.2,20,(1,.5)),cq('wiggle',1,.85),1.6); slide(cq('wiggle',1,.85),200,1400,.14,1.0)
    for i in range(4): thud(S['roll']['t']+.1+i*.25,.7)
    yay(cq('roll',1)); cluck(cq('end',0,.5),.4); slide(cq('end',1,.5),600,200,.5,.45); splash(cq('end',1,.7),.4); finale()
