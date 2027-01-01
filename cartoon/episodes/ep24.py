"""Episode 24: flood, the tips from places that flood all the time."""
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
# ---- new props: toilet geyser, water bags, shoes, stick, axe, broken roof
gm=mat('gey',(.30,.34,.16),.25,emit=.05,bump=0); gey=[ball((0,0,0),.08,gm) for _ in range(46)]
bgm=mat('bagk',(.10,.11,.14),.22,bump=.6,scale=7); bag=empty(); ball((0,0,.20),(.25,.23,.20),bgm,bag); cyl((0,0,.42),.05,.12,bgm,bag,r2=.10); ball((0,0,.40),.065,bgm,bag)
cb_=mat('bagc',(.62,.84,.95),.10,alpha=.42,bump=.3,scale=5); wb_=mat('bagw',(.10,.42,.80),.12,emit=.10,bump=0); cbag=empty(); cbs=ball((0,0,.62),(.50,.42,.60),cb_,cbag); cbw=ball((0,0,.30),(.46,.38,.28),wb_,cbag); cbn=empty((0,0,1.20),cbag); cyl((0,0,.10),.05,.24,mat('bagk2',(.75,.90,.97),.2,bump=.3),cbn,r2=.17); torus((0,0,.02),.07,.03,redm,cbn); hose=cyl((0,0,1.95),.045,3.1,wb_,cbag)
sb_=mat('bags',(.42,.70,.90),.16,bump=.5,scale=6); SB=[]
for k_ in range(6): e_=empty(); ball((0,0,.16),(.36,.26,.19),sb_,e_); cyl((.0,-.20,.26),.03,.12,sb_,e_,rot=(1.0,0,0),r2=.07); SB.append(e_)
step=box((-.9,1.55,.14),(1.3,.9,.36),mat('stp',(.72,.70,.68),.8),bev=.03)
W_=empty(); nav=mat('nav',(.10,.24,.36),.9); box((0,2.4,2),(14,.1,8),nav,W_,bev=0); box((0,0,-.05),(14,6,.1),mat('nav2',(.13,.30,.42),.7),W_,bev=0)
SN=empty(); snr=mat('snr',(.90,.16,.14),.6,bump=.3); 
def shoe(x):
    e=empty((x,0,0),SN); box((0,-.05,.07),(.46,1.16,.14),white,e,bev=.07); ball((0,-.36,.22),(.215,.27,.17),snr,e); ball((0,.10,.26),(.20,.42,.22),snr,e); cyl((0,.28,.44),.17,.34,snr,e,r2=.19); torus((0,.28,.61),.17,.04,white,e); ball((0,-.55,.17),(.17,.10,.10),white,e); [box((0,-.28+.12*i,.385+.035*i),(.24,.04,.035),white,e,rot=(.30,0,0),bev=.012) for i in range(4)]; [torus((s*.09,.05,.56),.075,.017,white,e,rot=(1.0,s*.5,0)) for s in(-1,1)]
    return e
