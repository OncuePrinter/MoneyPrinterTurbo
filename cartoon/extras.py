"""Extra props: lightning bolts, big tree, cutaway car, bear, shark. Import after stage."""
from stage import *
zap=mat('zap',(.80,.90,1),.4,emit=14,bump=0); zapb=mat('zapb',(.35,.65,1),.4,emit=7,bump=0); grass=mat('grass',(.32,.55,.27),.95,bump=.6,scale=6)
def seg(p,q,r,m,parent=None):
    p,q=Vector(p),Vector(q); d=q-p; o=cyl((0,0,0),r,1,m,parent,bev=0,v=8); o.location=(p+q)/2; o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Z','Y'); o.scale=(1,1,d.length*1.03); return o
def bolt(p,q,n=9,w=.45,r=.05,seed=0,fork=2,m=None):
    rg=random.Random(seed); p,q=Vector(p),Vector(q); e=empty(); P=[p+(q-p)*(i/n)+(Vector((rg.uniform(-w,w),rg.uniform(-w,w)*.3,0)) if 0<i<n else Vector()) for i in range(n+1)]
    for i in range(n): seg(P[i],P[i+1],r*(1-.45*i/n),m or zap,e)
    for k in range(fork):
        a=P[rg.randint(2,n-3)]; s=rg.choice((-1,1))
        for j in range(3): b=a+Vector((s*rg.uniform(.2,.6),0,-rg.uniform(.3,.7))); seg(a,b,r*.4,m or zap,e); a=b
    return e
def wire(o,p,q): p,q=Vector(p),Vector(q); d=q-p; o.location=(p+q)/2; o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Z','Y'); o.scale=(1,1,d.length)
def bigtree(loc,k=1):
    e=empty(loc); g=mat('leafy',(.20,.46,.24),.9,bump=.7,scale=6); cyl((0,0,1.1*k),.24*k,2.3*k,dwood,e,r2=.15*k,bev=0)
    for x,y,z,r in((0,0,3.0,1.05),(-.75,.1,2.5,.75),(.8,.1,2.6,.78),(.3,-.3,3.6,.7),(-.4,0,3.5,.72)): ball((x*k,y*k,z*k),r*k,g,e)
    return e
def carcut(col=(.95,.72,.12)):
    """big cutaway car, nose to -X, near side open. returns root and parts"""
    paint=mat('carm',col,.3); seat=mat('seat',(.30,.32,.42),.8,bump=.3); gl=mat('glass',(.55,.80,.92),.05,alpha=.30,bump=0); inn=mat('cin',(.42,.45,.52),.7); car=empty()
    box((0,0,.12),(4.5,1.9,.24),paint,car,bev=.1); box((0,.90,.62),(4.5,.12,.9),paint,car,bev=.05); box((-1.95,0,.60),(.95,1.86,.82),paint,car,bev=.22); box((1.95,0,.60),(.70,1.86,.82),paint,car,bev=.2); box((.15,-.92,.32),(3.4,.10,.40),paint,car,bev=.05)
    roof=box((.15,0,2.30),(2.95,1.86,.14),paint,car,bev=.07)
    for x in(-1.28,.18,1.55): cyl((x,.88,1.68),.055,1.25,paint,car,bev=0)
    for x in(-1.28,1.55): cyl((x,-.88,1.68),.05,1.25,paint,car,bev=0)
    box((-1.36,0,1.66),(.04,1.7,1.12),gl,car,bev=0); box((1.60,0,1.66),(.04,1.7,1.12),gl,car,bev=0)
    wins=[box((-.55,.88,1.66),(1.40,.04,1.14),gl,car,bev=0),box((.86,.88,1.66),(1.30,.04,1.14),gl,car,bev=0)]
    for x in(-.35,.95): box((x,.1,.46),(.75,1.4,.26),seat,car,bev=.08); box((x+.42,.1,.98),(.20,1.4,.95),seat,car,bev=.08)
    box((-1.25,0,.95),(.35,1.7,.35),inn,car,bev=.08); torus((-.98,.0,1.12),.24,.035,dark,car,rot=(0,pi/2-.4,0)); box((.45,.80,.95),(.24,.05,.08),steel,car)
    for x in(-1.55,1.5):
        for y in(-.96,.96): cyl((x,y,.12),.40,.24,dark,car,rot=(pi/2,0,0)); cyl((x,y*1.13,.12),.19,.05,trim,car,rot=(pi/2,0,0))
    for y in(-.55,.55): ball((-2.42,y,.62),(.06,.17,.14),mat('lamp',(1,.95,.7),.3,emit=5,bump=0),car)
    box((-2.45,0,.32),(.1,1.8,.14),steel,car); return car,wins
