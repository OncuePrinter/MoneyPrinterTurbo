"""Indoor sets for the 20-pack: a toy room and furniture factories. Import after world."""
from world import *
skirt=mat('skr',(.97,.94,.88),.6)
def room(wall=(.93,.78,.52),floor=(.62,.40,.25),W=7,seed=0,side=-2.6):
    e=empty(); wm=mat('wal%d'%seed,wall,.85); box((0,-1.5,-.05),(W,11.5,.1),mat('flo%d'%seed,floor,.5,bump=.2),e,bev=0); box((0,2.25,3.1),(W,.1,6.3),wm,e,bev=0); box((side,.6,3.1),(.1,3.4,6.3),mat('wlb%d'%seed,tuple(c*.90 for c in wall),.85),e,bev=0); box((0,2.17,.12),(W,.05,.24),skirt,e,bev=0); return reg(e)
def indoor(k=1,warm=1): sky((.62,.70,.80),.32*k); lights(520*k,160*k,160*k,kc=(1,.84,.62) if warm else (.86,.93,1))
def door(c=(.20,.45,.50)):
    e=empty(); box((0,0,1.05),(1.02,.07,2.15),skirt,e); p=empty((-.43,-.02,0),e); box((.43,-.02,1.02),(.86,.06,2.02),mat('dor%d'%int(c[0]*99),c,.5),p); ball((.75,-.08,.98),.055,brass,p); e['p']=1; ALL.append(e); return e,p
def window(w=1.25,h=1.05,night=0):
    e=empty(); box((0,0,0),(w,.07,h),skirt,e); g=box((0,-.03,0),(w-.17,.05,h-.17),mat('wnd%d'%night,((.55,.78,.98),(.06,.09,.24))[night],.2,emit=(.7,.5)[night],bump=0),e,bev=0); box((0,-.06,0),(.05,.04,h-.1),skirt,e,bev=0); box((0,-.06,0),(w-.1,.04,.05),skirt,e,bev=0); return reg(e)
def picture(c=(.55,.80,.90)):
    e=empty(); box((0,0,0),(.62,.05,.52),dwood,e); box((0,-.03,0),(.52,.03,.42),mat('pct',c,.7),e,bev=0); ball((0,-.05,-.02),(.10,.02,.12),white,e); ball((0,-.06,.09),(.055,.02,.06),white,e); ball((0,-.075,.15),(.03,.015,.03),redm,e); return reg(e)
def sofa(c=(.28,.48,.66)):
    e=empty(); m=mat('sof%d'%int(c[0]*99),c,.95,bump=.5,scale=20); box((0,0,.25),(1.9,.8,.34),m,e,bev=.12); box((0,.34,.62),(1.9,.24,.75),m,e,bev=.12); [box((s*.95,0,.42),(.24,.8,.55),m,e,bev=.11) for s in(-1,1)]; return reg(e)
def lamp(): e=empty(); cyl((0,0,.8),.035,1.6,brass,e); cyl((0,0,.03),.18,.05,brass,e); cyl((0,0,1.72),.34,.42,mat('shd_',(1,.80,.45),.6,emit=1.4,bump=.1),e,r2=.20); return reg(e)
def table(w=1.7,d=1.0,h=.98):
    e=empty(); m=mat('tbl',(.66,.43,.26),.5,bump=.3); box((0,0,h),(w,d,.10),m,e,bev=.04); [box((x*(w/2-.10),y*(d/2-.10),h/2),(.12,.12,h),m,e,bev=.02) for x in(-1,1) for y in(-1,1)]; return reg(e)
def bed(c=(.30,.50,.80)):
    """head end at -X, about 2.2 long; lie at z .52"""
    e=empty(); m=mat('bdw',(.55,.36,.23),.6,bump=.3); box((0,0,.20),(2.3,1.2,.22),m,e); box((-1.15,0,.62),(.12,1.3,1.15),m,e,bev=.05); box((1.15,0,.36),(.10,1.3,.60),m,e,bev=.05); box((0,0,.38),(2.15,1.12,.24),white,e,bev=.08); q=box((.30,0,.46),(1.55,1.20,.20),mat('qlt%d'%int(c[2]*99),c,.95,bump=.5,scale=12),e,bev=.09); return reg(e)
def pillow(): return reg(box((0,0,0),(.62,.42,.18),mat('plw',(.98,.97,.94),.95,bump=.3),bev=.085))
def tub():
    """long side to the camera"""
    e=empty(); p=mat('tubp',(.97,.97,.99),.15,bump=0); box((0,-.47,.36),(1.95,.12,.62),p,e,bev=.06); box((0,.47,.36),(1.95,.12,.62),p,e,bev=.06); [box((s*.93,0,.36),(.14,1.0,.62),p,e,bev=.06) for s in(-1,1)]; box((0,0,.12),(1.9,.95,.12),p,e,bev=.03); [ball((x,y,.05),(.10,.10,.08),brass,e) for x in(-.75,.75) for y in(-.40,.40)]; cyl((.80,.38,.80),.035,.30,steel,e); cyl((.74,.30,.94),.03,.22,steel,e,rot=(pi/2,0,0)); return reg(e)