shoe(-.30); shoe(.34)
BT=empty(); btm=mat('btm',(.98,.74,.06),.18,bump=0); box((0,-.10,.06),(.52,1.16,.12),dark,BT,bev=.05); ball((0,-.34,.24),(.26,.36,.22),btm,BT); ball((0,-.08,.28),(.265,.42,.27),btm,BT); cyl((0,.14,.66),.265,.98,btm,BT,r2=.30); [torus((0,.14,z_),.285,.016,mat('btm',(0,0,0)),BT) for z_ in(.45,.9)]; torus((0,.14,1.14),.30,.035,dark,BT); btw=ball((0,.14,1.12),(.285,.285,.02),wb_,BT); ovf=[ball((0,0,0),.05,wb_) for _ in range(26)]
stick=empty(); cyl((0,0,-.85),.032,1.9,mat('stk',(.66,.42,.20),.7,bump=.5,scale=9),stick,r2=.045); rip=[torus((0,0,0),.3,.018,foam) for _ in range(3)]
axe=empty(); cyl((0,0,0),.035,1.0,mat('axh',(.80,.55,.28),.5),axe); box((.12,0,.42),(.26,.055,.17),steel,axe,bev=.01); poly([(.24,-.03,.34),(.24,.03,.34),(.24,.03,.50),(.24,-.03,.50),(.37,0,.56),(.37,0,.28)],[(0,1,5),(3,2,4),(1,2,4,5),(0,3,4,5)],mat('edg',(.90,.92,.96),.15,metal=.6,bump=0),axe); box((-.03,0,.42),(.12,.075,.15),redm,axe,bev=.01)
hole=empty(); hk=mat('hk',(.05,.04,.05),.9,bump=0); HN=12; hr_=[1+.28*(-1)**i*(.5+.5*((i*7)%5)/4) for i in range(HN)]; poly([(.62*hr_[i]*cos(i/HN*2*pi),.50*hr_[i]*sin(i/HN*2*pi),.0) for i in range(HN)],[tuple(range(HN))],hk,hole); [box((.66*cos(a),.54*sin(a),.03),(.10,.30,.04),mat('pl2',(0,0,0)),hole,rot=(.3*sin(a*3),.25,a+pi/2+.4*sin(a*5)),bev=.005) for a in [k/9*2*pi for k in range(9)]]; hole.rotation_euler=(.643,0,0)
chip=[box((0,0,0),(.13,.05,.03),mat('pl2',(0,0,0)) if i%2 else rr,bev=.005) for i in range(18)]
ALL+=[*gey,bag,cbag,*SB,step,W_,SN,BT,*ovf,stick,*rip,axe,hole,*chip]
def put3(o,l,r=(0,0,0),s=1): show(o); o.location=l; o.rotation_euler=r; o.scale=(s,s,s) if not hasattr(s,'__len__') else s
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
def street(t,w=.32): storm(); show(O_); lv(wo,w,t); rainy(t); flecks(t,w,4.2,-3.2,3.4,-2.6,1.6)
def roofset(t): storm(); show(F_); lv(wo,-.55,t); rainy(t); flecks(t,-.53,1.2,-3.2,3.4,-3.4,-1.6)
def wave(t,x,y,z):
    show(flag); flag.location=(x,y,z); flag.rotation_euler=(0,.55*sin(t*7),0); [setattr(o,'location',(.11+.13*i,.05*sin(t*14-i*1.1),.28+.02*sin(t*12-i))) for i,o in enumerate(fm)]
def geyser(t,x,y,z,h):
    for i,o in enumerate(gey):
        u=(t*1.7+i/46)%1; a=i*2.4; q=min(1,u/.55); v=max(0,(u-.55)/.45); show(o,h>.02); r=.05+.10*q*(i%3)/2+.55*v; o.location=(x+r*cos(a),y+r*sin(a)*.8,z+h*(1-(1-q)**2)-h*1.05*v*v); o.scale=(.075+.075*q-.09*v,)*3
