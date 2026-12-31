"""Episode 14: brakes fail. Car drives to -X."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H,'..','kit')]
from stage import *; from extras import *
rg=random.Random(8)
road=mat('road',(.20,.21,.25),.9,bump=.3,scale=14); land=box((0,10,-.56),(90,60,.6),grass,None,bev=0); rd=box((0,-.2,-.25),(90,5.0,.05),road,None,bev=0); edge=[box((0,y,-.22),(90,.10,.02),trim,None,bev=0) for y in(-2.5,2.1)]
dash=[box((0,-1.75,-.215),(1.3,.12,.015),trim,None,bev=0) for _ in range(9)]
side=[]
for i in range(12):
    e=empty(); (pine((0,0,0),rg.uniform(1.0,1.9)) if i%3 else bigtree((0,0,0),.75)).parent=e; side.append(e)
posts=[]
for i in range(9): e=empty(); box((0,0,.35),(.10,.10,.9),white,e); box((0,-.06,.62),(.11,.02,.14),redm,e,bev=0); posts.append(e)
mts=empty(); [ball((-34+9*i,42,-3),(8,4,8+3*sin(i*2)),mat('hm',(.38,.55,.58),.9,bump=.4,scale=2),mts) for i in range(9)]
cl=[ball((-22+7*i,38,13+2*sin(i*3)),(2.8,1.4,1.2),mat('cld',(1,1,1),.9,emit=.35,bump=0),mts) for i in range(7)]
car,wins=carcut((.90,.24,.20)); streak=[box((0,0,0),(1.6,.015,.02),mat('strk',(1,1,1),.5,alpha=.5,emit=.8,bump=0),bev=0) for _ in range(14)]; SP=[(rg.uniform(-6,6),1.7+rg.random(),rg.uniform(.4,3.2)) for _ in streak]
# footwell, side view: driver's leg comes from +X, pedal pushes to -X
foot=empty(); cpt=mat('cpt',(.36,.38,.47),1,bump=.9,scale=26); pan=mat('pan',(.34,.37,.46),.6,bump=.1); box((0,-1.2,-.06),(7,7,.12),cpt,foot,bev=0); box((-1.75,.9,1.1),(.14,2.6,2.6),cpt,foot,rot=(0,.22,0)); box((0,2.1,1.5),(7,.14,3.4),pan,foot); box((-.7,.9,2.45),(2.6,2.4,.35),pan,foot,bev=.12)
ped=empty((-.95,.30,1.80),foot); box((.0,0,-.62),(.09,.12,1.3),steel,ped); box((.06,0,-1.28),(.12,.52,.42),dark,ped,rot=(0,-.35,0),bev=.04); [box((.135,y,-1.27),(.02,.05,.34),steel,ped,rot=(0,-.35,0),bev=0) for y in(-.16,-.05,.06,.17)]
gas=empty((-1.05,1.15,1.7),foot); box((0,0,-.60),(.07,.10,1.2),steel,gas); box((.06,0,-1.25),(.10,.30,.55),dark,gas,rot=(0,-.35,0),bev=.04)
leg=empty(); pm=mat('pants',(0,0,0)); bm=mat('boot',(0,0,0)); ball((0,.0,0),(.40,.20,.17),bm,leg); ball((.22,0,.12),(.20,.19,.22),bm,leg); shin=cyl((.80,0,.68),.19,1.5,pm,leg,rot=(0,.80,0),r2=.24)
# gear stick set
gset=empty(); box((0,-1.0,0),(8,5,.5),pan,gset,bev=.05); box((0,1.6,1.2),(7,.2,4),pan,gset); cyl((0,0,.27),.34,.10,dark,gset); stick=empty((0,0,.28),gset); cyl((0,0,.42),.05,.85,steel,stick); ball((0,0,.92),.17,dark,stick); [box((x,-.02,1.05-.0*0),(.035,.05,.05),trim,stick,bev=0) for x in(-.05,.05)]
hset=empty((1.0,-.35,.22),gset); lever=empty((.42,0,.05),hset); box((-.42,0,.03),(.95,.13,.13),dark,lever,bev=.05); cyl((-.93,0,.03),.045,.10,redm,lever,rot=(0,pi/2,0)); box((.35,0,0),(.5,.26,.22),dark,hset,bev=.06)
glove=empty(); ball((0,0,0),(.21,.21,.19),mat('scarf',(0,0,0)),glove); [ball((.13*cos(a),.13*sin(a),.09),.075,mat('scarf',(0,0,0)),glove) for a in(-1.2,-.4,.4,1.2)]; arm=cyl((.60,.05,.36),.15,1.3,mat('jacket',(0,0,0)),glove,rot=(0,1.03,0),r2=.20)
# small car for wide shots
mini=make_car(); [setattr(o.data.materials,'__len__',None) if 0 else None for o in []]
mcol=mat('mred',(.90,.24,.20),.3)
for o in mini.children:
    if o.type=='MESH' and o.data.materials and o.data.materials[0]==MATS['carm']: o.data.materials[0]=mcol
flash=[ball((-1.33,y,.52),.17,mat('fla',(1,.95,.6),.3,emit=16,bump=0),mini) for y in(-.4,.4)]; wheels=[]
skid=[torus((0,0,0),1.7,.05,mat('skd',(.05,.05,.06),.9),rot=(0,0,0)) for _ in range(2)]; smoke=[ball((0,0,0),.2,mat('smk',(.9,.9,.92),.9,alpha=.5,bump=.2)) for _ in range(12)]
hill=empty(); poly([(3,-3.2,-.24),(3,3,-.24),(-9,3,4.2),(-9,-3.2,4.2)],[(0,1,2,3)],road,hill,solid=.1); poly([(3,-14,-.28),(3,30,-.28),(-9,30,4.12),(-9,-14,4.12)],[(0,1,2,3)],grass,hill,solid=.1); [box((1.6-2.0*i,-.1,.32+.74*i),(1.1,.12,.02),trim,hill,rot=(0,.354,0),bev=0) for i in range(6)]
[setattr(p,'parent',hill) for p in [pine((2-1.7*i,3.8+rg.uniform(0,2),.2+.62*i),rg.uniform(1,1.5)) for i in range(7)]]
phone=empty(); box((0,0,0),(.17,.03,.30),dark,phone); box((0,-.018,0),(.14,.01,.26),mat('scr',(.3,.8,.45),.4,emit=1.3,bump=0),phone,bev=0)
keyo=empty(); torus((0,0,.28),.17,.05,brass,keyo,rot=(pi/2,0,0)); box((0,0,-.12),(.09,.06,.60),brass,keyo); [box((.09,0,-.24-.12*i),(.12,.06,.06),brass,keyo,bev=.01) for i in range(2)]; torus((0,0,.52),.12,.02,steel,keyo); ball((.12,0,.78),(.12,.06,.16),redm,keyo)
arrw=poly([(-.16,0,-.62),(.16,0,-.62),(.16,0,-.05),(.42,0,-.05),(0,0,.42),(-.42,0,-.05),(-.16,0,-.05)],[(0,1,2,3,4,5,6)],mat('arr',(1,.62,.05),.5,emit=.45,bump=0),solid=.05)
poof=[ball((0,0,0),.05,mat('hen',(0,0,0))) for _ in range(14)]
OUTS=[land,rd,*edge,*dash,*side,*posts,mts]
ALL+=[*OUTS,car,*wins,*streak,foot,leg,gset,glove,mini,*skid,*smoke,hill,phone,keyo,arrw,*poof]
def day(): sky((.50,.72,1),.8); lights(470,190,230,kc=(1,.95,.84))
def drive(t,v,off=0):
    d=v*t+off; [show(o) for o in OUTS]
    for i,o in enumerate(dash): o.location.x=((i*2.6+d)%23.4)-11.7
    for i,o in enumerate(side): o.location=(((i*3.4+d)%40.8)-20.4,4.6+1.9*(i%3),-.3)
    for i,o in enumerate(posts): o.location=(((i*4.4+d)%39.6)-19.8,2.5,-.25)
def streaks(t,v=14):
    for o,p in zip(streak,SP): show(o); o.location=(((p[0]+t*v)%12)-6,p[1],p[2])
def incar(t,shake=1): show(car); [show(w_) for w_ in wins]; car.location=(0,0,.05+.02*sin(t*31)*shake); you.root.location=(-.32,-.12,.42); you.z0=.42+.02*sin(t*31)*shake; you.root.rotation_euler=(0,0,-pi/2+.42); show(kev.root,0)
HOLD=dict(la=(1.25,-.1),ra=(1.25,.1))
def well(t,p,kick=0): sky((.7,.7,.75),.5); lights(420,260,120); show(foot); show(leg); show(you.root,0); ped.rotation_euler=(0,.42*p,0); gas.rotation_euler=(0,0,0); a=.42*p; leg.location=(-.95-1.28*sin(a)+.52,.30,1.80-1.28*cos(a)-.02); leg.rotation_euler=(0,-.28+.1*p,0)
def under(t,p,flat=0): kev.root.location=(-1.40 if not flat else -1.18,.05 if not flat else .32,.0); kev.z0=0; kev.root.rotation_euler=(0,0,-.35 if not flat else pi/2-.5); s=1-.45*p; kev.root.scale=(1.12+.25*p,1.12+.25*p,1.12*s) if not flat else (1.45,1.45,.40)
def s_fail(t,T):
    b,c=cue('fail',1),cue('fail',1,.62); 
    if t<c:
        day(); drive(t,11); streaks(t); incar(t); you.pose(sit=1,wide=1.2+.5*(t>b),brow=.5*(t>b),head=(-.05+.15*sin(t*20)*(t>b),0,.15),lean=.12*(t>b),**HOLD); k=max(0,t-b+.10); show(kev.root,k<.42); kev.root.scale=(1.15,)*3; kev.root.location=(.92-2.6*k,-.45,.55+1.5*k-6.5*k*k); kev.z0=kev.root.location.z; kev.root.rotation_euler=(0,-3.2*k,-.35); kev.pose(wide=1.2 if k<=0 else 1.9,head=(0,.12*sin(t*9),0),flap=0 if k<=0 else 1.4)
    else: p=max(0,sin((t-c)*13))**.7; well(t,p); under(t,p); kev.pose(head=(0,.10*sin(t*7),0),wide=1.3+.6*p,flap=.8*p)
    cams(t,[(0,(.25,-5.4,1.8),(.25,-5.0,1.75),(.28,0,1.12),38,0),(b+.26,(-.45,-3.6,1.7),(-.4,-3.3,1.65),(-.35,0,1.40),40,0),(c,(-.75,-4.5,1.3),(-.8,-4.1,1.2),(-.88,.3,.86),40,0)])
def s_pump(t,T):
    b,c=cue('pump',1),cue('pump',2); p=max(0,sin((t-.25)*2*pi*(2.2 if t<b else 3)))**.6 if t>.25 else 0
    if t<c: well(t,p); under(t,p); kev.pose(head=(0,.10*sin(t*7),0),wide=1.3+.6*p,flap=.8*p)
    else: day(); drive(t,11); streaks(t); incar(t); you.pose(sit=1,wide=1.45,brow=.4,head=(.35,0,.1),hop=.05*p,lean=.1*p,**HOLD)
    cams(t,[(0,(-.75,-4.4,1.25),(-.8,-3.8,1.15),(-.90,.3,.84),40,0),(c,(-.4,-4.3,1.8),(-.4,-3.9,1.75),(-.3,0,1.35),40,0)])
def gstick(k): stick.rotation_euler=((.32 if k%2 else -.32),(-.30+.30*(k//2)),0); m=stick.matrix_basis@Vector((0,0,.95)); return m
def s_gear(t,T):
    b,c=cue('gear',1),cue('gear',2); 
    if t<c: day(); lights(330,170,150); show(gset); show(hset,0); show(you.root,0); show(kev.root,0); n=0 if t<b else min(3,int((t-b)/((c-b)/3.2))+1); u=smooth((((t-b)/((c-b)/3.2))%1)/.35) if 0<n<=3 and t<b+(c-b)*3/3.2 else 1; m0=gstick(max(0,n-1)).copy(); r0=stick.rotation_euler.copy(); m1=gstick(n).copy(); r1=stick.rotation_euler.copy(); stick.rotation_euler=tuple(x+(y-x)*u for x,y in zip(r0,r1)); show(glove); glove.location=m0.lerp(m1,u)+Vector((0,0,.02)); 
    else: q=t-c; day(); drive(t,max(3,10-4.5*q)); incar(t); you.pose(sit=1,wide=1.1,brow=-.15,lean=.18*max(0,1-q),la=(1.25,-.1),ra=(.9,.3)); show(arrw); arrw.location=(-2.9,-1.2,1.0); arrw.location.x=-1.1; arrw.location=(-2.0+.12*sin(t*9),-1.15,2.75); arrw.rotation_euler=(0,pi/2,0); arrw.scale=(.8,)*3
    cams(t,[(0,(.05,-3.6,2.2),(.05,-3.2,2.0),(.02,0,.70),42,0),(c,(-.2,-6.2,2.0),(-.2,-5.7,1.9),(-.15,0,1.35),38,0)])
def s_hand(t,T):
    b,c=cue('hand',1),cue('hand',2)
    if t<c: day(); lights(330,170,150); show(gset); show(you.root,0); show(kev.root,0); gstick(3); u=smooth((t-b+.15)/(c-b)*1.0); a=.62*u; lever.rotation_euler=(0,a,0); show(glove); ex=Vector((1.42-.93*cos(a),-.35,.30+.93*sin(a))); glove.location=ex+Vector((.12,-.0,.10)); 
    else:
        q=t-c; day(); [show(o) for o in(land,rd,*edge,mts)]; show(mini); [show(f_,0) for f_ in flash]; [ (show(o),setattr(o,'location',(((i*2.6)%23.4)-11.7,-1.75,-.215))) for i,o in enumerate(dash)]; show(you.root); show(kev.root,0); k=max(0,q-.35); mini.location=(1.2-2.2*q,-.2,-.22); mini.rotation_euler=(0,0,k*7.5); mini.scale=(1,)*3; you.root.scale=(.5,)*3; you.root.location=mini.location; you.root.rotation_euler=(0,0,k*7.5-pi/2); you.z0=.28; you.pose(la=(0,2.3),ra=(0,2.3),wide=1.8,brow=.6)
        for i,o in enumerate(smoke): v=k*1.6-i*.12; show(o,0<v<1.4); a=i*1.9; o.location=(mini.location.x+(.9+.5*v)*cos(a),-.2+(.9+.5*v)*sin(a),.05+.4*v); o.scale=(.12+.22*max(v,0),)*3
    cams(t,[(0,(.75,-3.5,1.7),(.75,-3.1,1.6),(.72,-.2,.62),42,0),(c,(-.2,-6.4,4.3),(-.5,-6.0,4.1),(-.4,-.2,.25),40,0)])
def s_key(t,T):
    b=cue('key',1); day(); drive(t,9); streaks(t,10); incar(t); 
    if t<b: show(keyo); keyo.location=(-.40,-1.6,1.42); keyo.rotation_euler=(0,.25*sin(t*7),.3*sin(t*3)); keyo.scale=(.85,)*3; you.pose(sit=1,wide=1.3,head=(0,0,.35),**HOLD)
    else: k=sin((t-b)*24); you.pose(sit=1,wide=1.25,brow=-.45,lean=.22+.05*k,head=(.1,.28*sin((t-b)*5),0),la=(1.35+.12*k,-.1),ra=(1.35-.12*k,.1),blink=((t-b)%.8)<.35,squash=.05*k)
    cams(t,[(0,(-.35,-4.3,1.75),(-.35,-3.9,1.65),(-.35,0,1.38),40,0),(b,(-.55,-3.5,1.75),(-.6,-3.0,1.65),(-.55,0,1.38),40,0)])
def s_hill(t,T):
    b=cue('hill',0,.72); u=t/T; day(); show(mts); show(land); show(hill); show(mini); show(rd); show(edge[0]); show(edge[1]); f_=int(t*5)%2==0; [show(o,f_) for o in flash]
    s=6.0*smooth(.10+.62*u**.62)/smooth(.72) ; x=6.2-9.2*(1-(1-u)**2); ux=min(0,x-3); z=-.22-.37*ux if x<3 else -.22; mini.location=(x,-.3,z+.05); mini.rotation_euler=(0,.354*smooth((3.6-x)/1.4),0); mini.scale=(1,)*3; you.root.scale=(.5,)*3; o=you.root; o.location=(x,-.3,0); you.z0=z+.50; o.rotation_euler=(0,0,-pi/2+.5); you.pose(la=(1.2,0),ra=(1.2,0),wide=1.2); show(kev.root,0); [show(p,0) for p in dash]
    cams(t,[(0,(1.5,-9.4,3.2),(-.6,-9.0,3.6),(x*.6-.3,0,z*.7+.9),40,0)]); camera(mix((2.5,-9.0,2.6),(-1.6,-7.8,3.8),u),(x-.1,-.2,z+.75),40)
def s_stop(t,T):
    b,c=cue('stop',1),cue('stop',2); day(); show(mts); show(land); show(hill); show(mini); show(flash[0],int(t*4)%2==0); show(flash[1],int(t*4)%2==0); mini.location=(-3.0,.75,2.05); mini.rotation_euler=(0,.354,0); mini.scale=(1.35,)*3
    who((-1.75,-2.2,1.50),.25); show(kev.root,0); q=t-c; 
    for i,o in enumerate(smoke[:6]): v=(t*.8+i/6)%1; show(o); o.location=(-4.1+.2*sin(i*2),-.3,3.0+1.2*v); o.scale=(.08+.2*v,)*3
    if t<b: you.pose(la=(0,2.6),ra=(0,2.6),hop=.15*abs(sin(t*11)),wide=1.1,blink=(t%.7)<.35)
    elif t<c: you.pose(la=(0,.3),ra=(0,1.5+.0*t),head=(0,0,.45*sin((t-b)*13)),wide=1.1)
    else: you.pose(ra=(2.2,.55),la=(0,.4),head=(0,.12,.1*sin(t*5)),wide=1.0); show(phone); phone.location=(-1.36,-2.32,2.62); phone.rotation_euler=(0,.2,.9)
    cams(t,[(0,(-2.0,-7.6,3.2),(-2.0,-7.0,3.0),(-2.0,0,2.45),42,0),(c,(-1.75,-5.8,2.9),(-1.75,-5.4,2.8),(-1.75,-1.5,2.35),42,0)])
def s_end(t,T):
    b,c=cue('end',1),cue('end',2); d=c+.12
    if t<b-.05:  day(); drive(0,0); incar(t,0); you.pose(sit=1,wide=1.05,ra=(1.7,-.1),la=(1.25,-.1),head=(0,0,.35),blink=blink(t))
    else:
        q=t-d; p=.85*(q<0); well(t,p); show(leg,0); 
        if q<0: under(t,1,1); kev.pose(head=(1.0,0,0),wide=.01 if t<c-.35 else 1.3); kev.root.location.x=-1.25; ped.rotation_euler=(0,.40-.25*smooth((t-b)/.5),0)
        else: u=pop(q,.4); kev.root.location=(-.35,-.05,0); kev.root.rotation_euler=(0,0,.35); kev.root.scale=(1.5-.1*u,1.5-.1*u,.5+.95*u); kev.pose(head=(0,.12*sin(q*6),.25*sin(q*3)),flap=1.2*max(0,1-q),wide=1.6,hop=.25*max(0,sin(min(1,q/.35)*pi)))
        if q>0: ped.rotation_euler=(0,0,0)
        for i,o in enumerate(poof): show(o,0<q<1.6); a=i*2.4; o.location=(-.35+q*1.1*cos(a),-.1+.5*q*sin(a),.6+1.6*q-.9*q*q+.2*sin(i)); o.scale=(.07,.02,.04); o.rotation_euler=(q*5+i,q*3,i)
    cams(t,[(0,(-.35,-4.0,1.75),(-.35,-3.6,1.65),(-.32,0,1.4),40,0),(b-.05,(-.6,-3.6,1.15),(-.75,-2.9,.95),(-.95,.3,.62),42,0),(d,(-.35,-3.8,1.2),(-.35,-3.0,1.0),(-.36,.0,.68),42,0)])
if __name__=='__main__': run(globals())
