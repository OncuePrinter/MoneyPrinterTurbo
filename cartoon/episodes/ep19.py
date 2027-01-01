"""Episode 19: bee swarm."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H,'..','kit')]
from stage import *; from extras import *
rg=random.Random(15); G=empty(); cyl((0,6,-.5),45,1,mat('mdw',(.46,.68,.30),.95,bump=.6,scale=6),G,bev=0,v=64)
[ball((-26+7*i,30+3*(i%2),-1),(6,3,random.uniform(2.6,4.6)),mat('hl2',(.36,.60,.34),.9,bump=.5,scale=3),G) for i in range(9)]
[setattr(bigtree(q[:2]+(0,),q[2]),'parent',G) for q in((-4.4,6.5,1.05),(3.8,7.5,1.2),(-9,9,1.2),(9,9,1.1),(-1.0,13,1.2),(14,8,1.1),(-14,8,1.1))]
FC=((1,.45,.60),(1,.85,.25),(.60,.50,.95),(1,1,1))
for i in range(80):
    x,y=rg.uniform(-11,11),rg.uniform(.9,9); h=rg.uniform(.14,.30); cyl((x,y,h/2),.012,h,mat('stm',(.25,.50,.20),.8),G,bev=0,v=5); ball((x,y,h),(.07,.07,.045),mat('fw%d'%(i%4),FC[i%4],.7,bump=0),G); ball((x,y-.03,h+.03),.028,mat('fc',(.95,.65,.10),.7,bump=0),G)
for i in range(26): x,y=rg.uniform(-3,3),rg.uniform(-2.6,-.9); ball((x,y,.05),(.055,.055,.035),mat('fw%d'%(i%4),(0,0,0)),G)
cl=[ball((-22+7.5*i,40,13+3*sin(i*3)),(2.8,1.4,1.2),mat('cld',(1,1,1),.9,emit=.35,bump=0),G) for i in range(7)]
hm=mat('hive',(.93,.66,.22),.8,bump=.5,scale=16)
def mkhive(p=None):
    e=empty((0,0,0),p); [torus((0,0,.07+.115*i),r_,.075,hm,e) for i,r_ in enumerate((.27,.29,.275,.23,.15))]; ball((0,0,.26),(.27,.27,.26),hm,e); ball((0,0,.55),(.10,.10,.09),hm,e); cyl((0,-.30,.15),.075,.12,dark,e,rot=(pi/2,0,0)); return e
hive=mkhive(); khive=mkhive(empty((0,0,.0),kev.head)); khive.parent.location=(0,-.0,.02); khive.scale=(.86,.86,.86); [ball((s*.085,-.315,.215),(.045,.02,.052),white,khive.parent) for s in(-1,1)]; [ball((s*.085,-.335,.215),(.022,.012,.027),dark,khive.parent) for s in(-1,1)]; kh=khive.parent
by=mat('beeY',(1,.76,.12),.5,emit=.12,bump=0); bk=mat('beeK',(.05,.04,.04),.5,bump=0); wg=mat('beeW',(.92,.97,1),.3,alpha=.7,emit=.2,bump=0); bees=[]
for i in range(44):
    e=empty(); ball((0,0,0),(.075,.048,.050),by,e); [torus((x,0,0),.036,.016,bk,e,rot=(0,pi/2,0)) for x in(-.005,.035)]; ball((-.075,0,.01),(.033,.036,.034),bk,e); ws=[ball((.01,s*.035,.055),(.03,.018,.045),wg,e,rot=(s*-.6,.3,0)) for s in(-1,1)]; e['ph']=rg.random()*6.28; bees.append(e)
stump=empty(); cyl((0,0,.17),.30,.34,dwood,stump,r2=.26); cyl((0,0,.35),.25,.02,mat('ring',(.80,.60,.38),.8),stump)
pond=water('pnd',(.10,.45,.62),-30,30,-20,1.0,alpha=.62); reeds=empty(); [cyl((x,1.1+.2*sin(x*5),.4),.02,.9,mat('stm',(0,0,0)),reeds,bev=0,v=5) for x in(-2.2,-2,-1.7,1.6,1.9,2.3)]; bank=box((0,16,-.35),(80,30,.8),mat('mdw',(0,0,0)),reeds,bev=0); under=box((0,1.02,-2.1),(60,.1,4.0),mat('und',(.05,.34,.55),.8,emit=.35,bump=.1),reeds,bev=0)
tint=box((0,-.62,-2.05),(60,.02,4.0),mat('tint',(.25,.65,.85),.3,alpha=.14,bump=0),reeds,bev=0); topw=box((0,.2,-.03),(60,1.62,.05),mat('topw',(.55,.85,.95),.15,alpha=.55,bump=.3,scale=3),reeds,bev=0); bub=[ball((0,0,0),.04,mat('bb',(.9,.98,1),.2,emit=.4,bump=0)) for _ in range(12)]; rings=[torus((0,0,0),1,.03,mat('rf',(.9,.98,1),.5,emit=.4,bump=0)) for _ in range(3)]; drops=[ball((0,0,0),.05,mat('rf',(0,0,0))) for _ in range(24)]
alarm=[torus((0,0,0),1,.045,mat('alm',(1,.12,.10),.4,emit=1.6,bump=0)) for _ in range(4)]; dust=[ball((0,0,0),.1,mat('dst',(.86,.80,.68),1,alpha=.6,bump=0)) for _ in range(10)]
cover=empty((0,0,0),you.body); jm=mat('jacket',(0,0,0)); [ball((0,0,.70+.14*i),(r_,r_*.95,.12),jm,cover) for i,r_ in enumerate((.36,.39,.39,.36,.29))]; box((0,-.355,.94),(.40,.10,.13),dark,cover,bev=.05); ceye=[ball((s*.10,-.41,.94),(.045,.02,.052),white,cover) for s in(-1,1)]; [ball((s*.10,-.43,.94),(.022,.014,.028),dark,cover) for s in(-1,1)]
car,wins=carcut((.25,.62,.78)); glass=box((.15,-.95,1.52),(2.85,.03,1.52),mat('glf',(.75,.92,1),.05,alpha=.05,bump=0),car,bev=0); door=box((.15,-.98,.52),(2.9,.08,.62),mat('carm',(0,0,0)),car,bev=.05)
# arm closeup
armc=empty(); sk=mat('skin',(0,0,0)); cyl((0,0,0),.34,2.6,sk,armc,rot=(0,pi/2,0),r2=.42); [ball((1.35+.13*i,0,0),(.13,.50,.50),jm,armc) for i in range(5)]; bumps=[ball((x,-.24,z),(.13,.07,.12),mat('bmp',(.95,.35,.30),.5,bump=0),armc) for x,z in((-.12,.18),(-.75,.02),(.55,.22))]; stg=empty((-.12,-.33,.22)); cyl((0,-.12,0),.035,.26,dark,stg,rot=(pi/2,0,0),r2=.006,bev=0); sac=ball((0,-.27,0),(.065,.075,.065),mat('sac',(.85,.75,.30),.3,emit=.3),stg); ball((0,-.36,.03),.05,by,stg)
card=empty(); box((0,0,0),(.78,.03,.52),mat('crd',(.30,.35,.85),.3,bump=0),card,bev=.02); box((0,-.02,.10),(.78,.02,.08),dark,card,bev=0); box((-.18,-.022,-.06),(.12,.02,.09),brass,card,bev=.01); gl=empty((.26,-.10,-.24),card); ball((0,0,0),(.17,.16,.16),mat('scarf',(0,0,0)),gl); [ball((.13+.11*i,-.02,-.12*i-.05),(.15,.16,.14),jm,gl) for i in range(5)]
spots=[ball((x,-.30+.03*abs(x)*3,z),(.045,.03,.045),mat('bmp',(0,0,0)),you.head) for x,z in((-.23,.16),(.20,.10),(.02,.10),(-.05,.30),(.26,.24),(-.27,.27))]+[ball((x,y,z),(.05,.05,.05),mat('bmp',(0,0,0)),you.head) for x,y,z in((-.30,-.15,.55),(.18,-.22,.60))]
clinic=empty(); box((0,0,1.3),(2.8,1.2,2.6),white,clinic); box((0,-.62,.75),(.8,.06,1.5),mat('drc',(.45,.75,.90),.3),clinic); [box((0,-.64,2.05),s,redm,clinic,bev=.01) for s in((.6,.06,.2),(.2,.08,.6))]
ALL+=[G,hive,kh,*bees,stump,pond,reeds,*bub,*rings,*drops,*alarm,*dust,cover,car,armc,stg,card,*spots,clinic]
def day(): sky((.42,.68,1),.57); lights(770,170,300,kc=(1,.90,.68)); show(G)
def bee(i,p,face=0,t=0): e=bees[i]; show(e); e.location=p; e.rotation_euler=(.2*sin(t*30+i),0,face); [setattr(w,'scale',(.03,.018,.045*(.5+.5*abs(sin(t*40+i))))) for w in e.children[-2:]]
def swarm(t,c,r,n=44,sp=3.2,face=None):
    for i in range(n): a=t*sp*(1+.3*(i%3))+bees[i]['ph']; b=i*2.4; k=.45+.55*((i*7)%10)/10; x,y,z=r[0]*k*cos(a+b),r[1]*k*sin(a*1.3+b),r[2]*k*sin(a*.9+b*1.7); bee(i,(c[0]+x,c[1]+y,c[2]+z),(face if face is not None else a+b+pi),t)
def runp(t,sp=20): you.pose(la=(1.4*sin(t*sp),.1),ra=(-1.4*sin(t*sp),.1),lean=.28,hop=.13*abs(sin(t*sp)),wide=1.6,brow=.55); you.legs.rotation_euler=(.65*sin(t*sp),0,0)
def s_hive(t,T):
    b=cue('hive',1); k=.30; day(); show(stump); stump.location=(.42,-.55,0); show(hive); who((-.40,-.45,0),1.35 if t<k+.5 else .3,(1.0,.55,0),-.4)
    if t<k: u=t/k; hive.location=(.42,-.55,.36+.01*sin(t*30)); you.pose(la=(.9*sin(t*12),.2),ra=(-.9*sin(t*12),.2),lean=-.15*u,wide=1.1); you.legs.rotation_euler=(.55*smooth((t-k+.35)/.3),0,0); kid(t); [bee(i,(.42+.35*cos(t*4+i*2),-.7+.2*sin(t*5+i),.9+.15*sin(t*6+i*2)),t*4+i*2,t) for i in range(4)]
    else:
        q=t-k; hive.location=(.42+2.0*min(q,.45),-.55+1.5*min(q,.45),.36+3.0*q-5.2*q*q if q<.62 else .20); hive.rotation_euler=(0,q*9 if q<.62 else 5.6,0)
        you.pose(la=(0,1.4 if q<.45 else 2.4+.3*sin(t*22)),ra=(0,1.4 if q<.45 else 2.4-.3*sin(t*22)),lean=-.15 if q<.45 else 0,wide=1.2 if q<.45 else 1.8,brow=0 if q<.45 else .6,hop=.1*abs(sin(t*14))*(q>.45)); you.legs.rotation_euler=(-1.0*max(0,1-q*3),0,0); panic(t)
        if q>.25: v=smooth((q-.25)/.8); swarm(t,(.95-.55*v,.1-.2*v,.75+.95*v),(.15+1.0*v,.2+.6*v,.15+.75*v))
    cams(t,[(0,(-1.1,-5.2,.75),(-.9,-4.9,.75),(.12,0,.92),38,0),(k+.55,(.35,-5.0,1.2),(.25,-4.5,1.15),(.05,0,1.05),40,0)],.02)
def s_run(t,T):
    b=cue('run',1); day(); G.location=((t*3.4)%7-3.5,0,0); who((-.55,-.6,0),-pi/2+.3,(-.95,-.05,0),-pi/2+.3); runp(t); panic(t,hop=.12*abs(sin(t*18)))
    for i in range(44): u=(i%11)/11; w=.55*u; a=t*5+i*1.7; bee(i,(.15+1.1*u+.08*sin(a),-.55+w*.6*sin(i*2.4)+.06*cos(a),1.12+w*cos(i*2.4)+.06*sin(a*1.3)),.0,t)
    for i,o in enumerate(dust): u=(t*2+i/10)%1; show(o); o.location=(-.4+1.3*u,-.6+.2*sin(i*2),.08+.25*u); o.scale=(.05+.11*u,)*3
    cams(t,[(0,(.05,-5.9,1.4),(.05,-5.5,1.35),(.05,0,1.0),42,0),(b,(.2,-6.6,1.9),(.2,-7.4,2.1),(.2,0,1.0),42,0)])
def s_water(t,T):
    b=cue('water',1); day(); show(G,0); [show(c) for c in G.children[1:17]]; show(reeds); pond.location=(0,-2.9,-1); pond.location.y=-9.5+0; q=t-b
    pond.location.y=-9.5; dz=0
    if t<.30: u=t/.3; z=.9-1.7*u*u
    elif t<b: z=-1.55+.05*sin(t*4)
    else: z=-1.55+.95*max(0,sin(min(1,q/.95)*pi))**.7
    who((-.05,.35,z),.0,None); show(kev.root,0); you.pose(la=(0,2.6 if t<.35 else 1.1+.3*sin(t*5)),ra=(0,2.6 if t<.35 else 1.1-.3*sin(t*5)),wide=1.5,brow=.3 if q<.2 else .6,head=(-.15,0,0),blink=False); you.legs.rotation_euler=(.3*sin(t*9),0,0)
    swarm(t,(.0,.25,.78),(1.0,.35,.28),44,2.6)
    for i,o in enumerate(bub): u=(t*.7+i/12)%1; show(o,t>.35); o.location=(-.05+.12*sin(i*2+u*5),-.15,z+1.15+(-.05-z-1.15)*u); o.scale=(.025+.02*(i%3),)*3
    for i,o in enumerate(rings[:2]): u=(t*.8+i*.5)%1; show(o); o.location=(-.05,.2,.02); o.scale=(.4+.9*u,.25+.4*u,.5*(1-u)+.05)
    for i,o in enumerate(drops): v=(t-.22); a=i*2.4; show(o,0<v<.6); o.location=(-.05+(.3+1.2*v)*cos(a),.25+.3*sin(a),3.0*v*(.6+.2*(i%3))-5.5*v*v); o.scale=(.05,)*3
    cams(t,[(0,(.0,-5.8,.35),(.0,-5.4,.25),(.0,0,-.15),42,0)])
def s_swat(t,T):
    b,c=cue('swat',1),cue('swat',1,.45); day(); who((-.42,-.6,0),.35,(-1.0,.25,0),.4); panic(t,hop=.05*abs(sin(t*12)))
    if t<b: a=sin(t*17); you.pose(ra=(1.6+.8*a,.1),la=(1.6-.8*a,.1),wide=1.4,brow=-.4,head=(0,0,.3*a)); [bee(i,(.15+.6*cos(t*3.5+i*2.1),-.8+.3*sin(t*4+i*2.1),1.25+.45*sin(t*5+i*1.3)),t*3.5+i*2.1+pi,t) for i in range(6)]
    else:
        q=t-b; you.pose(ra=(1.5,.35),la=(.2,.5),wide=1.2+.5*(q>.5),brow=-.2+.7*(q>.5),head=(0,0,.45)); bee(0,(.42,-1.02,.98),0,0); bees[0].scale=(1.7,.5,1.7); bees[0].rotation_euler=(pi/2,.4,0)
        for i,o in enumerate(alarm): u=((q*1.3)+i/4)%1; show(o,q>.15); o.location=(.42,-.98,.98); o.rotation_euler=(pi/2,0,0); o.scale=(.12+1.0*u,.12+1.0*u,1-u*.7)
        if t>c: v=smooth((t-c)/(T-c)); [bee(i,(.42+(2.0-1.3*v)*cos(i*2.4+t),.2-.9*v+.5*sin(i),1.05+(1.7-1.1*v)*sin(i*2.4+t*.8)),i*2.4+t,t) for i in range(1,44)]
    cams(t,[(0,(.02,-5.0,1.4),(.02,-4.6,1.35),(.02,0,1.02),42,0),(b,(.12,-4.6,1.3),(.12,-4.9,1.35),(.14,0,1.0),42,0)])
def covr(v=1): show(cover,v); 
def s_cover(t,T):
    b=cue('cover',1); u=smooth((t-.25)/.35); day(); who((-.36,-.6,0),.1,(.52,-.7,0),-.15); covr(u>.05); cover.location=(0,0,-.55*(1-u)); show(you.head,1); [show(o,u<.9) for o in [you.head,*you.head.children_recursive]]; [show(o,0) for o in spots]
    you.pose(la=(0,2.55*u+.2) if t<b else (1.2,-.1),ra=(0,2.55*u+.2) if t<b else (1.2,-.1),wide=1.3,hop=.05*abs(sin(t*13)),brow=.4); show(kh,t>.75); kh.location.z=.02+.9*(1-smooth((t-.75)/.25)); kid(t,flap=1.0*(t<1.1),hop=0,wide=1.2)
    swarm(t,(.05,-.6,1.55),(1.05,.7,.45),30,3.4)
    cams(t,[(0,(.05,-4.9,1.4),(.05,-4.5,1.3),(.06,0,.98),42,0),(b,(.06,-4.4,1.3),(.06,-4.0,1.2),(.08,0,.95),42,0)])
def incar(t): show(car); [show(w_) for w_ in wins]; car.location=(0,0,.05); who((.62,-.10,.42),.12,(-.42,-.14,.63),-.05); show(kh)
def s_car(t,T):
    b,sh_=cue('car',0,.45),cue('car',0,.80); day(); incar(t); kid(t,hop=0,head=(0,0,.12*sin(t*3))); covr(t<b); [show(o,t>=b) for o in [you.head,*you.head.children_recursive]]; [show(o,0) for o in spots]; q=t-(T-.75); [setattr(o,'hide_render',t<sh_) for o in(glass,door)]
    you.pose(sit=1,wide=1.1,la=(.4,.3),ra=(.4,.3),head=(0,0,.35*sin(t*3)),blink=blink(t),hop=0 if t>.4 else .3*(1-t/.4))
    for i in range(44): a=i*2.4; h=abs(sin(t*7+i)); k=.30+.70*((i*5)%11)/10; x=.15+1.30*k*cos(a+t*.5); z=1.58+.66*k*sin(a*1.3+t*.7); bee(i,(x,-1.02-.28*h-(.9*(1-smooth(t/sh_))),z),pi/2+pi+.2*sin(i),t)
    cams(t,[(0,(.12,-6.0,1.7),(.12,-5.5,1.65),(.12,0,1.38),40,0)])
def s_sting(t,T):
    b=cue('sting',0,.55); sky((.80,.88,.80),.6); lights(420,240,170); show(you.root,0); show(kev.root,0); show(armc); show(card); G.location=(0,2,-1.2); show(G); u=smooth((t-b+.1)/.22); q=t-b-.02; armc.location=(0,0,.9); card.location=(.75-1.25*u,-.42,1.17); card.rotation_euler=(.0,.10,-.12); show(stg); p=.5+.5*sin(t*11); sac.scale=(.065*(1+.35*p),.075*(1+.2*p),.065*(1+.35*p))
    if q<.06: stg.location=(-.12,-.33,1.12)
    else: w=q-.06; stg.location=(-.12-2.2*w,-.5-.6*w,1.12+2.0*w-3.0*w*w); stg.rotation_euler=(w*9,0,w*7)
    if t>b+.75: v=(t-b-.75); card.location=(.75-1.6*smooth(v/.3)+0,-.42,1.02); 
    [setattr(o,'scale',tuple(x*(1+.10*sin(t*11+i)) for x in(.13,.07,.12))) for i,o in enumerate(bumps)]
    cams(t,[(0,(.0,-3.9,1.6),(.0,-3.4,1.45),(.0,0,1.02),42,0)])
def s_doc(t,T):
    b=cue('doc',1); day(); [show(o) for o in spots]
    if t<b: who((-.12,-.5,0),0,None); show(kev.root,0); k=sin(t*7); you.pose(la=(1.7,-.75),ra=(0,.5),wide=1.2,brow=.5,head=(.10*k,0,.06*k),squash=.05*k,lean=.08*k); [setattr(o,'scale',tuple(x*pop(t-.12*i,.25) for x in(.05,.035,.05))) for i,o in enumerate(spots)]; L=[(0,(.0,-3.7,1.4),(.0,-3.2,1.3),(-.05,0,1.0),42,0)]
    else: show(clinic); clinic.location=(.55,2.2,0); q=(t-b)/(T-b); who((-.55+.8*q,-1.0+1.8*q,0),pi-.7,(-1.0+.8*q,-1.2+1.7*q,0),pi-.7); runp(t,16); show(kh); kid(t,hop=.06*abs(sin(t*12))); L=[(0,(.1,-6.0,1.7),(.1,-5.7,1.6),(.1,.6,1.15),40,0)]
    cams(t if t<b else t-b,L)
def s_end(t,T):
    b,c,d=cue('end',2),cue('end',3),cue('end',4); z=d+.42; q=t-z; day(); incar(t); glass.hide_render=True; [show(o,0) for o in spots]
    if q<0:
        kid(t,hop=0,head=(0,0,.1*sin(t*3)),flap=.5*abs(sin(t*8))*(t<c)); you.pose(sit=1,wide=1.0 if t<c else 1.5,la=(.3,.3) if t<b else (.4,1.2 if t<c else .5),ra=(.3,.3) if t<b else (.4,.3),head=(-.25,0,0) if t<cue('end',1) else (0,0,-.75),blink=t<cue('end',1) and t>.1,brow=0 if t<c else .3,squash=-.05*(t<.4))
        kh.rotation_euler=(0,.06*sin(t*31)*(t>c),0)
        if t>c: [bee(i,(-.42+.28*cos(t*4+i*1.6),-.42+.12*sin(t*5+i),1.15+.35*i/5+.06*sin(t*6+i)),t*4+i*1.6+pi/2+pi/2,t) for i in range(5)]
    else:
        u=smooth(q/.4); [setattr(g_,'hide_render',True) for g_ in(glass,)]; swarm(t,(-.15*(1-u)+.10,-.55,1.50),(.25+1.0*u,.45,.2+.48*u),44,4.0); [setattr(e,'scale',(1.35,)*3) for e in bees]; you.pose(sit=1,wide=1.85,la=(0,2.2+.4*sin(t*24)),ra=(0,2.2-.4*sin(t*24)),brow=.6,head=(0,0,.4*sin(t*18))); panic(t,hop=0); car.rotation_euler=(.0,.035*sin(t*27),0); car.location.z=.05+.05*abs(sin(t*21))
    cams(t,[(0,(.12,-5.3,1.7),(.12,-4.9,1.6),(.12,0,1.36),40,0),(c,(-.20,-3.9,1.55),(-.30,-3.0,1.4),(-.36,0,1.18),42,0),(z,(.12,-5.2,1.65),(.12,-5.7,1.7),(.12,0,1.34),40,0)])
import stage; _r=stage.reset
def reset2(): _r(); G.location=(0,0,0); [setattr(e,'scale',(1,1,1)) for e in bees]; car.rotation_euler=(0,0,0); kh.location.z=.02; kh.rotation_euler=(0,0,0); stg.rotation_euler=(0,0,0); hive.rotation_euler=(0,0,0)
stage.reset=reset2
if __name__=='__main__': run(globals())
