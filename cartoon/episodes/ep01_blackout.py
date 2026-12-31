"""Episode 1 set and shots. usage: ep1.py still|render [shot...]"""
import sys,os,json,math,random,time
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bpy; bpy.ops.wm.read_factory_settings(use_empty=True)
from kit import *
random.seed(4); S=C.scene; pi=math.pi; sin=math.sin
FPS=12
def smooth(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def pop(t,d=.45):
    if t<=0: return 0.001
    if t>=d: return 1
    x=t/d; return 1+2.2*(x-1)**3+1.2*(x-1)**2
def ramp(t,a,b): return smooth((t-a)/(b-a))
def show(o,v):
    for x in [o,*o.children_recursive]: x.hide_render=not v
# ---------- world
w=D.worlds.new('w'); S.world=w; w.use_nodes=True; bg=w.node_tree.nodes['Background']
def sky(c,s): bg.inputs[0].default_value=(*c,1); bg.inputs[1].default_value=s
snow=mat('snow',(.93,.95,1),.7,bump=.5,scale=3,sss=0); 
ground=cyl((0,1.5,-.55),7,.9,snow,bev=.3,v=64)
for i in range(16):
    a=random.uniform(0,6.28); r=random.uniform(4.2,6.2); ball((r*math.cos(a),1.5+r*math.sin(a),-.15),(random.uniform(.6,1.3),random.uniform(.6,1.1),random.uniform(.15,.35)),snow)
grn=mat('tree',(.12,.36,.27),.9,bump=.6,scale=12); wood=mat('wood',(.50,.31,.18),.6,bump=.3); dwood=mat('dwood',(.32,.19,.12),.6)
for (x,y,k) in [(-3.6,1.8,1.25),(3.7,2.7,1.4),(-4.6,4.3,1.6),(4.9,.9,1.0),(-3.2,5.2,1.7),(2.4,5.6,1.9),(0,6.4,1.8),(-5.3,.7,.9)]:
    cyl((x,y,.2*k),.12*k,.5*k,dwood)
    for i,(z,r) in enumerate([(.75,.75),(1.3,.6),(1.8,.42)]):
        cyl((x,y,z*k),r*k,.8*k,grn,r2=.04*k,bev=0); cyl((x,y,(z+.17)*k),r*.62*k,.42*k,snow,r2=.03*k,bev=0)
# power pole
pole=empty(); cyl((2.9,-.4,1.9),.08,3.9,dwood,pole); box((2.9,-.4,3.5),(1.0,.1,.1),dwood,pole)
for x in(2.5,2.9,3.3): cyl((x,-.4,3.6),.05,.14,mat('ins',(.6,.8,.85),.2),pole)
for x in(2.5,3.3): cyl((x+2.2,-.4,3.75),.014,4.4,mat('eye',(0,0,0)),pole,rot=(0,pi/2-.05,0),bev=0)
# ---------- house: floors z 0..2.4 and 2.55..4.95
WX=1.75; DY=2.8
ext=mat('ext',(.72,.20,.17),.7); wk=mat('wk',(.55,.76,.72),.8); wr=mat('wr',(.93,.72,.47),.8); flr=mat('floor',(.66,.43,.26),.45); trim=mat('trim',(.96,.93,.86),.6)
tile=mat('tile',(.90,.88,.82),.35)
box((0,DY/2,-.06),(3.8,3.1,.16),dwood); box((0,DY/2,.03),(3.5,DY,.06),tile); box((0,DY/2,2.475),(3.7,3.0,.15),trim); box((0,DY/2,2.56),(3.5,DY,.05),flr)
for i in range(6): box((-1.46+i*.58,DY/2,2.588),(.02,DY,.01),dwood,bev=0)
for x in(-1,1): 
    for z,m in((1.2,wk),(3.75,wr)): box((x*(WX+.04),DY/2,z),(.08,DY,2.44),m)
    box((x*(WX+.11),DY/2,2.5),(.08,3.06,5.0),ext)
box((0,DY+.11,2.5),(3.8,.08,5.0),ext)
box((0,DY+.04,1.2),(3.5,.08,2.44),wk)
# upstairs back wall with window hole (window x .35..1.25, z 3.5..4.5)
wx0,wx1,wz0,wz1=.30,1.25,3.45,4.5
def holewall(y,x0,x1,z0,z1,hx0,hx1,hz0,hz1,m,th=.08,p=None):
    for (a,b,c,d) in [(x0,hx0,z0,z1),(hx1,x1,z0,z1),(hx0,hx1,z0,hz0),(hx0,hx1,hz1,z1)]: box(((a+b)/2,y,(c+d)/2),(b-a,th,d-c),m,p,bev=0)
holewall(DY+.04,-1.75,1.75,2.55,4.97,wx0,wx1,wz0,wz1,wr)
pane=mat('pane',(.10,.20,.45),.1,emit=1.2,bump=0); wpane=box(((wx0+wx1)/2,DY+.05,(wz0+wz1)/2),(wx1-wx0,.02,wz1-wz0),pane,bev=0)
for a in [((wx0+wx1)/2,wz0,wx1-wx0+.16,.09),((wx0+wx1)/2,wz1,wx1-wx0+.16,.09),((wx0+wx1)/2,(wz0+wz1)/2,wx1-wx0,.045)]: box((a[0],DY-.02,a[1]),(a[2],.09,a[3]),trim)
for a in (wx0,wx1,(wx0+wx1)/2): box((a,DY-.02,(wz0+wz1)/2),(.08 if a!=(wx0+wx1)/2 else .045,.09,wz1-wz0+.1),trim)
# roof
roofm=mat('roof',(.25,.30,.38),.7)
def roof(m,off,th,ov): 
    z=5.0+off; return poly([(-2.0-ov,-.2-ov,z),(0,-.2-ov,z+1.45),(2.0+ov,-.2-ov,z),(-2.0-ov,3.1+ov,z),(0,3.1+ov,z+1.45),(2.0+ov,3.1+ov,z)],[(0,1,4,3),(1,2,5,4)],m,solid=th)
roof(roofm,.05,.12,.12); roof(snow,.24,.2,.05)
poly([(-1.8,2.9,5),(1.8,2.9,5),(0,2.9,6.4)],[(0,1,2)],ext); gable=poly([(-1.85,-.08,5),(1.85,-.08,5),(0,-.08,6.42)],[(0,1,2)],ext,solid=.08)
cyl((0,-.14,5.55),.24,.06,trim,rot=(pi/2,0,0)); box((0,DY/2,4.98),(3.6,3,.08),trim)
box((-1.1,2.0,6.2),(.42,.42,1.1),mat('brick',(.55,.27,.22),.9,bump=.6),bev=.03); box((-1.1,2.0,6.8),(.5,.5,.14),snow)
# front wall (lifts away like a dollhouse)
front=empty(); FY=-.10; glow=mat('glow',(1,.75,.35),.4,emit=5,bump=0)
box((0,FY,2.5),(3.86,.10,5.0),ext,front)
for x in(-.9,.9): 
    box((x,FY-.05,3.75),(.95,.06,1.05),trim,front); box((x,FY-.08,3.75),(.78,.04,.88),glow,front,bev=0)
    box((x,FY-.11,3.75),(.05,.03,.88),trim,front); box((x,FY-.11,3.75),(.78,.03,.05),trim,front); box((x,FY-.14,3.2),(1.1,.16,.09),snow,front)
box((-.9,FY-.05,1.4),(.95,.06,1.05),trim,front); box((-.9,FY-.08,1.4),(.78,.04,.88),glow,front,bev=0); box((-.9,FY-.11,1.4),(.05,.03,.88),trim,front); box((-.9,FY-.14,.86),(1.1,.16,.09),snow,front)
box((.8,FY-.05,1.0),(1.02,.07,2.0),trim,front); box((.8,FY-.09,.97),(.84,.06,1.86),mat('door',(.10,.42,.45),.5),front); ball((1.1,FY-.15,.95),.05,mat('brass',(.85,.65,.25),.3,metal=.8),front)
# ---------- kitchen (downstairs)
kb=mat('kb',(.93,.62,.45),.5); steel=mat('steel',(.75,.78,.8),.25,metal=.7,bump=0)
box((.75,2.42,.48),(1.9,.72,.86),kb); box((.75,2.40,.95),(2.0,.8,.09),trim)
for x in(.1,.75,1.4): box((x,2.04,.5),(.56,.05,.7),mat('kd',(.97,.74,.58),.5)); ball((x+.18,2.0,.6),.03,steel)
box((.75,2.35,.985),(.78,.5,.05),steel); box((.75,2.35,1.0),(.66,.4,.05),mat('sinkin',(.35,.4,.42),.3))
cyl((.75,2.62,1.2),.04,.42,steel); torus((.75,2.51,1.40),.11,.035,steel,rot=(0,pi/2,0)); cyl((.75,2.40,1.35),.035,.12,steel)
for x in(.6,.9): ball((x,2.62,1.05),(.05,.05,.06),mat('knob'+str(x),(.85,.2,.2) if x<.7 else (.2,.4,.85),.4))
drop=ball((.75,2.40,1.2),(.022,.022,.035),mat('water',(.45,.8,1),.05,emit=.4,bump=0))
fr=empty(); box((-1.2,2.35,.98),(.85,.8,1.85),mat('fridge',(.93,.93,.90),.3),fr); box((-1.2,1.94,1.25),(.8,.04,.02),dwood,fr,bev=0)
for z in(1.45,.95): box((-.9,1.91,z),(.05,.06,.3),steel,fr)
box((.75,2.65,1.95),(1.9,.3,.5),kb); cyl((-.45,1.0,.5),.5,.07,wood); cyl((-.45,1.0,.26),.06,.46,dwood)
ball((-.5,.95,.62),(.18,.18,.1),mat('bowl',(.2,.45,.75),.3)); 
for a in range(3): ball((-.5+.09*math.cos(a*2.1),.95+.09*math.sin(a*2.1),.71),.075,mat('apple',(.85,.2,.15),.3))
ice=empty(); icem=mat('ice',(.70,.88,1),.15,emit=.25,bump=.3)
for i in range(26):
    x=random.uniform(-1.65,1.65); h=random.uniform(.15,.55); cyl((x,random.uniform(.1,.5) if i%2 else random.uniform(2,2.6),2.40-h/2),.012,h,icem,ice,r2=.06,bev=0,v=10)
for i in range(9): h=random.uniform(.12,.3); cyl((.0+i*.18,2.02,.92-h/2),.008,h,icem,ice,r2=.04,bev=0,v=10)
for i in range(13): ball((random.uniform(-1.6,1.6),random.uniform(.3,1.9),.06),(random.uniform(.2,.5),random.uniform(.2,.4),.05),snow,ice)
ball((-1.2,2.3,1.93),(.42,.4,.1),snow,ice); ball((.2,2.4,1.0),(.3,.25,.08),snow,ice); ball((-.45,1,.55),(.42,.42,.07),snow,ice)
cyl((.75,2.40,1.15),.03,.3,icem,ice,r2=.01,bev=0,v=10)
# ---------- bedroom (upstairs)
Z=2.59
rug=cyl((-.1,1.1,Z+.015),1.05,.03,mat('rug',(.20,.42,.50),1,bump=.6,scale=20),v=48); cyl((-.1,1.1,Z+.025),.8,.03,mat('rug2',(.93,.85,.70),1,bump=.6,scale=20),v=48)
# interior door on left part of back wall
box((-1.0,DY-.02,Z+.93),(.98,.06,1.9),trim); box((-1.0,DY-.04,Z+.90),(.80,.05,1.78),mat('hall',(.05,.06,.12),.9),bev=0)
hinge=empty((-1.4,DY-.08,Z)); box((.4,0,.90),(.79,.06,1.76),mat('idoor',(.98,.90,.76),.5),hinge)
for z in(.5,1.28): box((.4,-.035,z),(.52,.03,.55),trim,hinge)
ball((.7,-.08,.9),.045,MATS['brass'],hinge)
towel=empty((-1.0,DY-.18,Z+.07)); tm=mat('towel',(.35,.68,.86),1,bump=.8,scale=22)
cyl((0,0,0),.085,1.0,tm,towel,rot=(0,pi/2,0),bev=.05); 
for x in(-.38,.38): torus((x,0,0),.07,.022,trim,towel,rot=(0,pi/2,0))
film=box(((wx0+wx1)/2,DY-.10,(wz0+wz1)/2),(wx1-wx0+.22,.015,wz1-wz0+.22),mat('film',(.85,.95,1),.12,alpha=.28,bump=.5,scale=5),bev=0)
tape=empty(); tpm=mat('tape',(.95,.80,.25),.6)
for a in [((wx0+wx1)/2,wz0-.1,1.25,.07),((wx0+wx1)/2,wz1+.1,1.25,.07)]: box((a[0],DY-.12,a[1]),(a[2],.012,a[3]),tpm,tape,bev=0)
for x in(wx0-.1,wx1+.1): box((x,DY-.12,(wz0+wz1)/2),(.07,.012,1.25),tpm,tape,bev=0)
# picture
box((-.12,DY-.03,Z+1.5),(.36,.05,.3),dwood); box((-.12,DY-.06,Z+1.5),(.28,.02,.22),mat('pic',(.95,.75,.3),.6))
# alarm on right wall → back wall between
alarm=empty((-.12,DY-.06,Z+1.05)); cyl((0,0,0),.15,.08,trim,alarm,rot=(pi/2,0,0)); torus((0,-.04,0),.095,.012,mat('grey',(.6,.6,.6),.5),alarm,rot=(pi/2,0,0))
led=mat('led',(.2,1,.35),.3,emit=8,bump=0); ball((.05,-.05,.05),.028,led,alarm)
# tent: A-frame, open front
tent=empty((.0,1.25,Z+.03)); tn=mat('tent',(.93,.42,.16),.7,bump=.2,scale=4); tn2=mat('tentin',(.98,.66,.30),.8)
tw,tl,th=1.2,.75,1.85
poly([(-tw,-tl,0),(0,-tl,th),(tw,-tl,0),(-tw,tl,0),(0,tl,th),(tw,tl,0)],[(0,1,4,3),(1,2,5,4),(3,4,5)],tn,tent,solid=.03)
poly([(-tw,-tl-.01,0),(-.05,-tl-.01,th-.06),(-1.0,-tl-.05,.0)],[(0,1,2)],tn2,tent,solid=.02); poly([(tw,-tl-.01,0),(.05,-tl-.01,th-.06),(1.0,-tl-.05,0)],[(0,1,2)],tn2,tent,solid=.02)
for s in(-1,1): cyl((s*tw/2,-tl-.02,th/2),.025,math.hypot(tw,th)+.1,dwood,tent,rot=(0,s*-math.atan2(tw,th),0))
box((0,0,.04),(1.8,1.4,.08),mat('mattress',(.35,.40,.70),.9,bump=.6),tent)
lan=empty((.62,-.55,.0),tent); cyl((0,0,.07),.09,.1,mat('lanb',(.15,.35,.2),.4),lan); cyl((0,0,.2),.07,.17,mat('lang',(1,.82,.45),.4,emit=12,bump=0),lan); cyl((0,0,.31),.09,.05,MATS['lanb'],lan)
# barbecue + gas ghosts
bbq=empty((.75,.75,Z)); bk=mat('bbqk',(.12,.12,.14),.3)
ball((0,0,.62),(.36,.36,.27),bk,bbq); torus((0,0,.63),.355,.025,steel,bbq); cyl((0,-.36,.75),.025,.22,wood,bbq,rot=(0,pi/2,0))
for a in(0,2.1,4.2): cyl((.2*math.cos(a),.2*math.sin(a),.22),.022,.5,steel,bbq,rot=(.35*math.sin(a),-.35*math.cos(a),0))
ghosts=[]; gm=mat('ghost',(.72,.86,.62),.6,alpha=.62,emit=.35,bump=0)
for i in range(3):
    g=empty((0,0,0)); ball((0,0,0),(.2,.17,.22),gm,g); ball((.03,.0,-.18),(.13,.11,.16),gm,g); ball((-.02,0,-.33),(.07,.06,.12),gm,g)
    for x in(-.07,.07): ball((x,-.16,.03),(.03,.02,.045),MATS['eye'],g)
    ghosts.append(g)
egg=ball((0,0,0),(.085,.085,.11),mat('egg',(.98,.88,.76),.4,bump=.05))
# snowfall
flakes=[]; fm=mat('flake',(1,1,1),.9,emit=.7,bump=0)
for i in range(130):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=random.uniform(.02,.045),location=(0,0,0)); o=C.object; o.data.materials.append(fm)
    flakes.append((o,random.uniform(-4,4),random.uniform(-3.5,-.6) if i%3 else random.uniform(3.4,6),random.uniform(0,8),random.uniform(1,1.8),random.random()*6))
