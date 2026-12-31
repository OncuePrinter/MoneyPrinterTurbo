HAPPY=S['heli']['t']; DROPS=[(cq('lost',2),S['stop']['t']),(cq('end',0),END)]; FI=cq('light',0,.35); SK=cq('smoke',1,.45)
HITS=[(cq('lost',1),14),(cq('stop',0,.4),16),(FI,14),(SK,18),(cq('heli',1),10),(cq('end',2),16),(END,12)]+[(S['three']['t']+.05+.28*k,8) for k in range(3)]
def draw(im,t):
    big(im,t,-.1,cq('lost',1),'NO PHONE.',300,180,Wt); big(im,t,-.02,cq('lost',1),'NO MAP.',490,180)
    big(im,t,cq('stop',0,.3),cq('stop',1),'STOP!',330,240,(240,60,52),-5); note(im,t,cq('ring',0),S['build']['t'],'Never in dry, windy woods',330,62)
    big(im,t,cq('build',0),cq('build',1),'1. TINY',330,170); big(im,t,cq('build',1),cq('build',2),'2. SMALL',330,170); big(im,t,cq('build',2),S['light']['t'],'3. BIG',330,190)
    big(im,t,cq('smoke',1),SK,'GREEN!',330,200,(70,190,80)); big(im,t,cq('three',0,.4),S['heli']['t'],'3 = HELP',300,190); note(im,t,cq('heli',1),S['end']['t'],'Put it out with water after!',330,62); big(im,t,cq('end',2),END,'?!',330,230,rot=-8)
def sound(m):
    bed(2500,7000,[(0,TOT,.10)],.25); add(fxb,boom(),0,1.4); cluck(.4,.35); [slide(cq('lost',2)+.2+k*.35,520,430,.22,.45) for k in range(3)]; add(fxb,boom(),cq('stop',0,.4),1.3); add(fxb,buzz(),cq('stop',0,.4),.7)
    t=cq('stop',1)
    while t<S['ring']['t']: add(fxb,nz(.07,800,4000),t,.45); t+=.22
    for k in range(5): add(fxb,nz(.16,1500,7000)*np.exp(-np.linspace(0,4,int(.16*SR))),cq('ring',1)+.02+k*.13,.6)
    [thud(cq('ring',1,.5)+.15+k*.07,.55) for k in range(11)]; [add(fxb,nz(.03,2000,8000),S['build']['t']+.1+k*.05,.4) for k in range(16)]; [clank(cq('build',1)+.2+k*.07,.18) for k in range(8)]; [thud(cq('build',2)+.2+k*.09,.8) for k in range(6)]
    add(fxb,nz(.35,2000,9000)*np.linspace(1,0,int(.35*SR)),FI-.3,.8); add(fxb,whoosh(.7,200,2500),FI,1.4); add(fxb,boom(),FI+.1,.8); rg=np.random.default_rng(4); t=FI
    while t<TOT: add(fxb,nz(.012,1500,9000),t,rg.uniform(.2,.6)); t+=rg.exponential(.09)
    add(fxb,whoosh(1.4,150,1500),SK,1.6); add(fxb,boom(),SK,1); [add(fxb,whoosh(.4,200,2500),S['three']['t']+.05+.28*k,1.2) for k in range(3)]; [add(fxb,tn(660,.16,5),cq('three',0,.45)+k*.2,.35) for k in range(3)]
    t=S['heli']['t']
    while t<S['end']['t']: add(fxb,nz(.05,120,900)*np.hanning(int(.05*SR)),t,1.1); t+=.085
    yay(cq('heli',1)); add(fxb,nz(1.6,3500,9000),cq('end',1),.18); cluck(cq('end',2)+.3,.45); slide(cq('end',2,.5),400,900,.4,.4); finale()
