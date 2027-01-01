"""Shared outdoors, particles and small props for the 20-pack. Import after extras."""
from stage import *; from extras import *
import stage
TMP={}
def reg(*o): ALL.extend(o); return o[0] if len(o)==1 else o
def cone(p,q,r1,r2,m,parent=None):
    p,q=Vector(p),Vector(q); d=q-p; o=cyl((0,0,0),r1,d.length,m,parent,r2=r2,bev=0,v=16); o.location=(p+q)/2; o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Z','Y'); return o
# ---- outdoors
def field(g=(.40,.66,.28),hill=(.30,.56,.28),trees=((-5.2,8,1.0),(5.4,7,1.1),(-9,14,1.3),(9,15,1.2),(2.5,17,1.1)),flowers=26,y1=40,cl=7,seed=3):
    e=empty(); q=random.Random(seed); gm=mat('grs%d'%seed,g,.95,bump=.5,scale=5); hm=mat('hil%d'%seed,hill,.95,bump=.4,scale=3)
    box((0,(y1-12)/2,-.1),(60,y1+12,.2),gm,e,bev=0); [ball((x,y,-.6),(r*1.6,r,h),hm,e) for x,y,r,h in((-11,24,8,4.2),(4,28,10,4.8),(16,24,8,3.8),(-24,28,9,5))]
    for x,y,k in trees: bigtree((x,y,-.1),k).parent=e
    cm=mat('cld',(1,1,1),.9,emit=.25,bump=.2)
    for i in range(cl): x=-12+24*(i+.5)/cl+q.uniform(-1,1); z=7.0+q.uniform(-.8,2.6); [ball((x+dx,22,z+dz),(r*1.5,.5,r),cm,e) for dx,dz,r in((0,0,.8),(-.9,-.15,.55),(.9,-.1,.6))]
    for i in range(flowers):
        x,y=q.uniform(-4.5,4.5),q.uniform(-2.6,7); c=q.choice(((1,.85,.25),(.98,.98,.98),(.95,.45,.55))); ball((x,y,.05),(.05,.05,.035),mat('flw%d'%int(c[1]*100),c,.7,bump=0),e)
    return reg(e)
def day(k=1): sky((.46,.68,.92),.62*k); lights(520*k,170*k,230*k)
def fence(x0=-7,x1=7,step=1.5,m=None,h=1.0):
    """along x, root at y of the fence"""
    e=empty(); m=m or mat('fnc',(.66,.44,.27),.75,bump=.4); x=x0
    while x<=x1+.01: box((x,0,h*.55),(.15,.15,h*1.1),m,e,bev=.03); x+=step
    [box(((x0+x1)/2,-.09,z),(x1-x0,.06,.14),m,e,bev=.02) for z in(h*.38,h*.84)]; return reg(e)
# ---- particles: pools of balls
def pool(n,m,r=.1): L=[ball((0,0,0),r,m) for _ in range(n)]; ALL.extend(L); return L
PF=pool(30,mat('puff',(.90,.84,.74),1,emit=.10,bump=.5)); WP=pool(26,mat('wpuf',(.97,.97,1),.8,emit=.35,bump=.2))
def burst(L,q,p,r=1,up=1.2,g=2.2,s=.12,life=.8,n=None,flat=1):
    """one-off burst q seconds after it happens"""
    for i,o in enumerate(L[:n]):
        u=q/life*(.8+.4*((i*.618)%1)); show(o,0<u<1)
        if 0<u<1: a=i*2.4; v=.5+.5*((i*.377)%1); o.location=(p[0]+r*v*u*cos(a),p[1]+r*v*u*sin(a)*flat,max(.02,p[2]+up*v*u-g*.5*u*u)); o.scale=(s*(1-u)**.6*(.6+.8*v)+.002,)*3
