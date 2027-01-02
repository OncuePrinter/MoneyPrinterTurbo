"""Episode 36: tongue stuck to a frozen pole."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H,'..','kit')]
from home import *
cams=framed(.12)
F_=field((.88,.92,.98),(.70,.80,.92),seed=36,flowers=0); SNW=[ball((0,0,0),.022,mat('snf',(1,1,1),.6,emit=1,bump=0)) for _ in range(70)]; q_=random.Random(4); SNP=[(q_.uniform(-2.6,2.6),q_.uniform(-2.2,3),q_.uniform(0,3.6),q_.uniform(.5,1)) for _ in SNW]
pm=mat('pole',(.62,.72,.80),.25,metal=.6,bump=.1); POLE=empty(); cyl((0,0,2.0),.075,4.0,pm,POLE); ball((0,0,4.02),.13,brass,POLE); ball((0,0,.04),(.34,.30,.11),white,POLE); ice=mat('ice',(.72,.90,1),.05,alpha=.75,emit=.15,bump=.3); [cone((.07*cos(a),.07*sin(a),z),(.07*cos(a),.07*sin(a),z-.22),.03,.004,ice,POLE) for a,z in((-1.2,1.9),(-2.0,1.75),(-1.7,2.2),(-.8,2.05))]
flag=box((.42,0,3.6),(.75,.03,.48),redm,POLE,bev=.01); tm=mat('tong',(.95,.35,.42),.35,bump=.2)
def tongue(par,loc): e=empty(loc,par); ball((0,-.5,0),(.060,.52,.035),tm,e); ball((0,-1.0,0),(.085,.05,.075),tm,e); ball((0,-1.03,0),(.11,.04,.10),ice,e); return e
T1=tongue(you.head,(0,-.30,.06)); T2=tongue(kev.head,(0,-.16,.0)); mth=ball((0,-.335,.06),(.085,.03,.06),mat('mthd',(.35,.06,.08),.6),you.head)
NV=backdrop((.16,.32,.56),36); sl=empty(); cyl((0,0,1.2),.34,2.9,pm,sl); cyl((0,0,1.2),.36,.0001+.02,pm,sl)
HT=pool(18,mat('heat',(1,.42,.10),.4,emit=2.2,bump=0)); IC=[cone((0,0,0),(0,0,.25),.07,.005,ice) for _ in range(16)]; BR=pool(26,mat('brth',(1,.90,.80),.8,emit=.5,alpha=.35,bump=.2)); WA=pool(28,mat('wrm',(.45,.78,1),.05,emit=.25,alpha=.75,bump=0)); mug=empty(); cyl((0,0,0),.16,.30,redm,mug); torus((.19,0,0),.085,.026,redm,mug,rot=(pi/2,0,0)); cyl((0,0,.13),.135,.05,mat('wrm',(0,0,0)),mug); WDP=empty(); cyl((0,0,1.0),.13,2.0,wood,WDP); [torus((0,0,z),.131,.006,dwood,WDP) for z in(.3,.75,1.15,1.6)]; cyl((0,0,2.0),.125,.02,mat('wdt',(.90,.72,.48),.7),WDP)
ALL+=[*SNW,POLE,T1,T2,mth,sl,*IC,mug,WDP]; PZ=1.42
def snow(t,n=70): sky((.58,.72,.90),.70); lights(480,190,240,kc=(.95,.97,1)); show(F_); [(show(o),setattr(o,'location',(x+.25*sin(t+i),y,(z-t*.55*v)%3.6))) for i,(o,(x,y,z,v)) in enumerate(list(zip(SNW,SNP))[:n])]
# you lean toward the pole: pole at P, you stand to its left, facing it
def stick(t,pull=0,lick=1,c=None,x=.0,y=-.3,st=1,turn=.95):
    """you at left of the pole facing it. pull leans the body back, tongue stretches"""
    d=.66+.26*pull; who((x-d*sin(turn)*1.0,y+d*cos(turn)*.62,0),turn); show(T1); T1.scale=(1,.34+.30*pull,1); show(mth); put3(POLE,(x,y,0))
def s_lick(t,T):
    snow(t); pl=.5+.5*cos(t*8); stick(t,.25+(.75+.6*max(0,1-t/.9))*pl,x=.20,y=-.45); you.pose(la=(.2,1.7+.6*sin(t*19)),ra=(.2,1.7-.6*sin(t*19)),wide=1.9,brow=.65,lean=-.16*pl,head=(0,0,.03*sin(t*23)),hop=.04*abs(sin(t*18))); who(None,0,(.60,-.80,.0),-.35); kid(t,wide=1.6,flap=.6*abs(sin(t*17)),head=(-.15,0,.3*sin(t*5)),hop=.09*abs(sin(t*11)))
    cams(t,[(0,(.06,-4.0,1.5),(.04,-4.7,1.5),(.02,0,1.20),38,0)],.02*sin(t*8))
def s_pull(t,T):
    b=cue('pull',1); snow(t); pl=smooth((t-.1)/.4) if t<b else 1+.25*sin(t*14); stick(t,1.3*pl,x=.15,y=-.45); you.pose(la=(1.7,.2),ra=(1.7,.2),wide=1.9,brow=.6,lean=-.30*min(1,pl),head=(.20*min(1,pl),.04*sin(t*40),0)); who(None,0,(.75,-.85,0),-.5); kid(t,wide=1.5,head=(-.15,0,.2*sin(t*12)),flap=.5*abs(sin(t*18))*(t>b))
    cams(t,[(0,(.05,-4.9,1.5),(.0,-4.3,1.5),(-.02,0,1.24),38,0)],.02*sin(t*30)*(t>b))
def s_why(t,T):
    b=cue('why',0,.5); g=cue('why',1); studio((.20,.40,.66)); show(NV); show(you.root,0); put3(sl,(.55,.2,0)); put3(TG,(-1.35+.0*t,-.05,1.42),(0,0,0)); show(EY,1)
    for i,o in enumerate(HT): u=(i/18+t*.9)%1; on=t<b+.9; put3(o,(-.55+.95*u,-.32,1.42+.18*sin(i*2.1)*(1-.3*u)),(0,0,0),.062*sin(pi*u)*(on)+.001); show(o,on)
    k=smooth((t-b-.1)/.6)
    for i,o in enumerate(IC): a=i*2*pi/16; L=1.1+.5*(i%3)/2; put3(o,(.20-.05*(i%2),-.18+.10*cos(a*1)-.10,1.42+.27*sin(a)),(0,-pi/2+a*0+.0,0),1); o.rotation_euler=(.0,(pi/2-a)+.0,0); o.scale=(1,1,L*k+.001); show(o,k>.02)
    put3(CAP,(.19,-.12,1.42),(0,0,0),(1,1,1)); CAP.scale=(.17*k+.001,.36*k+.001,.36*k+.001); show(CAP,k>.02)
    who(None,0,(.86,-.95,0),-.35); kid(t,wide=1.6,head=(-.25,0,.15*sin(t*8))); cams(t,[(0,(.0,-5.0,1.5),(.0,-4.5,1.5),(.0,0,1.28),38,0)],.02*sin(t*40)*(0<t-g<.25))
TG=empty(); ball((0,0,0),(1.5,.30,.24),tm,TG); ball((1.38,0,0),(.24,.30,.30),tm,TG); q3=random.Random(5); [ball((q3.uniform(.3,1.3),-.25,q3.uniform(-.10,.14)),.030,mat('tbd',(1,.55,.60),.5),TG) for _ in range(16)]; CAP=ball((0,0,0),(.24,.36,.36),ice); EY=empty((0,0,0),TG); [(ball((x,-.30,.14),(.075,.04,.095),white,EY),ball((x+.02,-.345,.14),(.035,.02,.05),dark,EY)) for x in(.62,.84)]; ALL+=[TG,CAP]
def s_breath(t,T):
    b=cue('breath',1); snow(t); stick(t,.05,x=.12,y=-.45); pu=sin(max(0,t-.3)*4.2)>-.2 and t>.3; you.pose(la=(1.75,-.25),ra=(1.75,-.25),wide=1.1,brow=.15,lean=.05*(sin(t*4.2)>0),head=(0,0,0)); stream(BR,t,(-.17,-.66,1.22),(.62,-.05,.06),.8,.10,1.8,.12,pu,24); who(None,0,(.72,-.80,0),-.5); kid(t,wide=1.1,head=(-.15,0,.2*sin(t*5)))
    cams(t,[(0,(.05,-4.8,1.5),(.02,-4.2,1.5),(.0,0,1.24),38,0)],.01)
def s_water(t,T):
    b,c=cue('water',1),cue('water',2); free=c+1.05; snow(t); q=t-free; x,y=.10,-.45
    if q<0: stick(t,.15*abs(sin(t*9))*(t>c),x=x,y=y); you.root.rotation_euler.z+=.10*sin(t*20)*(t>c+.4); you.pose(la=(.3,.5),ra=(.3,.5),wide=1.3,brow=.2,head=(0,0,.06*sin(t*20)*(t>c+.4)))
    else: stick(t,0,x=x,y=y); show(T1,q<.25); T1.scale.y=.34*max(.1,1-q*4); you.root.location.x-=.14*smooth(q/.2); you.pose(la=(0,2.1),ra=(0,2.1),wide=1.1,brow=-.05,hop=.16*abs(sin(q*9)),head=(-.1,0,-.5))
    k=pop(t-.15); tip=smooth((t-c+.05)/.25)*(1-smooth((q-.1)/.2)); who(None,0,(.66,-.70,0),-.6); put3(mug,(.42,-.72,1.82),(0,-1.5*tip,0),.95*k+.01); stream(WP,t,(.42,-.7,2.0),(0,0,.9),.45,.04,1.6,.1,t>.3 and tip<.5,10); stream(WA,t*1.5,(.22,-.66,1.78),(-.18,.12,-.9),1.3,.055,1.0,.04,tip>.7,26); kid(t,wide=1.2,head=(-.25,0,.1),flap=.5*abs(sin(t*9)) if q<0 else 1.0*abs(sin(t*18)),hop=.08*abs(sin(t*9))*(q>0))
    cams(t,[(0,(.05,-4.9,1.5),(.03,-4.4,1.5),(.02,0,1.24),38,0)],.01)
def s_wood(t,T):
    b=cue('wood',1); studio((.20,.40,.66)); show(NV); show(you.root,0); put3(sl,(-.58,.3,0),(0,0,0),(.55,.55,1)); k=pop(t-b+.1) if t>b-.1 else 0; put3(WDP,(.38,.3,0),(0,0,0),(1.5,1.5,1.25*max(.001,k))); show(WDP,k>0)
    for i,o in enumerate(HT): 
        u=(i/18+t*(1.3 if i<12 else .25))%1
        if i<12: put3(o,(-.95+.37*u,-.25,1.15+.055*i),(0,0,0),.050*sin(pi*u)+.001)
        else: put3(o,(.0+.22*u,-.25,1.15+.11*(i-12)),(0,0,0),.050*sin(pi*min(1,u))+.001); show(o,t>b+.2)
    put3(TS,(-1.0,-.28,1.42),(0,0,0),.50); put3(TS2,(-.02,-.28,1.42),(0,0,0),.50*max(.01,k)); show(TS2,k>.1); put3(CP2,(-.70,-.26,1.42),(0,0,0),(.09,.16,.17)); who(None,0,(.90,-.95,0),-.35); kid(t,wide=1.2,head=(-.2,0,.3*sin(t*5))); cams(t,[(0,(.0,-5.2,1.5),(.0,-4.8,1.5),(.02,0,1.26),38,0)],0)
def tsm(): e=empty(); ball((0,0,0),(.55,.20,.17),tm,e); ball((.42,0,0),(.20,.20,.21),tm,e); return e
TS,TS2=tsm(),tsm(); CP2=ball((0,0,0),(.20,.30,.32),ice); ALL+=[TS,TS2,CP2]
def s_end(t,T):
    b,c,d=[cue('end',i) for i in(1,2,3)]; snow(t); x,y=.30,-.55; put3(POLE,(x,y,0)); m=t>=c-.05; who((-.64,-.50,0),.15 if t<b else .8); you.pose(**(dict(la=(0,2.1),ra=(0,2.1),hop=.10*abs(sin(t*11))) if t<b else dict(la=(.1,.4),ra=(1.2,.8)) if t<d else dict(la=(0,2.0),ra=(0,2.0),hop=.06*abs(sin(t*13)))),wide=1.0 if t<b else 1.15 if t<c else 1.8,brow=-.1 if t<b else 0 if t<c else .5,head=(.05*m,0,.08*sin(t*12)*m))
    hz=.72; w=sin(t*13)*(t>c-.2); show(T2); r=.50; kev.pose(wide=1.7,flap=(1.1*abs(sin(t*21)) if t>c-.1 else .1),head=(-.02,0,0)); ph_=.35 if t>c-.1 else 0
    kx,ky=x+.02,y-.0; who(None,0,(x+.44,y-.02,ph_),-pi/2-.35); T2.scale=(.9,.13+.03*w,.9); kev.root.rotation_euler.y=0
    if t>c-.1: kev.root.rotation_euler=(.0,.0,-pi/2-.35+.12*w); kev.root.location=(x+.46+.02*w,y-.06,ph_+.04*abs(w))
    cams(t,[(0,(.0,-5.5,1.5),(.0,-5.2,1.5),(.0,0,1.17),38,0),(c-.05,(.10,-4.8,1.4),(.10,-4.4,1.35),(.06,0,1.14),38,0)],.01)
_r=stage.reset
def reset2(): _r(); you.root.rotation_euler=(0,0,0); kev.root.rotation_euler=(0,0,0); T1.scale=(1,1,1); T2.scale=(1,1,1); [setattr(o,'scale',(1,1,1)) for o in(sl,WDP)]
stage.reset=reset2
if __name__=='__main__': run(globals())
