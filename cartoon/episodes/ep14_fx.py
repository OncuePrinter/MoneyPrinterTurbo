FL=cq('fail',1,.62); SP_=cq('hand',2)+.35; UP=cq('end',2)+.12; PB=S['pump']['t']; HAPPY=S['stop']['t']; DROPS=[(FL,PB+.1),(cq('end',1,.6),UP)]
HITS=[(cq('fail',1),14),(FL,16),(SP_,24),(UP,20)]+[(PB+.3+k*.45,7) for k in range(3)]
GT=cq('gear',1); GC=cq('gear',2); GS=(GC-GT)/3.2
def draw(im,t):
    big(im,t,cq('fail',1),FL,'BRAKES!',300,200,Wt); big(im,t,FL,PB,'NOTHING!',300,205,(240,60,52))
    big(im,t,PB,cq('pump',2),'1. PUMP!',300,205); note(im,t,cq('pump',2),S['gear']['t'],'Fast, all the way down',330,62)
    big(im,t,S['gear']['t'],GT,'2. GEARS',300,195); [big(im,t,GT+k*GS,GT+(k+1)*GS if k<3 else GC,str(5-k),310,330) for k in range(4)]; note(im,t,GC,S['hand']['t'],'Automatic? Use L, 2 or 1',330,62)
    big(im,t,S['hand']['t'],cq('hand',2),'3. SLOWLY',300,180); big(im,t,cq('hand',2),S['key']['t'],'NOT FAST!',300,190,(240,60,52))
    if S['key']['t']+.25<=t<cq('key',1): cross(im,W/2,330,popk(t-S['key']['t']-.25))
    big(im,t,cq('key',1),S['hill']['t'],'SO HEAVY!',300,190)
    big(im,t,S['hill']['t'],S['stop']['t'],'4. UPHILL',300,185)
    big(im,t,S['stop']['t'],cq('stop',2),'STOPPED!',300,205); note(im,t,cq('stop',2),S['end']['t'],"Don't drive it. Get it towed.",330,64)
    note(im,t,S['end']['t'],cq('end',1),'A bottle, a shoe, a loose mat…',330,62)
def squeak(t,g=.5): slide(t,900,1700,.09,g); slide(t+.09,1500,800,.07,g*.8)
def screech(t,d=.9,g=.6): x=tn(1050,d,1,(1,.6,.4))*(1+.4*np.sin(np.linspace(0,60,int(d*SR))))+nz(d,1500,6000)*.7; add(fxb,x*np.sin(np.linspace(0,np.pi,len(x)))**.5,t,g)
def engine(t,d,a,b,g=.35): q=np.linspace(0,1,int(d*SR)); f=a+(b-a)*q; ph=2*np.pi*np.cumsum(f)/SR; add(fxb,np.tanh(2*(np.sin(ph)+.6*np.sin(2*ph)+.3*np.sin(3*ph))),t,g)
def honk(t,d=.28,g=.6): x=(tn(415,d,1,(1,.7,.5,.3))+tn(523,d,1,(1,.7,.5,.3)))*.5; add(fxb,x,t,g)
def sound(m):
    engine(0,FL,85,120,.28); clank(cq('fail',1)+.05,.3); [ (thud(FL+.05+k*.24,.6),squeak(FL+.05+k*.24,.35)) for k in range(4)]
    [(thud(PB+.28+k*.227*2 if 0 else PB+.30+k*.40,.8),squeak(PB+.30+k*.40,.55)) for k in range(6)]; engine(PB,S['gear']['t']-PB,110,125,.18)
    [(clank(GT+k*GS,.6),engine(GT+k*GS,GS,170-25*k,120-18*k,.35)) for k in range(1,4)]; engine(GC,S['hand']['t']-GC,110,60,.35)
    [add(fxb,nz(.02,2500,8000),cq('hand',0,.5)+k*.13,.8) for k in range(int((cq('hand',2)-cq('hand',0,.5))/.13))]; clank(SP_-.1,.7); screech(SP_,.95,.7)
    [add(fxb,tn(f,.12,10),S['key']['t']+.1+k*.07,.35) for k,f in enumerate((2100,2500,2300))]; add(fxb,buzz(),S['key']['t']+.27,.8); slide(cq('key',1),180,130,.5,.5); slide(cq('key',1)+.55,190,125,.5,.5)
    h=S['hill']['t']; honk(h+.15); honk(h+.55); honk(h+1.05,.5); engine(h,S['stop']['t']-h,120,45,.3)
    screech(S['stop']['t']-.12,.25,.35); [add(fxb,tn(f,.5,5),S['stop']['t']+.12+i*.08,.3) for i,f in enumerate((523,659,784))]; [add(fxb,tn(f,.09,10,(1,.2)),cq('stop',2)-.1+k*.12,.4) for k,f in enumerate((1209,1336,1477))]
    squeak(cq('end',1)+.2,.25); riser(UP,.7,.4); add(fxb,sweep(200,1100,.25),UP,1.0); thud(UP+.33,1.0); cluck(UP+.4,.6); squeak(UP+.9,.4); finale()