def snowfall(t,on):
    for o,x,y,z,v,p in flakes: o.hide_render=not on; o.location=(x+.25*sin(t*1.3+p)-.5*((z-v*t)%8-4)*.12,y,(z-v*t)%8-.2)
# ---------- characters
you=Hero((-.25,.95,Z)); kev=Hen((.55,.75,Z))
# ---------- lights
def light(kind,loc,e,col,size=.3,rot=None):
    l=D.lights.new('l',kind); l.energy=e; l.color=col
    if kind=='AREA': l.size=size
    elif kind=='SUN': l.angle=.1
    else: l.shadow_soft_size=size
    o=D.objects.new('l',l); S.collection.objects.link(o); o.location=loc
    if rot: o.rotation_euler=rot
    return o
Lk=light('POINT',(0,.9,2.1),0,(1,.80,.55),.25); Lb=light('POINT',(0,.7,4.7),0,(1,.78,.5),.25); Lt=light('POINT',(.35,.75,Z+.75),0,(1,.66,.3),.12)
moon=light('AREA',(-4,-6,8),0,(.55,.70,1),5); moon.rotation_euler=(Vector((0,1.4,2.5))-moon.location).to_track_quat('-Z','Y').to_euler()
fill=light('AREA',(2,-7,3.5),0,(.75,.82,1),4); fill.rotation_euler=(Vector((0,1.4,2.6))-fill.location).to_track_quat('-Z','Y').to_euler()
def lights(k=60,b=60,tn=0,mo=250,fi=90,mc=(.55,.70,1),fc=(1,.93,.85)):
    Lk.data.energy=k; Lb.data.energy=b; Lt.data.energy=tn; moon.data.energy=mo; fill.data.energy=fi; moon.data.color=mc; fill.data.color=fc
