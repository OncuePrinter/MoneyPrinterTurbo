"""Episode 41: crowd crush."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H,'..','kit')]
from dry import *
cams=framed(.12); q_=random.Random(12)
FL_=empty(); box((0,4,-.05),(40,26,.1),mat('cfl_',(.30,.26,.40),.7,bump=.2),FL_,bev=0); BK=box((0,11,5),(40,.1,14),mat('cbk',(.10,.08,.22),.95),FL_,bev=0); STG=empty(); box((0,7.6,.55),(7.5,3.0,1.1),mat('stg',(.16,.14,.20),.6),STG,bev=.05); [box((x,6.06,.62),(.5,.03,.5),mat('stl%d'%(i%3),((1,.25,.45),(.25,.75,1),(1,.8,.2))[i%3],.4,emit=2.2,bump=0),STG,bev=.02) for i,x in enumerate([-3+k for k in range(7)])]; [box((x,7.3,2.0),(1.0,.8,1.8),dark,STG) for x in(-3.0,3.0)]; [cyl((x,6.88,z),r,.05,mat('spk_',(.35,.35,.40),.5),STG,rot=(pi/2,0,0)) for x in(-3.0,3.0) for z,r in((1.6,.36),(2.4,.24))]
BM=[cone((x,8.6,7.2),(x*.35+k*.5,8.2,1.1),.06,.85,mat('bm%d'%i,c,1,emit=.9,alpha=.13,bump=0)) for i,(x,k,c) in enumerate(((-3.6,-1,(1,.35,.6)),(-1.2,1,(.4,.8,1)),(1.2,-1,(1,.85,.35)),(3.6,1,(.6,.5,1))))]
SC=[(.90,.35,.35),(.35,.60,.90),(.95,.70,.25),(.45,.75,.45),(.75,.45,.85),(.95,.55,.70),(.35,.75,.75),(.85,.85,.45)]; SK=[(.96,.76,.60),(.62,.42,.30),(.45,.28,.20),(.85,.62,.45)]; HC=[(.12,.09,.08),(.45,.26,.12),(.85,.65,.30),(.30,.12,.10)]
P=[Pal(SC[i%8],HC[(i*3)%4],SK[(i*5+1)%4]) for i in range(16)]; PX=[(q_.uniform(0,6),q_.uniform(.94,1.08)) for _ in P]
sg=shades(kev.head); MIC=empty((.15,-.20,.20),kev.body); seg((0,0,0),(0,-.10,.16),.022,dark,MIC); ball((0,-.12,.20),.05,steel,MIC); CHN=torus((0,-.02,.24),.13,.02,brass,kev.body,rot=(.5,0,0)); CRN=torus((0,0,0),1,.03,brass); wl=empty(); brk=mat('brk',(.62,.32,.25),.9,bump=.4); [box((0,(j-3)*.62+(.31 if i%2 else 0),.16+.32*i),(.5,.58,.28),brk,wl,bev=.03) for i in range(11) for j in range(9)]; box((.02,.9,1.7),(.42,6,3.5),mat('mrt',(.80,.76,.70),.9),wl,bev=0); ph=phone(); NV=backdrop((.20,.14,.38),41)
RIB=empty(); rm=mat('ribs',(.95,.92,.84),.5,bump=0); seg((0,0,-.35),(0,0,.50),.05,rm,RIB); [[seg((s*(.10+.30*sin(a0)),-.02-.18*sin(a0),.42-.17*i-.05*a0),(s*(.10+.30*sin(a1)),-.02-.18*sin(a1),.42-.17*i-.05*a1),.028,rm,RIB) for a0,a1 in((0,.8),(.8,1.57),(1.57,2.3))] for i in range(4) for s in(-1,1)]; LUN=[ball((s*.19,.04,.08),(.16,.12,.30),mat('lng',(1,.50,.58),.5,emit=.2,bump=.2),RIB) for s in(-1,1)]; DZ=starz(6)
ARW=empty(); [(seg((x-.14,0,.12),(x,0,0),.035,mat('arw',(1,.80,.15),.4,emit=1.5,bump=0),ARW),seg((x-.14,0,-.12),(x,0,0),.035,mat('arw',(0,0,0)),ARW)) for x in(-.25,0,.25)]
ALL+=[FL_,STG,*BM,*[p.root for p in P],sg,MIC,CHN,CRN,wl,RIB,ARW]
def venue(t,st=1):
    c=.5+.5*sin(t*3); sky((.26,.20,.46),.42); lights(430,220,300,kc=mix((1,.80,.85),(.80,.88,1),c)); show(FL_); show(STG,st); [(show(o,st),setattr(o.rotation_euler,'y',.05*sin(t*1.7+i))) for i,o in enumerate(BM)]
def pal(i,x,y,rz,t,up=1,k=1.12,**kw):
    f,s=PX[i]; p=P[i]; p.at(x,y,.0,rz,k*s); p.pose(**{**dict(la=(2.5 if up else .5)+.35*sin(t*9+f),ra=(2.5 if up else .5)-.35*sin(t*9+f),hop=.05*abs(sin(t*9+f)),head=(0,0,.25*sin(t*3+f)),mouth=1.3),**kw})
RING=[(-.72,.10,1.2),(.70,.12,-1.2),(-.30,.72,.3),(.38,.74,-.3),(-1.12,.62,.6),(1.12,.60,-.6),(-.78,1.35,0),(0,1.40,0),(.80,1.35,0),(-1.45,1.25,0),(1.48,1.22,0),(-.42,2.0,0),(.42,2.0,0),(1.2,2.0,0),(-1.2,2.0,0)]
def crowd(t,sq=0,x0=0,y0=0,sk=None,up=1,n=15,face=1): [pal(i,x0+x*(1-.10*sq)+(sk or 0),y0+y*(1-.05*sq),rz if face else pi,t,up and i>1) for i,(x,y,rz) in enumerate(RING[:n])]
def surf(t,x,y,z=1.72,**k): kev.pose(**{**dict(wide=1,flap=.5+.5*sin(t*8),head=(0,0,.3*sin(t*3))),**k}); who(None,0,(x,y,z+.07*abs(sin(t*9))),-.1); kev.root.rotation_euler=(0,.10*sin(t*5),-.1); show(sg); show(CHN)
def s_crush(t,T):
    venue(t); s=.5+.5*sin(t*7); crowd(t,s); who((0,-.25,0),.06*sin(t*7)); you.root.scale=(1-.07*s,1,1+.05*s); you.pose(la=(.1,.15),ra=(.1,.15),wide=1.9,brow=.6,head=(-.12,.10*sin(t*7),.15*sin(t*5))); surf(t,.55-.25*t/T,.62,1.60)
    cams(t,[(0,(.05,-5.0,1.75),(.03,-4.4,1.7),(.03,0,1.36),38,0)],.02*sin(t*7))
def s_arms(t,T):
    b,c=cue('arms',1),cue('arms',2)
    if t<c: venue(t); k=smooth((t-.12)/.22); crowd(t,.5+.5*sin(t*7)*(1-k)-.5*k); who((0,-.35,0),0); you.pose(la=(1.9*k+.1,-.35*k),ra=(1.9*k+.1,-.35*k),wide=1.3,brow=-.35*k+.3*(1-k),hop=.05*abs(sin(t*9))*(t>b),head=(0,0,.08*sin(t*8))); surf(t,.55,.60,1.60); cams(t,[(0,(.03,-4.9,1.7),(.03,-4.2,1.6),(.0,0,1.32),38,0)],0)
    else: q=t-c; studio((.28,.20,.50)); show(NV); show(you.root,0); br=.5+.5*sin(q*5-1.2); put3(RIB,(-.10,0,1.52),(0,0,.25*sin(q*1.5)),1.55); [setattr(o,'scale',(.16*(.8+.25*br),.12*(.8+.3*br),.30*(.88+.16*br))) for o in LUN]; who(None,0,(.80,-.85,0),.4); show(sg); show(CHN); kid(t,wide=1.1,head=(-.3,0,.1*sin(t*4))); cams(t,[(0,(.05,-5.2,1.5),(.03,-4.9,1.5),(.03,0,1.25),38,0)],0)
def s_flow(t,T):
    b,c=cue('flow',1),cue('flow',2); venue(t); w=.22*sin(t*3.6)*(t<c); k=smooth((t-c-.1)/1.0); crowd(t,.3,sk=w); you.root.scale=(1,1,1); who((w-.0*k,-.35-.30*k,0),-.9*sin(pi*k)*.8); rn=0<k<1; you.root.location.x=w-.55*k; you.pose(la=(1.7,-.3),ra=(1.7,-.3),wide=1.1,brow=.1,lean=.0,head=(0,.25*w,0),hop=.04*abs(sin(t*14))*rn); you.legs.rotation_euler=(.6*sin(t*14)*rn,0,0); surf(t,.58+w,.60,1.60)
    put3(ARW,(w*.0+.05,-.95,1.98),(0,0,0) if t<c and cos(t*3.6)>0 else (0,pi,0),1.1); show(ARW,b<t<c or (t>c and 1)); ARW.location.x=-.62 if t<c else -.45-.2*k; cams(t,[(0,(.05,-5.2,1.6),(.0,-4.7,1.55),(-.02,0,1.28),38,0)],.03*sin(t*3.6)*(t<c))
def s_wall(t,T):
    b=cue('wall',1); venue(t,0); put3(wl,(1.30,0,0)); s=.5+.5*sin(t*8); L=[(.72,.55),(.68,1.35),(.25,1.0),(.15,1.8),(-.35,1.55),(.75,2.2)]; [pal(i,x+.05*s,y,-pi/2+.35 if i<2 else -.9,t,0,la=1.5,ra=1.5,mouth=2.2 if i<2 else 1.2) for i,(x,y) in enumerate(L)]; P[0].root.scale=(1.12,1.12*(1-.12*s),1.12*(1+.05*s)); k=smooth((t-b+.1)/.9); who((.10-.72*k,-.55,0),.9 if t<b else -.55); you.pose(la=(1.6,-.25),ra=(1.6,-.25),wide=1.5,brow=.35,hop=.05*abs(sin(t*15))*(0<k<1)); you.legs.rotation_euler=(.6*sin(t*15)*(0<k<1),0,0); surf(t,.52,1.0,1.62)
    cams(t,[(0,(.0,-5.4,1.65),(-.0,-5.0,1.6),(.05,0,1.30),38,0)],0)
def s_drop(t,T):
    b,c=cue('drop',1),cue('drop',2); venue(t); crowd(t,.2,n=15); show(ph); f=min(1,t/.35); ph.location=(.12,-1.05,1.0-.97*f*f); ph.rotation_euler=(-pi/2*f,0,.5+2*f*(f<1)); bd=smooth((t-.45)/.25)*(1-smooth((t-b)/.18)); who((-.18,-.45,0),.12); no=t>b; you.pose(la=(1.2*bd+.2,.1),ra=(1.5*bd+.2,.1) if not no else (1.75,-.3),wide=1.5,brow=.45 if not no else -.1,lean=.55*bd,head=(.3*bd,0,.35*sin(t*14)*(b<t<c)))
    if no: you.pose(la=(1.75,-.3),ra=(1.75,-.3),wide=1.3,brow=.1,head=(0,0,.4*sin(t*14)*(t<c)))
    if t>c: pal(0,-.72,-.15,1.2,t,0); pal(1,.55,-.72+.0,-1.9,t,0,lean=0) if 0 else None
    surf(t,.60,.60,1.60,head=(.3*(t<b),0,.1)); cams(t,[(0,(.05,-5.1,1.6),(.03,-4.6,1.55),(.02,0,1.22),38,0)],0)
def s_yell(t,T):
    b,c=cue('yell',1),cue('yell',2); venue(t); lv=smooth((t-c-.55)/1.3); crowd(t,.3); ys=t<b; x=-.05-.0*lv; who((-.05-.45*lv,-.45-.6*lv,0),0 if t<c+.5 else -.45); you.pose(la=(2.3,-.5) if t<c+.5 else (1.0*sin(t*13),.3),ra=(2.3,-.5) if t<c+.5 else (-1.0*sin(t*13),.3),wide=1.6 if ys else 1.0,brow=.45 if ys else .0,head=(0,0,.3*sin(t*13)*ys)); you.legs.rotation_euler=(.7*sin(t*13)*(t>c+.5),0,0); pal(2,-.30,.72,.3,t,0,mouth=3.0,head=(-.35,0,0)) if t<c else None
    surf(t,.60,.60,1.60); cams(t,[(0,(.05,-5.3,1.6),(.03,-5.0,1.55),(.02,0,1.24),38,0)],0)
def s_end(t,T):
    b,c=cue('end',1),cue('end',2); venue(t); rev=t>=c-.08; q=t-c+.08
    if not rev: crowd(t,.1,y0=2.4,face=0,up=1); who((-.35,-.45,0),.1 if t<b else pi-.6); you.pose(**(dict(la=(0,2.0),ra=(0,2.0),hop=.08*abs(sin(t*11))) if t<b else dict(la=(.2,.5),ra=(2.3,-.35))),wide=.95 if t<b else 1.3,brow=-.1,head=(0,0,0 if t<b else .25*sin(t*4))); surf(t,9,9); show(kev.root,0); show(sg,0); show(CHN,0); cams(t,[(0,(.05,-5.6,1.6),(.03,-5.1,1.6),(.0,0,1.26),38,0)],0)
    else:
        [pal(i,-1.55+.78*(i%5)+.3*(i//5%2),4.9-.9*(i//5),pi,t,1,1.0,hop=.14*abs(sin(t*9+i))) for i in range(10)]; who((-.55,2.2,-.15),pi-.5); show(you.root,0); kz=1.1; who(None,0,(.10,6.6,kz),0); kev.root.scale=tuple(KS0[i]*2.5 for i in range(3)); show(sg); show(CHN); show(MIC); ht=max(0,sin(pi*min(1,q/.4))); kev.pose(wide=1,flap=1.3*abs(sin(t*9)) if t<c+.9 else .4,head=(-.25+.15*sin(t*9),0,.3*sin(t*4.5)),hop=.25*ht+.06*abs(sin(t*9)))
        stream(CONF,t,(0,6.2,5.0),(.0,-.3,-1),1.6,.07,1.0,1.9,1,40); cams(t,[(0,(.05,.2,2.3),(.05,1.2,2.25),(.10,6.6,2.32),38,0)],.03*sin(t*9))
CONF=[ball((0,0,0),.05,mat('cnf%d'%(i%4),((1,.3,.5),(.3,.8,1),(1,.85,.2),(.6,1,.5))[i%4],.5,emit=1,bump=0)) for i in range(40)]; ALL+=CONF; KS0=tuple(kev.root.scale)
_r=stage.reset
def reset2(): _r(); you.root.rotation_euler=(0,0,0); you.root.scale=(1,1,1); kev.root.scale=KS0; kev.root.rotation_euler=(0,0,0)
stage.reset=reset2
if __name__=='__main__': run(globals())
