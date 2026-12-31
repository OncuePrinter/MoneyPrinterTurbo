HAPPY=S['fact']['t']; B_=S['fight']['t']+cq('fight',1)-S['fight']['t']; RIDE=cq('end',5)-.1; DROPS=[(cq('fin',1),S['splash']['t']),(S['fight']['t'],cq('fight',1)),(cq('end',2),RIDE)]
HITS=[(cq('fin',1),18),(cq('splash',0,.3),14),(cq('fight',0,.7),20),(cq('fight',2),12),(cq('fight',2,.6),12),(cq('fact',1)+.45,24),(RIDE,16)]+[(B_+.1+k*.385,14) for k in range(2)]
def jaws(a,b,g=.55):
    t=a; d=.5; i=0
    while t<b: add(fxb,tn(82.4 if i%2==0 else 87.3,d*.95,3,(1,.8,.6,.4,.3)),t,g*(1+i*.05)); t+=d; d=max(.17,d*.84); i+=1
def draw(im,t):
    big(im,t,-.1,cq('fin',1),'UM...',300,230,Wt); big(im,t,cq('fin',1),S['splash']['t'],'SHARK!',300,220,(240,60,52))
    if cq('splash',0,.3)<=t<cq('splash',1): cross(im,W/2,820,popk(t-cq('splash',0,.3),.12)*.8)
    big(im,t,S['face']['t'],cq('face',1),'EYES ON IT',300,170); big(im,t,cq('face',2),S['back']['t'],'TURN WITH IT',300,150); big(im,t,S['back']['t'],S['fight']['t'],'SLOW. NO SPLASHING.',300,100)
    big(im,t,cq('fight',1),cq('fight',2),'FIGHT BACK!',300,155,(240,60,52)); big(im,t,cq('fight',2),cq('fight',2,.6),'EYES',300,210); big(im,t,cq('fight',2,.6),S['press']['t'],'GILLS',300,210)
    big(im,t,S['press']['t'],cq('press',1),'PRESS HARD',300,165); note(im,t,cq('press',1),S['fact']['t'],"Don't let go until help comes",190,62)
    note(im,t,S['fact']['t'],cq('fact',1),'Shark attacks are super rare',330,64)
    if t>=cq('fact',1)+.35 and t<S['end']['t']: note(im,t,cq('fact',1)+.35,S['end']['t'],'Sharks: about 6 people a year',330,62); note(im,t,cq('fact',1)+.95,S['end']['t'],'Lightning: thousands',450,62)
    h=cq('fact',1)+.45
    if 0<=t-h<.10: im.paste(Image.blend(im,Image.new('RGB',im.size,(235,242,255)),.6*(1-(t-h)/.10)))
def sound(m):
    bed(250,1600,[(0,TOT,.40)],.38); rg=np.random.default_rng(5); t=.5
    while t<TOT: x=nz(1.6,300,3500)*np.hanning(int(1.6*SR)); add(fxb,x,t,.4); t+=rg.uniform(1.7,2.6)
    add(fxb,boom(),0,1.3); cluck(.4,.3); jaws(.1,S['splash']['t']-.1); add(fxb,boom(),cq('fin',1),1.2); t=S['splash']['t']
    while t<cq('splash',1): splash(t,.6); t+=.19
    add(fxb,buzz(),cq('splash',0,.3),.9); slide(cq('splash',1)+.25,400,1100,.2,.5); add(fxb,tn(1318,.4,5),cq('splash',1)+.4,.3); jaws(S['face']['t'],S['face']['t']+3.6,.35); [add(fxb,whoosh(.5,250,1500),cq('face',2)+k*.6,.7) for k in range(3)]; [slide(S['back']['t']+.2+k*.4,240,200,.12,.4) for k in range(4)]
    riser(cq('fight',0,.7),.5,.5); thud(cq('fight',0,.7),1.3); splash(cq('fight',0,.7),1.0); [(thud(B_+.1+k*.1925,1.5),splash(B_+.12+k*.1925,.35)) for k in range(4)]
    [slide(q,1400,500,.14,.6) for q in(cq('fight',2),cq('fight',2,.6))]; splash(cq('fight',3),1.2); [add(fxb,tn(2093+300*(k%3),.12,20),cq('fight',3)+.1+k*.12,.22) for k in range(9)]; slide(cq('fight',3)+.2,700,250,.8,.45)
    [add(fxb,nz(.12,1500,6000)*np.hanning(int(.12*SR)),S['press']['t']+.95+k*.12,.7) for k in range(4)]; [add(fxb,sweep(75,50,.12),cq('press',1)+k*.7+j*.16,1.3) for k in range(3) for j in(0,1)]
    yay(S['fact']['t']+.1,.25); h=cq('fact',1)+.45; [(add(fxb,nz(.5,700,9000)*np.exp(-np.linspace(0,9,int(.5*SR))),h+k,1.3*g),add(fxb,boom(),h+k,1.6*g),add(fxb,nz(1.5,60,320)*np.exp(-np.linspace(0,4,int(1.5*SR))),h+k,1.5*g)) for k,g in((0,1),(.9,.6))]
    yay(cq('end',1)); slide(cq('end',3),600,300,.25,.5); add(fxb,boom(),cq('end',4),.8); splash(RIDE,1.2); splash(RIDE+.6,.9); slide(RIDE,300,1200,.6,.5); splash(END-.35,1.2); slide(END-.4,300,1300,.5,.5); [cluck(RIDE+.35+k*.5,.4) for k in range(3)]; finale()
