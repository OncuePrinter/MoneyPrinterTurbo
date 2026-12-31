CR=cq('brace',0)+.02; KS=cq('end',2)-.10; LA=KS+.85; OUT_=cq('out',1); HAPPY=OUT_; DROPS=[(0,cq('odds',1)),(cq('end',1,.7),LA)]
HITS=[(cq('down',1)-.02,18),(CR+.15,22),(CR+.8,18),(CR+1.5,16),(LA,22),(cq('vest',1),12),(cq('vest',2)+.45,14)]
def draw(im,t):
    big(im,t,-.1,cq('down',1),'UH OH.',300,220,Wt)
    big(im,t,cq('odds',1),S['belt']['t'],'95%',300,270,(120,240,150)); 
    if S['belt']['t']+.2<=t<cq('belt',1): cross(im,W/2,330,popk(t-S['belt']['t']-.2))
    big(im,t,cq('belt',1),S['count']['t'],'1. HIPS!',300,210)
    big(im,t,S['count']['t'],cq('count',1),'2. COUNT',300,200); note(im,t,cq('count',1),S['brace']['t'],'Stay low. Feel each seat.',330,64)
    if cq('count',0,.35)<=t<cq('count',1)-.05: big(im,t,cq('count',0,.35)-.2,cq('count',1),str(min(4,1+int((t-cq('count',0,.35))/.28))),1540,230)
    big(im,t,S['brace']['t'],S['out']['t'],'3. BRACE!',300,190)
    if cq('out',1)<=t<S['vest']['t']: big(im,cq('out',1)+1,cq('out',1),S['vest']['t'],str(max(0,90-int((t-cq('out',1))*9))),300,300)
    big(im,t,cq('vest',0),cq('vest',2),'OUTSIDE!',300,200); big(im,t,cq('vest',2),S['end']['t'],'STUCK!',300,220,(240,60,52))
    big(im,t,S['end']['t'],cq('end',1),'NO BAGS!',300,210)
def rumble(t,d,g=.8): x=nz(d,40,300)*(1+.5*np.sin(np.linspace(0,d*50,int(d*SR)))); add(fxb,x*np.minimum(1,np.linspace(0,8,len(x)))*np.minimum(1,np.linspace(8,0,len(x))),t,g)
def dive(t,d,a=900,b=220,g=.5): q=np.linspace(0,1,int(d*SR)); f=a*(b/a)**q; add(fxb,np.sin(2*np.pi*np.cumsum(f)/SR)*(.6+.4*q),t,g)
def pong(t,g=.4): add(fxb,tn(880,.5,5),t,g); add(fxb,tn(698,.6,5),t+.28,g)
def psh(t,g=1): add(fxb,nz(.45,1200,9000)*np.linspace(1,0,int(.45*SR))**.6,t,g)
def sound(m):
    b=cq('down',1); dive(0,b+.3,1300,240,.6); rumble(0,S['odds']['t']+.6,1.0); [thud(b+k*.22,.5) for k in range(5)]; [clank(b+.1+k*.33,.2) for k in range(3)]
    pong(cq('odds',0)+.05,.35); [slide(cq('odds',1)+k*.02,500+k*40,560+k*40,.05,.2) for k in range(20)]; add(fxb,ding(),cq('odds',1,.62),.5)
    add(fxb,buzz(),S['belt']['t']+.22,.7); slide(cq('belt',1),700,350,.22,.4); clank(cq('belt',1)+.38,.9); [add(fxb,nz(.10,2000,7000),cq('belt',1)+.6+k*.3,.35) for k in range(2)]
    [add(fxb,tn(f,.10,14),cq('count',0,.35)+k*.28,.6) for k,f in enumerate((660,740,830,930))]; rumble(cq('count',1),S['brace']['t']-cq('count',1),.35); [add(fxb,nz(.06,300,1500),cq('count',1)+k*.33,.5) for k in range(5)]
    rumble(CR,S['out']['t']-CR,1.5); [ (thud(CR+k*.27,1.0),clank(CR+.1+k*.31,.35)) for k in range(9)]; add(fxb,boom(),CR+.15,1.4); add(fxb,boom(),CR+.8,1.2)
    psh(S['out']['t'],.7); [add(fxb,whoosh(.5,500,3000),cq('out',1)-.1+k*.5,.7) for k in range(4)]; [add(fxb,tn(1200,.04,30),cq('out',1)+k*.25,.4) for k in range(int((S['vest']['t']-cq('out',1))/.25))]; add(fxb,whoosh(.4),cq('out',3),1); thud(cq('out',3)+.75,.7)
    psh(cq('vest',1),1.3); slide(cq('vest',1),200,600,.3,.5); splash(cq('vest',2),.9); [slide(cq('vest',2)+.1+k*.17,300+60*(k%3),650,.09,.3) for k in range(9)]; thud(cq('vest',2)+.45,1.3); 
    yay(S['end']['t']+.05,.35); add(fxb,whoosh(.9,300,2600),KS,1.2); slide(KS,1000,300,.8,.5); [thud(LA+k*.09,1.2-.15*k) for k in range(5)]; clank(LA+.05,.6); cluck(LA+.35,.6); finale()
