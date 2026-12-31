TE=cq('log',1,.62); RN=cq('run',1); BI=S['bite']['t']; NB=cq('eyes',2)+.55; SP_=S['spin']['t']; CC=cq('end',2); HAPPY=S['safe']['t']; DROPS=[(TE,RN),(BI,S['go']['t']+.4),(cq('end',1,.8),CC)]
HITS=[(TE,22),(BI,22),(cq('bite',2),14),(NB,20),(cq('safe',1)+.15,14),(CC,14)]+[(cq('eyes',0)+.1+k*.483,12) for k in range(3)]
def draw(im,t):
    big(im,t,-.1,TE,'NICE LOG.',300,190,Wt); big(im,t,TE,S['run']['t'],'TEETH!',300,230)
    big(im,t,RN,cq('run',3),'1. RUN!',300,225)
    if cq('run',3)<=t<BI: cross(im,W/2,330,popk(t-cq('run',3)))
    big(im,t,BI,cq('bite',2),'CHOMP!',300,225,(240,60,52)); big(im,t,cq('bite',2),S['eyes']['t'],'2. FIGHT!',300,205)
    big(im,t,S['eyes']['t'],cq('eyes',2),'3. EYES!',300,215); big(im,t,cq('eyes',2),SP_,'4. NOSE!',300,210)
    big(im,t,SP_,S['go']['t'],'5. SPIN!',300,220,rot=6*np.sin(t*9))
    big(im,t,S['go']['t'],S['safe']['t'],'6. GET OUT',300,185)
    big(im,t,S['safe']['t']+.3,cq('safe',1),'5 METERS',300,200); note(im,t,S['safe']['t']+.4,cq('safe',1),'16 feet from the edge',460,60); big(im,t,cq('safe',1),S['end']['t'],'HI.',300,250,Wt)
    if S['end']['t']+.2<=t<cq('end',1): big(im,t,S['end']['t']+.2,cq('end',1),'NO FOOD!',300,200)
def chomp(t,g=1): add(fxb,nz(.05,600,7000)*np.exp(-np.linspace(0,6,int(.05*SR))),t,1.8*g); add(fxb,tn(190,.14,20),t,1.0*g); thud(t,1.1*g)
def growl(t,d=.6,g=.6): q=np.arange(int(d*SR))/SR; x=np.tanh(3*np.sin(2*np.pi*48*q)*(1+.9*np.sign(np.sin(2*np.pi*19*q))))+nz(d,90,700)*.6; add(fxb,x*np.sin(np.linspace(0,np.pi,len(x)))**.6,t,g)
def punch(t,g=1): thud(t,1.3*g); add(fxb,nz(.06,900,5000)*np.exp(-np.linspace(0,6,int(.06*SR))),t,.9*g)
def plip(t,g=.35): slide(t,700,1200,.06,g)
def sound(m):
    [plip(.2+k*.5) for k in range(3)]; slide(TE-.1,300,1100,.22,.6); growl(TE,.8,1.0); splash(TE,1.0); add(fxb,boom(),TE,1.3)
    r=S['run']['t']; [thud(r+k*.157,.55) for k in range(int((BI-r)/.157))]; [chomp(r+.35+k*.70,.6) for k in range(int((BI-r-.3)/.70))]; add(fxb,buzz(),cq('run',3),.8)
    chomp(BI,1.5); splash(BI+.05,1.2); growl(BI+.1,1.0,.9); [punch(cq('bite',2)+.05+k*.157,.9) for k in range(4)]
    e=S['eyes']['t']; [(punch(e+.17+k*.483,.8),slide(e+.17+k*.483,900,1700,.10,.5)) for k in range(int((cq('eyes',2)-e-.1)/.483))]; growl(e+.5,.7,.5); punch(NB,1.6); clank(NB,.4); slide(NB,1300,350,.35,.5)
    n=S['go']['t']-SP_; [add(fxb,whoosh(.36,250,1900),SP_+k*.37,1.2) for k in range(int(n/.37))]; [splash(SP_+k*.37,.6) for k in range(int(n/.37))]; [slide(SP_+k*.37,400,900,.3,.25) for k in range(int(n/.37))]
    g=S['go']['t']; add(fxb,sweep(200,900,.2),g+.1,.8); splash(g+.3,.9); [splash(g+.5+k*.2,.4) for k in range(4)]; [thud(g+1.2+k*.18,.5) for k in range(4)]; [add(fxb,whoosh(.25,400,2200),cq('go',1)+.1+k*.35,.6) for k in range(3)]
    slide(S['safe']['t']+.35,400,1000,.2,.5); add(fxb,ding(),S['safe']['t']+.55,.4); [plip(cq('safe',1)+.05+k*.12,.4) for k in range(4)]; slide(cq('safe',1)+.2,150,320,.4,.6)
    add(fxb,buzz(),S['end']['t']+.2,.6); b=cq('end',1); [(slide(b+k*.257,500,1000,.10,.35),chomp(b+.12+k*.257,.6)) for k in range(int((CC-b-.1)/.257))]; [cluck(b+.2+k*.7,.35) for k in range(3)]
    clank(CC+.40,.6); slide(CC+.05,900,300,.3,.4); growl(CC+.7,.9,.8); cluck(CC+1.0,.6); finale()
