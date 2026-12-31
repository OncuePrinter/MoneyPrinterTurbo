HAPPY=S['end']['t']; BE=cq('bear',1); ST=cq('charge',2)-.10; DR=cq('hump',3); HN=cq('end',3,1)-.1; DROPS=[(BE,S['run']['t']),(cq('charge',0),cq('charge',2)),(cq('end',2),END)]
HITS=[(BE+.05,20),(cq('run',0,.4),14),(ST,22),(cq('hump',1),12),(DR+.28,18),(cq('black',2,.2),14),(HN+.1,18)]+[(cq('black',3)+.35+k*.385,13) for k in range(3)]
def growl(t,d=.9,g=1):
    q=np.arange(int(d*SR))/SR; f=78+18*np.sin(2*np.pi*3*q); p=2*np.pi*np.cumsum(f)/SR; x=sum(np.sin(p*k)/k for k in range(1,14))*(.6+.4*np.sin(2*np.pi*27*q)); add(fxb,sosfilt(butter(2,900,fs=SR,output='sos'),x)*np.sin(np.pi*np.linspace(0,1,len(q)))**.5,t,1.1*g); add(fxb,nz(d,150,900)*np.sin(np.pi*np.linspace(0,1,int(d*SR))),t,.7*g)
def draw(im,t):
    big(im,t,-.1,BE,'BEHIND YOU!',300,150); big(im,t,cq('run',0,.3),cq('run',1),"DON'T RUN!",300,170,(240,60,52),-3); note(im,t,cq('run',1),cq('run',2),'56 km/h  =  35 mph',330,80)
    if cq('run',2,.3)<=t<cq('run',3): cross(im,W/2,760,popk(t-cq('run',2,.3),.12)*.8)
    big(im,t,cq('talk',0),cq('talk',1),'"Hi, bear."',330,130,Wt); big(im,t,cq('talk',1),S['back']['t'],'HUMAN. NOT LUNCH.',300,105)
    big(im,t,cq('back',0),S['charge']['t'],'SLOW + SIDEWAYS',300,118); big(im,t,cq('charge',1),cq('charge',2),'STAND STILL!',300,140,(240,60,52)); big(im,t,cq('charge',2),S['hump']['t'],'BLUFF!',300,200)
    big(im,t,cq('hump',2),DR,'HUMP = BROWN BEAR',300,105); big(im,t,DR,S['black']['t'],'PLAY DEAD',300,170)
    big(im,t,cq('black',0,.3),cq('black',2),'NO HUMP = BLACK BEAR',300,92)
    if cq('black',2,.2)<=t<cq('black',3): cross(im,W/2,800,popk(t-cq('black',2,.2),.12)*.8)
    big(im,t,cq('black',3),S['end']['t'],'FIGHT BACK!',300,155); 
    big(im,t,HN+.25,END,'UH OH.',300,190)
def sound(m):
    bed(2500,7000,[(0,TOT,.10)],.25); add(fxb,boom(),0,1.4); cluck(.4,.3); rg=np.random.default_rng(3); [slide(rg.uniform(0,TOT),2600,3300,.07,.12) for _ in range(26)]
    growl(BE+.05,1.0,1.2); add(fxb,boom(),BE+.05,1.3); add(fxb,buzz(),cq('run',0,.4),.9); t=cq('run',0)
    while t<cq('run',2): add(fxb,nz(.05,300,2200),t,.5); t+=.17
    t=cq('run',1)
    while t<cq('run',2): thud(t,.7); t+=.15
    growl(cq('run',1)+.4,.9,.7); add(fxb,buzz(),cq('run',2,.3),.7); [add(fxb,nz(.08,900,5000),cq('run',2)+.1+k*.13,.5) for k in range(4)]; [add(fxb,nz(.09,700,4000),cq('run',3)-.1+k*.14,.8) for k in range(6)]; growl(cq('run',3)+.2,.6,.8)
    slide(cq('talk',1)-.2,220,330,.5,.7); [thud(S['back']['t']+.2+k*.42,.45) for k in range(4)]
    t=S['charge']['t']
    while t<ST: thud(t,1.0*(t-S['charge']['t']+.4)); t+=.15
    growl(S['charge']['t']+.1,1.4,1.1); add(fxb,nz(.5,500,4000)*np.linspace(1,0,int(.5*SR)),ST,1.2); add(fxb,boom(),ST,1.2); slide(cq('charge',2)+.6,260,340,.35,.6)
    slide(cq('hump',1)-.1,300,900,.2,.6); add(fxb,boom(),cq('hump',1),.9); thud(DR+.28,1.7); thud(DR+.4,.9); [add(fxb,nz(.14,800,3000)*np.hanning(int(.14*SR)),cq('hump',4)+.6+k*.22,.8) for k in range(5)]
    add(fxb,buzz(),cq('black',2,.2),.9); [(thud(cq('black',3)+.35+k*.1925,1.5),add(fxb,nz(.05,1500,6000),cq('black',3)+.35+k*.1925,.9)) for k in range(7)]; growl(cq('black',3,.6),.6,.6); [add(fxb,tn(2093+300*(k%3),.12,20),cq('black',3,.6)+k*.12,.2) for k in range(6)]
    yay(cq('end',0)); slide(cq('end',2),500,300,.25,.5); add(fxb,boom(),HN+.1,1.4); growl(HN+.1,1.0,1.0); cluck(HN+.7,.4); finale()
