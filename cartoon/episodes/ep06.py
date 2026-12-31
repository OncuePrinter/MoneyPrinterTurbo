"""Episode 6: sinking car. Cutaway car: we look through the open near side."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H,'..','kit')]
from stage import *
lake=water('lake',(.09,.36,.46),-30,30,-16,40,alpha=.80); grass=mat('grass',(.32,.55,.27),.95,bump=.6,scale=6); paint=mat('carm',(.95,.72,.12),.3); seat=mat('seat',(.30,.32,.42),.8,bump=.3); gl=mat('glass',(.55,.80,.92),.05,alpha=.30,bump=0); inn=mat('cin',(.42,.45,.52),.7)
far=empty(); 
for i in range(9): x=-14+3.5*i; ball((x,20,-.2),(3.4,2.4,random.uniform(1.0,1.9)),grass,far); 
for i in range(12): p=pine((-13+2.4*i+random.uniform(-.6,.6),17.5+random.uniform(-1,1),.7),random.uniform(1.1,1.7)); p.parent=far
road=box((-9.5,6,.35),(9,2.4,.5),mat('road',(.32,.33,.36),.9),far); 
# big cutaway car, nose to the left (-X)
car=empty(); 
box((0,0,.12),(4.5,1.9,.24),paint,car,bev=.1); box((0,.90,.62),(4.5,.12,.9),paint,car,bev=.05); box((-1.95,0,.60),(.95,1.86,.82),paint,car,bev=.22); box((1.95,0,.60),(.70,1.86,.82),paint,car,bev=.2); box((.15,-.92,.32),(3.4,.10,.40),paint,car,bev=.05)
box((.15,0,2.30),(2.75,1.86,.14),paint,car,bev=.07)
for x in(-1.28,.18,1.55): cyl((x,.88,1.68),.055,1.25,paint,car,bev=0)
for x in(-1.28,1.55): cyl((x,-.88,1.68),.05,1.25,paint,car,bev=0)
wshield=box((-1.36,0,1.66),(.04,1.7,1.12),gl,car,bev=0); rear=box((1.60,0,1.66),(.04,1.7,1.12),gl,car,bev=0)
winF=box((-.55,.88,1.66),(1.40,.04,1.14),gl,car,bev=0); winR=box((.86,.88,1.66),(1.30,.04,1.14),gl,car,bev=0)
for x in(-.35,.95): box((x,.1,.46),(.75,1.4,.26),seat,car,bev=.08); box((x+.42,.1,.98),(.20,1.4,.95),seat,car,bev=.08)
box((-1.25,0,.95),(.35,1.7,.35),inn,car,bev=.08); wheel=torus((-.98,.0,1.12),.24,.035,dark,car,rot=(0,pi/2-.4,0)); cyl((-1.1,0,1.05),.03,.3,dark,car,rot=(0,pi/2-.4,0),bev=0)
handle=box((.45,.80,.95),(.24,.05,.08),steel,car); swd=box((.75,.80,.95),(.12,.06,.12),redm,car)
for x in(-1.55,1.5): cyl((x,-.96,.12),.36,.2,dark,car,rot=(pi/2,0,0)); cyl((x,-1.07,.12),.17,.05,trim,car,rot=(pi/2,0,0))
lampb=ball((-2.42,-.55,.62),(.06,.17,.14),mat('lamp',(1,.95,.7),.3,emit=5,bump=0),car); box((-2.45,0,.32),(.1,1.8,.14),steel,car)
belts=[]; bm=mat('belt',(.16,.17,.22),.7)
for x,z,l,s in((.80,.98,.85,.09),(-.44,.80,.5,.07)): e=empty((x,-.32,z),car); box((0,0,0),(s,.05,l),bm,e,rot=(0,.75,0),bev=.01); box((-.02,-.02,-l*.38),(.52*l/.85,.05,s),bm,e,bev=.01); belts.append(e)
buckle=box((1.12,-.36,.66),(.12,.06,.16),redm,car); fill=box((.12,-.02,0),(2.85,1.72,1),mat('inw',(.16,.48,.56),.06,bump=.35,scale=3,alpha=.60),car,bev=0)
bub=[ball((0,0,0),.07,mat('bub',(.9,.98,1),.1,alpha=.55,emit=.4,bump=0)) for _ in range(14)]; shard=[poly([(-.06,0,-.05),(.07,0,-.03),(0,0,.09)],[(0,1,2)],mat('shard',(.75,.95,1),.05,emit=.5,bump=0),solid=.01) for _ in range(24)]
hammer=empty(); cyl((0,0,0),.03,.42,redm,hammer); cyl((0,0,.2),.045,.26,steel,hammer,rot=(pi/2,0,0))
phone=empty(); box((0,0,0),(.17,.04,.30),dark,phone); box((0,-.025,0),(.145,.01,.26),mat('scr',(.3,.8,.45),.4,emit=2.5,bump=0),phone,bev=0)
shore=empty(); box((0,3,-.55),(14,8,1.2),grass,shore,bev=.3); [setattr(pine((x,y,.05),k),'parent',shore) for x,y,k in((-2.6,3.0,1.2),(2.7,3.6,1.5),(.4,5.2,1.7),(-4.6,4,1.5))]
wheel2=empty(); torus((0,0,0),.21,.035,dark,wheel2); [cyl((.10*cos(a),.10*sin(a),0),.02,.20,dark,wheel2,rot=(0,pi/2,a),bev=0) for a in(0,2.1,4.2)]
rings=[torus((0,0,0),1,.03,mat('foam',(.85,.97,1),.5,emit=.3,bump=0)) for _ in range(4)]
ALL+=[lake,far,car,fill,*bub,*shard,hammer,phone,shore,wheel2,*rings]
def day(): sky((.38,.58,.82),.85); lights(560,260,240)
SK=0
def carpos(t,z,tilt=.10): car.location=(0,0,z+.03*sin(t*2.4)); car.rotation_euler=(.02*sin(t*1.7),-tilt+.015*sin(t*2.1),0)
def inside(t,z=-.75,tilt=.09,wat=.25,win=0,belt=1,h=1,k=1,drv=1):
    """z car depth; wat = water height inside; win 0..1 opened"""
    day(); show(lake); show(far); show(car); carpos(t,z,tilt); level(lake,.05,t); show(fill,wat>.02); fill.scale=(1,1,max(.02,wat)); fill.location.z=.24+wat/2
    for o in(winF,winR): o.location.z=1.66-1.12*win; o.hide_render=win>.97
    for e in belts: show(e,belt)
    buckle.hide_render=False
    if h: you.root.parent=car; who((.80,.04,.48),.15); you.root.scale=(.86,)*3
    if k: kev.root.parent=car; who(None,0,(-.40,-.02,.60),-.35); wheel.rotation_euler=(.5*sin(t*8),pi/2-.4,0)
def free():
    you.root.parent=None; kev.root.parent=None; show(you.root); show(kev.root); bpy.context.view_layer.update()
def bubbles(t,a=1,x0=-2.4,x1=2.4,y=-1.15):
    for i,o in enumerate(bub): u=(t*1.1+i*.173)%1; show(o); o.location=(x0+(x1-x0)*((i*.37)%1),y,-.9+1.0*u); o.scale=(.04+.06*u,)*3
def s_sink(t,T):
    b,c=cue('sink',1),cue('sink',2); inside(t,-.12-.28*t/T,.12,.05+.1*t/T); bubbles(t); you.pose(sit=1,la=(0,2.2),ra=(0,2.2),wide=1.4,brow=.45,head=(0,0,.55*(t<b)-.5*(t>c))); panic(t,hop=.05*abs(sin(t*13)))
    cams(t,[(0,(-.1,-5.6,1.3),(0,-5.1,1.2),(.15,0,1.05),42,0),(b,(-1.2,-11.5,3.2),(-.8,-10.2,2.8),(0,0,.75),42,0),(c,(.05,-5.0,1.2),(.1,-4.4,1.15),(.2,0,1.02),42,0)])
def s_door(t,T):
    b=cue('door',1); inside(t,-.42,.09,.18); bubbles(t); you.root.rotation_euler.z=2.2 if t>.25 else .6; push=.12*abs(sin(t*10)); you.pose(sit=1,la=(1.4,.1),ra=(1.4,.1),lean=push,brow=-.4,wide=1.1); you.root.location.y=.12+push*.4; panic(t,hop=0)
    cams(t,[(0,(.2,-4.9,1.6),(.3,-4.3,1.5),(.35,0,1.02),42,0),(b,(.6,-10.0,2.6),(.4,-8.8,2.3),(.05,0,.95),42,0)])
def s_phone(t,T):
    b=cue('phone',1); inside(t,-.46,.09,.22); show(phone); f=t>b+.15; q=t-b-.15; you.pose(sit=1,ra=(1.5,.0) if not f else (0,1.3),la=(.4,.2),head=(.1,0,.15) if not f else (0,0,-.4),wide=1.2,brow=.4)
    m=car.matrix_basis@Vector((1.10,-.45,1.12)); phone.location=m if not f else (m[0]-1.6*q,m[1]-.7*q,m[2]+1.2*q-3.2*q*q); phone.rotation_euler=(-.1,8*q*f,.2); panic(t,hop=0)
    cams(t,[(0,(.3,-4.3,1.5),(.3,-3.9,1.4),(.30,0,.98),42,0)])
def s_belt(t,T):
    b=cue('belt',1); c=b+.35; inside(t,-.50,.09,.26,belt=1); q=t-c
    for i,e in enumerate(belts): e.location.z=(.98,.80)[i]+(4*q if q>0 else 0); e.rotation_euler=(0,4*q if q>0 else 0,0); show(e,q<.5)
    you.pose(sit=1,la=(1.1 if q<0 else 0,-.2 if q<0 else 2.3),ra=(.3 if q<0 else 0,.0 if q<0 else 2.3),head=(.3*(q<0),0,0),wide=1.2,blink=blink(t)); kid(t,wide=1.5,hop=.12*abs(sin(t*12))*(q>0),flap=1.2*abs(sin(t*22))*(q>0))
    cams(t,[(0,(.4,-3.9,1.5),(.4,-3.4,1.4),(.45,0,.92),42,0),(c,(.1,-5.0,1.4),(.1,-4.6,1.5),(.15,0,1.0),42,0)])
def s_window(t,T):
    b=cue('window',1); w=smooth((t-b-.05)/.9); inside(t,-.54,.09,.30,win=w,belt=0); you.root.rotation_euler.z=2.3 if b-.1<t<b+1 else .5; you.pose(sit=1,la=(1.2,.0),ra=(.4,.2) ,wide=1.25,brow=.35,head=(0,0,.3*sin(t*6))); panic(t,hop=.06*abs(sin(t*13)))
    cams(t,[(0,(-.1,-4.8,1.3),(-.1,-4.4,1.4),(.15,0,.95),42,0),(b,(.1,-4.6,1.8),(.2,-4.0,1.65),(.35,.6,1.0),42,0)])
def s_smash(t,T):
    b,c=cue('smash',1),cue('smash',2); hit=b+.55; done=t>=hit; inside(t,-.57,.09,.33,belt=0); winR.hide_render=done; show(hammer); you.root.rotation_euler.z=2.35 if t<c else .5; sw=sin(min(1,max(0,(t-b+.05)/.6))*pi)
    you.pose(sit=1,ra=(1.2+1.5*sw,.0) if t<c else (0,1.2),la=(.4,.3),brow=-.4,wide=1.1,head=(0,0,.45*sin(t*11)*(t>c))); m=car.matrix_basis@(Vector((.62,.52,1.42+.45*sw)) if t<c else Vector((1.18,-.42,1.25))); hammer.location=m; hammer.rotation_euler=(.5-1.0*sw,0,0); panic(t,hop=0)
    if done and t<hit+1.0:
        q=t-hit
        for i,o in enumerate(shard): a=i*2.4; show(o); o.location=car.matrix_basis@Vector((.86+.55*cos(a)*(i%4)/3+q*cos(a)*.9,.80-q*(1.0+.3*(i%3)),1.6+.45*sin(a)*(i%5)/4+q*1.2*sin(a)-2.5*q*q)); o.rotation_euler=(9*q+i,7*q,i)
    cams(t,[(0,(-.1,-4.7,1.3),(.1,-4.3,1.5),(.25,0,.95),42,0),(b,(.4,-3.9,1.7),(.35,-3.5,1.6),(.55,.6,.98),42,0),(c,(.3,-4.4,1.4),(.35,-4.0,1.35),(.45,0,.95),42,0)])
def s_out(t,T):
    b,c=cue('out',1),cue('out',2); inside(t,-.60,.09,.36,win=1,belt=0); u=smooth((t-b)/.6); v=smooth((t-c)/.55); free_k=mix((-.40,-.02,.60),(-.55,1.9,.75),u); kev.root.location=(free_k[0],free_k[1],free_k[2]+.75*sin(pi*u)); kev.z0=kev.root.location.z; kev.root.rotation_euler=(0,0,-.25+3*u); panic(t,hop=0)
    if v>0: p=mix((.80,.04,.48),(.75,1.8,.35),v); you.root.location=(p[0],p[1],p[2]+.55*sin(pi*v)); you.z0=you.root.location.z; you.root.rotation_euler=(0,0,.55+2.4*v)
    you.pose(sit=1-v,la=(1.6*(t<c),.2),ra=(1.6*(t<c),1.8*(t>c)),wide=1.2,brow=.3)
    cams(t,[(0,(.2,-5.0,1.9),(.1,-4.6,2.0),(.1,.5,1.0),42,0),(b,(.1,-5.4,2.2),(.1,-5.4,2.4),(.1,.8,1.05),42,0)])
def s_swim(t,T):
    b=cue('swim',1); free(); day(); show(lake); show(far); show(car); [show(e,0) for e in belts]; car.location=(2.1,4.2,-1.55-.5*t/T); car.rotation_euler=(0,-.25,.3); level(lake,0,t); a=t*7
    who((-.42,-.2,-.62+.06*sin(a)),.1,(.55,-.3,-.16+.05*sin(a+1)),-.1); you.pose(la=(1.4+.9*sin(a),.3),ra=(1.4-.9*sin(a),.3),head=(-.15,0,0),wide=1.2,blink=blink(t)); panic(t,hop=0,flap=1.3*abs(sin(t*18)))
    for i,o in enumerate(rings): u=(t*.9+i*.25)%1; show(o); o.location=((-.42,.55)[i%2],-.25,.02); o.scale=(.35+.6*u,.35+.6*u,.6*(1-u))
    if t>=b: you.pose(la=(0,2.7),ra=(0,2.7+.3*sin(t*14)),head=(-.2,0,0),wide=1.4)
    cams(t,[(0,(.1,-5.2,1.5),(.1,-4.8,1.4),(.1,0,.35),42,0),(b,(.05,-3.7,1.0),(.05,-3.3,.95),(.05,-.2,.36),42,5)])
def s_end(t,T):
    b,c,d=(cue('end',i) for i in(1,2,3)); free(); day(); show(shore); show(lake); show(far); level(lake,-.15,t); far.location=(0,6,0); w=t>=c
    who((-.45,.5,.05),.15 if t<b else .75,(.5,.35,.05),-.2); j=.22*abs(sin(t*9))*(t<b); you.pose(la=(0,2.6*(t<b)),ra=(0,2.6*(t<b)),hop=j,brow=-.4*(t>d) or .3*(t>b),wide=1.25,head=(.15*(t>c),0,.3*sin(t*5)*(b<t<c)),blink=blink(t)); 
    if t<b: panic(t,hop=.25*abs(sin(t*9+1)),wide=1.3)
    else: kid(t,wide=1.8 if w else 1.2,head=(0,0,0) if w else (0,0,1.0))
    if w: show(wheel2); wheel2.location=(.5,-.02,.27); wheel2.rotation_euler=(pi/2-.15,0,.3*sin(t*6)-.2)
    cams(t,[(0,(.05,-5.0,1.4),(.05,-4.6,1.3),(.03,.4,.75),42,5),(c,(.35,-3.3,.95),(.38,-2.9,.9),(.33,.3,.62),42,5)])
if __name__=='__main__': run(globals())
