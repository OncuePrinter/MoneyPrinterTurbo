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
class Pal:
    """simple toy passenger, faces -Y, 1.35 tall standing; sit=True hides legs. arms: a[0] left, a[1] right"""
    N=0
    def __init__(s,col,hair,skin=(.85,.60,.44),long=0):
        Pal.N+=1; n='pal%d'%Pal.N; c=mat(n,col,.8,bump=.3,scale=20); h=mat(n+'h',hair,.9,bump=.7,scale=18); k=mat(n+'s',skin,.5,bump=.05); s.root=empty(); s.legs=empty((0,0,0),s.root); [cyl((x,0,.18),.085,.34,dwood,s.legs) for x in(-.11,.11)]; s.body=empty((0,0,.30),s.root)
        ball((0,0,.26),(.25,.21,.33),c,s.body); s.head=empty((0,0,.60),s.body); ball((0,0,.20),(.24,.23,.25),k,s.head); ball((0,.05,.28),(.255,.23,.22),h,s.head)
        if long: ball((0,.14,.06),(.22,.13,.26),h,s.head)
        s.eyes=[ball((x,-.215,.19),(.030,.022,.044),dark,s.head) for x in(-.085,.085)]; s.mouth=ball((0,-.225,.075),(.045,.02,.02),mat('mth',(.45,.08,.10),.6),s.head); s.a=[]
        for x in(-1,1): e=empty((x*.22,0,.44),s.body); ball((0,0,-.15),(.075,.075,.19),c,e); ball((0,0,-.33),.075,k,e); s.a.append(e)
    def pose(s,la=0,ra=0,f=0,head=(0,0,0),hop=0,mouth=1,sit=0,run=0,lean=0):
        s.a[0].rotation_euler=(-f+.0,.25+la,0); s.a[1].rotation_euler=(-f,-.25-ra,0); s.head.rotation_euler=head; s.body.rotation_euler=(lean,0,0); s.body.location.z=.30+hop-.2*sit; s.legs.scale=(1,1,1-.7*sit); s.mouth.scale=(.045,.02,.02*mouth); s.legs.rotation_euler=(.5*sin(run),0,0)
    def at(s,x,y,z=0,r=0,k=1): s.root.location=(x,y,z); s.root.rotation_euler=(0,0,r); s.root.scale=(k,)*3; show(s.root)
def crowd(n=6): 
    C_=[((.90,.35,.40),(.20,.12,.08),(.86,.62,.46),1),((.30,.62,.45),(.10,.08,.08),(.46,.30,.20),0),((.55,.42,.80),(.80,.55,.20),(.94,.74,.60),1),((.95,.55,.20),(.35,.35,.38),(.72,.50,.36),0),((.30,.55,.85),(.45,.20,.10),(.90,.68,.54),0),((.92,.80,.35),(.08,.07,.07),(.36,.23,.16),1)]; return [Pal(*C_[i%6]) for i in range(n)]
class Dog:
    """big guard dog, faces -X, about 1.25 tall"""
    def __init__(s):
        m=mat('dogm',(.44,.33,.26),.95,bump=.5,scale=14); z=mat('dogz',(.90,.80,.66),.9,bump=.3); k=mat('dogk',(.16,.12,.11),.8,bump=.2); s.root=empty(); s.z0=0; s.body=empty((0,0,0),s.root)
        ball((-.28,0,.80),(.46,.42,.44),m,s.body); ball((.32,0,.80),(.48,.33,.34),m,s.body); ball((-.44,0,.68),(.34,.32,.36),z,s.body); s.tail=empty((.76,0,.95),s.body); cyl((.12,0,.12),.06,.38,m,s.tail,rot=(0,.8,0),r2=.03)
        s.head=empty((-.66,0,1.14),s.body); ball((-.05,0,.06),(.33,.34,.31),m,s.head); ball((-.34,0,-.05),(.21,.23,.15),z,s.head); [ball((-.34,y,-.12),(.15,.11,.13),z,s.head) for y in(-.13,.13)]; ball((-.54,0,.03),(.07,.10,.07),dark,s.head)
        s.jaw=empty((-.18,0,-.14),s.head); ball((-.14,0,-.05),(.19,.17,.07),z,s.jaw); ball((-.14,0,.0),(.17,.14,.04),mat('mth',(.45,.08,.10),.6),s.jaw); s.tong=ball((-.26,0,.02),(.13,.08,.025),mat('tng',(.95,.45,.50),.5),s.jaw)
        s.teeth=[cyl((-.47,y,-.17),.026,.10,white,s.head,rot=(pi,0,0),r2=.004,bev=0) for y in(-.12,-.05,.05,.12)]
        s.ears=[]
        for y in(-.24,.24): e=empty((.02,y,.28),s.head); ball((0,y*.15,.08),(.05,.10,.17),k,e); s.ears.append(e)
        s.eyes=[]; s.brows=[]
        for y in(-.14,.14): e=empty((-.31,y,.14),s.head); ball((0,0,0),(.05,.065,.075),white,e); ball((-.035,0,0),(.03,.038,.048),dark,e); s.eyes.append(e); s.brows.append(box((-.345,y,.235),(.04,.17,.05),k,s.head,bev=.012))
        torus((-.50,0,.99),.31,.055,redm,s.body,rot=(0,-.84,0)); ball((-.70,0,.74),.06,brass,s.body)
        s.legs=[]
        for x in(-.36,.52):
            for y in(-.23,.23): e=empty((x,y,.62),s.body); cyl((0,0,-.28),.13,.58,m,e,r2=.10); ball((-.06,0,-.55),(.16,.13,.08),z,e); s.legs.append(e)
    def pose(s,run=None,mouth=.3,mad=1,head=(0,0,0),hop=0,wag=0,sit=0,tong=0,pitch=0):
        for i,l in enumerate(s.legs): a=0 if run is None else .85*sin(run+(0 if i<2 else pi*.8)+.35*(i%2)); l.rotation_euler=(0,a-(1.25*sit if i>1 else -.35*sit),0)
        s.body.rotation_euler=(0,(.0 if run is None else .10*sin(run+1))+.42*sit+pitch,0); s.body.location.z=-.14*sit; s.head.rotation_euler=(head[0],head[1]-.42*sit-pitch*.6,head[2]); s.jaw.rotation_euler=(0,-.75*mouth,0); s.root.location.z=s.z0+hop; s.tail.rotation_euler=(.7*sin(wag),0,0); show(s.tong,tong>0); s.tong.scale=(.13+.08*tong,.08,.025)
        for t_ in s.teeth: t_.scale=(1,1,1 if mad>0 else .01)
        for b,k in zip(s.brows,(-1,1)): b.rotation_euler=(k*.55*mad,0,0); b.location.z=.235-.03*max(0,mad)+.05*(mad<0)
        for e in s.ears: e.rotation_euler=(0,.9*(mad>0),0)
    def at(s,x,y,z=0,r=0): s.root.location=(x,y,z); s.z0=z; s.root.rotation_euler=(0,0,r); show(s.root)