# ---------- camera
cam=D.objects.new('cam',D.cameras.new('cam')); S.collection.objects.link(cam); S.camera=cam; cam.data.sensor_fit='VERTICAL'; cam.data.sensor_height=36
def camera(pos,look,lens=40,f=0,shake=0,t=0):
    p=Vector(pos)+Vector((shake*sin(t*61),0,shake*sin(t*47))); cam.location=p; cam.rotation_euler=(Vector(look)-p).to_track_quat('-Z','Y').to_euler(); cam.data.lens=lens
    cam.data.dof.use_dof=f>0; cam.data.dof.aperture_fstop=f or 8; cam.data.dof.focus_distance=(Vector(look)-p).length
def mix(a,b,x): return tuple(p+(q-p)*x for p,q in zip(a,b))
# state helpers
GONE=0.0001
def base(t,**k):
    d=dict(front=0,door=0,towel=0,film=0,tape=0,tent=0,bbq=0,ghosts=0,alarm=0,egg=0,ice=0,snow=0,drop=0,lan=0); d.update(k)
    for o,n in((towel,'towel'),(film,'film'),(tape,'tape'),(tent,'tent'),(bbq,'bbq'),(alarm,'alarm'),(egg,'egg'),(ice,'ice')): show(o,d[n])
    for g in ghosts: show(g,d['ghosts'])
    show(front,d['front']); show(gable,1); hinge.rotation_euler.z=-1.25*(1-d['door']); drop.hide_render=not d['drop']; snowfall(t,d['snow'])
    if tent and d['tent']: show(lan,d['lan'])
    show(you.root,1); show(kev.root,1); tent.scale=(1,1,1); bbq.location=(.75,.75,Z); MATS['glow'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=5
    egg.scale=(.085,.085,.11)
def who(h=None,hr=0,k=None,kr=0):
    if h: you.root.location=(*h,); you.z0=h[2]; you.root.rotation_euler=(0,0,hr)
    if k: kev.root.location=(*k,); kev.z0=k[2]; kev.root.rotation_euler=(0,0,kr)
blink=lambda t:(t%2.6)<.09
NIGHT=((.02,.045,.13),1.0); DAY=((.50,.68,.95),.9)
def kid(t,**k): kev.pose(**{**dict(head=(0,0,.35*(1 if int(t*1.7)%2 else -1)),flap=.0),**k})
def s_ext(t,T):
    base(t,front=1,snow=1); sky(*NIGHT); lights(0,0,0,900,140,fc=(.7,.8,1)); show(you.root,0); show(kev.root,0)
    x=t/T; camera(mix((-3.4,-15,2.4),(-2.2,-12.6,2.9),x),(0,1,3.05),42)
def s_open(t,T):
    u=ramp(t,0,.8); base(t,front=1 if u<1 else 0,snow=0); front.location=(0,-.2*u,7.5*u*u); sky(*NIGHT); lights(75,75,0,350,160)
    who((-.45,.7,Z),0,(.6,.55,Z),-.2); wv=max(0,t-.7)
    you.pose(ra=(0,2.2+.35*sin(t*11)) if .8<t else (0,0),blink=blink(t),head=(0,.06*sin(t*3),0))
    h=abs(sin(max(0,t-1.4)*8))*.22 if t>1.4 else 0; kid(t,hop=h,flap=1.0*(h>.05)*(.5+.5*sin(t*30)))
    camera(mix((-1.2,-12.2,3.2),(-.5,-10.8,3.1),ramp(t,.2,T)),(0,1,2.95),42)
def s_dark(t,T):
    u=ramp(t,.9,2.2); base(t,ice=u>.45); front.location=(0,0,0); sky(*NIGHT); lights(75*(1-u),75*(1-u),0,350+350*u,160*(1-.6*u),fc=mix((1,.93,.85),(.45,.65,1),u))
    who((-.45,.7,Z),0,(.6,.55,Z),-.2); sh=.05*sin(t*40)*u; you.pose(la=(1.1*u,-.5*u),ra=(1.1*u,-.5*u),head=(0,sh,sh),brow=.45*u,blink=blink(t)); you.root.location.x=-.45+sh*.3; kid(t,head=(0,0,sh*3))
    if u>.45: ice.scale=(1,1,1)
    camera(mix((-.5,-10.8,3.1),(-.1,-10.2,2.6),t/T),(0,1,2.8),42)
def s_oneroom(t,T):
    u=ramp(t,1.0,1.7); base(t); sky(*NIGHT); lights(75*(1-u),75+35*u,0,350*(1-.6*u),160*(1-.55*u)); who((-.35,.7,Z),0,(.55,.55,Z),-.2)
    you.pose(ra=(2.6*u,0),brow=-.25*u,blink=blink(t),head=(-.08*u,0,0)); kid(t)
    camera(mix((0,-10.2,3.0),(0,-8.2,3.9),ramp(t,.6,T)),mix((0,1,2.8),(0,1,3.75),ramp(t,.6,T)),mix((42,),(52,),ramp(t,.6,T))[0])
def s_door(t,T):
    d=ramp(t,.15,.6); tw=t-1.35; base(t,door=d,towel=tw>0); sky(*NIGHT); lights(0,95,0,120,110)
    towel.location=(-1.0-1.1*(1-min(1,pop(tw,.4))) if tw>0 else -1,DY-.18,Z+.07+.5*max(0,.4-tw)); 
    who((-.12,1.75,Z),-pi/2-.35 if t<2.3 else -.25,(.62,1.2,Z),-.7+.2*sin(t*5))
    you.pose(ra=(1.4*(1-ramp(t,.6,1.2))+1.3*(t>1.35),0),la=(1.3*(t>1.3)*(t<2.2),0),brow=0,blink=blink(t),lean=.25*(1.3<t<2.2),head=(.1,0,0)); kid(t,peck=.5*(1.5<t<2 and int(t*8)%2))
    camera(mix((.1,-4.0,4.1),(0,-3.3,3.8),t/T),mix((-.3,2,3.5),(-.35,2,3.3),t/T),40,2.8)
def s_window(t,T):
    f=t-.35; base(t,door=1,towel=1,film=f>0,tape=t>1.1); towel.location=(-1.0,DY-.18,Z+.07); sky(*NIGHT); lights(0,95,0,120,110)
    film.scale=(1,1,min(1.05,pop(f,.5))) if f>0 else (1,1,1); film.location.z=(wz0+wz1)/2+.55*(1-min(1,pop(f,.5)))
    who((.0,1.75,Z),pi*.62 if t<2.6 else .15,(1.25,1.5,Z),2.6 if t<2.6 else -.3)
    pat=.4*sin(t*14)*(t<2.2); you.pose(la=((2.3+pat)*(t<2.5),0),ra=((2.3-pat)*(t<2.5)+2.0*(t>2.6),.4*(t>2.6)),blink=blink(t),head=(-.15*(t<2.5),0,0)); kid(t)
    camera(mix((.2,-3.6,4.2),(.45,-2.6,4.1),t/T),(.55,2.3,3.72),42,2.8)
def s_tent(t,T):
    p=t-.35; k=pop(p,.55); base(t,door=1,towel=1,film=1,tape=1,tent=p>0,lan=t>1.5); film.scale=(1,1,1); film.location.z=(wz0+wz1)/2; sky(*NIGHT)
    tent.scale=(k*(2-k) if k<1 else k,k,k); g=ramp(t,3.2,4.6); lights(0,95-70*g,30*(t>1.5)+14*g,120,110-55*g)
    if t<3.2:
        who((-1.2,.2,Z),.35,(1.25,.1,Z),-.5); j=abs(sin(max(0,p)*9))*.3*(0<p<.7); you.pose(la=(0,2.4*(0<p<1.6)),ra=(0,2.4*(0<p<1.6)),hop=j,wide=1.25 if 0<p<1 else 1,blink=blink(t),head=(0,0,.3)); kid(t,hop=j*.9,flap=1.2*(0<p<.8)*abs(sin(t*28)))
    else:
        who((-.16,.80,Z+.04),.05,(.40,.68,Z+.08),-.15); you.pose(sit=1,la=(.9,-.4),ra=(.9,-.4),blink=(int(t*1.4)%3==0) or blink(t),head=(0,.08*sin(t*2.2),0)); kid(t,hop=.02*sin(t*6),flap=.12)
    camera(mix((0,-7.6,3.9),(0,-4.3,3.6),ramp(t,2.6,5)),mix((0,1.2,3.6),(.05,1.0,3.3),ramp(t,2.6,5)),42,3.5)
def s_bbq(t,T):
    no=t>2.0; base(t,door=1,towel=1,film=1,tape=1,tent=1,lan=1,bbq=1,ghosts=t>2.7); sky(*NIGHT); g=ramp(t,2.6,3.6); lights(0,70-40*g,26,120,100-40*g,fc=mix((1,.93,.85),(.62,.95,.55),g))
    r=min(1,pop(t-.1,.5)); bbq.location=(.72+1.5*(1-r),.15,Z); 
    for i,gh in enumerate(ghosts):
        a=t-2.7-i*.45; u=ramp(a,0,.8); gh.scale=(max(GONE,u*1.25),)*3; gh.location=(.72+(-.65*i+.12*sin(a*2+i))*min(1,a*.8),.05-.12*i,Z+.95+min(1.25,max(0,a)*.55)-.10*i+.05*sin(a*4+i)); gh.rotation_euler=(0,.2*sin(a*3+i),0)
        show(gh,a>0)
    who((-.55,.15,Z),.55 if t<2.7 else .3,(.12,-.12,Z),.3)
    zz=ramp(t,5.6,6.6)
    you.pose(ra=(1.2*(.8<t<2),0),la=(0,1.9*(2<=t<2.8)),brow=.0 if not no else .5,wide=1.3 if 2<t<4.8 else 1,blink=t>5.7 or blink(t),head=(.35*zz,.25*zz,.0),lean=-.15*(2<t<3)); kid(t,head=(.6*zz,0,.4*(1-zz)))
    camera(mix((.05,-5.6,3.85),(.05,-4.9,3.7),t/T),(.05,.8,3.55),42,4,shake=.05*(2<t<2.35),t=t)
def s_alarm(t,T):
    p=t-.3; base(t,door=1,towel=1,film=1,tape=1,alarm=p>0,tent=0); sky(*NIGHT); lights(0,90,0,120,110); alarm.scale=(max(GONE,pop(p,.4))*1.7,)*3
    led.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=14 if (t%1)<.5 else .5
    who((-.72,1.75,Z),2.2 if t<2.2 else .1,(.5,1.5,Z),2.7 if t<2.2 else -.3)
    you.pose(ra=(2.5*(t<1.6)+0,2.3*(t>2.4)*(t<4)),blink=blink(t),head=(-.15*(t<2),0,0)); kid(t,hop=.15*abs(sin(t*9))*(2.4<t<3.4))
    camera(mix((.0,-3.4,3.95),(-.05,-2.5,3.8),t/T),(-.12,2.3,3.42),42,2.8)
def s_tap(t,T):
    base(t,drop=1); sky(*NIGHT); lights(80,0,0,120,130); d=(t%.75)/.75; drop.location=(.75,2.40,1.29-.30*d*d); drop.scale=(.026,.026,.04+.02*d) 
    who((-.02,1.75,.06),pi*.62 if t<2.5 else .3,(1.28,2.25,1.0),.2); you.pose(ra=(2.0*(t<1.3),0),blink=blink(t),head=(0,0,0)); kid(t,head=(.35,0,-.7),peck=.5*(d<.2)*(t>1.5))
    camera(mix((.4,-3.2,1.9),(.6,-2.0,1.7),ramp(t,.2,2.5)),(.6,2.3,1.12),42,2.8)
def s_click(t,T):
    off=t>.12; base(t,door=1,towel=1,film=1,tape=1,tent=1,lan=1,snow=1); sky(*NIGHT); lights(0 if off else 75,0 if off else 80,75,220,40 if off else 150,fc=(.6,.75,1))
    who((-.16,.80,Z+.04),.05,(.40,.68,Z+.08),-.15); you.pose(sit=1,la=(.9,-.4),ra=(.9,-.4),wide=1.25,brow=.3,head=(-.1,0,.25*sin(t*4))); kid(t,wide=1.4)
    camera(mix((-.6,-9.6,3.5),(-.3,-8.4,3.6),t/T),(0,1,3.35),42)
def s_morning(t,T):
    up=ramp(t,1.9,2.6); base(t,door=1,towel=1,film=1,tape=1,tent=1,lan=1,ice=1,snow=0); sky(*DAY); lights(0,8,26,700,150,mc=(1,.86,.66),fc=(.75,.86,1))
    pane_set((.75,.88,1),2.2); who((-.16,.80,Z+.04),.05,(.40,.68,Z+.08),-.15); st=ramp(t,2.6,3.0)
    you.pose(sit=1,la=(.9*(1-st),2.5*st),ra=(.9*(1-st),2.5*st),blink=t<2.5 or blink(t),head=(-.15*st,0,0)); kid(t)
    camera(mix((.2,-5.6,1.6),(0,-4.4,3.55),up),mix((.05,1.4,1.2),(0,1.0,3.4),up),42,4)
def s_egg(t,T):
    on=t>.2; e=t-3.0; base(t,door=1,towel=1,film=1,tape=1,tent=1,lan=1,egg=e>-.0); sky(*DAY); lights(75*on,60*on,20,600,150,mc=(1,.86,.66),fc=(1,.93,.85))
    who((-.55,.25,Z),.25 if t<3 else .75,(.45,.15,Z),-.35); h=.28*sin(min(1,max(0,(t-2.8)/.4))*pi); you.pose(la=(0,2.3*(t<1.2)),ra=(0,2.3*(t<1.2)),hop=.15*abs(sin(t*9))*(t<1),blink=blink(t),wide=1.3 if e>.2 else 1,head=(.2*(e>.2),0,0)); kid(t,hop=h if e<0.2 else .15,flap=1.2*(h>.03)*abs(sin(t*30)))
    egg.location=(.45,.12,Z+.12)
    if e>0.2: kev.root.location=(.72,.3,Z)
    camera(mix((0,-5.6,3.8),(-.02,-4.2,3.45),ramp(t,1.6,T)),mix((0,.8,3.55),(-.02,.3,3.25),ramp(t,1.6,T)),42,4)
def s_kevin(t,T):
    base(t,door=1,towel=1,film=1,tape=1,tent=1,lan=1,egg=1); sky(*DAY); lights(75,60,20,600,150,mc=(1,.86,.66),fc=(1,.93,.85)); egg.location=(.36,-.02,Z+.12)
    who((-.42,.1,Z),.5,(.62,.12,Z),-.6 if t<.75 else .1); you.pose(wide=1.4,brow=.5,head=(.05,.18*ramp(t,.3,.7),0)); kev.pose(head=(0,0,-.3 if t<.75 else 0),wide=1.2)
    camera(mix((.06,-4.1,3.4),(.06,-3.4,3.35),ramp(t,0,.9)),(.06,.1,3.2),42,4)
def pane_set(c,e):
    b=pane.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=e
SH={k[2:]:v for k,v in list(globals().items()) if k.startswith('s_')}
# ---------- render settings
r=S.render; r.engine='CYCLES'; cy=S.cycles; cy.device='CPU'; cy.use_denoising=True; cy.denoising_quality='FAST'; cy.denoising_prefilter='FAST'
cy.use_light_tree=False; cy.max_bounces=4; cy.diffuse_bounces=2; cy.glossy_bounces=1; cy.transmission_bounces=2; cy.transparent_max_bounces=6; cy.caustics_reflective=False; cy.caustics_refractive=False; cy.sample_clamp_indirect=3
r.use_persistent_data=True; r.resolution_x=540; r.resolution_y=960; r.image_settings.file_format='PNG'
S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast' ; S.view_settings.exposure=.35
if __name__=='__main__':
    OUT=os.environ.get('OUT',os.path.expanduser('~/work/out')); tim=[(n,d) for n,d,_ in json.load(open(OUT+'/timing.json'))]
    mode=sys.argv[1]; names=sys.argv[2:]
    if mode=='still':
        cy.samples=10; r.resolution_percentage=int(os.environ.get('PCT','60'))
        for spec in names:
            n,_,fr=spec.partition(':'); T=dict(tim)[n]+.12
            for q in (fr or '.5,').split(','):
                if not q: continue
                pane_set((.10,.20,.45),1.2); t0=time.time(); SH[n](float(q)*T,T); r.filepath=f'{OUT}/st_{n}_{q}.png'; bpy.ops.render.render(write_still=True); print('ST',n,q,round(time.time()-t0,1),flush=True)
    else:
        cy.samples=int(os.environ.get('SPP','14'))
        for n,d in tim:
            if names and n not in names: continue
            N=round((d+.12)*FPS); pane_set((.10,.20,.45),1.2); os.makedirs(f'{OUT}/f/{n}',exist_ok=True); t0=time.time()
            for f in range(N):
                p=f'{OUT}/f/{n}/{f:04d}.png'
                if os.path.exists(p): continue
                SH[n](f/FPS,N/FPS); r.filepath=p; bpy.ops.render.render(write_still=True)
            print('SHOT',n,N,round(time.time()-t0),flush=True)