def stream(L,t,p,d,sp=1.6,s=.10,grow=1,wob=.1,on=1,n=None):
    """steady trail of puffs from p along vector d"""
    L=L[:n]
    for i,o in enumerate(L):
        u=(t*sp+i/len(L))%1; show(o,on)
        if on: o.location=(p[0]+d[0]*u+wob*sin(i*2.1+u*4)*u,p[1]+d[1]*u+wob*cos(i*1.3),max(.02,p[2]+d[2]*u+wob*sin(i*3.3)*u)); k=s*((.35+grow*u)*(1-u)**.5); o.scale=(k+.002,)*3
def arc(a,b,u,h=.8): return (a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u,a[2]+(b[2]-a[2])*u+4*h*u*(1-u))
def put3(o,l,r=(0,0,0),s=1): show(o); o.location=l; o.rotation_euler=r; o.scale=(s,s,s) if not hasattr(s,'__len__') else s
def starz(n=6,m=None):
    m=m or mat('star_',(1,.85,.25),.4,emit=2.5,bump=0); L=[]
    for _ in range(n): P=[(r*sin(a),0,r*cos(a)) for i in range(10) for r,a in[((1,.45)[i%2],i*pi/5)]]; L.append(poly(P,[tuple(range(10))],m,solid=.25))
    ALL.extend(L); return L
def dizzy(L,t,p,r=.42,s=.09):
    for i,o in enumerate(L): a=t*4+i/len(L)*2*pi; put3(o,(p[0]+r*cos(a),p[1]+r*sin(a)*.6,p[2]+.05*sin(a*2)),(0,0,0),s)
# ---- cloth on a stick (Kevin's cape, flags, blankets)
class Cloth:
    def __init__(s,m,w=.8,h=.9,n=9,m2=None):
        s.w,s.h,s.n=w,h,n; s.root=empty(); s.st=[box((w*(i+.5)/n,0,-h/2),(w/n*1.12,.03,h),(m2 if m2 and i%2 else m),s.root,bev=.008) for i in range(n)]; s.rod=cyl((w/2,0,.01),.025,w*1.12,dwood,s.root,rot=(0,pi/2,0)); ALL.append(s.root)
    def wave(s,t,l,r=(0,0,0),a=.08,sp=9,k=1):
        put3(s.root,l,r,k)
        for i,o in enumerate(s.st): p=t*sp-i*.75; o.location=(s.w*(i+.5)/s.n,a*sin(p),-s.h/2+.25*a*sin(p*1.3)); o.rotation_euler=(a*1.1*sin(p+.8),0,.25*min(1,a/.08)*cos(p))