class Croc:
    """faces -X, belly at z=0; snout tip about x=-2.0, tail to x=+2.2"""
    def __init__(s):
        m=mat('crc',(.33,.50,.25),.75,bump=.9,scale=9); d=mat('crcd',(.22,.36,.18),.8,bump=.6); b=mat('crcb',(.86,.84,.60),.7,bump=.2); s.root=empty(); s.body=empty((0,0,.36),s.root)
        ball((.15,0,0),(.85,.46,.32),m,s.body); ball((.15,0,-.10),(.78,.42,.26),b,s.body); s.tail=[]; p=s.body; x=.75
        for i in range(4): e=empty((x,0,0),p); k=1-.2*i; ball((.26,0,-.02),(.40,.27*k,.23*k),m,e); [cyl((.10+.24*j,0,.20*k),.09*k,.20*k,d,e,r2=.005,bev=0,v=6) for j in range(2)]; s.tail.append(e); p=e; x=.48
        [cyl((-.45+.24*i,y,.29-.03*abs(i-2)),.085,.16,d,s.body,r2=.005,bev=0,v=6) for i in range(5) for y in(-.14,.14)]
        s.head=empty((-.72,0,.06),s.body); ball((-.10,0,.03),(.38,.36,.25),m,s.head); s.up=empty((-.18,0,.02),s.head); ball((-.42,0,.05),(.58,.24,.12),m,s.up); ball((-.93,0,.11),(.13,.17,.09),m,s.up); [ball((-.98,y,.19),(.03,.025,.02),dark,s.up) for y in(-.07,.07)]
        s.low=empty((-.18,0,-.05),s.head); ball((-.40,0,-.05),(.56,.22,.075),b,s.low); s.mth=ball((-.38,0,.0),(.50,.18,.03),mat('mth',(.45,.08,.10),.6),s.low)
        for y in(-1,1):
            for i in range(6): cyl((-.20-.125*i,y*(.215-.012*i),-.05),.030,.13,white,s.up,rot=(pi,0,0),r2=.003,bev=0,v=8)
            for i in range(5): cyl((-.26-.125*i,y*(.185-.010*i),.05),.026,.11,white,s.low,r2=.003,bev=0,v=8)
        s.eyes=[]; s.lids=[]; s.pup=[]
        for y in(-.17,.17): e=empty((-.10,y,.24),s.head); ball((0,0,0),(.13,.12,.13),m,e); ball((-.05,y*.25,.03),(.095,.085,.10),mat('ceye',(1,.86,.25),.3,emit=.4,bump=0),e); s.pup.append(ball((-.135,y*.32,.03),(.02,.022,.07),dark,e)); s.lids.append(ball((-.05,y*.25,.03),(.108,.10,.112),d,e)); s.eyes.append(e)
        s.legs=[]
        for x in(-.35,.60):
            for y in(-.42,.42): e=empty((x,y,-.05),s.body); ball((0,y*.15,-.10),(.13,.12,.17),m,e); ball((-.08,y*.30,-.27),(.17,.12,.055),m,e); s.legs.append(e)
    def pose(s,t,mouth=0,walk=0,sway=.25,lid=0,sp=5,head=(0,0,0),hop=0):
        s.up.rotation_euler=(0,.62*mouth,0); s.low.rotation_euler=(0,-.30*mouth,0); s.head.rotation_euler=head; s.body.location.z=.36+hop
        for i,e in enumerate(s.tail): e.rotation_euler=(0,0,sway*sin(t*sp-i*.7))
        for i,l in enumerate(s.legs): l.rotation_euler=(0,.55*sin(walk+pi*(i in(1,2))) if walk else 0,0)
        for l in s.lids: show(l,lid>0); l.scale=(.108,.10,.112)
    def at(s,x,y,z=0,r=0,k=1): s.root.location=(x,y,z); s.root.rotation_euler=(0,0,r); s.root.scale=(k,)*3; show(s.root)