def s_loo(t,T):
    b,c=cue('loo',1),cue('loo',2); w=.10+.02*t; room(w,t); show(sofa,0); show(lampb,0); flecks(t,w,.3); x,y=.42,.45; show(loo); loo.location=(x,y,0); loo.rotation_euler=(0,0,-.08); G=b+.30*(c-b)
    if t<c:
        k=smooth((t-G)/.22); wob=.07*sin(t*17)*k; h=1.55*k
        who((-.62,-.05,0),.75); who(None,0,(x+wob,y-.12,.46+(h-.12)*k),.05); ktoast() if 0 else None
        if t<G: kid(t,wide=1.0); you.pose(la=(.2,.4),ra=(1.35,.35),wide=1.15,brow=-.2,head=(0,0,.08*sin(t*6))); loo.location.x=x+.025*sin(t*60)*(t>b)
        else: geyser(t,x,y-.03,.40,h); panic(t,wide=1.8,hop=0); you.pose(la=(0,2.2+.2*sin(t*20)),ra=(0,2.2-.2*sin(t*20)),wide=1.75,brow=.6,lean=-.10,head=(-.25,0,0))
        ktoast()
        L=[(0,(-.25,-4.9,1.15),(-.1,-4.5,1.15),(.05,0,1.0),38,0),(G-.02,(-.05,-5.7,1.0),(.0,-5.3,1.05),(.08,0,1.42),38,0)]; cams(t,L,-.02)
    else:
        q=t-c; D_=.75; k=smooth((q-D_)/.13); up=smooth(q/.25); h=.75*(1-k); geyser(t,x,y-.03,.40,h); z=1.42-.98*k-.03*(k>=1)*abs(sin((q-D_)*16))*max(0,1-(q-D_)*2.5); put3(bag,(x-.02,y-.06,z),(0,0,.3),(1.15,1.1,1.15-.25*k)); who((-.34,.02,0),.95); you.pose(la=(1.75-.75*k,.05),ra=(1.75-.75*k,.05),wide=1.25,brow=-.5,lean=.18+.16*k,head=(.12,0,0),hop=.06*(1-k)*up)
        who(None,0,(1.42,-.25,0),-.6); kid(t,wide=1.5,head=(0,0,.2)); ktoast()
        if k>=1:
            for i,o in enumerate(bub): u=(q-D_)*2.2; show(o,u<1); a=i*.63; o.location=(x+(.3+.7*u)*cos(a),y+(.3+.5*u)*sin(a),.5+.7*u-1.0*u*u); o.scale=(.07*(1-u)+.005,)*3
        cams(q,[(0,(.95,-4.6,1.75),(.85,-4.1,1.65),(.26,0,.92),38,0)],.02)
def s_bags(t,T):
    b,c=cue('bags',1),cue('bags',2); w=.05
    if t<b: room(w+.03,t); show(sofa,0); show(lampb,0); flecks(t,w+.03,.9,-2.2,1,-.5,1.9); jet(t,w); [show(o,i%3==0 and 0) for i,o in enumerate(jets)]; who((-.55,.35,0),.1); you.pose(la=(.3,1.15+.1*sin(t*9)),ra=(.3,1.15+.1*sin(t*9)),wide=1.3,brow=.35,head=(0,.15,0)); who(None,0,(.45,-.1,0),-.1); kid(t,wide=1.2); ktoast(); cams(t,[(0,(.3,-5.3,1.35),(.2,-5.0,1.3),(-.25,0,1.05),38,0)],-.02)
    elif t<c:
        q=t-b; n=c-b; room(.035,t); show(sofa,0); show(lampb,0); f=smooth((q-.25*n)/(.38*n)); tie=smooth((q-.70*n)/.25); put3(cbag,(.28,-.55,0),(0,.03*sin(t*9)*(1-tie),0)); cbw.location.z=.06+.26*f; cbw.scale=(.18+.28*f,.15+.24*f,.02+.27*f); cbs.scale=(.50,.42,.60-.10*tie); cbs.location.z=.62-.08*tie; show(hose,.20*n<q<.66*n); show(cbn,tie>0); cbn.location.z=1.02; cbn.scale=(max(.01,tie),)*3
        who((-.62,-.1,0),.75); you.pose(la=(1.35,.05) if tie<.1 else (1.5+.2*sin(t*25)*(1-tie),-.1),ra=(1.35,.05) if tie<.1 else (1.5-.2*sin(t*25)*(1-tie),-.1),wide=1.15,brow=-.25,head=(.18,0,0)); who(None,0,(1.20,-.35,0),-.55); kid(t,wide=1.2,head=(.15*sin(t*4),0,.1)); ktoast(); cams(q,[(0,(.25,-4.7,1.35),(.30,-4.1,1.15),(.22,0,.86),38,0)],.015)
    else:
        q=t-c; room(.035,t); show(sofa,0); show(lampb,0); P=((-2.10,1.62,0),(-1.48,1.60,0),(-1.79,1.34,.02),(-2.06,1.66,.31),(-1.50,1.64,.31),(-1.78,1.60,.60))
        for i,(o,p) in enumerate(zip(SB,P)): k=min(1,max(0,(q-.06-.10*i)/.14)); show(o,k>0); o.location=(p[0]+.05*(i%2),p[1],p[2]+1.5*(1-k)**2); o.rotation_euler=(0,0,.25*(-1)**i); s=1-.18*max(0,sin(min(1,max(0,(q-.20-.10*i)/.22))*pi)); o.scale=(2-s,1,s)
        who((-.72,1.05,0),-.9 if q<.85 else -.15); you.pose(la=(1.4,.1),ra=(1.3+.25*sin(t*22),.1),wide=1.1,brow=-.4,lean=.12,hop=.05*abs(sin(t*16))) if q<.85 else you.pose(la=(0,2.4),ra=(.1,.5),wide=1.1,brow=-.3,hop=.08*abs(sin(t*12)))
        j=smooth((q-.75)/.2); who(None,0,(-1.79,1.50,.95*1+.9*(1-j)) if q>.75 else (-.2,.1,0),0); kid(t,wide=1.1,flap=1.2*(1-j)*abs(sin(t*26))); ktoast(); cams(q,[(0,(-.9,-3.5,1.30),(-1.0,-3.0,1.25),(-1.34,1.2,.98),36,0)],.02)
