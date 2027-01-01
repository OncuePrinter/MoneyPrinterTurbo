"""Episode 25: a bull is about to charge."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H,'..','kit')]
from world import *
cams=framed(.20)
F_=field(); fe=fence(-9,9,1.5); bull=Bull(); ALL.append(bull.root)
capm=mat('cap',(.92,.10,.10),.6,bump=.3); cap=Cloth(capm,.74,.62); capg=Cloth(mat('capg',(.60,.57,.46),.6,bump=.3),.74,.62)
hatk=empty((0,.0,.27),kev.head); cyl((0,0,.02),.15,.09,dark,hatk); [ball((s_*.15,0,.03),(.07,.075,.065),dark,hatk) for s_ in(-1,1)]; ball((0,-.02,.07),(.05,.05,.03),redm,hatk)
bag=empty(); bb=mat('bbag',(.16,.42,.80),.8,bump=.4,scale=16); ball((0,0,.24),(.24,.17,.27),bb,bag); box((0,-.15,.16),(.28,.10,.20),mat('bbg2',(.95,.65,.15),.7),bag,bev=.04); torus((0,.02,.52),.07,.02,dark,bag,rot=(pi/2,0,0)); [torus((x,.16,.26),.16,.025,dark,bag,rot=(0,pi/2,0)) for x in(-.1,.1)]
jac=empty(); jm=mat('jk2',(.95,.48,.12),.7,bump=.4); ball((0,0,0),(.27,.15,.30),jm,jac); [ball((s_*.33,0,.10),(.20,.10,.10),jm,jac,rot=(0,s_*.5,0)) for s_ in(-1,1)]; torus((0,0,.27),.11,.045,jm,jac)
star=starz(5); chips=[box((0,0,0),(.45,.06,.13),mat('fnc',(0,0,0)),bev=.02) for _ in range(12)]; ALL+=[bag,jac,*chips]
gap=empty(); [box((x,-.09,z),(4.6,.06,.14),mat('fnc',(0,0,0)),gap,bev=.02) for x in(-4.6,4.6) for z in(.38,.84)]; [box((s_*(2.3+1.5*i),0,.55),(.15,.15,1.1),mat('fnc',(0,0,0)),gap,bev=.03) for s_ in(-1,1) for i in range(3)]; ALL.append(gap)
def torero(t,x,y,r,on=1,a=.10,sp=11,c=None,z=0,**k):
    who(None,0,(x,y,z),r); show(hatk); kid(t,**{**dict(wide=1.2,flap=.5),**k}); q=c or cap; d=(cos(r),sin(r)); z=kev.root.location.z; q.wave(t,(x+.20*d[0]+.16*d[1],y+.20*d[1]-.16*d[0],z+.62+.03*sin(t*sp*.5)),(0,-.10+.10*sin(t*7),r),a,sp,1)
def snort(t,p,d,on=1): stream(WP,t,p,d,1.7,.13,1.2,.08,on,12)
def s_bull(t,T):
    day(); show(F_); show(fe); fe.location=(0,6.5,0); b=cue('bull',1); bull.at(.30,2.7+.0*t,0,pi/2+.12,1.12); bull.pose(mad=1,dip=.35+.15*sin(t*5),paw=t*13,wag=t*6,head=(0,0,.06*sin(t*3))); stream(PF,t*1.4,(.0,2.0,.05),(.5,1.6,.45),1.4,.22,1,.2); snort(t,(.25,1.35,1.05),(-.1,-.55,-.35),sin(t*6)>-.3)
    who((-.55,-.75,0),.30 if t<b else .30+.0); you.pose(la=(0,2.2+.3*sin(t*18)),ra=(0,2.2-.3*sin(t*18)),wide=1.7,brow=.6,hop=.05*abs(sin(t*12)),head=(0,0,.35*sin(t*7)))
    torero(t,.34,-1.05,-.1,hop=.05*abs(sin(t*10)),wide=1.3)
    cams(t,[(0,(.0,-6.0,1.5),(.0,-5.6,1.45),(.0,0,1.18),38,0),(b,(.25,-4.9,1.35),(.25,-4.3,1.35),(.13,0,1.22),36,0)],.02*sin(t*3))
def s_red(t,T):
    b,c=cue('red',1),cue('red',2); day(); show(F_); show(fe); fe.location=(0,7,0); show(you.root,0); m=t>=c; bull.at(.62,.55,0,.95 if not m else .95+.0); lk=sin(t*12) if m else 0
    bull.pose(mad=-1 if not m else 1,dip=.0 if not m else .25+.1*sin(t*9),head=(.22*(t>b and not m)*sin((t-b)*3),0,.18*lk if m else .1*sin(t*2)),look=lk,wag=t*4,paw=t*13 if m else 0)
    if m: snort(t,(-.05,-.35,1.05),(-.35,-.5,-.25)); stream(PF,t*1.3,(.3,.0,.05),(.9,.4,.4),1.4,.18,1,.2)
    torero(t,-.62,-.62,.35,c=capg if b+.35<t<c else cap,a=.02 if not m else .17,sp=3 if not m else 15,flap=.1 if not m else .8,hop=0 if not m else .05*abs(sin(t*14)),wide=1.0 if not m else 1.5,head=(0,0,.3))
    cams(t,[(0,(-.25,-5.3,1.35),(-.15,-4.9,1.3),(-.02,0,1.12),38,0),(c,(-.25,-4.4,1.25),(-.2,-4.0,1.3),(-.02,0,1.15),38,0)],0 if not m else .02*sin(t*9))
def s_back(t,T):
    b,c=cue('back',1),cue('back',2); day(); show(F_); show(fe); fe.location=(0,6,0); x=-.15-.17*t; bull.at(1.75-.05*t,1.5,0,.45); bull.pose(mad=.7,dip=.2+.05*sin(t*3),wag=t*4,paw=t*9 if t<b else 0)
    who((x,-.35,0),1.05); k=smooth((t-.3)/.3); you.pose(la=(.35*k,2.2*(1-k)+.45),ra=(.35*k,2.2*(1-k)+.45),wide=1.3,brow=.25,head=(0,0,.1*sin(t*2)),lean=-.05); you.legs.rotation_euler=(.35*sin(t*6),0,0)
    if t<c: torero(t,x-.62,-.60,1.0,a=.12 if t<b else .03,sp=11 if t<b else 3,hop=.02*abs(sin(t*7)),run=t*9)
    else: q=t-c; r=1.0+pi*smooth(q/.25)*(1-smooth((q-.75)/.22)); who(None,0,(x-.55-.15*min(q,.7),-.62,0),r); show(hatk); kid(t,run=t*14,wide=1.1 if q<.8 else 1.7,head=(0,0,0)); you.pose(la=(.35,.45),ra=(.2,1.0) if q<.72 else (-.5,1.2),wide=1.4,brow=-.3 if q>.5 else .25,head=(0,0,-.9*smooth((q-.3)/.2)*(1-smooth((q-.95)/.2))))
    cams(t,[(0,(.1,-6.4,1.35),(-.1,-6.1,1.35),(-.02,0,1.12),38,0),(c,(-.55,-5.5,1.3),(-.70,-5.1,1.3),(-.50,0,1.08),38,0)],.01)
def s_throw(t,T):
    a,b,c=cue('throw',1),cue('throw',2),cue('throw',3); day(); show(F_); show(fe); fe.location=(0,7,0)
    if t<c:
        u=t/c; bull.at(1.5-.35*u,8.0-5.4*u,0,pi/2-.25,1.1); bull.pose(run=t*15,mad=1,dip=.55,hop=.07*abs(sin(t*7.5))); stream(PF,t*1.3,(1.6-.35*u,9-5.4*u,.1),(.3,1.6,.7),1.5,.35,1,.3)
        who((-.50,-.50,0),.75); n=b if t>=b else a; q=t-n; w=q<0; r=-1.9*smooth((t-a+.35)/.3) if w else -1.9+3.4*smooth(q/.12)
        wind=smooth((q+.30)/.2)*(1-smooth(q/.12)); you.pose(la=(.2,.8),ra=(2.6*wind+1.3*(1-wind),.3),wide=1.5,brow=-.4,lean=-.12*wind+.14*(1-wind),hop=.08*wind)
        for o,z0,tx in((bag,a,(.55,1.9)),(jac,b,(.95,1.5))):
            q=t-z0; nx=b if o is bag else 9
            if -.35<q<0: put3(o,(-.20,-.55,1.55),(0,.4,.5),.95)
            elif q>=0: u_=min(1,q/.55); put3(o,arc((-.15,-.55,1.5),(*tx,.05 if o is bag else .2),u_,.55),(q*9*(u_<1),q*5*(u_<1),.4),.95)
        torero(t,.50,-1.05,-.2,a=.12,run=t*18,wide=1.5)
        cams(t,[(0,(-.1,-5.9,1.55),(.0,-5.5,1.5),(.08,0,1.16),38,0)],.015*sin(t*6))
    else:
        q=t-c; bull.at(1.05,1.15,0,.45); th=abs(sin(q*7)); bull.pose(mad=1,dip=.75-.9*th,head=(.25*sin(q*9),0,.2*sin(q*6)),hop=.05*th,wag=t*9); put3(jac,(-.10,.62,1.18+.52*th),(.3*sin(q*8),.5*sin(q*9),.6),1.0); put3(bag,(.10,.10,.62+.75*abs(sin(q*7+.9))),(q*7,q*5,0),.9); stream(PF,t,(.6,.9,.05),(-1.2,-.1,.5),1.5,.2,1,.3)
        who((-.86,-.45,0),.75); you.pose(la=(0,1.3),ra=(.2,1.5),wide=1.4,brow=.1,head=(0,0,.5*smooth(q/.3))); torero(t,.45,-1.15,.0,a=.06,sp=6,wide=1.3)
        cams(q,[(0,(.0,-5.8,1.4),(.0,-5.4,1.4),(.0,0,1.14),38,0)],.02)
def s_dodge(t,T):
    a,b,c=cue('dodge',1),cue('dodge',2),cue('dodge',3); day(); show(F_); show(fe); fe.location=(0,7,0); J=a+.10
    if t<b:
        x=3.0-3.2*min(1,t/J)-5.2*max(0,t-J); bull.at(x+1.3,.25,0,0,1.05); bull.pose(run=t*19,mad=1,dip=.5,hop=.06*abs(sin(t*9))); stream(PF,t*1.3,(x+2.4,.3,.1),(1.8,.1,.6),1.8,.28,1,.25)
        k=smooth((t-J+.12)/.30); who((-.45+.15*k,.20-1.35*k,0),1.3-.9*k); you.pose(la=(0,1.3+1.3*k),ra=(0,1.3+1.3*k),wide=1.7,brow=.5,hop=.55*sin(pi*min(1,max(0,(t-J+.12)/.42))),lean=.25*k*(1-smooth((t-J-.3)/.2)))
        torero(t,-.98+.1*k,-.25-.85*k,1.2-.9*k,a=.15,sp=14,hop=.5*sin(pi*min(1,max(0,(t-J+.04)/.45))),flap=1.1*abs(sin(t*22)))
        cams(t,[(0,(-.1,-6.3,1.45),(-.1,-5.9,1.45),(.05,0,1.10),38,0)],.02)
    elif t<c:
        q=t-b; x=-.35+1.1*q; bull.at(-3.0+0*q,2.6,0,-.2-2.4*smooth(q/1.1)*0,1.0); bull.pose(run=t*16,mad=1,dip=.3); who((x,-.5,0),1.25); you.pose(la=(1.1*sin(t*14),.3),ra=(-1.1*sin(t*14),.3),wide=1.5,brow=.3,lean=.16,hop=.07*abs(sin(t*14))); you.legs.rotation_euler=(.85*sin(t*14),0,0); stream(PF,t,(x-.2,-.45,.05),(-1.0,.1,.35),1.8,.14,1,.1)
        torero(t,x+.72,-.75,1.3,a=.16,sp=14,run=t*22,hop=.05*abs(sin(t*16)),wide=1.6); cams(q,[(0,(-.15+.5,-5.6,1.15),(.95,-5.4,1.15),(.45,0,1.08),38,0)],-.02)
    else:
        q=t-c; n=T-c; show(you.root,0); show(kev.root,0); s_=smooth(q/(.8*n)); bull.at(.55-.45*s_,1.1+.3*s_,0,.1+2.0*s_,1.0); bull.pose(run=q*17,amp=.55,mad=-1,dip=-.1,head=(.15*sin(q*13),0,-.35),wag=t*9); bull.body.rotation_euler=(.22*sin(pi*s_),0,.1*sin(q*14)); stream(PF,t*1.2,(-.1-.9*s_,.3,.05),(-1.5,-.5,.6),1.7,.36,1,.3); hr=bull.root.rotation_euler[2]; dizzy(star,t,(bull.root.location.x-1.15*cos(hr),bull.root.location.y-1.15*sin(hr),2.05),.45,.09)
        cams(q,[(0,(.1,-6.2,1.5),(-.1,-5.7,1.5),(-.10,0,1.10),38,0)],.03)
def s_fence(t,T):
    b,c=cue('fence',1),cue('fence',2); day(); show(F_); show(fe); fe.location=(0,.45,0); X=-.35; bx=7.0-1.45*min(t,3)*1.0
    bull.at(.85,max(2.2,bx),0,pi/2+.1,1.05); rn=bx>2.2; bull.pose(run=t*16 if rn else None,mad=1,dip=.45 if rn else .1,wag=t*6); stream(PF,t*1.2,(.9,max(2.2,bx)+1,.1),(.2,1.4,.6),1.5,.3,1,.3,rn)
    if t<b:
        u=min(1,t/(b*.86)); up=smooth(u/.5); dn=smooth((u-.55)/.45); y=1.05-.62*up-.85*dn; z=1.02*up-1.0*dn; who((X,y,max(0,z)),.15); you.pose(la=(.3,2.3-.8*dn),ra=(.3,2.3-.8*dn),wide=1.6,brow=.2,lean=.35*up*(1-dn)+.25*dn); you.legs.rotation_euler=(.7*sin(t*13),0,0)
        torero(t,X+.95,1.0-1.9*smooth((t-.15)/.75),.0,a=.15,z=0,hop=1.25*sin(pi*min(1,max(0,(t-.12)/.85))),flap=1.3*abs(sin(t*24)),wide=1.7)
    else:
        q=t-b; f=smooth(q/.16)*(1-smooth((q-.50)/.28)); g=t>c; who((X-.25*max(0,t-c),-.45,.30*f),.15 if not g else -.9*smooth((t-c)/.2)+.15); you.root.rotation_euler.x=1.25*f; you.pose(la=(1.2*f+(1.1*sin(t*14) if g else .2),.6),ra=(1.2*f+(-1.1*sin(t*14) if g else .2),.6),wide=1.6,brow=.3,hop=.07*abs(sin(t*14))*g); you.legs.rotation_euler=(.8*sin(t*14)*g,0,0); burst(WP,q-.10,(X,-.9,.1),1.0,.6,1.5,.16,.6,14)
        torero(t,X+.95-.3*max(0,t-c),-.9,-.1 if not g else -1.0,a=.10,wide=1.6,hop=.06*abs(sin(t*12)))
    cams(t,[(0,(.25,-5.7,1.5),(.2,-5.3,1.45),(.08,0,1.12),38,0)],.015)
def s_end(t,T):
    b,c=cue('end',3),cue('end',4); day(); show(F_); B=c+.95; q=t-B
    if q<0: show(fe); fe.location=(0,.55,0)
    else: put3(gap,(.3,.55,0)); [(show(o,q<1.1),setattr(o,'location',(.3+(-1)**i*(.15+.16*i)*(1+1.2*q),.45-1.6*q*(1+.1*(i%4)),.6+(1.3+.15*(i%5))*q-3.2*q*q+.0)),setattr(o,'rotation_euler',(q*7+i,q*5,i))) for i,o in enumerate(chips)]; burst(PF,q,(.3,.4,.5),1.6,1.0,1.0,.15,.8)
    m=t>=b; kx=.44
    bull.at(.35,2.6 if not m else 2.6-.35*smooth((t-b)/.4) if q<0 else 2.25-2.5*min(q,.62),0,pi/2+.05,1.0); bull.pose(run=t*18 if q>=-.25 else None,mad=1,dip=.15+.12*sin(t*6) if q<-.2 else .5,paw=t*14 if m and q<-.25 else 0,wag=t*7,look=.8*sin(t*10) if m else 0); snort(t,(.33,1.1,1.0),(-.1,-.5,-.3),m and q<0)
    if not m: who((-.45,-.30,0),.2); you.pose(la=(.1,.5),ra=(.1,.5) if t<cue('end',1) else (0,2.0),wide=1.0,brow=.1,head=(.15 if t<.35 else 0,0,.3*smooth((t-cue('end',2))/.25)),lean=.15*(1-smooth(t/.4))); torero(t,kx-.12,-.75,.0,a=.10,wide=1.0,hop=.06*abs(sin(t*9)))
    else: q2=t-b; who((-.48 if q<0 else -.48-.9*q,-.30,0),.55); you.pose(la=(1.3,.4) if q<0 else (0,2.6),ra=(1.5,.35) if q<0 else (0,2.6),wide=1.75,brow=.5,hop=.05*abs(sin(t*16)),head=(0,0,.2)); k3=smooth(q/.45) if q>0 else 0; kp=arc((kx,-.75,0),(.36,2.25-2.5*min(max(q,0),.62)-.95,1.62),k3,.6); torero(t,kp[0]-.1*k3,kp[1],.25*sin(t*5),z=kp[2],a=.17,sp=15,wide=1.1 if q<0 else 1.9,hop=.10*abs(sin(t*8)),head=(0,0,.4*sin(t*8)))
    cams(t,[(0,(-.1,-5.8,1.4),(.0,-5.4,1.4),(.02,0,1.12),38,0),(b,(.2,-5.2,1.3),(.15,-4.8,1.3),(.06,0,1.10),38,0)],.01 if q<0 else .05*sin(q*40)*max(0,1-q*2))
_r=stage.reset
def reset2(): _r(); show(hatk); you.root.rotation_euler=(0,0,0); bull.body.rotation_euler=(0,0,0)
stage.reset=reset2
if __name__=='__main__': run(globals())