class Bull:
    """faces -X, about 1.75 tall at the hump"""
    def __init__(s):
        m=mat('bulm',(.24,.15,.12),.9,bump=.6,scale=14); z=mat('bulz',(.86,.66,.58),.6,bump=.1); hn=mat('bulh',(.95,.90,.78),.35,bump=.05); hf=mat('bulf',(.10,.07,.06),.6); s.root=empty(); s.z0=0; s.body=empty((0,0,0),s.root)
        ball((-.42,0,1.12),(.72,.62,.62),m,s.body); ball((.45,0,1.02),(.72,.50,.50),m,s.body); ball((-.45,0,1.52),(.48,.36,.30),m,s.body); ball((.95,0,1.04),(.34,.42,.44),m,s.body)
        s.tail=empty((1.24,0,1.28),s.body); cyl((.05,0,-.30),.035,.66,m,s.tail,rot=(0,-.12,0)); ball((.09,0,-.66),(.09,.09,.15),dark,s.tail)
        s.head=empty((-1.08,0,1.18),s.body); ball((-.10,0,.04),(.36,.36,.36),m,s.head); ball((-.34,0,-.12),(.27,.27,.22),m,s.head); ball((-.50,0,-.16),(.19,.26,.18),z,s.head); [ball((-.66,y,-.11),(.03,.05,.045),dark,s.head) for y in(-.11,.11)]; torus((-.67,0,-.25),.10,.022,brass,s.head,rot=(0,pi/2-.3,0)); ball((-.08,0,.36),(.20,.20,.12),mat('bult',(.36,.22,.16),1,bump=.9,scale=18),s.head)
        for y in(-1,1):
            seg((.0,y*.24,.22),(-.02,y*.52,.30),.095,hn,s.head); ball((-.02,y*.52,.30),.095,hn,s.head); cone((-.02,y*.52,.30),(-.20,y*.64,.74),.095,.012,hn,s.head)
            ball((.05,y*.46,.10),(.07,.20,.10),m,s.head,rot=(y*.35,0,0))
        s.eyes=[]; s.brows=[]; s.pup=[]
        for y in(-.17,.17): e=empty((-.385,y,.13),s.head); ball((0,0,0),(.06,.085,.095),white,e); s.pup.append(ball((-.045,0,-.01),(.03,.045,.052),dark,e)); s.eyes.append(e); s.brows.append(box((-.45,y,.245),(.05,.21,.065),dark,s.head,bev=.015))
        s.legs=[]
        for x in(-.62,.72):
            for y in(-.30,.30): e=empty((x,y,.78),s.body); cyl((0,0,-.33),.15,.74,m,e,r2=.12); cyl((0,0,-.70),.15,.16,hf,e,r2=.12); s.legs.append(e)
    def pose(s,run=None,amp=.8,mad=1,head=(0,0,0),paw=0,hop=0,look=0,dip=0,wag=0):
        for i,l in enumerate(s.legs): l.rotation_euler=(0,0 if run is None else amp*sin(run+(0 if i<2 else pi*.8)+.35*(i%2)),0)
        if paw: s.legs[0].rotation_euler.y=-.25-.55*max(0,sin(paw)); 
        s.body.rotation_euler=(0,.0 if run is None else .07*sin(run+1),0); s.head.rotation_euler=(head[0],head[1]-dip*.75,head[2]); s.head.location.z=1.18-.34*dip; s.root.location.z=s.z0+hop; s.tail.rotation_euler=(.6*sin(wag),.5*(run is not None),0)
        for b,k in zip(s.brows,(-1,1)): b.rotation_euler=(k*.5*mad,0,0); b.location.z=.245-.035*max(0,mad)+.06*(mad<0)
        for p in s.pup: p.location.y=.03*look
    def at(s,x,y,z=0,r=0,k=1): s.root.location=(x,y,z); s.z0=z; s.root.rotation_euler=(0,0,r); s.root.scale=(k,)*3; show(s.root)

_cams=stage.cams
def framed(dz):
    """move the look point down by dz, so feet stay above the captions"""
    def f(t,L,roll=0): _cams(t,[(x[0],x[1],x[2],(x[3][0],x[3][1],x[3][2]-dz),*x[4:]) for x in L],roll)
    return f
from mathutils import Euler
def flo(c,p,r=(0,0,0),h=None):
    """float a character (you/kev/Pal) with its middle at p, turned by r"""
    h=h or (.78 if c is you else .36 if c is kev else .6); v=Euler(r).to_matrix()@Vector((0,0,h*c.root.scale[2])); c.root.location=Vector(p)-v; c.z0=c.root.location.z; c.root.rotation_euler=r
def kflo(t,p,r=(0,0,0),**k): kev.pose(**{**dict(head=(0,0,.25*sin(t*3)),flap=.3,wide=1.2),**k}); flo(kev,p,r)
def xmark(): pass
# ---- fire, electricity, skeleton joke
FL=pool(34,mat('flm1',(1,.36,.03),.6,emit=1.5,bump=0)); FL2=pool(16,mat('flm2',(1,.72,.08),.6,emit=2.4,bump=0)); SM=pool(20,mat('smk',(.16,.15,.16),1,bump=.5))
def flames(t,p,w=.5,h=1.0,s=.20,d=.3,smoke=1,n=None):
    for L,k in((FL[:n],1),(FL2[:n],.6)):
        for i,o in enumerate(L): u=(t*(1.3+.5*((i*.37)%1))+i*.618)%1; show(o); x=(((i*.754)%1)*2-1)*w*k; o.location=(p[0]+x*(1-.6*u)+.06*sin(t*7+i),p[1]+(((i*.317)%1)*2-1)*d*k-(.05 if k<1 else 0),p[2]+h*k*u); r=s*k*(1-u)**.7*(.7+.5*sin(min(1,u*4)*pi/2)); o.scale=(r+.002,r+.002,r*1.5+.002)
    if smoke: stream(SM,t*.8,(p[0],p[1]+.1,p[2]+h*.7),(.3,.2,h*1.6),1.2,.20,1.6,.16)