def helmet_(par,c=(.90,.18,.16)):
    e=empty((0,.02,.40),par); m=mat('hlm%d'%int(c[2]*99),c,.25,bump=0); ball((0,0,.04),(.40,.42,.29),m,e); [box((x,0,.30),(.05,.50,.05),white,e,bev=.02) for x in(-.12,.12)]; torus((0,0,-.02),.385,.03,dark,e); return e
phone_=None
def phone():
    e=empty(); box((0,0,0),(.17,.03,.30),dark,e); box((0,-.018,0),(.14,.01,.26),mat('scr',(.3,.8,.95),.4,emit=1.3,bump=0),e,bev=0); return reg(e)
def backdrop(c=(.10,.24,.36),n=0): e=empty(); box((0,2.6,2),(16,.1,10),mat('bd%d'%n,c,.9),e,bev=0); box((0,-2.5,-.05),(16,11,.1),mat('bf%d'%n,tuple(min(1,x*1.25) for x in c),.7),e,bev=0); return reg(e)
def studio(c=(.14,.20,.34)): sky(c,.6); lights(540,230,350)
def sneakers():
    SN=empty(); snr=mat('snr',(.90,.16,.14),.6,bump=.3)
    for x in(-.30,.34): e=empty((x,0,0),SN); box((0,-.05,.07),(.46,1.16,.14),white,e,bev=.07); ball((0,-.36,.22),(.215,.27,.17),snr,e); ball((0,.10,.26),(.20,.42,.22),snr,e); cyl((0,.28,.44),.17,.34,snr,e,r2=.19); torus((0,.28,.61),.17,.04,white,e); ball((0,-.55,.17),(.17,.10,.10),white,e); [box((0,-.28+.12*i,.385+.035*i),(.24,.04,.035),white,e,rot=(.30,0,0),bev=.012) for i in range(4)]
    return reg(SN)
def lie(t,p,yaw=pi/2,c=None):
    """lay someone on the back, head toward -X when yaw=pi/2"""
    c=c or you; c.root.location=p; c.z0=p[2]; c.root.rotation_euler=(-pi/2,0,yaw)
def house(c=(.98,.90,.74),rc=(.72,.28,.22)):
    """toy house seen from outside, 2.4 wide, door at left. e['door'] swings"""
    e=empty(); w=mat('hsw%d'%int(c[2]*99),c,.8); rm=mat('hsr',rc,.8,bump=.4); box((0,0,.9),(2.4,1.8,1.8),w,e,bev=.04); poly([(-1.4,-1.1,1.75),(1.4,-1.1,1.75),(1.4,1.1,1.75),(-1.4,1.1,1.75),(-1.4,0,2.9),(1.4,0,2.9)],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5)],rm,e); box((-.5,-.905,.64),(.66,.04,1.28),skirt,e); box((-.5,-.915,.62),(.55,.04,1.2),mat('hsi',(.25,.17,.13),.9),e,bev=0); p=empty((-.775,-.95,0),e); box((.275,0,.62),(.55,.05,1.2),mat('hsd',(.18,.45,.50),.5),p); ball((.47,-.05,.62),.04,brass,p); box((.55,-.92,1.0),(.78,.06,.68),skirt,e); box((.55,-.95,1.0),(.66,.04,.56),mat('hsg',(1,.85,.5),.3,emit=1.2,bump=0),e,bev=0); return reg(e),p
ST_=pool(26,mat('stnk',(.55,.72,.18),.9,emit=.35,alpha=.55,bump=.3))
def stink(t,p,d=(0,0,1.0),s=.13,on=1,n=26,sp=.8): stream(ST_,t,p,d,sp,s,1.6,.26,on,n)
EGW=mat('egw',(.97,.93,.86),.4,bump=.05); EGG_=mat('egr',(.62,.66,.34),.6,bump=.5)
def basket(n=7,bad=1):
    e=empty(); q=random.Random(2); torus((0,0,.10),.27,.07,wood,e); torus((0,0,.20),.30,.05,wood,e); ball((0,0,.07),(.27,.27,.08),dwood,e); [ball((.15*cos(i*1.05)*(i>0),.15*sin(i*1.05)*(i>0),.25+.05*(i==0)),(.085,.085,.11),EGG_ if bad and i%2==0 else EGW,e,rot=(q.uniform(-.5,.5),q.uniform(-.5,.5),0)) for i in range(n)]; return reg(e)
def stove():
    e=empty(); box((0,0,.46),(.92,.72,.90),mat('stv',(.94,.94,.95),.3,bump=0),e,bev=.03); box((0,-.37,.40),(.70,.03,.44),dark,e,bev=.02); cyl((0,-.41,.66),.02,.66,steel,e,rot=(0,pi/2,0)); [cyl((x,-.38,.82),.045,.05,dark,e,rot=(pi/2,0,0)) for x in(-.30,-.10,.10,.30)]; [torus((x,y,.93),.12,.018,dark,e) for x in(-.22,.22) for y in(-.15,.17)]; box((0,.34,1.06),(.92,.06,.26),mat('stv',(0,0,0)),e,bev=.02); return reg(e)
for m_,c_,e_ in(('flm1',(1,.17,.01,1),.75),('flm2',(1,.48,.03,1),1.1)):
    b_=MATS[m_].node_tree.nodes['Principled BSDF'].inputs; b_['Base Color'].default_value=c_; b_['Emission Color'].default_value=c_; b_['Emission Strength'].default_value=e_
