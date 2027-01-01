"""Episode 21: snake bite."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H,'..','kit')]
from stage import *; from extras import *
rg=random.Random(21); G=empty(); cyl((0,6,-.5),50,1,mat('dry',(.86,.70,.44),.95,bump=.6,scale=5),G,bev=0,v=64); [ball((-15+1.2*i,-.3+.3*sin(i*.8),-.03),(1.1,.95,.05),mat('pth',(.93,.80,.58),.95,bump=.4,scale=7),G) for i in range(26)]
rk=mat('rck',(.72,.42,.28),.9,bump=.8,scale=4); ds=mat('dsg',(.62,.60,.28),.9)
for x,y,s_ in((-5,9,1.6),(4.6,10,2.0),(-1.5,15,2.4),(10,14,2.6),(-11,14,2.4)): box((x,y,.9*s_),(2.4*s_,1.6*s_,2.2*s_),rk,G,rot=(0,0,.3*x),bev=.35*s_); box((x+.4,y,2.2*s_),(1.5*s_,1.2*s_,1.0*s_),rk,G,rot=(0,0,.5*x),bev=.25*s_)
[ball((x,y,.12),(r_,r_*.8,r_*.7),rk,G) for x,y,r_ in((-2.6,2.2,.4),(2.4,2.6,.5),(3.4,1.5,.28),(-3.7,1.6,.3))]
def tuft(x,y,k=1): [cyl((x+.05*cos(j*2.1),y+.05*sin(j*2.1),.18*k),.022,.45*k,ds,G,rot=(.35*sin(j*2.1),.35*cos(j*2.1),0),r2=.002,bev=0,v=5) for j in range(7)]
for i in range(46): x=rg.uniform(-9,9); y=rg.uniform(1.2,8); tuft(x,y,rg.uniform(.9,1.7))
for x,y,k in((-3.2,5,1),(2.6,5.6,1.2),(6.5,7,1.1)):
    c=mat('cac',(.28,.52,.32),.8,bump=.4,scale=14); cyl((x,y,.9*k),.20*k,1.8*k,c,G,bev=.1); [(cyl((x+s*.36*k,y,.95*k),.10*k,.4*k,c,G,rot=(0,pi/2,0)),cyl((x+s*.52*k,y,1.22*k),.10*k,.62*k,c,G,bev=.06)) for s in(-1,1)]
[ball((-24+8*i,44,14+3*sin(i*3)),(3,1.4,1.2),mat('cld',(1,1,1),.9,emit=.35,bump=0),G) for i in range(7)]
gA=mat('snA',(.24,.66,.26),.4,bump=.3,scale=18); gB=mat('snB',(.82,.90,.34),.4,bump=.2); NS=40
def headpart(p):
    h=empty((0,0,0),p); ball((0,-.05,0),(.085,.12,.06),gA,h); [(ball((s*.055,-.09,.045),(.028,.03,.03),mat('sey',(1,.85,.2),.3,emit=.5,bump=0),h),ball((s*.066,-.112,.048),(.010,.012,.022),dark,h)) for s in(-1,1)]; tg=empty((0,-.16,-.01),h); [seg((0,0,0),(s*.02,-.12,0),.008,redm,tg) for s in(-1,1)]; return h,tg
sn=empty(); SG=[ball((0,0,0),1,gB if i%5==2 else gA,sn) for i in range(NS)]; SH,STG=headpart(sn)
def snake(f,t,look=None):
    """f(u)-> point, u 0 head .. 1 tail"""
    show(sn); 
    for i,o in enumerate(SG): u=i/(NS-1); o.location=f(u); r_=.076*(1-.80*max(0,(u-.55)/.45))*(.75+.25*min(1,u*8)); o.scale=(r_*1.05,)*3
    a,b=Vector(f(0)),Vector(f(.05)); d=(a-b) if look is None else Vector(look); SH.location=a; SH.rotation_mode='QUATERNION'; SH.rotation_quaternion=d.to_track_quat('-Y','Z'); STG.scale=(1,.4+abs(sin(t*13)),1)
# scarf snake on Kevin
SC=empty((0,-.13,.30),kev.body); M_=46
for i in range(M_): u=i/(M_-1); a=u*2.3*2*pi+.6; ball((.165*cos(a),.150*sin(a),.10-.17*u+.0),.047*(1 if u<.8 else 1-.6*(u-.8)/.2),gB if i%5==2 else gA,SC)
tl=[ball((.03+.02*sin(i*1.2),-.17-.012*i,-.06-.045*i),.042*(1-.07*i),gB if i%5==2 else gA,SC) for i in range(8)]
hk=empty((.165*cos(.6),.150*sin(.6),.10),SC); HK=[ball((0,0,0),.045,gB if i%4==2 else gA,hk) for i in range(9)]; hh,htg=headpart(hk); hh.rotation_euler=(0,0,.3)
def scarf(v=1,up=0,t=0,yaw=.25): 
    show(SC,v); show(hk,v and up>.02)
    for i,o in enumerate(HK): u=i/8; o.location=(.10*sin(u*pi)*up+.02*u,-.05*u*up,.34*u*up)
    hh.location=(.02,-.05*up,.34*up+.02); hh.rotation_euler=(.05*sin(t*5),0,yaw+.3*sin(t*2.3)); htg.scale=(1,.3+abs(sin(t*13)),1)
bites=empty((.14,-.13,.24),you.legs); [ball((s*.035,-.03,0),(.022,.02,.022),redm,bites) for s in(-1,1)]
skb=MATS['skin'].node_tree.nodes['Principled BSDF'].inputs['Base Color']; SK0=tuple(skb.default_value)
def green(k): skb.default_value=tuple(a*(1-k)+b*k for a,b in zip(SK0,(.28,.55,.16,1)))
# leg close-up
LG=empty(); skl=mat('legsk',(.85,.60,.44),.5,bump=.05); LGC=skl.node_tree.nodes['Principled BSDF'].inputs['Base Color']; LG0=tuple(LGC.default_value); shin=cyl((0,0,1.15),.33,1.7,skl,LG,r2=.42); ball((0,-.12,.18),(.36,.50,.26),skl,LG); [ball((-.22+.11*i,-.58,.12),(.07,.09,.07),skl,LG) for i in range(5)]; cyl((0,0,2.0),.50,.5,mat('pants',(0,0,0)),LG); torus((0,0,1.78),.47,.05,mat('pants',(0,0,0)),LG); bm=[ball((s*.09,-.335,1.0),(.05,.03,.05),redm,LG) for s in(-1,1)]; swl=ball((0,-.10,1.0),(.36,.34,.34),skl,LG)
rope=empty(); rm=mat('rope',(.85,.68,.40),.95,bump=1,scale=30); [torus((0,0,.07*i),.40,.045,rm,rope) for i in range(3)]; ball((.0,-.44,.07),.09,rm,rope); [seg((0,-.46,.07),(s*.28,-.58,.22),.035,rm,rope) for s in(-1,1)]
knife=empty(); poly([(0,0,-.05),(.62,0,-.05),(.50,0,.10),(0,0,.12)],[(0,1,2,3)],steel,knife,solid=.03); box((-.22,0,.03),(.44,.08,.13),dwood,knife,bev=.03); ice=empty(); icm=mat('icb',(.70,.90,1),.1,alpha=.75,emit=.15,bump=.1); [box((x,y,z),(.24,.24,.24),icm,ice,rot=(.2*x,.3*z,.4*y),bev=.04) for x,y,z in((-.14,0,0),(.14,-.05,.03),(0,-.05,.24),(-.02,-.22,.05))]
# hand close-up
HD=empty(); hs=mat('hndsk',(.85,.60,.44),.5,bump=.05); palm_=ball((0,0,0),(.36,.17,.38),hs,HD); FG=[]
for i,(x,l,r_) in enumerate(((-.26,.46,.25),(-.09,.56,.08),(.09,.54,-.08),(.26,.42,-.25))): e=empty((x,0,.26),HD); e.rotation_euler=(0,-r_*1.1,0); [ball((0,0,.07+l*j/4),(.095,.09,.12),hs,e) for j in range(5)]; FG.append(e)
th=empty((.32,0,-.05),HD); th.rotation_euler=(0,.95,0); [ball((0,0,.05+.10*j),(.10,.10,.11),hs,th) for j in range(4)]; [ball((0,0,-.42-.14*i),(.30,.22,.11),mat('jacket',(0,0,0)),HD) for i in range(5)]; torus((0,0,-.36),.24,.07,mat('scarf',(0,0,0)),HD); ring=empty(); torus((0,0,0),.105,.030,brass,ring); ball((0,-.13,0),(.055,.05,.055),mat('gem',(.25,.70,1),.05,emit=.8,bump=0),ring)
ven=[ball((0,0,0),.05,mat('ven',(.60,.15,.75),.4,emit=.6,bump=0)) for _ in range(16)]; pals=crowd(2)
STR=empty(); box((0,0,0),(1.9,.62,.07),mat('strc',(.95,.95,.97),.8),STR); [cyl((0,y,.0),.035,2.7,wood,STR,rot=(0,pi/2,0)) for y in(-.34,.34)]; box((.75,0,.09),(.36,.5,.13),white,STR,bev=.05)
clinic=empty(); box((0,0,1.5),(3.4,1.2,3.0),white,clinic); box((0,-.62,.8),(.9,.06,1.6),mat('drc',(.45,.75,.90),.3),clinic); [box((0,-.64,2.35),s,redm,clinic,bev=.01) for s in((.7,.06,.23),(.23,.08,.7))]; [box((s*1.15,-.62,1.6),(.6,.05,.7),mat('wn',(.70,.88,1),.2,emit=.5,bump=0),clinic) for s in(-1,1)]
VL=empty(); cyl((0,0,.42),.30,.80,mat('gls2',(.80,.94,1),.05,alpha=.35,bump=0),VL); cyl((0,0,.34),.27,.60,mat('avn',(.30,1,.55),.2,emit=1.0,bump=0),VL); cyl((0,0,.93),.17,.24,steel,VL); cyl((0,0,1.08),.20,.14,redm,VL); box((0,-.30,.42),(.42,.04,.34),white,VL,bev=.02); [box((0,-.33,.42),s,redm,VL,bev=0) for s in((.22,.02,.07),(.07,.03,.22))]; rays=[box((0,0,0),(.05,.03,.38),mat('ray',(1,.90,.35),.4,emit=1.0,bump=0),bev=0) for _ in range(12)]
back=box((0,2.2,1.4),(12,.1,9),mat('bckb',(.12,.30,.36),.9,bump=0),bev=0)
hrm=empty(); box((0,1.6,2),(12,.15,4.6),mat('hw',(.80,.92,.90),.7,bump=.05),hrm,bev=0); box((0,-1,-.05),(12,6,.1),mat('hf',(.84,.86,.88),.3,bump=.03),hrm,bev=0); box((0,1.5,.9),(12,.06,.14),mat('hstr',(.25,.62,.62),.5),hrm,bev=0); bed=empty((-.62,.25,0),hrm); box((0,0,.42),(1.05,1.5,.20),white,bed,bev=.07); box((0,.70,.85),(1.05,.10,.95),mat('hstr',(0,0,0)),bed,bev=.05); [cyl((x,y,.18),.035,.36,steel,bed) for x in(-.45,.45) for y in(-.6,.6)]; blk=box((0,-.30,.60),(1.10,.98,.20),mat('blkt',(.45,.70,.90),.9,bump=.4,scale=16),bed,bev=.08); [box((1.0,1.5,2.35),s,redm,hrm,bev=.01) for s in((.5,.05,.16),(.16,.06,.5))]
ALL+=[G,sn,SC,bites,LG,rope,knife,ice,HD,ring,*ven,*[p.root for p in pals],STR,clinic,VL,*rays,back,hrm]
def day(): sky((.46,.70,1),.57); lights(790,170,300,kc=(1,.88,.62)); show(G); green(0); show(bites)
def lsnake(x0,y0,rear,t,am=.10,L=1.5,dirx=1,sp=4,yd=.0):
    def f(u):
        if u<.28: k=1-u/.28; return (x0-dirx*(.05+.16*k*rear),y0,.06+.60*rear*k**.8)
        v=(u-.28)/.72; return (x0+dirx*L*v,y0+yd*v+am*sin(v*11-t*sp)*min(1,v*4),.06)
    return f
def s_bite(t,T):
    b=cue('bite',1); hit=b+.10; day(); show(bites,t>hit+.35); who((-.40,-.6,0),.12,(.38,.55,0),-.1); q=t-hit
    if q<0: rr=.55+.45*smooth(t/.5); snake(lsnake(1.05,-.62,rr,t,sp=2),t,(-1,0,-.1)); you.pose(wide=1.5,brow=.3,la=(0,.9),ra=(0,.9),head=(.15,0,.45),blink=False); panic(t)
    else:
        k=smooth(q/.10)*(1-smooth((q-.5)/.25)); 
        def f(u): a=Vector(lsnake(1.05,-.62,1,t,sp=6)(u)); w=max(0,1-u/.45); return Vector((a.x-1.02*k*w**.8,a.y-.02*w,.06+(a.z-.06)*(1-.70*k)+.05*k*sin(min(1,u/.45)*pi)))
        snake(f,t,(-1,0,-.05)); you.pose(la=(0,2.4+.3*sin(t*24)),ra=(0,2.4-.3*sin(t*24)),wide=1.85,brow=.6,hop=.26*abs(sin(max(0,q-.3)*9)),head=(-.2,0,0)); panic(t)
    cams(t,[(0,(1.5,-4.9,.55),(1.3,-4.5,.55),(.06,-.1,.80),38,0),(hit-.10,(.02,-4.5,.95),(.0,-4.2,.95),(-.02,-.3,.64),42,0),(hit+.50,(.05,-5.4,1.4),(.05,-5.0,1.35),(.05,0,.90),42,0)])
def s_away(t,T):
    b,c=cue('away',1),cue('away',2); day(); u=smooth(t/.7); who((-.25-.35*u,-.6,0),.55); j=t<.8; you.pose(la=(.2,1.0),ra=(.2,1.0),hop=.20*abs(sin(t*9))*j,wide=1.4 if t<c else 1.15,brow=.4*(t<c),head=(.12,0,.12*sin(t*4))); 
    sx=.95 if t<c else .95+.0; rr=1 if t<c else 1-smooth((t-c)/.3); dx=0 if t<c else 2.2*max(0,t-c-.2); snake(lsnake(sx+dx,-.55+.9*min(1,dx),rr*.95,t,sp=8 if t>c else 3,am=.11,dirx=1 if 1 else -1),t,(-1,-.15,0)) if t<c+.2 else snake(lambda u:(sx+1.6-1.6*u+dx-1.2,-.55+.55*min(1,dx)+.12*sin(u*11-t*12),.06),t)
    who(None,0,(.30,.75,0),-.1); kid(t,wide=1.3)
    if t>c: show(ven[0],0)
    cams(t,[(0,(.10,-5.6,1.4),(.10,-5.2,1.35),(.12,0,.88),42,0)])
def s_suck(t,T):
    b=cue('suck',1); day(); scarf(); who((-.22,-.6,0),.65); who(None,0,(.72,.15,0),-.35); kid(t,wide=1.0)
    if t<b: k=max(0,sin(t*9)); you.pose(sit=.85,lean=.75+.1*k,la=(1.3,-.35),ra=(1.3,-.35),head=(.45+.1*k,0,0),wide=.9,blink=k>.5,squash=.04*k); you.legs.rotation_euler=(-.8,0,0); you.root.location.z=.02; L=[(0,(.10,-4.7,1.3),(.10,-4.2,1.2),(.12,0,.62),42,0)]
    else: q=t-b; g_=smooth((q-.1)/.8); green(g_); you.root.rotation_euler=(0,0,.12); you.pose(la=(.3,.35),ra=(1.9,-.55) if q>.8 else (.3,.35),wide=1.5+.15*sin(t*20)*(q>.6),brow=.6,head=(.04*sin(t*24)*g_,.08*sin(t*5),0),squash=.05*sin(t*9)*g_,lean=.12*max(0,sin(t*8))*(q>1)); L=[(0,(.10,-4.3,1.4),(.10,-3.6,1.3),(.10,0,.98),42,0)]
    cams(t if t<b else t-b,L)
def s_tie(t,T):
    a1,a2,a3,b=0,cue('tie',0,.36),cue('tie',0,.68),cue('tie',1); sky((.6,.78,.95),.7); lights(440,220,170); show(G); G.location=(0,1.5,-.12); show(you.root,0); show(kev.root,0); show(LG); LG.location=(0,0,-.05); green(0)
    P=((rope,a1,(0,0,1.28),(1.3,-.4,2.2)),(knife,a2,(.40,-.48,1.02),(1.6,-.6,1.5)),(ice,a3,(.0,-.55,.86),(-1.5,-.7,1.2))); E=(a2,a3,b)
    for (o,s,p,q_),e in zip(P,E):
        if s<=t<e: u=smooth((t-s)/.22); show(o); o.location=mix(q_,p,u); o.rotation_euler=(0,.35 if o is knife else .06*sin(t*30),pi if o is knife else 0); o.scale=(1.1,)*3
    k=smooth((t-b)/.7); LGC.default_value=tuple(x*(1-k)+y*k for x,y in zip(LG0,(.36,.10,.42,1))); swl.scale=(.36+.22*k+.03*sin(t*14)*k,.34+.20*k,.34+.24*k); [setattr(o.location,'y',-.445-.20*k) for o in bm]
    cams(t,[(0,(.05,-4.6,1.5),(.05,-4.2,1.4),(.02,0,1.02),42,0),(b,(.05,-4.0,1.35),(.05,-3.5,1.3),(.02,0,1.02),42,0)])
def s_ring(t,T):
    b=cue('ring',1); fly=cue('ring',0,.42); sh=cue('ring',0,.70); green(0); show(you.root,0); show(kev.root,0); sky((.6,.78,.95),.7); lights(430,230,170); show(G); G.location=(0,1.5,-.6)
    show(HD); show(ring); HD.location=(0,0,1.02); k=smooth((t-b)/.8); HD.rotation_euler=(0,.05*sin(t*5),.15*sin(t*3)); HD.scale=(1.05,)*3
    for i,e in enumerate(FG): e.scale=(1+.45*k+.06*sin(t*13+i)*k,1+.45*k,1+.04*k)
    palm_.scale=(.36+.10*k,.17+.13*k,.38+.05*k); u=max(0,(t-fly)/.45)
    f=HD.matrix_basis@(Vector((-.09,0,.26))+Vector((-.045,0,.30+min(.45,.55*u)))); ring.location=f if u<.8 else f+Vector(((u-.8)*1.6,-(u-.8)*.6,(u-.8)*1.8-(u-.8)**2*1.6)); ring.rotation_euler=(0 if u<.8 else (u-.8)*9,-.07,(0 if u<.8 else u*5))
    cams(t,[(0,(.05,-3.9,1.4),(.05,-3.5,1.35),(.04,0,1.12),42,0)])
def s_still(t,T):
    b=cue('still',1); day(); scarf(); 
    if t<b: show(STR); STR.location=(.05,-.4,.55); o=you.root; o.rotation_euler=(-pi/2,0,-pi/2) ; from mathutils import Matrix; o.rotation_mode='QUATERNION'; o.rotation_quaternion=(Matrix.Rotation(pi/2,4,'Y')@Matrix.Rotation(pi/2,4,'Z')).to_quaternion() if 0 else (Matrix.Rotation(pi/2,4,'Z')@Matrix.Rotation(-pi/2,4,'X')).to_quaternion() if 0 else Matrix.Rotation(-pi/2,4,'Z').to_quaternion()@Matrix.Rotation(-pi/2,4,'X').to_quaternion(); o.location=(-.75,-.4,.86); you.z0=.86; you.pose(la=(0,.05),ra=(0,.05),wide=1.1,blink=blink(t)); [p.at(x,-.4,0,r,1.0) for p,x,r in zip(pals,(-1.32,1.42),(pi/2,-pi/2))]; [p.pose(f=.7,mouth=1,hop=.012*abs(sin(t*6+i))) for i,p in enumerate(pals)]; who(None,0,(.35,-1.25,0),0); kid(t,wide=1.0); L=[(0,(.05,-6.6,1.8),(.05,-6.2,1.7),(.05,0,.80),40,0)]
    else:
        q=t-b; who((-.12,-.6,0),0); you.pose(la=(1.0*sin(t*16),.4),ra=(-1.0*sin(t*16),.4),hop=.16*abs(sin(t*16)),wide=1.5,brow=.5); you.legs.rotation_euler=(.55*sin(t*16),0,0); who(None,0,(.72,-.1,0),-.35); kid(t,wide=1.1)
        for i,o in enumerate(ven): u=((q*1.5)+i/16)%1; show(o); o.location=(.02+.10*(1-u)+.16*sin(i*2.4)*u,-1.0,.22+.80*u+.16*abs(sin(t*16))); o.scale=(.045+.02*(i%2),)*3
        L=[(0,(.10,-4.6,1.3),(.10,-4.1,1.2),(.10,0,.88),42,0)]
    cams(t if t<b else t-b,L)
def s_hosp(t,T):
    b=cue('hosp',1); d=cue('hosp',2)
    if t<b: day(); scarf(); show(clinic); clinic.location=(.25,2.2,0); q=t/b; show(STR); X=-.3+.5*q; STR.location=(X,-.35+.5*q,.55); STR.rotation_euler=(0,0,.35); from mathutils import Matrix; o=you.root; o.rotation_mode='QUATERNION'; o.rotation_quaternion=Matrix.Rotation(-pi/2+.35,4,'Z').to_quaternion()@Matrix.Rotation(-pi/2,4,'X').to_quaternion(); o.location=(X-.70,-.35+.5*q-.26,.86); you.z0=.86; you.pose(la=(0,.05),ra=(0,.05),wide=1.1); [p.at(X+dx,-.35+.5*q+dy,0,r) for p,dx,dy,r in zip(pals,(-1.27,1.27),(-.46,.46),(pi/2+.35,pi/2+.35))]; [p.pose(f=.7,run=t*18+i,hop=.05*abs(sin(t*18))) for i,p in enumerate(pals)]; who(None,0,(X+.25,-1.35,0),pi/2+.3); kid(t,hop=.10*abs(sin(t*15))); L=[(0,(.05,-7.0,1.9),(.05,-6.7,1.8),(.05,0,1.15),40,0)]
    else:
        sky((.4,.6,.65),.5); lights(420,230,130); show(back); show(you.root,0); show(kev.root,0); show(VL); q=t-b; VL.location=(0,0,.50+.06*sin(t*4)); VL.rotation_euler=(0,.08*sin(t*3),.4*sin(t*2)); VL.scale=(1.1*pop(q,.35),)*3
        for i,o in enumerate(rays): a=i*pi/6+t*.8; r_=1.05+.12*sin(t*9+i*3)+.25*(t>d); show(o,q>.2); o.location=(r_*cos(a)*.85,.6,1.10+r_*sin(a)); o.rotation_euler=(0,pi/2-a,0); o.scale=(1,1,1+.6*(t>d))
        L=[(0,(.0,-4.6,1.3),(.0,-4.1,1.2),(0,0,1.10),42,0)]
    cams(t if t<b else t-b,L)
def s_end(t,T):
    b,c=cue('end',1),cue('end',2); k_=cue('end',2,.55); green(0); sky((.82,.90,.92),.6); lights(390,240,110); show(hrm); who((-.62,.42,.42),0); you.pose(sit=1,wide=1.05,la=(.9,.3),ra=(.9,.3),head=(0,0,.15)); who(None,0,(.38,-.55,0),-.05); kid(t,wide=1.0,head=(0,0,.12*sin(t*2)))
    show(bites,0); up=smooth((t-c-.25)/.55); scarf(1,up,t,.30)
    if t<b: you.pose(sit=1,wide=1.0,la=(.6,.3),ra=(2.0,-.5),head=(-.12,.10,0),blink=blink(t))
    elif t<c: w=smooth((t-b)/.4); you.pose(sit=1,wide=1.05,la=(1.1,.2+1.0*w),ra=(1.1,.2+1.0*w),head=(0,.08*sin(t*5),.3))
    else: you.pose(sit=1,wide=1.75,brow=.5,la=(.6,.4),ra=(1.5,.35),head=(.05,0,.75)); kev.pose(wide=1.0 if t<k_+.4 else 1.9,head=(0,0,0 if t<k_+.4 else .75*smooth((t-k_-.4)/.2)),hop=0 if t<k_+.75 else .10*abs(sin(t*20)),flap=0 if t<k_+.75 else 1.4*abs(sin(t*26)))
    cams(t,[(0,(-.05,-5.4,1.6),(-.05,-5.0,1.5),(-.08,0,.88),42,0),(c,(.22,-3.7,1.0),(.32,-2.7,.85),(.34,-.55,.62),42,0),(k_+.75,(.10,-4.4,1.2),(.10,-4.0,1.15),(.08,-.3,.80),42,0)])
import stage; _r=stage.reset
def reset2(): _r(); G.location=(0,0,0); STR.rotation_euler=(0,0,0); [setattr(o,'rotation_mode','XYZ') for o in(you.root,)]; [setattr(o.location,'y',-.335) for o in bm]; LGC.default_value=LG0
stage.reset=reset2
if __name__=='__main__': run(globals())