SPK=pool(20,zap); BO=[bolt((0,0,0),(0,0,-1.0),6,.22,.022,i,1) for i in range(6)]; ALL.extend(BO)
def sparks(t,p,s=1,n=3,every=.07):
    k=int(t/every)
    for i,o in enumerate(BO[:n]): show(o,(k+i)%2==0); r=random.Random(k*7+i); o.location=p; o.rotation_euler=(0,r.uniform(-2.6,2.6),0); o.scale=(s*r.uniform(.5,1),)*3
    for i,o in enumerate(SPK): u=(t*2.6+i/20)%1; r=random.Random(i+20*int(t*2.6+i/20)); show(o); a=r.uniform(0,2*pi); o.location=(p[0]+s*.9*u*cos(a),p[1]-.25*s*u,max(.03,p[2]+s*(.9*u*abs(sin(a))-1.3*u*u))); o.scale=(.028*(1-u)+.004,)*3
RG=[torus((0,0,0),1,.022,mat('rng',(1,.80,.10),.4,emit=3.2,bump=0)) for _ in range(5)]; ALL.extend(RG)
def rings(t,p,R=3,sp=.7,flat=1):
    for i,o in enumerate(RG): u=(t*sp+i/len(RG))%1; show(o); o.location=p; o.scale=(.3+R*u,(.3+R*u)*flat,max(.05,1.2-u))
class Skel:
    """the classic cartoon X-ray, same size as the kid"""
    def __init__(s):
        k=mat('skb',(.02,.02,.05),.9,bump=0); w=mat('skw',(1,1,.92),.5,emit=2.2,bump=0); s.root=empty(); ball((0,0,1.27),(.36,.32,.33),k,s.root); ball((0,0,.66),(.34,.28,.38),k,s.root); [cyl((x,0,.20),.12,.34,k,s.root) for x in(-.14,.14)]
        ball((0,-.30,1.28),(.24,.06,.20),w,s.root); box((0,-.31,1.08),(.22,.06,.10),w,s.root,bev=.02); [ball((x,-.35,1.27),(.07,.03,.085),k,s.root) for x in(-.10,.10)]; [box((x,-.345,1.08),(.015,.02,.10),k,s.root,bev=0) for x in(-.06,0,.06)]
        cyl((0,-.27,.68),.03,.56,w,s.root); [torus((0,-.12,.86-.13*i),.19-.015*i,.026,w,s.root) for i in range(4)]; [cyl((x,-.10,.20),.035,.32,w,s.root) for x in(-.14,.14)]; s.arms=[]
        for x in(-1,1): e=empty((x*.27,0,.84),s.root); seg((0,0,0),(x*.42,0,.34),.10,k,e); seg((0,-.10,0),(x*.42,-.10,.34),.032,w,e); ball((x*.44,-.06,.38),(.09,.06,.09),w,e); s.arms.append(e)
        ALL.append(s.root)
