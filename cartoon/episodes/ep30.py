"""Episode 30: tsunami."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H,'..','kit')]
from home import *
cams=framed(.10); q_=random.Random(5)
sd=mat('snd_',(.96,.84,.58),.95,bump=.5,scale=6); wsd=mat('wsd',(.66,.54,.38),.45,bump=.6,scale=4); sea=mat('seaw',(.10,.50,.68),.08,bump=.5,scale=1.6); fo=mat('foam_',(.96,.98,1),.8,emit=.25,bump=.5)
# beach looking out to sea
BE=empty(); box((0,-4.0,-.1),(40,12,.2),sd,BE,bev=0); wet=box((0,12,-.16),(60,22,.2),wsd,BE,bev=0); [ball((x,y,-.12),(r*1.5,r,.12),wsd,BE) for x,y,r in[(q_.uniform(-6,6),q_.uniform(3,14),q_.uniform(.4,1.1)) for _ in range(16)]]; rocks=[ball((x,y,0),(r*1.2,r,r*.8),mat('rkb',(.38,.34,.34),.8,bump=.8),BE) for x,y,r in((-3.0,6,.6),(2.9,5,.45),(4.2,9,.8),(-5,10,.9),(-1.6,11,.5))]
SEA=box((0,36,-.1),(90,40,.4),sea,bev=0); cm=mat('cld',(1,1,1),.9,emit=.25,bump=.2); CL_=empty(); [ball((-12+4*i+dx,40,9+1.1*((i*7)%3)+dz),(r*1.6,.6,r),cm,CL_) for i in range(7) for dx,dz,r in((0,0,1.1),(-1.3,-.2,.75),(1.3,-.1,.8))]
WV=empty(); wm2=mat('wvm',(.08,.42,.62),.12,bump=.5,scale=1.2); 
def curl(h=3.2,w=34,n=14):
    P=[(0,0),(-.5,.5),(-.8,1.2),(-.85,2.0),(-.6,2.7),(-.9,3.15),(-1.5,3.2),(-1.2,3.6),(-.3,3.7),(.9,3.2),(2.2,2.0),(4,.8),(7,0)]; V=[(x,y_,z*h/3.7) for x in(-w/2,w/2) for y_,z in P]; k=len(P); return poly(V,[(i,i+1,k+i+1,k+i) for i in range(k-1)],wm2,WV)
curl(); WF=[ball((-17+.62*i,-1.25+.25*((i*7)%3),3.05+.22*((i*5)%3)),(.55,.45,.40),fo,WV) for i in range(56)]; WB=[ball((-17+1.0*i,-.25,.10),(.7,.5,.35),fo,WV) for i in range(35)]
def fish(c,k=1): e=empty(); m=mat('fsh%d'%int(c[0]*99),c,.3,bump=0); ball((0,0,0),(.22*k,.07*k,.12*k),m,e); poly([(.18*k,0,0),(.36*k,0,.13*k),(.36*k,0,-.13*k)],[(0,1,2)],m,e,solid=.02); ball((-.13*k,-.055*k,.03*k),.025*k,dark,e); return reg(e)
FI=[fish(c,1.15) for c in((1,.55,.12),(.30,.65,.95),(.95,.35,.45),(.98,.80,.20),(.45,.80,.45))]
sb=empty(); sbm=mat('sbm',(.98,.38,.52),.25,bump=0); ball((0,0,0),(.19,.045,.62),sbm,sb); box((0,-.035,0),(.045,.02,1.12),white,sb,bev=.01); [box((0,-.04,z),(.30,.015,.06),mat('sbs',(1,.85,.2),.3),sb,bev=0) for z in(-.22,.22)]
ph=phone(); umb=empty((-2.3,2.0,0)); cyl((0,0,.9),.03,1.9,white,umb); cyl((0,0,1.85),.95,.35,redm,umb,r2=.02); ball((.4,-.2,.05),(.5,.3,.05),mat('twl',(.3,.6,.9),.9),umb)
# hill town
HT=empty(); gz=mat('hgz',(.42,.68,.32),.95,bump=.5,scale=5); pth=mat('pth',(.86,.74,.54),.9,bump=.4); stm=mat('stm',(.72,.70,.68),.8,bump=.3)
tower=empty(); tw_=mat('twr',(.93,.88,.80),.7); box((0,0,3.2),(2.2,1.8,6.4),tw_,tower,bev=.05); [box((x,-.92,.9+1.1*j),(.5,.06,.6),mat('twg',(.45,.75,.95),.2,emit=.4,bump=0),tower,bev=0) for x in(-.6,.0+.0,.6) for j in range(5)]; box((0,0,6.45),(2.4,2.0,.14),stm,tower)
def hill(n=9,dx=.62,dz=.42): e=empty(); [box((i*dx,1.0,i*dz/2-.3),(dx+.02,5,i*dz+.6),gz,e,bev=.05) for i in range(n)]; [box((i*dx-.02,-.9,i*dz+.02),(dx*.96,.9,.06),stm,e,bev=.02) for i in range(n)]; box((n*dx+3-.31,1.0,n*dz/2-.3),(6,5,n*dz+.6),gz,e,bev=.05); return reg(e)
HI=hill(); sgn=empty(); cyl((0,0,.6),.04,1.3,steel,sgn); box((0,-.03,1.35),(.72,.05,.52),mat('sgb',(.12,.45,.85),.4),sgn,bev=.03); poly([(-.24,-.07,1.18),(.24,-.07,1.18),(.24,-.07,1.50)],[(0,1,2)],white,sgn,solid=.01); 
cars=[]
for i,c in enumerate(((.95,.72,.12),(.35,.60,.90),(.90,.35,.32),(.55,.80,.55))):
    if i==0: k=make_car()
    else:
        k=empty(); m=mat('cr%d'%i,c,.3); box((0,0,.42),(2.3,1.15,.5),m,k,bev=.16); box((.05,0,.90),(1.3,1.0,.50),m,k,bev=.14); box((.05,-.50,.92),(1.1,.03,.32),mat('glass',(0,0,0)),k,bev=0); [cyl((x,y,.2),.25,.2,dark,k,rot=(pi/2,0,0)) for x in(-.7,.7) for y in(-.52,.52)]; [ball((-1.16,y,.48),(.05,.13,.10),mat('lamp',(0,0,0)),k) for y in(-.38,.38)]
    cars.append(k)
rd=mat('road',(.30,.31,.35),.9,bump=.4,scale=14); road=empty(); box((0,0,-.02),(40,2.6,.06),rd,road,bev=0)
KD=[Pal((.95,.45,.40),(.12,.09,.08),(.94,.76,.60),1),Pal((.35,.60,.90),(.10,.08,.08),(.92,.72,.56)),Pal((.98,.80,.25),(.14,.10,.09),(.94,.76,.60)),Pal((.50,.78,.50),(.20,.12,.08),(.88,.66,.50),1)]
for p in KD: ball((0,-.02,.42),(.27,.25,.10),mat('kcap',(1,.85,.10),.5),p.head); cyl((0,-.10,.37),.31,.03,mat('kcap',(0,0,0)),p.head); box((0,.24,.26),(.30,.16,.32),redm,p.body,bev=.05)
TP=empty(); box((0,1.2,-.6),(9,6.5,1.2),gz,TP,bev=.2); [pine((x,y,0),.7) for x,y in()]; ben=empty((1.0,1.6,0),TP); box((0,0,.42),(1.2,.35,.08),wood,ben); [box((x,0,.2),(.08,.3,.4),dwood,ben) for x in(-.45,.45)]; low=box((0,26,-5.2),(70,44,.4),sea,bev=0); roofs=empty(); [box((x,y,-4.9),(1.3,1.1,1.6),mat('rf%d'%(i%3),((.95,.85,.65),(.75,.85,.90),(.92,.70,.62))[i%3],.8),roofs,bev=.03) for i,(x,y) in enumerate(((-5,10),(-2.4,12),(3.4,11),(6,13),(.6,15)))]; [poly([(x-.8,y-.7,-4.1),(x+.8,y-.7,-4.1),(x+.8,y+.7,-4.1),(x-.8,y+.7,-4.1),(x-.8,y,-3.4),(x+.8,y,-3.4)],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5)],redm,roofs) for x,y in((-5,10),(-2.4,12),(3.4,11),(6,13),(.6,15))]
ALL+=[BE,SEA,CL_,WV,sb,umb,tower,sgn,*cars,road,*[p.root for p in KD],TP,low,roofs]
FG=field(trees=(),flowers=10,seed=30)
def beach(k=1): sky((.50,.72,.92),.62); lights(560,180,250); show(BE); show(SEA); show(CL_)
def wave(y,z=0,k=1,t=0): put3(WV,(0,y,z),(0,0,0),k); [setattr(o.location,'z',3.05+.22*((i*5)%3)+.12*sin(t*6+i)) for i,o in enumerate(WF)]
def surfer(t,x,y,r=0,z=0,on=1,**k): who(None,0,(x,y,z),r); kid(t,**{**dict(wide=1.2),**k}); show(sb,on); sb.location=(x+.24*cos(r)+.05*sin(r),y+.24*sin(r)-.05*cos(r),kev.root.location.z+.60); sb.rotation_euler=(.06,.10+.04*sin(t*6),r)
def flop(t,i,x,y,r=0): o=FI[i]; h=abs(sin(t*7+i*1.7)); show(o); o.location=(x,y,.10+.28*h); o.rotation_euler=(.5*sin(t*13+i),.7*sin(t*15+i*2),r)
def runner(t,w=1,sp=14,a=1.1): you.pose(la=(a*sin(t*sp),.3),ra=(-a*sin(t*sp),.3),wide=1.6,brow=.4,hop=.07*abs(sin(t*sp)),lean=.15); you.legs.rotation_euler=(.85*sin(t*sp),0,0)
def s_sea(t,T):
    b=cue('sea',1); beach(); y=17+7*smooth(t/T); SEA.location=(0,y+20-(0),-.12); show(umb); [flop(t,i,x,yy,i) for i,(x,yy) in enumerate(((-1.1,1.6),(.2,2.6),(1.5,1.3),(.9,4.0),(-.6,4.8)))]
    who((-.45,-.30,0),pi-.45 if t<b else .35); you.pose(la=(.1,.4) if t<b else (0,1.9),ra=(.1,.4) if t<b else (.9,1.9),wide=1.2 if t<b else 1.7,brow=.3,head=(0,0,.35*sin(t*5)),hop=.04*abs(sin(t*12))*(t>b)); surfer(t,.50,-.60,-.05,hop=.07*abs(sin(t*8)))
    cams(t,[(0,(.0,-5.9,1.7),(.0,-5.5,1.65),(.03,0,1.15),38,0)],.01)
def s_back(t,T):
    b,c=cue('back',1),cue('back',2); m=b+.45*(c-b); beach()
    if t<c:
        d=smooth((t-b)/(m-b)) if t<m else 1; SEA.location=(0,44,-.12); r_=smooth((t-m)/(c-m)); wave(42-26*r_,-3.6*(1-smooth((t-m+.1)/.5))-.0,1.15,t) if t>m-.1 else None; [flop(t,i,x,yy,i) for i,(x,yy) in enumerate(((-1.2,2.0),(.2,3.0),(1.4,1.7)))]
        who((-.48,-.5,0),pi-.35 if t>b else .3); you.pose(la=(0,2.1+.3*sin(t*16)) if t>m or t<b else (.1,.5),ra=(0,2.1-.3*sin(t*16)) if t>m or t<b else (1.5,.3),wide=1.7,brow=.5,hop=.05*abs(sin(t*13))*(t>m)); surfer(t,.50,-.75,pi+.25 if t>b else -.1,hop=.12*abs(sin(t*10))*(t>m),flap=.5); cams(t,[(0,(.0,-6.1,1.6),(.0,-5.6,1.6),(.03,0,1.25),38,0)],.01+.02*sin(t*25)*r_)
    else: q=t-c; SEA.location=(0,44,-.12); wave(15-6*q,0,1.1,t); who((-.35,-.5-1.3*q,0),.1); runner(t); surfer(t,.48,-.8-1.0*q,-.1,run=t*22,flap=1.0*abs(sin(t*20)),wide=1.8); stream(PF,t,(-.3,-.1-1.2*q,.05),(0,1.0,.4),1.9,.15,1,.3); cams(q,[(0,(.0,-6.2,1.2),(.0,-6.6,1.1),(.03,0,1.30),38,0)],.03*sin(q*25))
def s_fish(t,T):
    b,c=cue('fish',1),cue('fish',2); beach(); SEA.location=(0,44,-.12); y=34-3.2*t; wave(y,0,1.05,t)
    if t<b: who((-.40,-.35,0),.55); you.pose(la=(1.3,.1),ra=(1.3,.1),wide=1.4,brow=-.2,lean=.45,head=(.1,0,0)); show(FI[0]); FI[0].location=(-.02,-1.0,.72+.08*abs(sin(t*14))); FI[0].rotation_euler=(.3*sin(t*19),.5*sin(t*23),.5); [flop(t,i,x,yy,i) for i,x,yy in((1,.15,-.1),(2,-1.1,.5),(3,1.2,.8))]; surfer(t,.62,-.55,-.2,peck=.6*max(0,sin(t*9)))
    elif t<c: who((-.40,-.35,0),pi-.6); you.pose(la=(.2,.6),ra=(1.75,.15),wide=1.2,brow=.0,head=(-.05,0,0)); show(ph); ph.location=(-.02,.30,1.35); ph.rotation_euler=(0,0,pi-.5); surfer(t,.55,-.45,.15,wide=1.0,flap=.9,head=(0,.25,0))
    else: who((-.40,-.45,0),.15); you.pose(la=(0,2.3+.3*sin(t*17)),ra=(0,2.3-.3*sin(t*17)),wide=1.8,brow=.6,hop=.06*abs(sin(t*14))); surfer(t,.52,-.75,-.15,wide=1.8,hop=.08*abs(sin(t*16)),flap=1.0)
    cams(t,[(0,(.05,-5.3,1.45),(.05,-5.0,1.4),(.03,0,1.12),38,0)],.01)
def climb(t,x0,v=1.0): x=x0+v*t; i=max(0,(x+.31)/.62); return x,max(0,min(9,math.floor(i)))*.42+.42*0
def s_up(t,T):
    b,c,d=cue('up',1),cue('up',2),cue('up',3); day(); show(FG)
    if t<c: show(HI); HI.location=(-.9,.9,.02); show(sgn); sgn.location=(-1.25,-.2,0); u=max(0,t-.15)*1.05; x=-1.35+u; i=max(0,math.floor((x+.9+.31)/.62)+0); z=i*.42*(x>-1.2)+.05; who((x,.0,z),1.35); runner(t); surfer(t,x+.68,-.2,1.3,z=(i+1)*.42+.05,run=t*22,flap=.9*abs(sin(t*18))); cams(t,[(0,(-.5,-6.3,1.6),(.35,-6.1,2.1),(.0+.35*min(1,t/c),0,1.35+.5*t/c),38,0)],.01)
    else: q=t-c; show(tower); tower.location=(.0,1.6,0); z=min(6.5,1.2+3.4*q); u=smooth(q/(d-c)); who((-.35,1.15,6.50),.1); you.pose(la=(0,2.5+.2*sin(t*12)),ra=(0,2.5-.2*sin(t*12)),wide=1.3,brow=-.1,hop=.06*abs(sin(t*12))); surfer(t,.45,1.05,-.1,z=6.52); k=smooth(q/(d-c+.4)); cams(q,[(0,(.1,-7.0,1.3+5.9*k),(.1,-7.0,1.3+5.9*k),(.03,0,2.0+4.9*k),36,0)],0)
def s_foot(t,T):
    b=cue('foot',1); day(); show(FG); show(road); road.location=(0,1.5,0)
    for i,k in enumerate(cars): show(k); k.location=(-3.6+2.55*i,1.5,.02*abs(sin(t*17+i))); k.rotation_euler=(0,0,pi)
    x=-1.0+.75*t; who((x,-.25,0),1.2); runner(t); surfer(t,x+.78,-.5,1.25,run=t*23,flap=.8*abs(sin(t*19))); cams(t,[(0,(-.35,-5.7,1.5),(.35,-5.4,1.4),(.18,0,1.12),38,0)],.01)
def s_wait(t,T):
    b,c=cue('wait',1),cue('wait',2); day(); show(FG); 
    if t<c:
        show(HI); HI.location=(1.0,1.6,.02); show(sgn); sgn.location=(-.9,.9,0)
        for i,p in enumerate(KD): x=-2.9+.72*i+.85*t; st=max(0,math.floor((x-1.0+.31)/.62)); p.at(x,(.55,.15)[i%2]+.1,st*.42*(x>.7)+.03,1.35,.92); p.pose(f=1.0*sin(t*14+i*2),hop=.07*abs(sin(t*14+i*2)),run=t*14+i*2,mouth=1.4,head=(0,0,-.5))
        xk=-1.6+.62*t; who((xk,-.65,0),1.2); runner(t); surfer(t,xk+.85,-.85,1.2,run=t*22,flap=.8); cams(t,[(0,(-.35,-6.3,1.6),(.3,-5.9,1.6),(.05,0,1.12),38,0)],.01)
    else: q=t-c; show(FG,0); show(TP); show(low); show(roofs); [(p.at(-1.05+.68*i,.55+.15*(i%2),0,.1*(1.5-i),.95),p.pose(la=2.3,ra=2.3,hop=.14*abs(sin(t*10+i)),mouth=2)) for i,p in enumerate(KD)]; who((-.35,-.5,0),.1); you.pose(la=(0,2.5),ra=(0,2.5),wide=1.2,hop=.10*abs(sin(t*11)),brow=-.1); surfer(t,.50,-.65,-.1,hop=.10*abs(sin(t*9)),flap=.9); cams(q,[(0,(.05,-5.9,1.6),(.05,-5.5,1.6),(.03,0,1.12),38,0)],0)
def s_stay(t,T):
    b=cue('stay',1); day(.9); show(TP); TP.location=(0,-1.9,0); show(roofs); show(low); k=smooth((t-b+.1)/1.0); low.location.z=-5.2+(1.0 if t<b else 1.0+1.2*k); put3(WV,(0,30-15*k,low.location.z+.1),(0,0,0),(1,1,.75+.35*k)) if t>b-.1 else None; who((-.45,-.55,0),pi-.4 if t>b else .2); you.pose(la=(0,1.1),ra=(.2,1.5) if t>b else (1.5,.4),wide=1.6 if t>b else 1.1,brow=.5 if t>b else -.3,hop=.04*abs(sin(t*14))*(t>b)); surfer(t,.48,-.75,pi+.3 if t>b else -.1,hop=.10*abs(sin(t*11))*(t>b),flap=.4)
    cams(t,[(0,(.0,-6.3,2.3),(.0,-6.1,2.4),(.03,0,.90),38,0)],.01)
def s_end(t,T):
    b,c,d,e_=[cue('end',i) for i in(1,2,3,4)]; Z=e_+.95; q=t-Z; day(); show(TP); show(roofs); show(low); low.location.z=-3.9
    [(p.at(-1.05+.68*i,.75+.15*(i%2),0,.1*(1.5-i),.92),p.pose(la=.3 if t<b or t>d else 2.2,ra=.3 if t<b or t>d else 2.2,hop=.08*abs(sin(t*10+i))*(b<t<d),mouth=1.3 if t<d else 2.2,head=(0,0,.25*(1.5-i)*(t>d)))) for i,p in enumerate(KD)]
    who((-.45,-.45,0),.1 if t<c else .75); you.pose(la=(.1,.5) if t<b or t>c else (0,2.3),ra=((.1,.5) if t<b else (0,2.3) if t<c else (.1,1.2) if t<d else (1.5,.4)),wide=1.1 if t<d else 1.75,brow=.0 if t<d else .45,hop=.06*abs(sin(t*12))*(b<t<c),lean=.12*(1-smooth(t/.3)))
    if q<0: surfer(t,.48,-.75,-.05,hop=.08*abs(sin(t*9)),wide=1.1,flap=.6); g=0
    else: k=smooth(q/.35); sb.rotation_euler; kx=.48+.25*k+1.1*max(0,q-.35)**1.6; zz=.06+.30*sin(pi*min(1,q/.35)); who(None,0,(kx,-.75+.9*max(0,q-.3),zz+.08),1.1); kid(t,flap=1.2,wide=1.5,head=(0,0,-.5),run=None); show(sb); sb.location=(kx,-.75+.9*max(0,q-.3),zz+.05); sb.rotation_euler=(pi/2,0,1.45 if 1 else 0); sb.rotation_mode='XYZ'; sb.rotation_euler=(pi/2,0,pi/2-.15); stream(PF,t,(kx-.5,-.75,.05),(-.8,0,.3),2,.10,1,.1,q>.35)
    cams(t,[(0,(.05,-5.9,1.6),(.05,-5.5,1.6),(.03,0,1.10),38,0),(c,(.2,-5.0,1.4),(.15,-4.7,1.35),(.05,0,1.08),38,0)],.01)
_r=stage.reset
def reset2(): _r(); you.root.rotation_euler=(0,0,0); low.location.z=-5.2; TP.location=(0,0,0); WV.scale=(1,1,1)
stage.reset=reset2
if __name__=='__main__': run(globals())