def studio(): sky((.10,.24,.36),.5); lights(520,220,340); show(W_)
def s_shoes(t,T):
    b,c=cue('shoes',1),cue('shoes',2); m=b+.52*(c-b)
    if t<b: w=.30; street(t,w); show(step); who((-.9,1.35,.32),.15); you.pose(la=(0,1.55),ra=(0,1.55),wide=1.45,brow=-.35,head=(0,0,.30*sin(t*7))); who(None,0,(1.30,-.72,2.66),-.35); kev.root.scale=(.9,)*3; kid(t,wide=1.3); ktoast(); show(bin_); bin_.location=(-2.6+2.6*t,.3,w-.05); bin_.rotation_euler=(.3*sin(t*3),.9,0); cams(t,[(0,(-.7,-5.6,1.5),(-.6,-5.0,1.5),(.10,0,1.52),38,0)],.02)
    elif t<m: w=.21; street(t,w); k=(t-b)/(m-b); who((-.75+.55*k,.9-1.0*k,0),.35); you.pose(la=(.2,.9+.4*sin(t*9)),ra=(.2,.9-.4*sin(t*9)),wide=1.3,brow=.35,head=(0,.1*sin(t*9),0)); you.legs.rotation_euler=(.35*sin(t*8),0,0); who(None,0,(1.30,-.72,2.66),-.35); kev.root.scale=(.9,)*3; kid(t,wide=1.3); ktoast(); cams(t-b,[(0,(-.9,-5.9,1.15),(-.7,-5.5,1.1),(.28,0,1.34),38,0)],-.02)
    elif t<c: q=t-m; studio(); show(you.root,0); k=pop(q); put3(SN,(0,-.3,.30*abs(sin(min(pi,q*7)))*max(0,1-q*1.2)),(0,0,.62+.5*q),1.25*k+.01); who(None,0,(1.12,.55,0),-.5); kid(t,wide=1.3); ktoast(); cams(q,[(0,(.05,-4.6,1.9),(.05,-4.1,1.7),(.12,0,.62),40,0)],0)
    else:
        q=t-c; n=T-c; studio(); show(you.root,0); f=smooth(q/(.55*n)); put3(BT,(-.05,.0,0),(0,.03*sin(t*22)*f,.55),1.35); btw.location.z=.45+.70*f; show(btw)
        z=-.35+.62*f; who(None,0,(-.05-.10,.19,1.00+.42*f),.15); kid(t,wide=1.2+.6*f,flap=1.1*f*abs(sin(t*24)),hop=.03*abs(sin(t*18))*f,run=0); ktoast(h=.34)
        for i,o in enumerate(ovf): u=(t*1.8+i/26)%1; a=i*2.4; show(o,f>.9); R_0=.40+.30*u; o.location=(-.15+R_0*cos(a),.16+R_0*sin(a),1.55+.25*u-1.9*u*u); o.scale=(.075-.04*u,)*3
        cams(q,[(0,(.15,-5.2,1.9),(.1,-4.7,1.8),(.0,0,1.16),40,0)],.02*sin(t*3))
