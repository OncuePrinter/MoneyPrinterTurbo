"""Episode 27: a power line on the car."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H,'..','kit')]
from world import *
camL=framed(.08); cams=framed(-.30)
F_=field(trees=((-6.5,9,1.0),(6.4,8,1.1),(-10,15,1.3),(10,16,1.2),(1.0,19,1.1))); rd=mat('road',(.30,.31,.35),.9,bump=.4,scale=14); road=empty(); box((0,0,-.02),(40,4.2,.06),rd,road,bev=0); [box((-12+2.4*i,.0,.015),(1.2,.13,.01),white,road,bev=0) for i in range(11)]; [box((0,s*2.0,.015),(40,.10,.01),white,road,bev=0) for s in(-1,1)]
pm=mat('pole',(.45,.31,.21),.85,bump=.5)
def mkpole(x,y): e=empty((x,y,0)); cyl((0,0,2.7),.13,5.4,pm,e,r2=.10); box((0,0,4.9),(1.5,.12,.14),pm,e); [cyl((dx,0,5.05),.06,.2,mat('ins',(.55,.80,.75),.2,bump=0),e) for dx in(-.62,0,.62)]; return e
PA=mkpole(-3.4,3.0); PB=mkpole(3.4,3.0); PC=mkpole(1.55,.1)
car,wins=carcut((.90,.28,.24)); car.scale=(.80,)*3; WR=[cyl((0,0,0),.036,1,dark,bev=0,v=10) for _ in range(22)]; skel=Skel(); CUR=pool(40,mat('cur',(1,.85,.15),.4,emit=9,bump=0))
phone=empty(); box((0,0,0),(.13,.03,.24),dark,phone); box((0,-.018,0),(.11,.01,.20),mat('scr',(.3,.8,.95),.4,emit=1.3,bump=0),phone,bev=0)
P1,P2,P3=Pal((.30,.55,.90),(.25,.14,.08)),Pal((.92,.45,.60),(.85,.60,.25),(.94,.74,.60),1),Pal((.45,.75,.45),(.08,.07,.07),(.40,.26,.18)); tape=empty(); [box((-3+.3*i,0,.82),(.3,.02,.13),(mat('tp1',(1,.80,.10),.5) if i%2 else dark),tape,bev=0) for i in range(21)]; [cyl((x,0,.45),.045,.95,steel,tape) for x in(-1.6,0,1.6)]
HN=[torus((0,0,0),.18,.03,mat('hnk',(1,.95,.6),.4,emit=3,bump=0)) for _ in range(4)]; shad=Shades()
ALL+=[F_,road,PA,PB,PC,car,*WR,phone,P1.root,P2.root,P3.root,tape,*HN]
def gray(): sky((.50,.62,.78),.56); lights(430,160,240,kc=(1,.96,.90))
def cable(P,t=0,k=1):
    """smooth wire through points, with a little sag in each span"""
    n=len(WR)//(len(P)-1); pts=[]
    for a,b,s in zip(P[:-1],P[1:],[p[3] if len(p)>3 else .1 for p in P[:-1]]): pts+=[tuple(a[j]+(b[j]-a[j])*i/n-(4*s*(i/n)*(1-i/n) if j==2 else 0) for j in range(3)) for i in range(n)]
    pts.append(tuple(P[-1][:3])); [show(o,i<len(pts)-1) for i,o in enumerate(WR)]; [wire(WR[i],pts[i],pts[i+1]) for i in range(len(pts)-1)]; return pts
def incar(t,**k): who((-.27,-.12,.36),.0); you.root.scale=(.86,)*3; you.legs.rotation_euler=(0,0,0); you.pose(**{**dict(sit=1,la=(1.2,.1),ra=(1.2,.1),wide=1.3),**k})
ROOF=(.1,-.25,1.93)
def setcar(t,jolt=0): show(car); car.location=(0,0,.10+jolt); show(F_); show(road)
def onwire(t,x,y,z,r=0,sh=1,**k): who(None,0,(x,y,z+.02),r); kev.root.scale=(1.0,)*3; kid(t,**{**dict(wide=1.0,flap=.15+.1*sin(t*6),head=(0,0,.3*sin(t*2.2))),**k}); show(shad.o,sh)
def s_zap(t,T):
    b=cue('zap',1); gray(); L=.50; k=min(1,(t/L)**2); q=t-L; j=.10*sin(q*30)*math.exp(-6*q) if q>0 else 0; setcar(t,j*.6); show(PA); show(PB); z=3.1-(3.1-ROOF[2])*k+(.14*abs(sin(q*11))*math.exp(-4*q) if q>0 else 0)
    cable([(-3.4+.62,3.0,5.1,.5),(-.75,-.25,z,.02),(.95,-.25,z-.02,.3),(2.6,-.6,.05 if k>=1 else 2.5-2.4*k)]); onwire(t,.45,-.25,z,-.1,flap=1.2*abs(sin(t*22)) if t<L+.3 else .25,wide=1.6 if t<L+.3 else 1.1)
    incar(t,la=(1.0,1.4+.3*sin(t*17)) if q>0 else (1.25,.05),ra=(1.0,1.4-.3*sin(t*17)) if q>0 else (1.25,.05),wide=1.2 if q<0 else 1.8,brow=.0 if q<0 else .6,head=(0,0,.3*sin(t*8)) if q>0 else (0,0,.3),hop=max(0,j))
    if q>0: sparks(t,(-.55,-.45,z),1.0,4); glow.data.energy=60*(int(t*17)%2); glow.location=(-.5,-1,2.3)
    cams(t,[(0,(-.1,-6.9,1.9),(-.05,-6.3,1.8),(.02,0,1.45),38,0),(b,(-.15,-5.3,1.7),(-.1,-4.9,1.65),(-.05,0,1.42),38,0)],.02*sin(t*3))
def flow(t,on=1):
    R=[[(-.5,-.55,2.02),(-1.02,-.74,1.90),(-1.08,-.78,1.0),(-1.20,-.86,.55),(-1.22,-.90,.05),(-1.9,-1.3,.04)],[(-.5,-.55,2.02),(1.20,-.74,1.92),(1.28,-.78,1.0),(1.26,-.86,.5),(1.22,-.9,.05),(1.9,-1.3,.04)]]
    for i,o in enumerate(CUR):
        p=R[i%2]; u=((t*.75+(i//2)/20)%1)*(len(p)-1); a=int(u); f=u-a; show(o,on); o.location=tuple(p[a][j]+(p[a+1][j]-p[a][j])*f for j in range(3)); o.location.x+=.02*sin(t*40+i); o.scale=(.042,)*3
def wired(t): cable([(-3.4+.62,3.0,5.1,.5),(-.75,-.25,1.97,.02),(.95,-.25,1.95,.3),(2.6,-.6,.05)])
def s_stay(t,T):
    b=cue('stay',1); gray(); setcar(t); show(PA); wired(t); onwire(t,.45,-.25,1.97,-.1,hop=.03*abs(sin(t*7))*(t>b)); flow(t,t>b); rings(t,(0,-.6,.06),2.0,.9) if t>b+1.0 else 0
    if t<b: incar(t,la=(1.9,.35),ra=(1.2,.1),wide=1.5,brow=-.3,head=(0,0,.35*sin(t*9))); sparks(t,(-.55,-.45,1.97),.7,2)
    else: incar(t,la=(.9,.1),ra=(.9,.1),wide=1.25,brow=.2,head=(-.15*sin(pi*min(1,(t-b)/1.2)),0,.5*sin((t-b)*2.4))); sparks(t,(-.55,-.45,1.97),.45,1)
    cams(t,[(0,(-.1,-5.3,1.55),(-.1,-5.0,1.5),(-.02,0,1.30),38,0),(b,(.0,-6.3,1.7),(.0,-5.8,1.6),(.02,0,1.22),38,0)],.01)
def s_step(t,T):
    b=cue('step',1); gray(); setcar(t); show(PA); wired(t); onwire(t,.75,-.25,1.97,-.25,peck=.5 if t>b else .2,wide=1.3); rings(t,(0,-.6,.06),2.0,.9); F0=cue('step',0,.78)
    k=smooth(t/(.45*F0)); q=t-F0; x,y,z=-.35-.05*k,-.35-.90*k,.36*(1-k); who((x,y,z),.1); you.root.scale=(.95,)*3; you.pose(la=(.3,.6),ra=(-.5,1.0),wide=1.3 if q<0 else 1.9,brow=.2,lean=.1); you.legs.rotation_euler=(-.5*sin(pi*k),0,0)
    if q>0:
        f=int(t*12)%2==0; show(you.root,not f); show(skel.root,f); skel.root.location=(x+.03*sin(t*70),y,0); skel.root.scale=(.95,)*3; skel.root.rotation_euler=(0,.05*sin(t*60),.1); you.pose(la=(0,1.9),ra=(0,1.9),wide=1.9,brow=.6); sparks(t,(x,y-.25,1.0),1.0,5,.05); glow.data.energy=90*f; glow.location=(x,y-1,1.5)
        if t>b: flow(t); flowk=[setattr(o,'location',(x+.05*sin(t*50+i),y-.30,1.7-1.65*((t*1.5+i/40)%1))) for i,o in enumerate(CUR)]; [setattr(o,'scale',(.035,)*3) for o in CUR]
    cams(t,[(0,(-.1,-6.0,1.5),(-.15,-5.4,1.4),(-.12,0,1.14),38,0)],.02)
def s_honk(t,T):
    b,c=cue('honk',1),cue('honk',2); gray()
    if t<c:
        setcar(t); wired(t); onwire(t,.50,-.25,1.97,-.1,wide=1.4 if t<b else 1.0,hop=.10*abs(sin(t*18))*(t<b)); h=abs(sin(t*16)); sparks(t,(-.9,-.45,1.97),.4,1)
        if t<b:
            incar(t,la=(1.35+.35*h,-.1),ra=(1.35+.35*h,-.1),wide=1.3,brow=-.5,lean=.10*h); you.root.rotation_euler.z=-.55
            for i,o in enumerate(HN): u=(t*2.2+i/4)%1; put3(o,(-1.1-.75*u,-.9,1.1+.3*u),(pi/2,0,.3),.5+1.3*u)
        else: incar(t,la=(.9,.1),ra=(2.3,-.35),wide=1.2,brow=.3,head=(0,-.15,.1*sin(t*9))); put3(phone,(.085,-.43,1.36),(.1,.15,.5),.95)
        cams(t,[(0,(-.25,-4.9,1.45),(-.25,-4.5,1.4),(-.12,0,1.30),38,0)],.01*sin(t*8))
    else:
        q=t-c; setcar(t); car.location.y=9; car.location.x=-.2; cable([(-3.4+.62,12,5.1,.5),(-.75,8.8,1.97,.02),(.95,8.8,1.95,.3),(2.6,8.4,.05)]); sparks(t,(-.5,8.3,2.1),1.4,4); incar(t,ra=(0,2.3),la=(0,2.3),wide=1.5); you.root.location.y+=9; you.root.location.x-=.2; show(tape); tape.location=(0,.55,0); bk=smooth(q/.5)
        [(p.at(x,-.1-.0*bk+1.9*(1-bk),0,r,1.0),p.pose(la=1.4 if i!=1 else .3,ra=1.4,hop=.06*abs(sin(t*13+i))*(q<.6),head=(0,0,.2*sin(t*5+i)),mouth=1.6,run=t*12*(q<.6))) for i,(p,x,r) in enumerate(((P1,-.72,pi-.5),(P2,.05,.25),(P3,.78,pi+.5)))]; onwire(t,.25,8.7,1.97,0)
        cams(q,[(0,(.1,-5.4,1.75),(.1,-5.0,1.7),(.02,0,1.18),38,0)],0)
def s_jump(t,T):
    a,b,c=cue('jump',1),cue('jump',2),cue('jump',3); gray(); setcar(t); wired(t); flames(t,(-1.45,-.2,.80),.42,1.0,.24,.4); J=cue('jump',1,.72); D_=.48; q=t-J; rings(t,(0,-.6,.06),2.2,.9); onwire(t,.80,-.25,1.97,-.2,wide=1.5,flap=.9*abs(sin(t*17)),hop=.05*abs(sin(t*12)),head=(0,0,.6))
    st=smooth((t-.25)/.35); p0=(.25,-.80,.42); p1=(.38,-2.05,0)
    if q<0: who((-.27+.52*st,-.12-.68*st,.36+.06*st),.15*st); cr=smooth((t-J+.22)/.18); you.root.scale=(.86+.06*st,)*3; you.pose(la=(.5-1.3*cr,.8),ra=(.5-1.3*cr,.8),wide=1.6,brow=.45,sit=(1-st)+.65*cr,lean=.25*cr,head=(0,0,-.5*(1-st)))
    else: u=min(1,q/D_); l=arc(p0,p1,u,.42); who(l,.15); you.root.scale=(.92,)*3; ld=max(0,sin(min(1,max(0,(q-D_)/.28))*pi)); you.pose(la=(.2,2.5*(1-smooth((q-D_)/.25))+.7),ra=(.2,2.5*(1-smooth((q-D_)/.25))+.7),wide=1.7 if u<1 else 1.3,brow=.3 if u<1 else -.1,sit=.35*(u<1)+.6*ld); burst(WP,q-D_,p1,.8,.35,1.2,.12,.5,14)
    cams(t,[(0,(.05,-6.6,1.6),(.1,-6.3,1.55),(.05,0,1.10),38,0),(b,(.2,-7.3,1.25),(.25,-6.6,1.2),(.28,-1.0,.92),38,0)],.015)
def s_hop(t,T):
    a,b,c=cue('hop',1),cue('hop',2),cue('hop',3); gray(); setcar(t); car.location.x=-2.1; cable([(-5.5,3,5.1,.5),(-2.8,-.25,1.97,.02),(-1.1,-.25,1.97,.02),(-.9,-.3,1.97,.12),(4.5,-.3,2.3)]); flames(t,(-3.5,-.2,.80),.42,1.0,.24,.4,0); rings(t,(-1.6,-.9,.06),4.2,.5,.7); sl=max(0,t-.3); x=-.42+.22*sl; st=abs(sin(t*9)); nr=t<a
    who((x,-1.0,0),1.0 if t>a else .9); you.root.scale=(.95,)*3; you.pose(la=(.25,.35+.1*st),ra=(.25,.35+.1*st),wide=1.3,brow=-.15 if t<c else .4,head=(.25 if t>b else 0,0,-.35),lean=.05*sin(t*9)); you.legs.rotation_euler=((.9*sin(t*13) if nr and t<a*.55 else .07*sin(t*18)),0,0)
    kx=x+.55; onwire(t,kx,-.3,2.02+.0,pi/2-.5,run=t*9,step=.35,head=(0,0,-.6),flap=.7+.3*sin(t*5))
    cams(t,[(0,(x+.25,-6.3,1.55),(x+.25,-5.9,1.5),(x+.22,-.5,1.22),38,0)],.01)
def s_end(t,T):
    b,c,d=cue('end',1),cue('end',2),cue('end',3); Z=d+.95; q=t-Z; gray(); show(F_); show(PC); PC.location=(1.0,.5,0); wz=1.72; cable([(-5,.1,2.3,.2),(-.9,.15,wz+.02,.02),(.2,.15,wz,.02),(1.0,.42,wz+.06,.2),(5,.5,2.6)]); show(tape); tape.location=(0,4,0)
    who((-.62,-.35,0),.15 if t<b else .75); you.pose(la=(0,2.4) if t<b else (.2,.5),ra=(0,2.4) if t<b else ((1.9,.3) if t<d or q>0 else (.3,1.3)),wide=1.1 if t<b else 1.5 if q<0 else 1.9,brow=-.1 if t<c else .4,hop=.10*abs(sin(t*11))*(t<b),head=(-.28*(t>b),0,0))
    if q<0: w=smooth((t-d-.35)/.5); onwire(t,.25+.17*w,.10,wz,-.1+.5*w*0,wide=1.0,hop=.05*abs(sin(t*8))*(t<d),flap=.2+1.25*w,head=(0,0,.15*sin(t*3)+.5*w))
    elif q<.55: onwire(t,.42+.03*sin(t*80),.10,wz,-.1,flap=1.5,wide=2.0,hop=.02*sin(t*90),head=(0,0,.3*sin(t*60))); sparks(t,(.60,-.1,wz+.35),1.0,6,.045); soot(.5*(int(t*14)%2)); glow.data.energy=90*(int(t*14)%2); glow.location=(.5,-1,2.4); kev.root.scale=(1.1,)*3
    else: onwire(t,.42,.10,wz,-.1,flap=.2,wide=1.3*(0 if 0 else 1),head=(.15,0,0)); soot(1); kev.root.scale=(1.22,1.22,1.12); show(shad.o,0); stream(SM,t*.7,(.42,.0,wz+.72),(.1,0,.75),1.1,.10,1.4,.08,1,12)
    camL(t,[(0,(-.1,-5.6,1.6),(-.05,-5.3,1.6),(-.02,0,1.50),38,0),(c,(.15,-5.2,1.6),(.15,-4.8,1.65),(.02,0,1.58),38,0)],.01)
_r=stage.reset
def reset2(): _r(); show(shad.o,0); soot(0); glow.data.energy=0
stage.reset=reset2
if __name__=='__main__': run(globals())
