"""Episode 23: your house is flooding."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H,'..','kit')]
from stage import *; from extras import *
import stage
rg=random.Random(23); cos=math.cos
wm=mat('fw',(.30,.40,.38),.06,bump=.55,scale=1.9,alpha=.84); foam=mat('foam',(.86,.90,.88),.8,emit=.12,bump=.4)
def wbox(x0,x1,y0,y1): return box(((x0+x1)/2,(y0+y1)/2,-1),(x1-x0,y1-y0,2),wm,bev=0)
# ---- living room
R_=empty(); wall=mat('wl',(.93,.78,.52),.85); skirt=mat('sk',(.97,.94,.88),.6); box((0,1,-.05),(7,6,.1),mat('fl',(.62,.40,.25),.5),R_,bev=0); box((0,2.25,3.1),(7,.1,6.3),wall,R_,bev=0); box((-2.6,.6,3.1),(.1,3.4,6.3),mat('wl2',(.84,.66,.44),.85),R_,bev=0); box((0,2.17,.12),(7,.05,.24),skirt,R_,bev=0)
door=empty((-1.75,2.18,0),R_); box((0,0,1.05),(1.02,.07,2.15),skirt,door); box((0,-.04,1.02),(.86,.06,2.02),mat('dr',(.20,.45,.50),.5),door); ball((.32,-.10,.98),.055,brass,door)
win=empty((-.15,2.18,1.75),R_); box((0,0,0),(1.25,.07,1.05),skirt,win); box((0,-.03,0),(1.08,.05,.88),mat('sky_',(.22,.33,.45),.2,emit=.6,bump=0),win,bev=0); box((0,-.06,0),(.05,.04,.9),skirt,win,bev=0); box((0,-.06,0),(1.1,.04,.05),skirt,win,bev=0)
pic=empty((1.35,2.17,1.95),R_); box((0,0,0),(.62,.05,.52),dwood,pic); box((0,-.03,0),(.52,.03,.42),mat('pc',(.55,.80,.90),.7),pic,bev=0); ball((0,-.05,-.02),(.10,.02,.12),white,pic); ball((0,-.06,.09),(.055,.02,.06),white,pic); ball((0,-.075,.15),(.03,.015,.03),redm,pic)
plug=empty((.62,2.17,1.02),R_); box((0,0,0),(.24,.04,.30),skirt,plug); [box((s*.045,-.025,.0),(.025,.02,.07),dark,plug,bev=0) for s in(-1,1)]
lampb=empty((1.95,1.6,0)); cyl((0,0,.8),.035,1.6,brass,lampb); cyl((0,0,1.72),.34,.42,mat('shd',(1,.80,.45),.6,emit=1.6,bump=.1),lampb,r2=.20)
sofa=empty(); sm=mat('sofa',(.28,.48,.66),.95,bump=.5,scale=20); box((0,0,.25),(1.9,.8,.34),sm,sofa,bev=.12); box((0,.34,.62),(1.9,.24,.75),sm,sofa,bev=.12); [box((s*.95,0,.42),(.24,.8,.55),sm,sofa,bev=.11) for s in(-1,1)]
wr=wbox(-2.55,3.5,-9,2.2); jets=[ball((0,0,0),.05,mat('jet',(.62,.78,.80),.2,emit=.2,bump=0)) for _ in range(40)]; fl=[ball((0,0,0),(.05+.05*rg.random(),.04,.012),foam) for _ in range(26)]
book=[box((0,0,0),(.26,.18,.05),mat('bk%d'%i,c,.7),bev=.01) for i,c in enumerate(((.8,.25,.2),(.25,.55,.35),(.9,.7,.2)))]; duck=empty(); dm=mat('duck',(1,.80,.12),.35,bump=0); ball((0,0,.07),(.14,.10,.09),dm,duck); ball((-.09,0,.19),.07,dm,duck); cyl((-.17,0,.18),.025,.06,mat('beak',(0,0,0)),duck,rot=(0,-pi/2,0),r2=.01,bev=0); [ball((-.135,y,.21),.012,dark,duck) for y in(-.035,.035)]
# toaster and raft
toast=empty(); chrome=mat('chr',(.86,.88,.92),.12,metal=.85,bump=0); box((0,0,.13),(.38,.22,.26),chrome,toast,bev=.07); box((0,0,.02),(.40,.24,.05),dark,toast,bev=.02); box((.205,0,.17),(.03,.06,.05),dark,toast,bev=.01); bread=[box((0,y,.24),(.24,.045,.16),mat('brd_',(.86,.62,.32),.9,bump=.4),toast,bev=.03) for y in(-.05,.05)]
cord=empty(); cordm=[ball((0,0,0),.022,dark,cord) for _ in range(12)]; pl=box((0,0,0),(.09,.10,.07),dark,cord,bev=.02)
raft=box((0,0,0),(.80,.62,.16),mat('cush',(.88,.35,.30),.95,bump=.5,scale=20),bev=.07)
bolts=[bolt((0,0,0),(1.1,0,0),6,.16,.022,i,0) for i in range(5)]
# ---- street in the flood
O_=empty(); wo=wbox(-30,30,-14,40); bh=mat('bh',(.70,.34,.28),.8); box((.1,3.6,1.7),(4.4,3,3.6),bh,O_,bev=.05); poly([(-2.5,1.9,3.45),(2.7,1.9,3.45),(2.7,5.4,3.45),(-2.5,5.4,3.45),(-2.5,3.6,5.0),(2.7,3.6,5.0)],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5)],mat('rf',(.30,.34,.44),.8),O_)
box((-.9,2.06,1.15),(1.0,.1,2.3),skirt,O_); box((-.9,2.02,1.1),(.8,.08,2.1),mat('inr',(1,.72,.35),.6,emit=.9,bump=0),O_,bev=0); [box((1.1,2.06,z),(1.0,.08,.85),skirt,O_) for z in(1.5,)]; box((1.1,2.02,1.5),(.84,.06,.70),mat('wn',(1,.80,.45),.3,emit=1.1,bump=0),O_,bev=0)
for x,y,k in((-5.2,7,1.0),(5.6,6,1.1),(-9,14,1.3),(9,15,1.2),(2,18,1.1)): bigtree((x,y,-.4),k).parent=O_
post=empty((1.28,-.75,0),O_); cyl((0,0,1.2),.07,2.9,steel,post); box((0,-.02,2.3),(.62,.06,.62),mat('sgn',(1,.78,.10),.4),post,rot=(0,pi/4,0)); box((0,-.06,2.36),(.07,.03,.26),dark,post,bev=.01); ball((0,-.06,2.14),(.045,.02,.045),dark,post)
bin_=empty(); cyl((0,0,.25),.24,.6,mat('bin',(.25,.52,.40),.5),bin_,r2=.28); cyl((0,0,.57),.30,.06,mat('bin',(0,0,0)),bin_); rain=[cyl((0,0,0),.007,.34,mat('rn',(.80,.90,1),.3,emit=.5,bump=0,alpha=.55),bev=0,v=5) for _ in range(130)]; RP=[(rg.uniform(-4,4),rg.uniform(-3.5,5),rg.random()) for _ in rain]
# ---- stairs
T_=empty(); [box((-.9+.42*i,.55,.14+.28*i-.4),(.46,1.5,.28+0),mat('fl',(0,0,0)) if i%2 else mat('fl2',(.70,.46,.29),.5),T_,bev=.02) for i in range(11)]; [box((-.9+.42*i,.55,-1+.14*i-.2),(.46,1.45,1.6+.28*i),wall,T_,bev=0) for i in range(11)]; box((1,1.4,1.5),(9,.1,7),mat('wl3',(.55,.70,.68),.85),T_,bev=0); [cyl((-.7+.84*i,-.16,.55+.56*i-.62),.03,.7,white,T_,bev=0) for i in range(5)]; seg((-1.1,-.16,.05),(3.1,-.16,2.85),.045,dwood,T_)
ws=wbox(-4,5,-9,1.38)
phone=empty(); box((0,0,0),(.17,.03,.30),dark,phone); box((0,-.018,0),(.14,.01,.26),mat('scr',(.3,.8,.95),.4,emit=1.3,bump=0),phone,bev=0)
med=empty(); box((0,0,.14),(.40,.22,.28),white,med,bev=.04); box((0,-.115,.14),(.15,.02,.05),redm,med,bev=0); box((0,-.115,.14),(.05,.02,.15),redm,med,bev=0)
jug=empty(); cyl((0,0,.2),.13,.38,mat('jg',(.45,.80,1),.08,alpha=.8,emit=.25,bump=0),jug); cyl((0,0,.42),.06,.08,mat('blu',(.08,.28,.80),.4),jug)
loo=empty(); por=mat('por',(.97,.97,.98),.12,bump=0); ball((0,0,.22),(.33,.42,.26),por,loo); torus((0,-.02,.40),.26,.06,por,loo); ball((0,-.02,.40),(.24,.27,.02),mat('lw',(.35,.40,.25),.1,bump=0),loo); box((0,.42,.55),(.66,.26,.62),por,loo); box((0,.42,.88),(.72,.32,.06),por,loo); cyl((0,.42,.93),.05,.04,steel,loo)
# ---- attic
A_=empty(); box((0,1,-.05),(5,4,.1),mat('pln',(.66,.46,.30),.8,bump=.4),A_,bev=0); rf2=mat('pl2',(.58,.38,.24),.85,bump=.4); poly([(-1.95,-.6,-.05),(0,-.6,2.15),(0,3,2.15),(-1.95,3,-.05)],[(0,1,2,3)],rf2,A_,solid=.06); poly([(1.95,-.6,-.05),(0,-.6,2.15),(0,3,2.15),(1.95,3,-.05)],[(0,1,2,3)],rf2,A_,solid=.06); poly([(-1.95,2.6,0),(1.95,2.6,0),(0,2.6,2.15)],[(0,1,2)],mat('pln',(0,0,0)),A_,solid=.05)
[seg((s*1.90,-.1+.9*j,.02),(0,-.1+.9*j,2.10),.05,dwood,A_) for s in(-1,1) for j in range(4)]; cb=[box((x,1.9,.2),(.5,.4,.4),mat('cbx',(.74,.54,.32),.9),A_,bev=.02) for x in(-.9,.95)]; bl_=D.objects.new('bl',D.lights.new('bl','POINT')); D.collections[0].objects.link(bl_) if D.collections else C.scene.collection.objects.link(bl_); bl_.data.energy=34; bl_.data.color=(1,.72,.40); bl_.data.shadow_soft_size=.12; bl_.location=(0,.1,1.72); bl_.parent=A_; bulb=ball((0,.4,1.85),.07,mat('blb',(1,.85,.5),.3,emit=14,bump=0),A_); wa=wbox(-30,30,-14,30)
# ---- roof island
F_=empty(); rr=mat('rr',(.62,.26,.22),.85,bump=.5,scale=8); poly([(-3.4,-2.2,-1.3),(3.4,-2.2,-1.3),(3.4,0,.35),(-3.4,0,.35),(3.4,2.2,-1.3),(-3.4,2.2,-1.3)],[(0,1,2,3),(3,2,4,5)],rr,F_,solid=.1); [box((-3.1+.56*i,-.40-.5*j,.07-.375*j),(.50,.50,.05),rr if (i+j)%3 else mat('rr2',(.52,.20,.18),.85),F_,rot=(.64,0,0),bev=.02) for i in range(12) for j in range(4)]; box((0,0,.40),(6.8,.26,.10),mat('rr2',(0,0,0)),F_,bev=.03); chim=empty((1.72,.15,.3),F_); box((0,0,.5),(.55,.5,1.2),bh,chim); box((0,0,1.12),(.66,.6,.12),skirt,chim)
flag=empty(); cyl((0,0,0),.025,1.0,dwood,flag); fm=[box((.11+.13*i,0,.28),(.14,.02,.46),mat('hv',(1,.42,.05),.7,emit=.9,bump=0),flag,bev=0) for i in range(6)]
boat=empty(); bm=mat('hull',(.98,.55,.10),.35); ball((0,0,.12),(1.3,.55,.34),bm,boat); box((.1,0,.42),(1.9,.72,.10),skirt,boat,bev=.04); pal=Pal((.90,.30,.15),(.15,.10,.08)); pal.root.parent=boat; pal.root.location=(.1,0,.35); ball((-1.15,0,.62),(.09,.12,.12),mat('spot',(1,.97,.80),.3,emit=12,bump=0),boat)
far=[bigtree((x,y,-1.4),k) for x,y,k in((-6,12,1.2),(5,14,1.3),(-1,19,1.2),(10,11,1.1),(-12,18,1.5))]; [setattr(o,'parent',F_) for o in far]; hs=empty((-4.6,9,0),F_); poly([(-1.8,-1.5,.0),(1.8,-1.5,.0),(1.8,1.5,.0),(-1.8,1.5,.0),(-1.8,0,1.4),(1.8,0,1.4)],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5)],mat('rf',(0,0,0)),hs)
bub=[ball((0,0,0),.1,foam) for _ in range(10)]
ALL+=[R_,lampb,sofa,wr,*jets,*fl,*book,duck,toast,cord,raft,*bolts,O_,wo,bin_,*rain,T_,ws,phone,med,jug,loo,A_,wa,F_,flag,boat,*bub]
def lv(o,z,t): show(o); o.location.z=z-1+.014*sin(t*3)
def storm(): sky((.40,.52,.66),.55); lights(430,170,420,kc=(.80,.90,1))
def room(w,t,lit=1): sky((.62,.70,.80),.30); lights(520,150,150,kc=(1,.82,.58)); show(R_); show(lampb); show(sofa); sofa.location=(1.35,1.45,max(0,w-.28)+.02*sin(t*2)); sofa.rotation_euler=(.04*sin(t*2),.05*sin(t*1.7),-.06); lv(wr,w,t)
def flecks(t,w,vx=.5,x0=-2.4,x1=2.6,y0=-2.2,y1=1.8):
    for i,o in enumerate(fl): show(o); o.location=(x0+((i*.731+t*vx*(.7+.5*((i*7)%5)/5)/(x1-x0))%1)*(x1-x0),y0+((i*.377)%1)*(y1-y0),w+.012*sin(t*3+i)); o.rotation_euler=(0,0,i+t)
def junk(t,w):
    for i,o in enumerate(book): show(o); o.location=((-.9,1.1,.35)[i]+.25*sin(t*.9+i*2),(.6,-.5,1.2)[i],w+.02+.02*sin(t*3+i)); o.rotation_euler=(.1*sin(t*2+i),.1*sin(t*2.3),i+.5*t)
def ktoast(z=0,f=-.34,h=.20,k=.95):    # toaster hugged in front of Kevin
    show(toast); a=kev.root.rotation_euler[2]; l=kev.root.location; toast.location=(l.x-f*-sin(a)*-1 if 0 else l.x-sin(a)*f*1.0*kev.root.scale[0],l.y+cos(a)*f*kev.root.scale[0],kev.z0+(h+.0)*kev.root.scale[0]+z); toast.rotation_euler=(0,0,a); toast.scale=(k*kev.root.scale[0],)*3
def kraft(t,x,y,w,r=0,toastin=True):
    show(raft); z=w+.05+.03*sin(t*2.6); raft.location=(x,y,z); raft.rotation_euler=(.07*sin(t*2.1),.07*sin(t*2.7),r+.1); who(None,0,(x,y+.04,z+.06),r); 
    if toastin: ktoast()
def rainy(t,y0=0):
    for o,(x,y,p) in zip(rain,RP): show(o); u=(t*1.9+p)%1; o.location=(x+.35*u,y+y0,4.6-5.2*u); o.rotation_euler=(0,-.07,0)
def jet(t,w):
    for i,o in enumerate(jets): u=(t*1.9+i/40)%1; s=(-1,1)[i%2]; show(o); z0=(.25+1.7*((i*.618)%1)); o.location=(-1.75+s*.45+s*.25*u+.1*sin(i*3),2.1-1.5*u,max(w,z0+.25*u-1.5*u*u)); o.scale=(.035+.05*u,)*3
def panicarms(t): you.pose(la=(0,2.3+.3*sin(t*17)),ra=(0,2.3-.3*sin(t*17)),wide=1.7,brow=.6,head=(0,0,.25*sin(t*8)))
def s_rise(t,T):
    b=cue('rise',1,.30); w=.50+.34*smooth(t/T)+.06*t; room(w,t); jet(t,w); flecks(t,w,.9); junk(t,w)
    if t<b: kraft(t,.50-.28*t,-1.35,w,.25); panic(t,hop=.03*abs(sin(t*9))); who((-.50,-.35,0),.25); panicarms(t); L=[(0,(.35,-5.3,w+.42),(.28,-4.9,w+.40),(.02,0,1.06),38,0)]
    else: kraft(t,.62-.10*(t-b),-.95,w,-.15); kid(t,wide=1.5); who((-.42,-.60,0),.15+.5*smooth((t-b-.35)/.3)); you.pose(la=(0,1.9+.2*sin(t*12)),ra=(0,1.9-.2*sin(t*12)),wide=1.65,brow=.55,head=(0,.1,.45*smooth((t-b-.5)/.3))); show(duck); duck.location=(1.3-1.2*(t-b),-2.0,w); duck.rotation_euler=(.08*sin(t*4),0,.1); L=[(0,(-.30,-4.7,w+.62),(-.22,-4.35,w+.58),(.10,0,1.16),38,0)]
    cams(t if t<b else t-b,L,-.025)
def wirec(p,q,sag=.25):
    show(cord); p,q=Vector(p),Vector(q)
    for i,o in enumerate(cordm): u=i/11; v=p+(q-p)*u; o.location=(v.x,v.y,v.z-sag*4*u*(1-u))
    pl.location=q
def s_power(t,T):
    b=cue('power',1); w=.60; room(w,t); show(sofa,t>=b); flecks(t,w,.4); junk(t,w); kraft(t,1.0,1.15,w,-.35); kev.pose(wide=1.2,head=(0,0,.1*sin(t*6)),flap=.5*abs(sin(t*7)))
    k=smooth(t/(b*.55)); r=smooth((t-b*.55)/.2); px=(.62,2.0,1.02); tl=toast.location
    q=Vector((.85,1.35,1.18))*(1-k)+Vector((.64,1.78,1.05))*k+Vector((.10,-.15,.22))*r; wirec((tl.x,tl.y,tl.z+.1),q,.18)
    who((-.42,.60,0),1.75 if t>b*.3 else .3); you.pose(la=(1.7*r,.2),ra=(1.7*r,.2),wide=1.7,brow=.5,hop=.05*abs(sin(t*12))*r,head=(0,0,.2*sin(t*14)*r)) if t<b else you.pose(la=(0,2.1+.15*sin(t*30)),ra=(0,2.1-.15*sin(t*30)),wide=1.75,brow=.6,head=(0,0,.05*sin(t*40)))
    if t>=b:
        q=t-b; who((-.72,-.35,0),.35); kraft(t,-.20,.75,w,.15); panic(t,hop=.05); lampb.location=(1.30,-.1,.0); lampb.rotation_euler=(0,-1.15*smooth(q/.28),0); lampb.location=(1.55,.0,.15); f=q>.24
        for i,o in enumerate(bolts): show(o,f and (int(t*16)+i)%3!=0); o.location=(.50,-.1,w+.04); o.rotation_euler=(pi/2*(i%2),.0,i*1.26+int(t*12)*.7); o.scale=(.75,)*3
        if f and int(t*18)%3==0: sky((.60,.80,1),.62)
        L=[(0,(.25,-5.2,1.75),(.22,-4.9,1.65),(.12,0,.98),38,0)]
    else: L=[(0,(.95,-4.3,1.75),(.80,-3.8,1.65),(.20,1.0,1.12),38,0)]
    cams(t if t<b else t-b,L)
def street(t,w=.32): storm(); show(O_); lv(wo,w,t); rainy(t); flecks(t,w,4.2,-3.2,3.4,-2.6,1.6)
def s_wade(t,T):
    b=cue('wade',1); h=cue('wade',1,.60); w=.21; street(t,w); show(bin_); bin_.location=(-3.6+((t*1.5)%5.0)*1.5,.9,w-.05); bin_.rotation_euler=(.3*sin(t*3),.9+.2*sin(t*2),0)
    kx=.9 if t<b else .9; show(raft,0)
    who(None,0,(1.30,-.72,2.66),-.35); kev.root.scale=(.9,)*3; kid(t,wide=1.5 if t>h else 1.1); ktoast()     # Kevin is already safe on the sign
    if t<h:
        k=smooth(t/h); who((-.50+.34*k,.9-1.4*k,0),.10); wob=.14*sin(t*9)*(t>b); you.pose(la=(0,.5+(t>b)*(1.0+.4*sin(t*9))),ra=(0,.5+(t>b)*(1.0-.4*sin(t*9))),wide=1.1+.5*(t>b),brow=.15+.4*(t>b),lean=0,head=(0,wob,0)); you.root.rotation_euler=(0,wob,.1); you.legs.rotation_euler=(.35*sin(t*8),0,0)
    else:
        q=t-h; k=smooth(q/.35); x=-.16+.95*min(1,q/.5); who((x,-.72,-.08*k),0); you.root.rotation_euler=(0,-1.35*k+.10*sin(t*9)*k,0); you.z0=.30*k-.05; you.pose(la=(0,2.9),ra=(0,2.9),wide=1.75,brow=.6,head=(0,-.3*k,0)); you.legs.rotation_euler=(.3*sin(t*13),0,0)
        for i,o in enumerate(bub): u=(t*2.2+i/10)%1; show(o); o.location=(x-.5+.25*sin(i*2.3)+.5*u,-.95-.3*(i%2),w+.5*u-.65*u*u); o.scale=((.05+.07*u),)*3
    cams(t,[(0,(-.9,-5.9,1.15),(-.7,-5.5,1.1),(.28,0,1.34),38,0),(h-.04,(.6,-5.8,.95),(.55,-5.4,.95),(.42,0,1.40),38,0)],.02)
def s_up(t,T):
    b,c=cue('up',1),cue('up',2); 
    if t<c:
        sky((.62,.70,.80),.32); lights(560,150,160,kc=(1,.82,.58)); show(T_); lv(ws,.10+.10*t,t); flecks(t,.10+.10*t,.5,-3,1.0,-2.4,-.3)
        u=t/c; x=-.55+2.2*u; z=.30+(x+.55)*.667; i_=abs(sin(t*9)); who((x,.35,z-.18),pi/2-.55); you.pose(la=(1.2,-.1),ra=(1.3,.3),lean=.16,hop=.09*i_,wide=1.35,brow=.2); you.legs.rotation_euler=(.6*sin(t*9),0,0); who(None,0,(x-.85,.05,z-.72),pi/2-.55); kid(t,hop=.12*abs(sin(t*11)),flap=.6*abs(sin(t*11))); ktoast()
        for j,(o,a) in enumerate(((phone,b),(med,b+.33*(c-b)),(jug,b+.66*(c-b)))): 
            if t>a: show(o); k=pop(t-a); o.location=((x+.52,x+.30,x+.02)[j],(-.10,-.28,-.34)[j],z+(1.02,.62,.50)[j]+.02*sin(t*18)); o.rotation_euler=(0,0,.15); o.scale=((1.25,.8,.85)[j]*k+.01,)*3
        cx=x-.15; cams(t,[(0,(-.55+.0,-5.6,1.2),(.9,-5.4,2.0),(.15+1.15*u,0,1.05+1.15*u),40,0)])
    else:      # the toilet floats past with Kevin on it
        q=t-c; w=.62; room(w,t); flecks(t,w,.8); show(sofa,0); x=1.35-.93*smooth(q/(T-c)*1.25); z=w-.16+.03*sin(t*3.2); show(loo); loo.location=(x,-.75,z); loo.rotation_euler=(.06*sin(t*2.4),.09*sin(t*2.9),.25); who(None,0,(x,-.80,z+.42),.25); kid(t,head=(0,.05,.3*sin(t*3)),wide=1); ktoast(); who((-.60,.15,0),.95); you.pose(la=(0,1.9),ra=(1.5,.25),wide=1.7,brow=-.3,head=(0,-.05,-.1)); show(jug); jug.location=(-.98,-.12,1.28); cams(q,[(0,(.15,-5.0,1.25),(.10,-4.5,1.2),(.08,0,1.02),38,0)],.02)
def s_attic(t,T):
    b=cue('attic',1); sky((.34,.46,.66),.42); w=(.12+.25*t) if t<b else .55+.42*(t-b)/(T-b); lights(620,260,300,kc=(1,.80,.52)); show(A_); lv(wa,w,t); flecks(t,w,.15,-.9,.9,-.4,1.3); kraft(t,.50,-.02,w,-.2); kid(t,wide=1.5)
    who((-.36,.25,min(.0,0)),.15); you.pose(la=(0,2.6+.1*sin(t*10)),ra=(0,2.6-.1*sin(t*10)),wide=1.45 if t<b else 1.75,brow=.5,head=(0,0,.5*sin(t*4)),hop=.02*abs(sin(t*9)))
    for i,o in enumerate(bub): u=(t*.9+i/10)%1; show(o); o.location=(.9*sin(i*2.4)*.8,-.1+.9*((i*.37)%1),w-.05+.05*u); o.scale=(.05*sin(pi*u)+.005,)*3
    cams(t,[(0,(.5,-5.4,1.5),(.4,-5.0,1.45),(0,0,1.0),40,0),(b,(-.45,-4.3,1.30),(-.3,-3.8,1.35),(.05,0,1.20),38,0)],.01*sin(t*3))
def roofset(t): storm(); show(F_); lv(wo,-.55,t); rainy(t); flecks(t,-.53,1.2,-3.2,3.4,-3.4,-1.6)
def wave(t,x,y,z):
    show(flag); flag.location=(x,y,z); flag.rotation_euler=(0,.55*sin(t*7),0); [setattr(o,'location',(.11+.13*i,.05*sin(t*14-i*1.1),.28+.02*sin(t*12-i))) for i,o in enumerate(fm)]
def s_roof(t,T):
    b=cue('roof',1); c=cue('roof',2); roofset(t); who((-.42,0,.44),.15 if t<b else .25); show(boat); bx=(5.5,9.5) ; k=t/T; boat.location=(3.8-2.1*k,11-4.5*k,-.62+.04*sin(t*3)); boat.rotation_euler=(.05*sin(t*2),.05*sin(t*2.4),.75); boat.scale=(1.1,)*3; pal.pose(la=.2,ra=2.4+.3*sin(t*9))
    if t<b: you.pose(la=(0,1.2),ra=(0,1.2),wide=1.5,brow=.5,head=(0,0,.7*sin(t*5))); kk=0
    else: you.pose(la=(0,2.5),ra=(0,2.5+.2*sin(t*7)),wide=1.2,hop=.08*abs(sin(t*7)),brow=.1,head=(0,.1*sin(t*7),0)); wave(t,-.05+.10*sin(t*7),-.16,2.05)
    who(None,0,(.58,-.05,.44),-.1); kid(t,wide=1.1); ktoast()
    cams(t,[(0,(-1.1,-6.2,.55),(-.9,-5.9,.6),(.10,0,1.30),38,0),(b,(.55,-6.4,1.7),(.4,-6.0,1.65),(.08,0,1.42),38,0)],.02)
def s_end(t,T):
    b,c,d=cue('end',1),cue('end',2),cue('end',3,.15); roofset(t); show(boat); boat.location=(2.7-.2*t,4.8-.6*t,-.60+.04*sin(t*3)); boat.rotation_euler=(.04*sin(t*2),.05*sin(t*2.4),.5); pal.pose(la=.3,ra=.3); q=t-d
    who((-.50,0,.44),.75); who(None,0,(.45,-.10,.44),-.05)
    if t<c: you.pose(la=(.3,.75),ra=(.9+.5*sin(t*9),.5),wide=1.2,brow=-.55,head=(.12,0,.05*sin(t*9))); kid(t,wide=1.1)
    elif q<0: you.pose(la=(0,.5),ra=(.9,.3),lean=.22,wide=1.5,brow=.0,head=(.28,0,0)); kev.pose(wide=1.3,head=(0,0,0))
    else: you.pose(la=(0,.9),ra=(0,.9),wide=1.75,brow=.5,head=(-.15*smooth(q/.2),0,0)); kev.pose(wide=1.15,flap=1.0*abs(sin(t*13)),hop=.07*abs(sin(t*9)),head=(-.3,0,0))
    ktoast()
    if q>=0:
        for i,o in enumerate(bread): v=max(0,q-.03*i); h=3.6*v-3.9*v*v; o.location=((.10+.05*i)*(-1)**i*min(v,.9),(-.05,.05)[i],max(.24,.24+h)); o.rotation_euler=((-1)**i*v*7*(h>0),0,0)
        for i,o in enumerate(bub[:6]): u=(q*1.3+i/6)%1; show(o); o.location=(.45+.1*sin(i*2+u*3),-.42,.95+.7*u); o.scale=(.03+.06*u,)*3
    cams(t,[(0,(.15,-5.6,1.5),(.12,-5.2,1.45),(.0,0,1.22),38,0),(c,(.35,-4.6,1.35),(.32,-3.9,1.3),(.10,0,1.12),38,0)])
_r=stage.reset
def reset2():
    _r(); kev.root.scale=(1,1,1); you.root.scale=(1,1,1); lampb.location=(1.95,1.6,0); lampb.rotation_euler=(0,0,0); you.root.rotation_euler=(0,0,0); [setattr(o,'location',(0,(-.05,.05)[i],.24)) for i,o in enumerate(bread)]; [setattr(o,'rotation_euler',(0,0,0)) for o in bread]
stage.reset=reset2
if __name__=='__main__': run(globals())