def s_stick(t,T):
    b=cue('stick',1); F0=b+.42; w=.27; street(t,w); k=min(1,t/F0); q=t-F0; gx,gy=.72,-.55
    X=-1.05+.65*k; who((X,-.35,0),.95); tap=abs(sin(t*6.5)); you.pose(la=(1.3,-.05),ra=(1.35,-.05),wide=1.15 if q<0 else 1.75,brow=-.1 if q<0 else .6,lean=.06 if q<0 else -.08,head=(.12,0,0) if q<0 else (0,0,.1)); you.legs.rotation_euler=(.3*sin(t*8)*(q<0),0,0)
    show(stick); stick.location=(X+.56,-.72,.98+.10*tap*(q<0)); stick.rotation_euler=(-.06,-.34 if q<0 else -.50,0)
    if q<0: who(None,0,(gx-.55*(1-k),gy+.25*(1-k),.0),.9); kid(t,wide=1.0,run=t*16); ktoast()
    else:
        up=smooth((q-.62)/.16); d=smooth(q/.13); who(None,0,(gx,gy,-1.35*d+1.17*up+.03*sin(t*9)*up),.0); kid(t,wide=1.9,flap=.8*abs(sin(t*20))); show(toast); toast.location=(gx-.02,gy-.10,(w+.02+.05*sin(t*6)) if up<.05 else w+.02+.40*up); toast.rotation_euler=(.15*sin(t*5),.15*sin(t*6),.2); toast.scale=(.95,)*3
        for i,o in enumerate(rip): u=(q*1.3+i/3)%1; show(o); o.location=(gx,gy,w+.012); s=.6+3.0*u; o.scale=(s,s*.8,max(.05,1-u))
        for i,o in enumerate(bub): u=min(1,q*1.9); v=(t*1.4+i/10)%1; show(o); a=i*.63; o.location=(gx+(.2+.6*u)*cos(a),gy+(.2+.4*u)*sin(a),w+1.2*u-1.3*u*u) if u<1 else (gx+.15*sin(i*2.1),gy+.1*cos(i),w+.03*sin(v*pi)); o.scale=(.10*(1-u)+.03,)*3
    cams(t,[(0,(-.1,-6.0,1.2),(0,-5.6,1.15),(-.10,0,1.05),38,0),(F0-.03,(.5,-5.0,1.7),(.45,-4.6,1.6),(.12,0,.88),38,0)],-.02)
def atticset(w,t): sky((.34,.46,.66),.42); lights(620,260,300,kc=(1,.80,.52)); show(A_); lv(wa,w,t); flecks(t,w,.15,-.9,.9,-.4,1.3); kraft(t,.58,-.02,w,-.2)
def s_attic(t,T):
    b=cue('attic',1); i1=cue('attic',1,.44); o1=cue('attic',1,.62)
    if t<o1:
        w=.14+.16*t; atticset(w,t); who((-.36,.25,0),.15); kid(t,wide=1.5)
        if t<i1: you.pose(la=(0,2.6+.1*sin(t*10)),ra=(0,2.6-.1*sin(t*10)),wide=1.45,brow=.5,head=(0,0,.5*sin(t*4)))
        else: q=t-i1; you.pose(la=(0,.9),ra=(1.5,.35),wide=1.25,brow=-.55,head=(-.05,0,0),hop=.05*abs(sin(t*14))); put3(axe,(-.66,-.74,1.28),(0,-.22+.1*sin(t*9),0),pop(q)*1.0+.01)
        cams(t,[(0,(.5,-5.4,1.5),(.4,-5.0,1.45),(0,0,1.0),40,0),(b,(-.45,-4.5,1.30),(-.3,-4.0,1.35),(-.02,0,1.18),38,0)],.01*sin(t*3))
    else:      # seen from outside: the roof breaks open
        q=t-o1; n=T-o1; roofset(t); show(kev.root,0); show(you.root,0); hx,hy,hz=-.05,-.95,-.335; h1,h2=.14*n,.38*n; g=smooth((q-h2)/.10)
        put3(hole,(hx,hy-.07,hz+.095),(.643,0,0),(max(.01,.34*(q>h1)+.72*g),)*3)
        for i,o in enumerate(chip):
            a=i*2.4; u=(q-(h1 if i<7 else h2))*1.5; show(o,0<u<1); o.location=(hx+1.1*u*cos(a),hy-.3-.7*u*abs(sin(a)),hz+.2+2.0*u-2.4*u*u); o.rotation_euler=(u*9+i,u*7,i)
        if g<1:
            p=max(0,sin(min(1,max(0,(q-h1+.05)/(.20*n)))*pi)); put3(axe,(hx-.10,hy+.10-.30*p,hz-.95+1.15*p),(.55,0,.25),1.3)
        else:
            k=smooth((q-h2-.06)/.22); show(you.root); who((hx,hy+.22,hz-1.95+1.42*k),.05); you.pose(la=(0,2.5+.15*sin(t*13)),ra=(0,2.65),wide=1.4,brow=.1,head=(-.1,0,0)); put3(axe,(hx-.33,hy+.05,hz-1.95+1.42*k+1.92),(0,-.35+.1*sin(t*9),0),1)
            k2=smooth((q-h2-.34)/.18); show(kev.root); who(None,0,(hx+.50,hy-.05,hz-1.1+1.25*k2),-.1); kid(t,wide=1.6); ktoast() if k2>0 else None
        cams(q,[(0,(.3,-6.0,2.3),(.2,-5.4,2.0),(.0,-.5,.22),38,0)],.02)
