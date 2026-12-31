"""Episode 10: bear."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H,'..','kit')]
from stage import *; from extras import *
g=cyl((0,6,-.5),45,1,grass,bev=0,v=64); path=mat('path',(.66,.52,.34),.95,bump=.5,scale=6); 
for i in range(26): ball((-15+1.2*i,-.2+.35*sin(i*.7),-.02),(1.1,.95+.1*sin(i*2),.045),path)
tm=[mat('t1',(.16,.42,.28),.9,bump=.6,scale=12),mat('t2',(.24,.50,.26),.9,bump=.6,scale=12)]
trees=[]
for i in range(60):
    x=-24+.85*i+random.uniform(-.4,.4); y=random.choice((random.uniform(4.6,7),random.uniform(8,14))); trees.append(pine((x,y,0),random.uniform(1.5,2.6),tm[i%2]))
bush=[ball((-14+1.6*i+random.uniform(-.5,.5),random.uniform(2.6,3.6),.12),(random.uniform(.4,.75),.45,random.uniform(.3,.5)),tm[i%2]) for i in range(20)]; 
fl=[(cyl((x,y,.08),.01,.2,tm[1],bev=0,v=5),ball((x,y,.20),(.05,.05,.03),mat(f'f{i%3}',((.95,.4,.5),(1,.85,.3),(.95,.95,1))[i%3],.6))) for i,(x,y) in enumerate((random.uniform(-9,9),random.choice((random.uniform(1.2,3),random.uniform(-2.4,-1.4)))) for _ in range(46))]
clouds=empty(); [ball((-24+6*i,50,random.uniform(15,24)),(random.uniform(3,5),1.5,random.uniform(1,1.7)),white,clouds) for i in range(9)]
brown=Bear((.50,.31,.18),True,(.72,.54,.36)); black=Bear((.085,.085,.10),False,(.55,.40,.27)); BR=brown.root; BK=black.root
climb=empty((0,1.2,0)); cyl((0,0,3),.24,6.6,trunk:=mat('trunk',(.45,.30,.19),.9,bump=.8,scale=10),climb,bev=0); [cyl((.45*(-1)**i,0,2.0+.9*i),.05,.9,trunk,climb,rot=(0,pi/2-.4*(-1)**i,0),bev=0) for i in range(4)]; [ball((x,y,z),(1.0,.8,.7),tm[1],climb) for x,y,z in((0,.5,6.4),(-.8,.5,5.9),(.8,.5,5.9))]
arrw=poly([(-.16,0,.62),(.16,0,.62),(.16,0,.05),(.42,0,.05),(0,0,-.42),(-.42,0,.05),(-.16,0,.05)],[(0,1,2,3,4,5,6)],mat('arr',(1,.62,.05),.5,emit=.45,bump=0),solid=.05)
dust=[ball((0,0,0),.1,mat('dust',(.80,.68,.50),1,alpha=.55,bump=0)) for _ in range(14)]; stars=[ball((0,0,0),.06,mat('star',(1,.85,.2),.5,emit=2.5,bump=0)) for _ in range(5)]
pot=empty(); hon=mat('hon',(1,.62,.05),.12,emit=.25,bump=0); ball((0,0,.17),(.20,.20,.18),mat('potm',(.80,.45,.25),.35),pot); torus((0,0,.31),.13,.035,mat('potm',(0,0,0)),pot); ball((0,0,.32),(.125,.125,.045),hon,pot); [ball((.17*cos(a),.17*sin(a),.24-.03*i),(.04,.04,.09),hon,pot) for i,a in enumerate((-1.2,-2.0,-.4))]; box((0,-.195,.15),(.17,.02,.10),white,pot,bev=.008)
drip=empty((0,0,0),kev.body); [ball(p,s,hon,drip) for p,s in(((.0,-.20,.20),(.09,.06,.11)),((-.12,-.12,.25),(.07,.08,.06)),((.11,-.14,.12),(.05,.06,.09)))]; drip2=empty((0,0,0),kev.head); ball((0,-.13,.055),(.075,.045,.05),hon,drip2)
trail=[ball((0,0,0),(.09,.07,.02),hon) for _ in range(14)]; lily=empty((0,-.16,.16),kev.body); lily.rotation_euler=(pi/2,0,0); cyl((0,0,.12),.014,.3,tm[1],lily,bev=0); [ball((.06*cos(a),.06*sin(a),.30),(.05,.05,.03),white,lily) for a in(0,1.57,3.14,4.7)]; ball((0,0,.31),.035,mat('yel',(1,.8,.2),.5),lily)
ALL+=[BR,BK,climb,arrw,*dust,*stars,pot,drip,drip2,*trail,lily]
def kshow(): show(kev.root); [show(o,0) for o in(drip,drip2,lily)]
def day(): sky((.42,.66,.95),.85); lights(560,170,260,kc=(1,.93,.78))
def bear(b,x,y,rz,**k): show(b.root); b.z0=k.pop('z',0); b.root.location=(x,y,b.z0); b.root.rotation_mode='XYZ'; b.root.rotation_euler=(0,0,rz); b.pose(**k)
def s_bear(t,T):
    b=cue('bear',1); u=smooth((t-b+.15)/.5); day(); who((-.45,-.4,0),.12,(.55,-.6,0),-.12); 
    bear(brown,.15,2.6,pi/2,rear=.0,mouth=.6*(t>b+.9),z=-2.2+2.2*u,head=(0,.1*sin(t*3),0),walk=0,mad=.6)
    if t<b: you.pose(la=(0,.4),ra=(1.3,.9),wide=1.05,blink=blink(t)); kid(t)
    else: you.pose(la=(0,2.3+.1*sin(t*30)),ra=(0,2.3-.1*sin(t*30)),head=(0,0,0),wide=1.55,brow=.5); panic(t)
    cams(t,[(0,(.05,-4.9,1.25),(.05,-4.5,1.2),(.05,0,.80),42,5),(b,(.05,-6.4,1.5),(.05,-5.4,1.45),(.08,.4,1.02),42,0)])
def s_run(t,T):
    b,c,d=cue('run',1),cue('run',2),cue('run',3); day()
    if t<c:
        X=-9+4.2*t; who((X,-.6,0),-pi/2+.35+pi,None); you.root.rotation_euler.z=pi/2-.25; you.pose(la=(1.4*sin(t*18),0),ra=(-1.4*sin(t*18),0),lean=.3,hop=.13*abs(sin(t*18)),wide=1.45,brow=.45,head=(0,0,-.7*(t>b))); you.legs.rotation_euler=(.6*sin(t*18),0,0)
        who(None,0,(X+.95,-.9,0),pi/2-.3); panic(t); bx=X-6+5.0*smooth(max(0,t-b*.5)/(c-b*.5)); bear(brown,bx,.75,pi+.12,walk=t*20,amp=.85,mouth=.7,mad=.7,hop=.18*abs(sin(t*10)))
        for i in range(8): u=(t*2.2+i/8)%1; o=dust[i]; show(o); o.location=(bx-.9-1.2*u,.7+.3*sin(i*2),.12+.35*u); o.scale=(.10+.22*u*(1-u)*3,)*3
        x=X+.25; cams(t,[(0,(x,-6.8,1.5),(x,-6.8,1.5),(x,0,1.0),40,0),(b,(x-.7,-8.4,1.7),(x-.7,-8.4,1.7),(x-.7,0,1.15),40,0)])
    else:
        show(climb); u=smooth((t-c)/.5); who((-.02,.80,3.55),pi,(-.62,.75,4.35),-.2); you.root.rotation_euler=(0,0,pi*.86 if t<d else pi*.62); you.pose(la=(1.7,-.4),ra=(1.7,-.4),wide=1.5,brow=.5,head=(.35*(t<d),0,0),hop=.03*sin(t*40)); panic(t,hop=.03)
        v=smooth((t-d+.1)/.6); bear(brown,.0,.35,-pi/2,z=0,walk=t*9,amp=.45,mouth=.5,mad=.4); BR.rotation_euler=(0,1.35,pi*1.5); BR.location=(0,.28,-.6+2.5*v if t>=d-.1 else -3); show(BR,t>=d-.1)
        cams(t,[(0,(1.0,-6.2,2.6),(1.0,-5.8,2.7),(0,1,4.0),40,0),(d-.1,(1.6,-8.4,1.5),(1.5,-7.9,1.5),(0,1,2.9),38,0)])
def s_talk(t,T):
    b=cue('talk',1); day(); who((-1.05,-.35,0),.75,(-.45,-1.05,0),.6); you.root.rotation_euler.z=1.0; kev.root.rotation_euler.z=.9; you.pose(ra=(1.0+.25*sin(t*4),.5),la=(1.0-.25*sin(t*4),.5),wide=1.1,blink=blink(t),head=(0,0,0),brow=.15); kid(t,hop=0)
    bear(brown,1.55,.15,-.45 if 0 else .35,mouth=0,head=(.28*smooth((t-b*.6)/.4)*(1),.05*sin(t*3),0),mad=.6*(t<b*.6)-.5*(t>=b*.6)); 
    cams(t,[(0,(-.1,-6.2,1.6),(-.05,-5.8,1.5),(.0,0,.88),38,0),(b,(-.5,-5.2,1.4),(-.4,-4.7,1.35),(.12,-.05,.98),38,0)])
def s_back(t,T):
    day(); u=t/T; who((-.4-1.5*u,-.4-.5*u,0),.95,(-.05-1.5*u,-1.15-.5*u,0),.9); st_=t*7; you.pose(la=(.9,.5),ra=(.9,.5),hop=.05*abs(sin(st_)),wide=1.15,brow=.2); you.legs.rotation_euler=(0,.22*sin(st_),0); kid(t,hop=.05*abs(sin(t*8)),head=(0,0,.2)); bear(brown,2.0,.6,.4,head=(0,.05*sin(t*2),0),mad=.2)
    camera(mix((.1,-7.2,2.9),(-.3,-7.4,3.0),u),(.15,-.1,.7),36)
def s_charge(t,T):
    b,c=cue('charge',1),cue('charge',2); day(); st=c-.10; u=min(1,t/st)
    x=.12; by=9.5-7.6*(u**1.2) if t<st else 1.9+.10*sin((t-st)*30)*max(0,1-(t-st)*3); who((-.35,-.5,0),pi-.15 if t<b else .1,(.55,-.75,0),.0); 
    bear(brown,x,by,pi/2,walk=t*20 if t<st else 0,amp=.8 if t<st else 0,mouth=.8 if t<c+.3 else 0,mad=.8 if t<c+.3 else -.4,hop=.2*abs(sin(t*10))*(t<st),head=(0,0,.5*smooth((t-c-.6)/.4)))
    if t<b: you.root.rotation_euler.z=pi-.15; you.pose(la=(0,.6),ra=(0,.6)); panic(t); kev.root.rotation_euler.z=pi
    else: you.root.rotation_euler.z=.1; you.pose(la=(0,1.25),ra=(0,1.25),wide=1.1,brow=-.35 if t<c else .1,blink=b<t<c+.35,head=(.05,0,.05*sin(t*45)*(t<c))); kid(t,hop=0,head=(.5,0,0),wide=.4 if t<c else 1.5)
    if t>st-.05:
        for i,o in enumerate(dust): q=(t-st+.05)/.9; show(o,q<1); a=i*.7; o.location=(x+1.5*q*cos(a),1.2+.8*q*sin(a),.15+.5*q); o.scale=(.10+.30*q*(1-q)*3,)*3
    cams(t,[(0,(.1,-5.6,1.7),(.1,-5.3,1.6),(.1,1,1.0),38,0),(b,(.08,-5.4,1.2),(.08,-4.6,1.15),(.08,0,.92),40,0)])
def s_hump(t,T):
    b,c,d,e=[cue('hump',i) for i in(1,2,3,4)]; day(); show(kev.root,0); show(you.root,0)
    if t<d:
        bear(brown,0,0,.25,walk=t*5,amp=.18,head=(.15*sin(t*2),.05*sin(t*2.3),0),mouth=.3*(t<b),mad=.5); 
        if t>=b-.1: show(arrw); arrw.location=(-.42,-.1,2.55+.10*sin(t*9)); q=pop(t-b+.1,.3); arrw.scale=(q,q,q)
        cams(t,[(0,(-.1,-6.0,1.6),(-.1,-5.6,1.6),(0,0,1.1),38,0),(b-.1,(-.5,-3.9,1.9),(-.45,-3.4,1.9),(-.35,0,1.75),38,0),(c,(-.1,-6.0,1.5),(-.1,-5.5,1.5),(-.05,0,1.15),38,0)])
    else:
        show(you.root); kshow(); u=min(1,(t-d)/.28); who((-.25,-.05,.0),0,(.85,-.75,.0),-.3)
        you.root.rotation_mode='XYZ'; you.root.rotation_euler=((pi/2)*u*u,0,-.62*u); you.root.location=(-.35+.35*u,-.1+.85*u,.30*u); you.pose(la=(3.75*u,-.5*u),ra=(3.75*u,-.5*u),wide=.9,blink=u>.8,head=(-.12*u,0,0)); you.legs.scale=(1+.5*u,1,1)
        kev.pose(wide=.35 if t<e+.9 else 1.3,flap=.9); kev.root.rotation_euler=(-1.5*u,0,-.5); kev.root.location.z=.24*u; show(lily,u>=1)
        if t>e-.15: v=smooth((t-e+.15)/.8); bear(brown,3.2-1.05*v,1.0,.42,walk=t*7*(v<1),amp=.3,head=(0,-.55*v+.06*sin(t*9),.1*sin(t*4)),mad=-.3)
        cams(t,[(0,(.15,-5.2,2.5),(.15,-4.8,2.4),(.05,-.1,.45),40,0),(e-.15,(.3,-6.2,2.8),(.3,-5.6,2.6),(.45,0,.72),36,0)])
def s_black(t,T):
    b,c,d=[cue('black',i) for i in(1,2,3)]; day(); show(kev.root,0); show(you.root,0)
    if t<c: bear(black,0,0,.25,walk=t*5,amp=.18,head=(.12*sin(t*2),0,0),mouth=.2,mad=.6); cams(t,[(0,(-.45,-3.8,1.9),(-.42,-3.4,1.85),(-.30,0,1.55),38,0),(b,(-.1,-6.0,1.5),(-.1,-5.6,1.5),(-.05,0,1.1),38,0)])
    elif t<d: 
        show(you.root); kshow(); you.root.rotation_mode='XYZ'; who((.0,.75,.30),0,(.85,-.75,.24),-.3); you.root.rotation_euler=(pi/2,0,-.62); you.pose(la=(3.75,-.5),ra=(3.75,-.5),blink=1); kev.root.rotation_euler=(-1.5,0,-.5); kev.pose(wide=.35,flap=.9); show(lily); bear(black,2.15,1.0,.42,head=(0,-.5+.06*sin(t*9),0),mouth=.5,mad=.8); camera((.3,-5.6,2.6),(.45,0,.72),36)
    else:
        q=t-d; k=cue('black',3,.55)-d; show(you.root); kshow(); ph=max(0,q-.25)*2*pi*2.6; pu=max(0,sin(ph)); pv=max(0,-sin(ph)); hit=q>.3
        who((-.55,-.15,.0),1.25,(-.75,-1.1,0),1.0); you.pose(ra=(1.62*(.55+.45*pu),.1-.3*pu),la=(1.62*(.55+.45*pv),.1-.3*pv),lean=.12+.15*max(pu,pv),brow=-.5,wide=1.15,hop=.05*abs(sin(ph))); panic(t,flap=1.4*abs(sin(t*26)))
        r_=.13*max(pu,pv)*hit; bear(black,1.52+.25*min(1,q),.05,.0,rear=0,head=(.35*sin(ph)*hit,-.25*max(pu,pv)*hit-.15,.0),mouth=.8,mad=-.6 if hit else .8); BK.location.x+=r_
        for i,o in enumerate(stars): show(o,q>k); a=t*5+i*1.256; o.location=(.62+.42*cos(a),.05+.3*sin(a),2.0+.05*sin(t*8+i))
        cams(t,[(0,(.1,-5.2,1.5),(.15,-4.4,1.4),(.25,0,1.0),38,0)])
def s_end(t,T):
    b,c,d=[cue('end',i) for i in(1,2,3)]; day(); show(trail[0]); 
    for i,o in enumerate(trail): show(o); o.location=(.62+.12*sin(i*2),-.2+.55*i,.03)
    who((-.5,-.4,0),.1,(.55,-.55,0),-.1); show(drip); show(drip2); show(pot,t>=c-.05); pot.location=(.52,-.98,.0) 
    if t<b: you.pose(la=(0,2.6),ra=(0,2.6),hop=.2*abs(sin(t*10)),wide=1.15); show(drip,0); show(drip2,0); kid(t)
    elif t<c: you.pose(ra=(1.8,-.6),la=(0,0),head=(.05,0,-.35),wide=1.1,brow=.2,blink=blink(t)); show(drip,0); show(drip2,0); kid(t,head=(0,0,.5))
    else: you.pose(brow=-.45 if t<cue('end',3,1)+.15 else .5,head=(.05,0,.75) if t<cue('end',3,1)+.15 else (0,0,0),wide=1.1 if t<cue('end',3,1)+.15 else 1.7,la=(0,.5),ra=(0,.5)); kev.pose(head=(0,0,.45*sin(t*2)),wide=1.25,flap=.1)
    z=cue('end',3,1)-.1
    if t>z: u=smooth((t-z)/.4); bear(brown,.25,1.9,pi/2,z=-2.0+2.0*u,mouth=.5+.4*sin(t*6),mad=-.4,head=(0,.05*sin(t*4),.12*sin(t*3)))
    cams(t,[(0,(.03,-4.6,1.2),(.03,-4.2,1.15),(.03,-.2,.80),42,5),(c-.05,(.40,-3.6,.95),(.40,-3.2,.9),(.38,-.5,.60),42,0),(z,(.1,-5.8,1.45),(.1,-5.3,1.4),(.08,.2,1.0),42,0)])
if __name__=='__main__': run(globals())
