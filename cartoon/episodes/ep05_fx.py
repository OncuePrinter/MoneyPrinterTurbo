HAPPY=S['ding']['t']; DROPS=[(0,cq('fall',1)),(cq('jump',3)+.3,S['cable']['t']),(cq('stuck',0),cq('stuck',1)),(S['end']['t'],END)]; F1=cq('fall',1); BONK=cq('jump',3)+.17; BR=cq('brake',1)
HITS=[(F1,20),(cq('jump',1),14),(BONK,26),(cq('cable',1)+.2,10),(BR+.1,26),(cq('flat',1),10),(cq('stuck',2),12),(cq('end',1),10),(END,12)]+[(cq('cable',1)+.15+.16*i,5) for i in range(5)]
def draw(im,t):
    big(im,t,-.1,F1,'GOING DOWN?',300,150); big(im,t,F1,S['jump']['t'],'FALLING!',280,190)
    big(im,t,cq('jump',0,.3),cq('jump',1),'JUMP?',300,220); big(im,t,cq('jump',1),cq('jump',2),'NO!',300,250,(240,60,52),-6); big(im,t,BONK,S['cable']['t'],'BONK!',300,230,rot=5)
    big(im,t,cq('cable',1,.35),S['brake']['t'],'1 IS ENOUGH!',300,140); big(im,t,BR,S['flat']['t'],'BRAKES!',300,200); big(im,t,cq('flat',1),cq('flat',2),'LIE FLAT',300,180)
    big(im,t,cq('stuck',1),cq('stuck',2),'PRESS IT!',300,170); big(im,t,cq('stuck',2),S['ding']['t'],'STAY INSIDE',300,150,(240,60,52)); note(im,t,cq('ding',0),S['end']['t'],'DING!',300,120)
def sound(m):
    L=[(F1,cq('brake',1)+.8,.6),(S['flat']['t'],S['stuck']['t'],.6)]; bed(500,3000,L,.40); add(fxb,boom(),0,1); [add(fxb,tn(f,.5,5),.02+i*.18,.3) for i,f in enumerate((1047,784))]
    slide(F1,1400,300,1.4,.35); clank(F1,1); add(fxb,boom(),F1,1.3); cluck(F1+.3,.4); add(fxb,buzz(),cq('jump',1),.9); slide(cq('jump',3),300,1200,.15,.8); add(fxb,tn(240,.3,14,(1,.6,.4)),BONK,1.6); add(fxb,boom(),BONK,1.2)
    [add(fxb,tn(f,.25,8),BONK+.25+i*.1,.2) for i,f in enumerate((1568,1319,1568,1319,1175))]
    for i in range(5): t=cq('cable',1)+.15+.16*i; clank(t,.8); slide(t,1800,500,.16,.5)
    slide(cq('cable',1,.4),180,150,.8,.7); riser(BR,.7,.4); x=nz(1.0,1800,6500)*np.exp(-np.linspace(0,2.5,int(1.0*SR))); add(fxb,x,BR,1.4); add(fxb,sweep(2600,900,1.0)*np.linspace(1,0,SR),BR,.35); add(fxb,boom(),BR+.1,1.5); clank(BR+.1,1)
    thud(cq('flat',1)+.35,1.4); thud(cq('flat',1)+.45,.7); [add(fxb,tn(880 if k%2 else 700,.13,4,(1,.6,.4)),cq('stuck',1)+.1+k*.15,.35) for k in range(6)]; cluck(cq('stuck',2)+.1,.4); slide(cq('stuck',2),300,900,.2,.5)
    [add(fxb,tn(f,1.0,4),S['ding']['t']+.02+i*.2,.6) for i,f in enumerate((1319,1047))]; slide(S['ding']['t']+.2,200,330,.5,.4); yay(cq('ding',1)); slide(cq('end',1),600,180,.7,.45); cluck(cq('end',1,.7),.3); finale()
