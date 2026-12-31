# names from compose2 are already in scope; cq(scene, sentence, fraction) = video time of a spoken moment
def cq(n,i,f=0): s=S[n]; z=s['s'][i]; return s['t']+z[1]+f*(z[2]-z[1])
HAPPY=S['boat']['t']; T0,T1=cq('phone',1),S['carry']['t']; SWITCH=cq('power',2)+.25; PLOP=cq('toilet',3)+.5; DROP=cq('phone',2)+.8
DROPS=[(S['toilet']['t'],cq('toilet',1)),(cq('attic',2),S['signal']['t']),(cq('boat',2),cq('end',2))]
INCUT=[cq(*z) for z in(('ext',1),('phone',2),('power',1),('bags',2),('toilet',1),('toilet',4),('carry',1),('carry',2),('wade',2),('wade',3),('attic',1),('attic',2),('signal',1),('boat',2),('end',1),('end',2))]
BAG0=cq('bags',1,.32); L_='carry'
HITS=[(cq('ext',1),12),(DROP,14),(SWITCH,10),(cq('toilet',1),14),(PLOP,12),(S['carry']['t']+.02,16),(cq('wade',0),20),(cq('attic',1),10),(cq('end',1),10),(cq('end',2),20),(END,12)]+[(BAG0+.17+i*.12,4) for i in range(11)]
def note(im,t,a,b,txt,y=640):
    if a<=t<b: put(im,lab(txt,58,Wt,bg=(30,40,70)),W/2,y,popk(t-a))
def draw(im,t):
    if t<cq('ext',1): put(im,lab('FLOOD.',210,Wt,sw=18),W/2,300,popk(t+.09)); put(im,lab('ONE HOUR.',150,Or,sw=16),W/2,490,popk(t+.02))
    if S['power']['t']<=t<T1:
        u=(t-S['power']['t'])/(T1-S['power']['t']); m=60*(1-u); red=m<20 and int(t*5)%2; put(im,lab(f'{int(m):02d}:{int(m*60)%60:02d}',116,Wt,bg=(200,40,36) if red or m<20 else (30,40,70)),250,285,.55+.45*popk(t-S['power']['t'],.25))
    if T1<=t<cq('carry',1): put(im,lab("TIME'S UP!",170,Or,sw=16,rot=4),W/2,330,popk(t-T1+.03))
    note(im,t,cq('power',2)+.1,S['power']['t']+S['power']['d'],'Only if you can reach it dry',470)
    if cq('toilet',0,.3)<=t<cq('toilet',1): put(im,lab('?!',260,Or,sw=20,rot=-8),W/2,420,popk(t-cq('toilet',0,.3)))
    if cq('wade',0)<=t<cq('wade',2)-.2: put(im,lab('NO!',240,(240,60,52),sw=20,rot=-6),W/2,360,popk(t-cq('wade',0)))
    note(im,t,cq('wade',2)+.1,cq('wade',3),'15 cm  /  6 in',360)
    a=cq('attic',1,.35)
    if a<=t<cq('attic',2): cross(im,W/2,520,popk(t-a,.12)*.75)
    note(im,t,cq('signal',1),S['boat']['t'],'Call your emergency number',330)
