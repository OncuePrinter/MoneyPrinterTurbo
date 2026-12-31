GV=cq('end',2,.80); B1=cq('bag',2)-.25; HAPPY=S['wash']['t']; DROPS=[(cq('dog',1),S['run']['t']),(cq('end',1),GV)]
HITS=[(cq('dog',1),18),(B1,16),(cq('bag',3)+.02,14),(cq('ball',0,.7),18),(cq('end',1),14),(GV+.2,10)]
def draw(im,t):
    big(im,t,-.1,cq('dog',1),'GRRR…',300,230,Wt)
    if S['run']['t']+.12<=t<cq('run',1): cross(im,W/2,330,popk(t-S['run']['t']-.12))
    big(im,t,S['tree']['t'],cq('tree',1),'1. FREEZE',300,190); note(im,t,cq('tree',1),S['back']['t'],'No staring. No screaming.',330,64)
    big(im,t,S['back']['t'],S['bag']['t'],'2. SLOW',300,210)
    big(im,t,cq('bag',1),S['ball']['t'],'3. BLOCK',300,200)
    big(im,t,cq('ball',1),S['wash']['t'],'4. BALL',300,220)
    big(im,t,S['wash']['t'],cq('wash',1),'15 MIN',300,220); note(im,t,cq('wash',1),S['end']['t'],'Rabies needs shots, FAST',330,66)
    big(im,t,S['end']['t'],cq('end',1),'WHY?!',300,220,Wt)
def growl(t,d=.6,g=.6): q=np.arange(int(d*SR))/SR; x=np.tanh(3*np.sin(2*np.pi*72*q)*(1+.9*np.sign(np.sin(2*np.pi*27*q))))+nz(d,120,900)*.6; add(fxb,x*np.sin(np.linspace(0,np.pi,len(x)))**.6,t,g)
def bark(t,g=1.0): d=.17; q=np.linspace(0,1,int(d*SR)); f=420*np.exp(-1.3*q)+60*np.sin(np.pi*q); ph=2*np.pi*np.cumsum(f)/SR; x=np.tanh(2.5*(np.sin(ph)+.6*np.sin(2*ph)+.4*np.sin(3*ph)))*np.sin(np.pi*q)**.5+nz(d,500,3000)*.5*np.exp(-6*q); add(fxb,x,t,g)
def steps(a,b,dt,g=.6):
    while a<b: thud(a,g); a+=dt
def tear(t,d=.3,g=.8): add(fxb,nz(d,1200,8000)*(.5+.5*np.sign(np.sin(np.linspace(0,140,int(d*SR))))),t,g)
def sound(m):
    growl(0,.6,.7); [bark(.25+k*.36,.5+.12*k) for k in range(5)]; steps(0,S['run']['t'],.165,.45); steps(S['run']['t'],S['tree']['t'],.157,.6); [bark(S['run']['t']+.3+k*.8,.8) for k in range(3)]; add(fxb,buzz(),S['run']['t']+.14,.8); slide(cq('run',1)+.02,600,1500,.12,.5); [slide(cq('run',1)+.5+k*.3,900,1600,.07,.35) for k in range(4)]
    t=S['tree']['t']; add(fxb,nz(.35,1500,7000)*np.linspace(1,0,int(.35*SR)),t+.35,.7); [slide(t+.8+k*.45,2300,2900,.07,.3) for k in range(5)]; growl(t+.9,.9,.45); [add(fxb,whoosh(.12,900,3500),cq('tree',1)+.3+k*.22,.6) for k in range(5)]
    slide(S['back']['t']+.1,500,760,.18,.35); steps(cq('back',1)+.1,S['bag']['t'],.45,.35)
    [bark(S['bag']['t']+.05+k*.27,1.0) for k in range(3)]; thud(B1,1.2); growl(B1+.05,cq('bag',3)-B1,.8); [tear(B1+.15+k*.37,.2,.4) for k in range(3)]; thud(cq('bag',3)+.05,1.1); tear(cq('bag',3)+.15,.4,.7); growl(cq('bag',3)+.1,.7,.8)
    bark(S['ball']['t']+.05); slide(S['ball']['t']+.1,700,200,.35,.5); thud(S['ball']['t']+.45,1.2); [add(fxb,whoosh(.11,900,3500),cq('ball',1,.35)+k*.2,.7) for k in range(7)]
    w=S['wash']['t']; add(fxb,nz(cq('wash',1)-w,1500,8000),w,.18); [slide(w+.2+k*.24,500+90*(k%4),900+90*(k%4),.07,.25) for k in range(9)]; [add(fxb,tn(1500,.03,40),w+k*.3,.3) for k in range(9)]; [add(fxb,tn(f,.5,5),cq('wash',1)+i*.09,.22) for i,f in enumerate((523,659,784))]
    growl(S['end']['t']+.2,.9,.5); add(fxb,buzz(),cq('end',1),.6); growl(cq('end',1)+.3,.8,.8); cluck(cq('end',2)-.12,.4); slide(GV+.15,500,1300,.25,.6); [bark(GV+.5+k*.22,.5) for k in range(2)]; [add(fxb,tn(f,.4,6),GV+.35+i*.10,.25) for i,f in enumerate((784,988,1175))]; [add(fxb,whoosh(.09,600,2500),GV+.5+k*.12,.5) for k in range(8)]; finale()