def s_end(t,T):
    b,c,d=cue('end',1),cue('end',2),cue('end',3,.45); w=.50+.07*t; atticset(w,t); q=t-d; g=smooth((t-b-.45*(c-b))/.25); who((-.40,.20,0),.10)
    hx,hy,hz=.14,-.80,1.02
    if t<c: you.pose(la=(1.1,.55+.12*sin(t*11)*(g<1)),ra=(0,2.6),wide=1.2,brow=-.5,head=(-.28,0,-.25))
    elif q<0: you.pose(la=(1.35,.15),ra=(1.35,.05),wide=1.35,brow=-.1,head=(.22,.08,.15))
    else: you.pose(la=(1.35,.15),ra=(1.35,.05),wide=1.8,brow=.5,head=(-.12,0,.05))
    kid(t,wide=1.1,hop=.10*sin(pi*g),flap=1.2*sin(pi*g)+(.9*abs(sin(t*13)) if q>0 else 0),head=(-.1,0,.1)); kz=kev.z0
    if g<=0: ktoast()
    else: a=Vector(toast.location) ; p0=Vector((.60,-.36,w+.28)); p1=Vector((hx,hy,hz)); show(toast); toast.location=p0.lerp(p1,g)+Vector((0,-.1,.25*sin(pi*g))); toast.rotation_euler=(0,0,.15); toast.scale=(.95,)*3
    if q>=0:
        for i,o in enumerate(bread): v=max(0,q-.03*i); h=3.0*v-3.9*v*v; o.location=((.10+.05*i)*(-1)**i*min(v,.9),(-.05,.05)[i],max(.24,.24+h)); o.rotation_euler=((-1)**i*v*7*(h>0),0,0)
        for i,o in enumerate(bub[:6]): u=(q*1.3+i/6)%1; show(o); o.location=(hx+.1*sin(i*2+u*3),hy-.2,hz+.35+.6*u); o.scale=(.03+.06*u,)*3
    cams(t,[(0,(.3,-5.4,1.4),(.2,-5.0,1.4),(.05,0,1.12),38,0),(c,(.35,-4.7,1.5),(.30,-4.2,1.45),(.12,0,1.30),38,0)],.01*sin(t*3))
_r=stage.reset
def reset2():
    _r(); kev.root.scale=(1,1,1); you.root.scale=(1,1,1); lampb.location=(1.95,1.6,0); lampb.rotation_euler=(0,0,0); you.root.rotation_euler=(0,0,0); [setattr(o,'location',(0,(-.05,.05)[i],.24)) for i,o in enumerate(bread)]; [setattr(o,'rotation_euler',(0,0,0)) for o in bread]
stage.reset=reset2
if __name__=='__main__': run(globals())