def sound(m):
    w=nz(TOT+.1,500,3500)[:n]; lv=np.full(len(w),.05)                       # rain bed, loud outside
    for a,b,g_ in((0,S['phone']['t'],.4),(S['bags']['t'],S['toilet']['t'],.35),(cq('wade',3),S['attic']['t'],.35),(S['signal']['t'],TOT,.3)): lv[int(a*SR):int(b*SR)]=g_
    fxb[:len(w)]+=w*np.convolve(lv,np.ones(4800)/4800,'same')*.35
    for c in INCUT: add(fxb,whoosh(.2),c-.1,.45)
    add(fxb,boom(),0,1.4); add(fxb,boom(),cq('ext',1),.9); cluck(.45,.3); cluck(cq('ext',1,.5),.25)
    for k in range(3): add(fxb,tn(1245 if k%2 else 988,.14,6,(1,.6,.4)),cq('phone',0,.3)+k*.16,.4)
    add(fxb,nz(.18,1500,7000)*np.exp(-np.linspace(0,6,int(.18*SR))),DROP,1.1); add(fxb,tn(310,.4,9,(1,.7,.6,.5)),DROP,.8); add(fxb,tn(415,.3,12,(1,.7,.6)),DROP+.14,.4)
    t=S['power']['t']; i=0
    while t<T1:                                                             # clock ticks, faster and faster
        add(fxb,tn(2100 if i%2 else 1700,.03,90),t,.4); u=(t-S['power']['t'])/(T1-S['power']['t']); t+=.5-.3*u; i+=1
    add(fxb,tn(1400,.05,70),SWITCH,1.3); add(fxb,sweep(420,45,.6),SWITCH+.03,.7); add(fxb,sweep(900,500,.25),cq('power',3,.3),.4)
    add(fxb,whoosh(.35,300,2500),cq('bags',1),.9)
    for i in range(11): add(fxb,sweep(150,60,.13),BAG0+.15+i*.12,1.0); add(fxb,nz(.07,300,1800),BAG0+.15+i*.12,.35)
    for i,f in enumerate((523,659,784)): add(fxb,tn(f,.5,5),cq('bags',2)+i*.07,.35)
    rg=np.random.default_rng(5); t=cq('toilet',0,.25)
    while t<PLOP: f=rg.uniform(120,300); add(fxb,sweep(f,f*rg.uniform(1.6,2.6),rg.uniform(.05,.12)),t,.75); t+=rg.uniform(.09,.22) if t>cq('toilet',1) else rg.uniform(.2,.35)
    riser(cq('toilet',1),.6,.4); add(fxb,boom(),cq('toilet',1),1.1); add(fxb,boom(),PLOP,1.2); add(fxb,nz(.25,300,2500)*np.exp(-np.linspace(0,5,int(.25*SR))),PLOP,.9); add(fxb,sweep(520,300,.35),cq('toilet',4,1),.35)
    riser(S['carry']['t'],.8,.5); add(fxb,buzz(),S['carry']['t'],.8); add(fxb,whoosh(1.4,200,2500),S['carry']['t'],1.0)
    a,b=cq('carry',2),cq('carry',2,1)
    for f in(.10,.42,.68,.80): add(fxb,sweep(350,1300,.22),a+(b-a)*f+.05,.6); add(fxb,ding(),a+(b-a)*f+.35,.25)
    add(fxb,sweep(300,1500,.4),cq('carry',3)+.05,.7); cluck(cq('carry',3)+.55,.4)
    add(fxb,buzz(),cq('wade',0),1.0); add(fxb,boom(),cq('wade',0),1.2); add(fxb,whoosh(.7,250,2500),cq('wade',2)+.6,1.1); cluck(cq('wade',2)+.8,.35)
    for f in(392,494): add(fxb,tn(f,.22,3,(1,.6,.5,.3)),cq('wade',3)+.4,.4); add(fxb,tn(f,.3,3,(1,.6,.5,.3)),cq('wade',3)+.68,.4)
    add(fxb,sweep(250,900,.35),S['attic']['t'],.7); add(fxb,buzz(),cq('attic',1,.35),.7); add(fxb,boom(),cq('attic',2),1.0); add(fxb,boom(),cq('attic',2)+.9,.6)
    riser(cq('signal',1),.7,.35)
    for k in range(4): add(fxb,whoosh(.2),cq('signal',1)+.2+k*.4,.6)
    x=tn(147,1.0,1.5,(1,.7,.5,.4)); add(fxb,x,S['boat']['t']+.1,.6)
    add(fxb,sweep(600,180,.6),cq('boat',2,.6),.45); add(fxb,boom(),cq('end',1),.9); cluck(cq('end',1,.7),.45)
    for k in range(5): add(fxb,sweep(700,1100,.16),cq('end',2)+k*.2,.4)
    add(fxb,x,cq('end',2)+.1,.6)
    for i,f in enumerate((523,659,784,1047)): add(fxb,tn(f,.9,4),END+i*.07,.45)
    add(fxb,boom(),END,1)