class Bear:
    """faces -X. hump=True is a brown bear."""
    def __init__(s,col,hump,mz):
        n='bear%d'%hump; m=mat(n,col,.95,bump=.8,scale=11); z=mat(n+'m',mz,.9,bump=.3); s.root=empty(); s.z0=0; s.body=empty((0,0,0),s.root)
        ball((.15,0,1.02),(.98,.58,.56),m,s.body); ball((.75,0,1.0),(.52,.55,.56),m,s.body); ball((-.55,0,1.08),(.50,.50,.52),m,s.body); ball((1.24,0,1.12),.13,m,s.body)
        if hump: ball((-.42,0,1.58),(.46,.34,.30),m,s.body)
        s.head=empty((-.98,0,1.34),s.body); ball((-.10,0,.05),(.40,.40,.37),m,s.head); ball((-.44,0,-.05),(.24,.21,.17),z,s.head); ball((-.66,0,.02),(.07,.10,.07),dark,s.head); s.jaw=empty((-.32,0,-.13),s.head); ball((-.12,0,-.04),(.21,.17,.07),z,s.jaw); s.mouth=ball((-.13,0,.0),(.19,.14,.04),mat('mth',(.45,.08,.10),.6),s.jaw)
        s.teeth=[cyl((-.52,y,-.17),.028,.09,white,s.head,rot=(pi,0,0),r2=.004,bev=0) for y in(-.10,-.04,.04,.10)]
        for y in(-.27,.27): ball((-.0,y,.36),(.07,.13,.13),m,s.head); ball((-.05,y,.36),(.04,.08,.08),z,s.head)
        s.eyes=[]; s.brows=[]
        for y in(-.16,.16): e=empty((-.43,y,.14),s.head); ball((0,0,0),(.035,.05,.062),dark,e); ball((-.03,-.012,.02),.014,mat('glint',(1,1,1)),e); s.eyes.append(e); s.brows.append(box((-.46,y,.25),(.03,.15,.035),dwood if hump else dark,s.head,bev=.01))
        s.legs=[]
        for x in(-.55,.80):
            for y in(-.30,.30): e=empty((x,y,.80),s.body); cyl((0,0,-.36),.20,.80,m,e,r2=.17); ball((-.08,0,-.72),(.25,.19,.11),m,e); [ball((-.31,k*.09,-.74),(.05,.025,.03),trim,e) for k in(-1,0,1)]; s.legs.append(e)
    def pose(s,walk=0,amp=.5,mouth=0,head=(0,0,0),mad=0,rear=0,hop=0):
        for i,l in enumerate(s.legs): l.rotation_euler=(0,amp*sin(walk+pi*(i in(1,2)))-rear*(.5+.35*sin(walk+i))*(i<2)*1.2-rear*(i>1)*1.0*1,0)
        s.body.rotation_euler=(0,rear*1.0,0); s.body.location=(-.0,0,rear*.55); s.head.rotation_euler=(head[0],head[1]-rear*.9,head[2]); s.jaw.rotation_euler=(0,-.6*mouth,0); s.root.location.z=s.z0+hop
        for b,k in zip(s.brows,(-1,1)): b.rotation_euler=(k*.5*mad,0,0)
class Shark:
    """nose to -X, belly at z=0 when z=0"""
    def __init__(s):
        m=mat('shk',(.36,.52,.64),.45,bump=.1); b=mat('shkb',(.93,.95,.96),.5,bump=.05); s.root=empty(); s.body=empty((0,0,0),s.root)
        ball((0,0,0),(1.35,.50,.50),m,s.body); ball((-.05,0,-.11),(1.24,.46,.42),b,s.body); ball((-.95,0,.05),(.52,.38,.36),m,s.body)
        poly([(-.30,0,.40),(.42,0,.40),(.38,0,1.12)],[(0,1,2)],m,s.body,solid=.09)
        for y in(-1,1): poly([(-.45,y*.38,-.10),(.15,y*.38,-.12),(.35,y*1.15,-.28)],[(0,1,2)],m,s.body,solid=.07)
        s.tail=empty((1.15,0,.02),s.body); ball((.18,0,0),(.40,.16,.17),m,s.tail); poly([(.35,0,0),(.62,0,.02),(.98,0,.78)],[(0,1,2)],m,s.tail,solid=.07); poly([(.35,0,0),(.62,0,-.02),(.85,0,-.50)],[(0,1,2)],m,s.tail,solid=.07)
        s.jaw=empty((-.62,0,-.12),s.body); s.mouth=ball((-1.12,0,-.14),(.37,.37,.10),mat('mth',(.45,.08,.10),.6),s.body); 
        s.teeth=[cyl((-1.13-.345*cos(a),.345*sin(a),-.10),.036,.12,white,s.body,rot=(pi,0,0),r2=.003,bev=0) for a in(-1.2,-.8,-.4,0,.4,.8,1.2)]
        s.eyes=[]
        for y in(-1,1): e=empty((-1.10,y*.33,.16),s.body); ball((0,0,0),(.085,.05,.085),white,e); ball((-.02,y*.035,0),(.045,.03,.05),dark,e); s.eyes.append(e)
        s.brows=[box((-1.12,y*.35,.28),(.19,.05,.04),m,s.body,rot=(0,-.35,0),bev=.01) for y in(-1,1)]
        for y in(-1,1): [box((-.50+.11*i,y*.475,.03),(.028,.05,.26),dark,s.body,rot=(0,.15,0),bev=0) for i in range(3)]
    def pose(s,t,mouth=.2,sp=9,roll=0,mad=1):
        s.tail.rotation_euler=(0,0,.4*sin(t*sp)); s.body.rotation_euler=(roll,0,.06*sin(t*sp+1)); s.mouth.scale=(.37,.37,.07+.14*mouth)
        for x in s.teeth: x.location.z=-.12+.05*mouth
        for b in s.brows: b.rotation_euler=(0,-.4*mad,0)
class Shades:
    def __init__(s): 
        s.o=empty((0,0,0),kev.head)
        for x in(-.075,.075): box((x,-.135,.165),(.12,.03,.085),dark,s.o,bev=.012)
        box((0,-.14,.19),(.12,.02,.02),dark,s.o,bev=0)
def spin(o,t,s=1): o.rotation_euler=(0,0,t*s)