HW=MATS['hen'].node_tree.nodes['Principled BSDF'].inputs['Base Color']; HW0=tuple(HW.default_value)
def soot(k): HW.default_value=tuple(a+(b-a)*k for a,b in zip(HW0,(.02,.02,.025,1)))
class Ele:
    """elephant, faces -X, about 2.5 tall. ears: 1 wide open, 0 pinned back. trunk: curl per joint, + is forward and up"""
    N=0
    def __init__(s,col=(.50,.50,.55)):
        Ele.N+=1; m=mat('ele%d'%Ele.N,col,.9,bump=.5,scale=7); z=mat('elz',(.86,.62,.62),.8,bump=.2); iv=mat('bulh',(.95,.90,.78),.35,bump=.05); s.root=empty(); s.z0=0; s.body=empty((0,0,0),s.root)
        ball((.25,0,1.48),(1.15,.82,.84),m,s.body); ball((.95,0,1.42),(.62,.72,.74),m,s.body); ball((-.55,0,1.55),(.62,.66,.70),m,s.body); s.tail=empty((1.55,0,1.75),s.body); cyl((.04,0,-.35),.035,.7,m,s.tail); ball((.05,0,-.72),(.07,.07,.13),dark,s.tail)
        s.head=empty((-1.10,0,1.92),s.body); ball((-.12,0,.10),(.50,.50,.56),m,s.head); ball((-.34,0,-.16),(.34,.36,.34),m,s.head); [cone((-.36,y*.24,-.34),(-.86,y*.32,-.44),.075,.02,iv,s.head) for y in(-1,1)]; s.jaw=ball((-.24,0,-.44),(.20,.17,.10),m,s.head)
        s.ears=[]
        for y in(-1,1): e=empty((.06,y*.38,.16),s.head); ball((0,y*.44,-.04),(.07,.50,.60),m,e); ball((-.05,y*.44,-.05),(.04,.40,.48),z,e); s.ears.append(e)
        s.trunk=[]; p=s.head; l=(-.56,0,-.12)
        for i in range(8): e=empty(l,p); r=.19-.014*i; ball((0,0,-.10),(r,r,.16),m,e); s.trunk.append(e); p=e; l=(0,0,-.185)
        ball((0,0,-.235),(.075,.075,.03),z,p); s.tip=empty((0,0,-.28),p)
        s.eyes=[]; s.brows=[]
        for y in(-.23,.23): e=empty((-.52,y,.20),s.head); ball((0,0,0),(.05,.075,.085),white,e); ball((-.04,0,0),(.03,.042,.05),dark,e); s.eyes.append(e); s.brows.append(box((-.56,y,.32),(.05,.20,.05),dark,s.head,bev=.014))
        s.legs=[]
        for x in(-.45,.90):
            for y in(-.42,.42): e=empty((x,y,1.05),s.body); cyl((0,0,-.48),.25,1.10,m,e,r2=.22); [ball((-.22,k*.11,-.98),(.04,.05,.05),iv,e) for k in(-1,0,1)]; s.legs.append(e)
        ALL.append(s.root)
    def pose(s,t,run=None,amp=.5,ears=1,flap=.1,trunk=.06,sway=.15,mad=1,head=(0,0,0),hop=0,base=0,tw=0):
        for i,l in enumerate(s.legs): l.rotation_euler=(0,0 if run is None else amp*sin(run+(0 if i in(0,3) else pi)),0)
        s.body.rotation_euler=(0,0 if run is None else .04*sin(run+1),0); s.head.rotation_euler=head; s.root.location.z=s.z0+hop; s.tail.rotation_euler=(.5*sin(t*5),0,0)
        for e,k in zip(s.ears,(-1,1)): e.rotation_euler=(0,0,k*(-(1-ears)*1.15+flap*sin(t*7)))
        for i,e in enumerate(s.trunk): e.rotation_euler=(sway*.5*sin(t*3-i*.5),trunk+(base if i==0 else 0)+.04*sin(t*2.3-i*.6),tw)
        for b,k in zip(s.brows,(-1,1)): b.rotation_euler=(k*.5*mad,0,0); b.location.z=.32-.03*max(0,mad)+.07*(mad<0)
    def at(s,x,y,z=0,r=0,k=1): s.root.location=(x,y,z); s.z0=z; s.root.rotation_euler=(0,0,r); s.root.scale=(k,)*3; show(s.root)
