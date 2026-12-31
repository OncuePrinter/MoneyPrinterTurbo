"""Episode 4: quicksand."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H,'..','kit')]
from stage import *
sand=mat('sand',(.90,.76,.50),.95,bump=.6,scale=7); mudm=mat('mud',(.62,.47,.28),.35,bump=.5,scale=4); palm=mat('palm',(.20,.55,.30),.7,bump=.3); trunk=mat('trunk',(.56,.38,.22),.9,bump=.7,scale=10); rockm=mat('rock',(.52,.50,.50),.9,bump=.6,scale=4)
# ground is a ring so the pool can be lower than the sand
beach=empty(); PX,PY,PR=0,0,1.75; N=40; vs=[]
for rr,z in((PR,0),(PR+.25,.06),(5,.12),(26,.2)):
    for i in range(N): a=2*pi*i/N; wob=1+.05*sin(a*3)+.04*sin(a*5+1); vs.append((rr*wob*cos(a),rr*wob*sin(a),z))
g=poly(vs,[(k*N+i,k*N+(i+1)%N,(k+1)*N+(i+1)%N,(k+1)*N+i) for k in range(3) for i in range(N)],sand,beach)
for q in g.data.polygons: q.use_smooth=True
pool=empty(); cyl((0,0,-1.0),PR+.55,2,mudm,pool,bev=0,v=48)
hole=[torus((0,0,.0),1,.035,mat('mudl',(.74,.58,.37),.4,bump=0)) for _ in range(6)]
def mkpalm(x,y,h,l):
    e=empty((x,y,0)); 
    for i in range(8): u=i/7; cyl((l*u*u,0,h*u),.15-.06*u,h/7+.08,trunk,e,rot=(0,l*u*.7/h*2,0),bev=0)
    for i in range(8):
        a=i*pi/4; f=empty((l,0,h),e); f.rotation_euler=(0,0,a)
        for j in range(4): ball((.28+.33*j,0,.10-.10*j*j*.55),(.24,.15-.02*j,.035),palm,f,rot=(0,.2+.28*j,0))
    for a in(0,2.1,4.2): ball((l+.13*cos(a),.13*sin(a),h-.14),.1,dwood,e)
palms=[mkpalm(-3.0,3.4,4.2,.7),mkpalm(3.2,4.6,5.0,-.8),mkpalm(4.8,3.0,3.6,.5),mkpalm(-5,6,4.6,.4)]
for x,y,s in((-2.5,1.6,.45),(2.7,2.2,.55),(3.2,1.7,.3),(-3.4,-.3,.3)): ball((x,y,.1),(s,s*.8,s*.6),rockm)
sign=empty((-1.15,2.1,0)); cyl((0,0,.6),.05,1.3,wood,sign); box((0,-.06,1.2),(1.0,.06,.5),wood,sign); bpy.ops.object.text_add(location=(0,-.10,1.2),rotation=(pi/2,0,0)); tx=C.object; tx.data.body='QUICKSAND'; tx.data.align_x='CENTER'; tx.data.align_y='CENTER'; tx.data.size=.155; tx.data.extrude=.005; tx.data.materials.append(redm); tx.parent=sign
sea=water('sea',(.10,.50,.62),-30,30,7,60,alpha=1); tide=water('tide',(.22,.60,.68),-12,12,-12,12,alpha=.72)
car=make_car(); rope=cyl((0,0,0),.03,6,trim,None,bev=0)
bag=empty(); ball((0,0,.28),(.27,.18,.32),mat('bagp',(.75,.25,.30),.7,bump=.3),bag); box((0,-.16,.18),(.3,.1,.2),mat('bagq',(.90,.45,.35),.7),bag)
tub=empty(); por=mat('por',(.97,.97,.98),.15,bump=0); torus((0,0,.30),.95,.10,por,tub).scale=(1.25,.72,1)
duck=empty(); dm=mat('duck',(1,.82,.12),.3,bump=0); ball((0,0,.1),(.15,.2,.12),dm,duck); ball((0,-.12,.26),.1,dm,duck); cyl((0,-.23,.25),.035,.07,mat('beak',(0,0,0)),duck,rot=(pi/2,0,0),r2=.01,bev=0)
bub=[ball((0,0,0),.07,mat('mudl',(0,0,0))) for _ in range(6)]
puddle=empty(); cyl((0,0,.13),.36,.03,mat('pud',(.30,.55,.72),.05,bump=0),puddle).scale=(1.2,.8,1)
bun=empty(); 
ALL+=[*hole,tide,car,rope,bag,tub,duck,*bub,puddle]
def day(): sky((.30,.58,.95),.80); lights(520,120,230,kc=(1,.93,.78))
def ring_(t,i,x,y,s): u=(t*.6+i/3)%1; o=hole[i]; show(o); o.location=(x,y,.015); o.scale=(s*(.7+.7*u),s*(.7+.7*u),.7*(1-u)+.05)
def stuck(t,d=.62,kd=.22,x=-.45,k=(.6,-.1)): who((x,0,-d),.1,(k[0],k[1],-kd),-.15); [ring_(t,i,x,0,.40) for i in range(3)]; [ring_(t,i+3-3,x,0,.40) for i in range(3)]; [ (show(hole[i+3]),setattr(hole[i+3],'location',(k[0],k[1],.015)),setattr(hole[i+3],'scale',(.26*(.7+.7*((t*.6+i/3)%1)),)*2+(.4,))) for i in range(3)]
def s_step(t,T):
    b=cue('step',1); day(); u=smooth(t/T); stuck(t,.05+.35*u,.02+.12*u); panic(t,hop=0); you.pose(la=(0,2.2+.4*sin(t*15)),ra=(0,2.2-.4*sin(t*15)),wide=1.4,brow=.45,head=(.3*(t>b),0,.3*(t<b)),blink=False)
    cams(t,[(0,(.05,-4.6,1.5),(.05,-3.9,1.3),(.05,0,.72),42,5),(b,(.2,-6.6,2.7),(.15,-5.8,2.4),(0,.2,.6),42,0)])
def s_sink(t,T):
    n,b=cue('sink',1),cue('sink',2); day()
    if t<n: u=t/n; stuck(t,.4+.85*u,.14+.42*u); you.pose(la=(0,2.8),ra=(0,2.8),wide=1.5,brow=.5,head=(-.3,0,0),blink=False)
    else: q=min(1,(t-n)/.3); stuck(t,1.25-.65*pop(q*.35),.56-.36*q); you.pose(la=(0,1.3*(t<b)+.7*(t>=b)),ra=(0,1.3*(t<b)+.7*(t>=b)),wide=1.2,head=(.35*(t>b),0,0),blink=blink(t))
    panic(t,hop=0,flap=1.3*abs(sin(t*26))*(t<b)); cams(t,[(0,(.05,-4.0,1.7),(.05,-3.4,1.5),(.05,0,.45),42,5),(n,(.05,-4.4,1.3),(.05,-3.6,1.1),(.05,0,.42),42,5)])
def s_float(t,T):
    day(); a=.06*sin(t*4); stuck(t,.55+a,.10-a); show(duck); duck.location=(.12,-1.05,-.03+.03*sin(t*5)); duck.rotation_euler=(0,.1*sin(t*4),.4); you.pose(la=(0,1.4+.2*sin(t*4)),ra=(0,1.4-.2*sin(t*4)),wide=1.1,brow=.1,blink=blink(t)); kid(t,wide=1.2,flap=.8)
    b=cue('float',1); cams(t,[(0,(.05,-4.9,1.5),(.05,-4.3,1.35),(.05,-.1,.45),42,0),(b,(.15,-3.4,1.0),(.15,-2.9,.9),(.10,-.3,.28),42,5)])
def s_car(t,T):
    b=cue('car',1); day(); y_=.10*abs(sin(t*9)) if t<b else 0; stuck(t,.58-y_,.2); you.pose(la=(1.3,.2),ra=(1.3,.2),lean=.25*(sin(t*9)) if t<b else -.1,brow=-.4 if t<b else .5,wide=1 if t<b else 1.5,head=(.3 if t<b else -.55,0,0)); panic(t,hop=0,head=(-.5*(t>b),0,0))
    if t>=b-.05: q=t-b; z=1.75+max(0,1-q/.22)*3+.05*sin(t*6); show(car); car.location=(.1,.25,z); car.rotation_euler=(.06*sin(t*3),.09*sin(t*2.6),.35); show(rope); rope.location=(.05,.25,z+4.2)
    cams(t,[(0,(.05,-3.9,1.3),(.05,-3.4,1.2),(-.05,0,.50),42,5),(b,(.1,-8.0,1.7),(.1,-7.0,1.6),(.05,0,1.45),42,0)])
def s_tide(t,T):
    b=cue('tide',1); day(); stuck(t,.6,.2); you.pose(head=(0,0,2.2*0+.5*sin(t*3)) if t<b else (-.2,0,0),la=(0,2.5*(t>b)),ra=(0,2.5*(t>b)),wide=1.4,brow=.45,blink=False); panic(t,hop=0)
    if t>b-.3: u=(t-b+.3)/(T-b+.3); show(tide); level(tide,-.05+.33*u,t)
    [show(h,0) for h in hole if t>b]; cams(t,[(0,(.05,-4.9,2.0),(.05,-4.5,1.9),(.05,.2,.65),42,0),(b,(-.1,-3.9,1.1),(-.05,-3.2,.95),(.05,0,.45),42,5)])
def back(t,u,d=.6): 
    who((-.35,.25*u,-d*(1-u)-.02*u),.0,(.85,-.25,-.18),-.6); you.root.rotation_euler=(-1.12*u,0,.25*u)
def s_lean(t,T):
    b,c=cue('lean',1),cue('lean',1,.42); day(); u=smooth((t-c)/.5); back(t,u); q=t-b; show(bag); bag.location=(.55+.15*min(1,q/.4),.85,.12+max(0,.5*(1-(q/.4)**2)) if q>0 else .6); bag.rotation_euler=(0,.9*min(1,max(0,q)/.4),.3)
    if t<b: bag.location=(-.35,.33,.45); bag.rotation_euler=(0,0,pi)
    [ring_(t,i,-.35,.1,.45) for i in range(3)]; you.pose(la=(0,1.5*u+.3),ra=(0,1.5*u+.3),wide=1.1,head=(.45*u,0,0),blink=blink(t)); kid(t,wide=1.3)
    if u>.6: show(duck); duck.location=(.35,-.95,-.03); duck.rotation_euler=(0,.1*sin(t*4),.5)
    cams(t,[(0,(.1,-4.6,1.8),(.1,-4.2,1.7),(.1,0,.55),42,5),(c,(.1,-4.4,2.4),(.1,-3.8,2.2),(.05,.1,.25),42,5)])
def s_wiggle(t,T):
    b=cue('wiggle',1); day(); back(t,1); l=you.legs; you.root.location.z=-.02+.16*smooth((t-b)/2); you.pose(la=(0,1.8),ra=(0,1.8),wide=1.05,head=(.45,0,.05*sin(t*8)),blink=blink(t)); you.legs.rotation_euler=(.25*sin(t*7),0,.18*sin(t*5)); kid(t,wide=1.3)
    [ring_(t,i,-.35,-.35,.5) for i in range(3)]
    for i,o in enumerate(bub): u=(t*1.3+i*.29)%1; show(o,t>b*.4); o.location=(-.35+.42*sin(i*2.3),-.55+.3*cos(i*1.7),-.02+.03*u); o.scale=(.09*u+.01,)*3
    cams(t,[(0,(.25,-4.0,2.3),(.2,-3.5,2.1),(-.05,-.1,.2),42,5),(b,(-.6,-3.4,1.5),(-.55,-3.0,1.4),(-.25,-.2,.18),42,5)])
def s_roll(t,T):
    b=cue('roll',1); day(); 
    if t<b: u=t/b; who((-.4+2.4*u,-.5-1.0*u,.36),0,(.95+1.6*u,-1.9-.2*u,.10),-1.2); you.root.rotation_euler=(0,pi/2,0); you.root.rotation_euler=(-pi/2,2*pi*1.5*u,pi/2*0); you.pose(la=(0,-.1),ra=(0,-.1)); panic(t,hop=.1*abs(sin(t*13)))
    else: who((1.9,-1.9,.10),-.25,(2.75,-2.1,.10),-.4); j=.3*abs(sin(t*9)); you.pose(la=(0,2.6),ra=(0,2.6),wide=1.2,hop=j,blink=blink(t)); panic(t,hop=.25*abs(sin(t*9+1)))
    cams(t,[(0,(1.0,-6.6,2.5),(1.1,-6.2,2.4),(.9,-1.0,.5),42,0),(b,(2.3,-6.3,1.4),(2.3,-5.7,1.3),(2.3,-1.9,.85),42,5)])
def s_end(t,T):
    b=cue('end',1); day(); show(puddle); puddle.location=(2.9,-2.2,0); who((2.05,-1.9,.10),.75,(2.9,-2.2,.12),-.2); panic(t,hop=0,flap=1.45*abs(sin(t*24))); you.pose(la=(0,0),ra=(0,.0),brow=-.35 if t>b else .4,wide=1.1,head=(.25,0,.1),blink=blink(t) or 1.0<t-b<1.15); 
    cams(t,[(0,(2.4,-5.4,1.2),(2.4,-5.1,1.15),(2.4,-2.0,.75),42,5),(b,(2.75,-4.8,1.0),(2.75,-4.4,.9),(2.72,-2.1,.48),42,5)])
if __name__=='__main__': run(globals())
