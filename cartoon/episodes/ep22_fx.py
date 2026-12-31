FW=cq('fire',1,.62); TH=cq('water',1,.40); W2,W3=cq('why',0,.32),cq('why',0,.60); OFF=cq('heat',0,.5)+.12; CL=cq('lid',0,.62); RE=cq('wait',1,.48); DS=cq('big',1,.36)+.08; OH=cq('end',3); EGQ=cq('end',4); HAPPY=S['end']['t']; DROPS=[(TH,S['why']['t']),(RE,S['big']['t']),(OH,END)]
HITS=[(FW,20),(TH,28),(W3,22),(CL,12),(RE,24),(DS,14),(EGQ,12)]
def draw(im,t):
    big(im,t,-.1,cq('fire',1),'DINNER!',300,210,Wt); big(im,t,FW,S['water']['t'],'FIRE!!!',300,240,(240,60,52))
    if S['water']['t']+.12<=t<TH: cross(im,W/2,330,popk(t-S['water']['t']-.12))
    big(im,t,TH,S['why']['t'],'FIREBALL!',300,195,(240,60,52))
    big(im,t,S['why']['t'],W2,'WATER SINKS',300,150,(130,215,255)); big(im,t,W2,W3,'STEAM...',300,210,Wt); big(im,t,W3,S['heat']['t'],'BOOM!',300,260,(240,60,52))
    big(im,t,S['heat']['t'],S['lid']['t'],'1. HEAT OFF',300,165)
    big(im,t,S['lid']['t'],cq('lid',1),'2. LID ON',300,190); big(im,t,cq('lid',1),S['wait']['t'],'NO AIR!',300,220,Wt)
    big(im,t,S['wait']['t'],cq('wait',1),'3. WAIT',300,215); note(im,t,S['wait']['t'],cq('wait',1),'Until the pan is completely cool',460,54); big(im,t,cq('wait',1),RE,'PEEK?',300,230,Wt); big(im,t,RE,S['big']['t'],'NOPE!',300,250,(240,60,52))
    big(im,t,S['big']['t'],cq('big',1),'TOO BIG?',300,205,(240,60,52)); big(im,t,cq('big',1),S['end']['t'],'4. GET OUT',300,180)
    big(im,t,cq('end',1),cq('end',2),'SAFE!',300,230); big(im,t,EGQ,END,'EGGS.',300,250,Wt)
def fire(t,d,g=.4):
    x=nz(d,90,1500); q=np.arange(len(x))/SR; x=x*(.7+.3*np.sin(2*np.pi*7*q+2*np.sin(9*q))); add(fxb,x*np.minimum(1,np.linspace(0,10,len(x)))*np.minimum(1,np.linspace(8,0,len(x))),t,g); [add(fxb,nz(.012,1800,8000),t+((k*.618)%1)*d,g*1.1) for k in range(int(d*9))]
def sizz(t,d,g=.3): x=nz(d,3800,11000); add(fxb,x*np.minimum(1,np.linspace(0,8,len(x)))*np.minimum(1,np.linspace(4,0,len(x))),t,g)
def sound(m):
    fire(0,FW,.35); add(fxb,whoosh(.45,200,2600),FW-.05,1.5); add(fxb,boom(),FW,.9); fire(FW,S['why']['t']-FW,.55); slide(FW+.05,500,1300,.35,.45); cluck(FW+.35,.5)
    add(fxb,buzz(),S['water']['t']+.12,.7); splash(TH-.22,.8); add(fxb,boom(),TH,1.8); add(fxb,whoosh(.7,150,2200),TH-.03,1.8); fire(TH,S['why']['t']-TH,.9); cluck(TH+.3,.6)
    w=S['why']['t']; fire(w,W3-w,.3); [slide(w+.1+k*.10,900-50*k,350-20*k,.12,.4) for k in range(8)]; sizz(W2,W3-W2+.2,.7); riser(W3,.6,.5); add(fxb,boom(),W3,1.5); add(fxb,whoosh(.6,200,3000),W3,1.4); fire(W3,S['heat']['t']-W3,.8)
    h=S['heat']['t']; fire(h,OFF-h,.5); [add(fxb,tn(1800,.02,60),h+.55*(OFF-h)+k*.05,.4) for k in range(5)]; clank(OFF,.7); add(fxb,ding(),OFF+.05,.4)
    l=S['lid']['t']; fire(l,CL-l,.5); add(fxb,nz(CL-l,1200,5000)*.5,l,.3); clank(CL,1.3); thud(CL,.9); add(fxb,whoosh(.35,300,2500),CL+.02,.8); sizz(CL+.1,.8,.25)
    a=S['wait']['t']; [add(fxb,tn(1500 if k%2 else 1200,.03,50),a+.05+k*.17,.35) for k in range(int((cq('wait',1)-a)/.17))]; slide(cq('wait',1)+.05,300,650,RE-cq('wait',1)-.1,.35); add(fxb,boom(),RE,1.4); add(fxb,whoosh(.5,200,2800),RE-.03,1.5); fire(RE,S['big']['t']-RE,.8); clank(min(RE+.75,S['big']['t']-.05),1.1); cluck(RE+.3,.6)
    b=S['big']['t']; c=cq('big',1); fire(b,c-b,.9); [thud(c+k*.17,.6) for k in range(int((DS-c)/.17))]; thud(DS,1.7); fire(c,S['end']['t']-c,.2); [add(fxb,tn(f,.08,12),cq('big',1,.66)+k*.11,.3) for k,f in enumerate((941,1209,1336))]
    e=S['end']['t']; [add(fxb,tn(f,.5,5),cq('end',1)+i*.09,.3) for i,f in enumerate((523,659,784))]; clank(cq('end',2)+.12,.6); sizz(cq('end',2)+.2,1.1,.3); slide(OH+.02,420,300,.3,.5); [add(fxb,tn(f,.9,2.5),EGQ+k*.28,.4) for k,f in enumerate((330,262))]; cluck(cq('end',5)+.35,.7); finale()
