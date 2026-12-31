AV=cq('snow',1); C1=cq('side',1); PK=cq('pocket',1); FZ=S['stuck']['t']; DG=cq('time',1); BK=cq('end',2)+.32; HAPPY=DG; DROPS=[(AV,FZ),(cq('end',1),BK)]
HITS=[(AV,24),(AV+.6,18),(C1,14),(S['swim']['t'],22),(cq('swim',1),14),(FZ+.45,14),(DG,14),(BK-.3,20),(BK,26)]
def draw(im,t):
    big(im,t,-.1,AV,'BOING…',300,200,Wt); big(im,t,AV,S['side']['t'],'RUUUUN!',300,215)
    big(im,t,C1,cq('side',2),'130 KM/H',300,195,(240,60,52)); note(im,t,C1+.1,cq('side',2),'80 miles per hour',455,58); big(im,t,cq('side',2),S['swim']['t'],'1. SIDEWAYS',300,165)
    big(im,t,cq('swim',1),S['pocket']['t'],'2. SWIM!',300,215)
    big(im,t,PK,cq('pocket',2),'3. AIR',300,230); big(im,t,cq('pocket',2),FZ,'4. ARM UP',300,190)
    big(im,t,FZ,cq('stuck',1),'CONCRETE',300,195,(205,215,230)); note(im,t,cq('stuck',2),S['time']['t'],'Slow breaths. Save your air.',330,64)
    if S['time']['t']<=t<DG: s_=int((t-S['time']['t'])*150); big(im,S['time']['t']+1,S['time']['t'],DG,'%d:%02d'%(max(0,(900-s_)//60),max(0,(900-s_)%60)),300,250)
    big(im,t,DG,S['yell']['t'],'ALIVE!',300,230)
    big(im,t,cq('yell',1),S['end']['t'],'MYTH!',300,240,(240,60,52))
    if cq('end',1)<=t<BK-.3: big(im,t,cq('end',1),cq('end',2),'BOING!',300,210,Wt)
def rumble(t,d,g=1,lo=35,hi=420): x=nz(d,lo,hi)*(1+.4*np.sin(np.linspace(0,d*45,int(d*SR)))); add(fxb,x*np.minimum(1,np.linspace(0,7,len(x)))*np.minimum(1,np.linspace(7,0,len(x))),t,g)
def boing(t,g=.6): slide(t,220,560,.14,g); thud(t-.02,.4*g)
def crack(t,g=1): add(fxb,nz(.10,700,8000)*np.exp(-np.linspace(0,6,int(.10*SR))),t,1.8*g); add(fxb,sweep(500,70,.25),t,1.0*g)
def crunch(t,g=.6): add(fxb,nz(.10,900,5000)*np.exp(-np.linspace(0,4,int(.10*SR))),t,g)
def sound(m):
    [boing(k*.37+.02,.55) for k in range(int(AV/.37))]; crack(AV-.12,1.3); rumble(AV,S['pocket']['t']+.6-AV,1.5); add(fxb,boom(),AV+.05,1.5)
    q=np.linspace(0,1,int((cq('side',2)-C1)*SR)); f=180+260*q+30*np.sin(q*40); add(fxb,np.tanh(2*np.sin(2*np.pi*np.cumsum(f)/SR)),C1,.35); [thud(cq('side',2)+k*.157,.6) for k in range(int((S['swim']['t']-cq('side',2))/.157))]
    splash(S['swim']['t'],1.0); add(fxb,boom(),S['swim']['t'],1.4); [add(fxb,whoosh(.2,300,2500),cq('swim',1)+k*.27,.9) for k in range(5)]
    rumble(S['pocket']['t'],2.2,.7); add(fxb,whoosh(.25,500,3500),PK,.9); add(fxb,whoosh(.25,700,4500),cq('pocket',2),1.0); slide(cq('pocket',2),400,1000,.2,.4)
    [crunch(FZ+.1+k*.09,1.2-.1*k) for k in range(6)]; crack(FZ+.45,.8); [slide(cq('stuck',1)+k*.28,170,140,.18,.5) for k in range(3)]; [add(fxb,whoosh(.7,250,1200),cq('stuck',2)+.1+k*.9,.5) for k in range(2)]
    T_=S['time']['t']; [crunch(T_+.05+k*.24,1.0) for k in range(int((DG-T_)/.24))]; [add(fxb,tn(1200,.04,30),T_+k*.5,.35) for k in range(5)]; add(fxb,sweep(200,900,.25),DG,.9); [add(fxb,tn(f,.6,4),DG+.1+i*.08,.3) for i,f in enumerate((523,659,784,1047))]
    [add(fxb,tn(330+15*k,.22,6,(1,.7,.5,.4)),S['yell']['t']+.1+k*.35,.6) for k in range(4)]; add(fxb,buzz(),cq('yell',1),.8); slide(cq('yell',1)+.8,2200,2600,.08,.2)
    [boing(cq('end',1)-.02+k*.46,.9) for k in range(3)]; [crack(cq('end',1)+.45+k*.18,.5) for k in range(3)]; rumble(cq('end',2),1.0,1.6); crack(cq('end',2),1.2); add(fxb,boom(),BK,1.6); splash(BK,1.2); crunch(BK+.45,.8); cluck(BK+.95,.5); finale()
