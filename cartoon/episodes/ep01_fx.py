# names from compose2 are already in scope; times are the times the scene was drawn to
NO=at('bbq',1.86); HAPPY=S['morning']['t']; DROPS=[(NO-.6,S['alarm']['t']),(S['click']['t'],HAPPY),(S['kevin']['t'],END)]
PRICE=[(at('ext',2.94),100,None),(at('door',2.21),100,'FREE!'),(at('window',1.71),88,'-$12'),(at('tent',1.98),48,'-$40'),(at('alarm',3.86),23,'-$25')]
HITS=[(NO,22),(at('door',.55),9),(at('dark',1.6),8),(at('tent',.8),9),(S['click']['t']+.08,14),(at('egg',2.95),10),(END,12)]+[(p[0],5) for p in PRICE]
def draw(im,t):
    if t<at('ext',2.6):
        put(im,lab('20 BELOW.',170,Wt,sw=16),W/2,360,popk(t+.09)); put(im,lab('NO POWER.',170,Or,sw=16),W/2,535,popk(t-.05) if t>.05 else .05); put(im,lab('-20°C  /  -4°F',64,Wt,bg=(30,40,70)),W/2,690,popk(t-.15) if t>.15 else .05)
    if t>=PRICE[0][0] and t<END:
        p=[x for x in PRICE if t>=x[0]][-1]; a=t-p[0]; top=t<S['open']['t']
        put(im,lab(f'${p[1]}',112,Wt,bg=(24,128,84)),W/2 if top else 205,430 if top else 285,.55+.45*popk(a,.25))
        if p[2] and a<1.2: put(im,lab(p[2],150,Or,sw=14,rot=6),W/2+130,500-90*min(1,a*2.5),popk(a),1 if a<.9 else max(0,(1.2-a)/.3))
    if NO<=t<at('bbq',2.75): cross(im,770,990,popk(t-NO,.12)*.95)
    if at('tent',3.3)<t<at('tent',6.4): put(im,lab('Still too cold? Go to a warm shelter.',52,Wt,bg=(30,40,70)),W/2,450,popk(t-at('tent',3.3)))
def sound(m):
    w=.5*nz(TOT+.1,2500,7000)[:n]; lv=np.full(len(w),.05)
    for a,b,g_ in((0,S['open']['t'],.8),(at('dark',.9),S['oneroom']['t'],.7),(S['click']['t'],HAPPY,.8)): lv[int(a*SR):int(b*SR)]=g_
    fxb[:len(w)]+=w*np.convolve(lv,np.ones(9600)/9600,'same')*.4
    add(fxb,boom(),0,1.4); add(fxb,whoosh(.5),S['open']['t'],.9); cluck(at('open',1.5)); add(fxb,sweep(900,100,.8),at('dark',.9),.4); add(fxb,boom(),at('dark',1.6),.9)
    add(fxb,boom(),at('oneroom',1.25),.8); add(fxb,tn(95,.3,18),at('door',.55),1.3); add(fxb,whoosh(.3),at('door',1.35),.9)
    for k in range(4): add(fxb,nz(.08,2000,8000),at('window',.9+k*.13),.4)
    add(fxb,sweep(180,800,.16),at('tent',.4),.8); add(fxb,boom(),at('tent',.8),.7); cluck(at('tent',5.6),.22)
    riser(NO,.7,.5); add(fxb,buzz(),NO,1.0); add(fxb,boom(),NO,1.4)
    q=np.arange(int(3*SR))/SR; add(fxb,np.sin(2*np.pi*(330*q+4*np.sin(q*5)))*np.sin(np.pi*q/3),at('bbq',2.8),.14)
    for k in range(3): add(fxb,np.sin(2*np.pi*3100*np.arange(int(.08*SR))/SR),at('alarm',.45)+k*.14,.2)
    for k in range(5): add(fxb,sweep(700,1500,.06),at('tap',.6+k*.75),.55)
    add(fxb,tn(1500,.04,80),S['click']['t']+.05,1.4); add(fxb,sweep(400,45,.7),S['click']['t']+.08,.7)
    for i,f in enumerate((784,988,1175)): add(fxb,tn(f,.7,5),HAPPY+i*.06,.3); add(fxb,tn(f,.7,5),at('egg',.2)+i*.06,.25)
    cluck(at('egg',2.5),.35); add(fxb,sweep(300,1000,.12),at('egg',3.0),1.0)
    for a,_,l in PRICE: add(fxb,ding(),a,.32)
    add(fxb,sweep(500,180,.5),at('kevin',.75),.4)
    for i,f in enumerate((523,659,784,1047)): add(fxb,tn(f,.9,4),END+i*.07,.45)
    add(fxb,boom(),END,1)
