"""Episode 2: flood. usage: ep2.py still NAME:0.5 | render"""
import sys,os
H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,os.path.join(H,'..','kit'),os.path.join(H,'..')]
import house; from house import *; from kit import *
rain_look(); make_rain()
DARK=((.10,.14,.19),1.0)
wm=mat('flood',(.36,.36,.27),.08,bump=.35,scale=2.2,alpha=.86); wm2=mat('flood2',(.36,.38,.30),.1,bump=.35,scale=3,alpha=.8)
def slab(x0,x1,y0,y1,m): return box(((x0+x1)/2,(y0+y1)/2,-.5),(x1-x0,y1-y0,1),m,bev=0)
outer=[slab(-8,-1.93,-6,9,wm),slab(1.93,8,-6,9,wm),slab(-1.93,1.93,-6,-.16,wm),slab(-1.93,1.93,2.96,9,wm)]; inner=slab(-1.74,1.74,-.02,2.8,wm2)
def level(out=None,inn=None,t=0):
    for o in outer: o.hide_render=out is None; o.location.z=(out or 0)-.5+.012*math.sin(t*3)
    inner.hide_render=inn is None; inner.location.z=(inn or 0)-.5+.012*math.sin(t*3+1)
# half front wall for shots where the top floor stays open
low=empty(); box((0,FY,1.27),(3.86,.10,2.54),MATS['ext'],low); box((-.9,FY-.05,1.4),(.95,.06,1.05),MATS['trim'],low); box((-.9,FY-.08,1.4),(.78,.04,.88),mat('darkwin',(.08,.12,.18),.1,bump=0),low,bev=0)
box((.8,FY-.05,1.0),(1.02,.07,2.0),MATS['trim'],low); box((.8,FY-.09,.97),(.84,.06,1.86),MATS['door'],low)
# phone with alert
phone=empty(); box((0,0,0),(.30,.05,.52),mat('ph',(.08,.08,.1),.3),phone); scr=box((0,-.03,0),(.26,.01,.46),mat('scr',(.95,.16,.12),.4,emit=2.5,bump=0),phone,bev=0)
poly([(-.09,-.04,-.10),(.09,-.04,-.10),(0,-.04,.08)],[(0,1,2)],mat('warn',(1,.85,.2),.5,emit=3,bump=0),phone); box((0,-.045,-.015),(.018,.004,.06),MATS['eye'],phone,bev=0); box((0,-.045,-.07),(.018,.004,.018),MATS['eye'],phone,bev=0)
# breaker panel + gas valve
panel=empty((-.28,2.70,1.45)); box((0,0,0),(.62,.12,.86),mat('pan',(.62,.66,.70),.4,metal=.3),panel); box((0,-.07,0),(.50,.02,.72),mat('pan2',(.86,.88,.9),.5),panel)
for i in range(6): box((-.11+.22*(i%2),-.09,-.02-.13*(i//2)),(.15,.04,.08),mat('brk',(.15,.15,.18),.5),panel,bev=.01)
lever=empty((0,-.09,.22),panel); box((0,-.03,.05),(.13,.09,.16),mat('lev',(.9,.15,.12),.4),lever)
gas=empty((-.28,2.62,.55)); cyl((0,0,0),.045,.9,mat('gasp',(.95,.75,.15),.4),gas,rot=(0,pi/2,0)); gh=empty((0,-.08,0),gas); box((0,0,.14),(.07,.05,.34),mat('lev',(0,0,0)),gh)
# plastic sheet + sandbags at the front door
sheet=box((.8,-.24,.42),(1.35,.03,.9),mat('tarp',(.18,.45,.85),.35,bump=.6,scale=4),bev=0); bags=[]; bm=mat('bag',(.80,.68,.47),1,bump=.7,scale=30)
for row in range(3):
    for i in range(4 if row%2==0 else 3):
        x=.8+(-.57+.38*i if row%2==0 else -.38+.38*i); o=ball((x,-.42,.02+.17*row),(.215,.15,.105),bm); bags.append(o)
BZ=[o.location.z for o in bags]
# bathroom, replaces the kitchen
G['kitchen_own']=G['kitchen']; before=set(o.name for o in D.objects)
por=mat('por',(.97,.97,.98),.15,bump=0); bt=mat('btile',(.52,.74,.86),.3)
box((0,2.76,.62),(3.46,.04,1.12),bt,bev=0)
for i in range(9): box((-1.6+i*.4,2.735,.62),(.015,.01,1.12),por,bev=0)
for i in range(3): box((0,2.735,.25+i*.37),(3.46,.01,.015),por,bev=0)
TX=.35; ball((TX,1.75,.52),(.36,.46,.30),por); cyl((TX,1.9,.22),.2,.4,por,r2=.27); torus((TX,1.72,.70),.27,.065,por); ball((TX,1.72,.70),(.24,.28,.03),mat('bowlw',(.25,.45,.5),.05,bump=0)); box((TX,2.38,.95),(.8,.34,.75),por); box((TX,2.36,1.34),(.86,.4,.07),por); cyl((TX,2.36,1.40),.06,.05,MATS['steel'])
lid=empty((TX,2.12,.76)); ball((0,-.02,.30),(.32,.05,.36),por,lid); 
tbag=empty((TX,1.7,.78)); ball((0,0,0),(.24,.24,.17),mat('pbag',(.80,.90,.98),.15,alpha=.75,bump=.5),tbag); ball((0,0,-.02),(.20,.20,.14),bm,tbag); cyl((0,0,.18),.05,.12,mat('pbag',(0,0,0)),tbag,r2=.09)
box((-1.15,1.75,.42),(.75,1.7,.72),por,bev=.12); box((-1.15,1.75,.75),(.58,1.5,.1),mat('tubin',(.75,.85,.9),.3)); cyl((1.35,2.62,1.6),.02,.6,MATS['steel'],rot=(0,pi/2,0)); box((1.35,2.58,1.42),(.5,.06,.5),MATS['towel'])
G['bath']=[D.objects[n] for n in set(o.name for o in D.objects)-before]
burp=[ball((TX,1.7,.8),.05,mat('goo',(.42,.46,.22),.2,bump=0)) for _ in range(5)]
# things to carry up
def med():
    e=empty(); box((0,0,.14),(.44,.24,.28),mat('medb',(.96,.96,.96),.4),e); c=mat('medc',(.88,.12,.12),.4); box((0,-.125,.14),(.16,.02,.05),c,e,bev=0); box((0,-.125,.14),(.05,.02,.16),c,e,bev=0); return e
def papers():
    e=empty(); box((0,0,.2),(.36,.03,.4),MATS['pbag'],e); box((0,-.0,.18),(.27,.02,.3),mat('pap',(1,.98,.9),.8,emit=.2),e,bev=0); box((0,-.02,.37),(.36,.03,.03),mat('zip',(.2,.45,.9),.4),e); return e
def jug():
    e=empty(); cyl((0,0,.2),.14,.38,mat('jugm',(.45,.78,.98),.1,alpha=.75,bump=0),e); cyl((0,0,.42),.06,.08,mat('zip',(0,0,0)),e); return e
items=[med(),papers(),jug(),jug()]; DST=[(-1.35,1.9,Z),(-.85,2.1,Z),(.95,2.0,Z),(1.3,1.8,Z)]; SRC=[(-.45,1,.55),(-.6,.7,.06),(.4,2.1,1.0),(1.2,2.1,1.0)]
# attic hatch, cloth, light, big X, boat
hatch=empty((0,1.3,4.93)); box((0,0,0),(.95,.8,.06),MATS['wood'],hatch); box((0,-.41,0),(1.05,.06,.1),MATS['trim'],hatch); cyl((0,-.2,-.12),.012,.25,MATS['trim'],hatch); ball((0,-.2,-.26),.04,MATS['trim'],hatch)
flag=empty(); fm=[]; 
for i in range(6): fm.append(box((.12+.14*i,0,0),(.15,.02,.5),mat('hiviz',(1,.42,.05),.7,emit=1.2,bump=0),flag,bev=0))
cyl((0,0,-.1),.022,.9,MATS['dwood'],flag)
boat=empty(); hm=mat('hull',(.98,.38,.12),.35); 
bv=[];N=20
for zz,sc in((-.25,.72),(.32,1)):
    for i in range(N+1):
        u=i/N; x=-1.35+2.9*u*(1 if zz>0 else .93); w=.62*sc*(1 if u<.55 else max(.02,1-((u-.55)/.45)**2)); bv+=[(x,-w,zz+.12*u*u*(zz>0)),(x,w,zz+.12*u*u*(zz>0))]
o1=2*(N+1); fs=[(0,1,o1+1,o1)]+[f for i in range(N) for f in((2*i,2*i+2,o1+2*i+2,o1+2*i),(2*i+1,o1+2*i+1,o1+2*i+3,2*i+3),(2*i,2*i+1,2*i+3,2*i+2),(o1+2*i,o1+2*i+2,o1+2*i+3,o1+2*i+1))]
hull=poly(bv,fs,hm,boat)
for q in hull.data.polygons: q.use_smooth=len(q.vertices)==4 and abs(q.normal.z)<.6

for i in range(N): 
    a,b_=Vector(bv[o1+2*i]),Vector(bv[o1+2*i+2]); m=(a+b_)/2; cyl(tuple(m),.05,(b_-a).length+.05,MATS['trim'],boat,rot=(pi/2*0,pi/2-math.atan2(b_.z-a.z,b_.x-a.x),math.atan2(b_.y-a.y,b_.x-a.x)),bev=0)
box((-1.45,0,.25),(.25,.3,.5),mat('motor',(.15,.16,.2),.3),boat); box((.72,0,.42),(.16,.5,.40),MATS['trim'],boat); wheel=torus((.55,0,.68),.2,.028,MATS['dwood'],boat,rot=(0,pi/2-.35,0))
cap=empty((0,.0,.265),kev.head); cyl((0,.02,.05),.13,.10,mat('capw',(1,1,1),.6,bump=0),cap,r2=.17); cyl((0,.01,.005),.128,.04,mat('capb',(.05,.08,.2),.5),cap); ball((0,-.12,-.005),(.11,.08,.018),mat('capb',(0,0,0)),cap); ball((0,-.14,.06),.025,MATS['brass'],cap)
SPEC=dict(phone=phone,panel=panel,gas=gas,sheet=sheet,hatch=hatch,flag=flag,boat=boat,cap=cap,low=low,lid=lid,tbag=tbag,towel=towel,film=film,tape=tape,tent=tent,bbq=bbq,alarm=alarm,egg=egg)
TABLE=[o for o in G['kitchen_own'] if o.type=='MESH' and -.75<o.location.x<-.2 and .6<o.location.y<1.3 and o.location.z<.85]
def scene(t,on=(),room='kitchen',rain=0,fr=0,sky_=DARK,L=(60,60,90,90)):
    show(you.root,1); show(kev.root,1); show(front,fr); show(gable,1); show(ice,0)
    for g in ghosts: show(g,0)
    group('flakes',0); group('kitchen',room=='kitchen'); show(ice,0); group('bath',room=='bath'); drop.hide_render=True
    for k,o in SPEC.items(): show(o,k in on)
    for b in burp: b.hide_render='burp' not in on
    for b in bags: b.hide_render='bags' not in on
    for i in items: show(i,'items' in on)
    for o in D.objects:
        if o.get('gone'): o.hide_render=True
    for o in TABLE: o.hide_render=not(room=='kitchen' and 'table' in on)
    rainfall(t,rain); level(); hinge.rotation_euler.z=0; sky(*sky_); lights(L[0],L[1],0,L[2],L[3],mc=(.65,.76,1)); pane_set_((.35,.45,.55),.6); you.root.scale=kev.root.scale=(1,1,1); you.root.rotation_euler=(0,0,0); kev.root.rotation_euler=(0,0,0); kev.root.parent=None
def pane_set_(c,e):
    b=pane.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=e
def s_ext(t,T):
    scene(t,rain=1,fr=1,L=(0,0,800,170)); level(out=-.05+.06*t/T,t=t); a=t*2.4
    who((1.75,-.75,-.1),-.35,(.1+.75*math.sin(a),-1.15,-.1),(pi/2 if math.cos(a)>0 else -pi/2)); kid(t,flap=1.2*abs(sin(t*26)),hop=.12*abs(sin(t*13)),wide=1.6,head=(0,0,0))
    you.pose(la=(.9,0),head=(.1,0,.45),blink=blink(t)); camera(mix((-1.6,-13.2,2.6),(-.3,-10.2,2.0),smooth(t/T)),mix((.1,1,2.7),(.4,0,1.75),smooth(t/T)),42)
def s_phone(t,T):
    go=t>1.7; scene(t,on=('phone',)); who((-.48,.75,.06),.2,(.62,.55,.06),-.35); phone.location=(-.10,.24,.98+.02*sin(t*30)*(t%1<.4)); phone.rotation_euler=(-.15,0,.12)
    you.pose(ra=(1.55,.0),head=(.12,0,.1) if not go else (0,.0,0),la=(0,2.0*(2.6<t<4.2)),brow=.2,blink=blink(t)); kid(t,peck=.4*(int(t*3)%4==0),wide=1.3)
    camera(mix((.1,-4.3,1.75),(.05,-3.2,1.45),t/T),(.05,.8,1.02),42,4)
def s_power(t,T):
    f=t>3.35; g=ramp(t,4.0,4.6); scene(t,on=('panel','gas'),L=(75*(not f)+4,30*(not f),90,95)); lever.location.z=.22-.10*f; gh.rotation_euler=(0,pi/2*g,0)
    who((.42,1.75,.06),-2.25 if t<4.8 else -.2,(-.80,1.3,.06),2.6 if t<4.8 else .4); kid(t,wide=1.5 if f else 1); you.pose(la=(2.35*(2.4<t<3.7)+1.2*(3.7<t<4.8),0),blink=blink(t))
    camera(mix((-.1,-3.0,1.75),(-.18,-2.0,1.5),smooth(t/T)),(-.15,2.2,1.1),42,3)
def s_bags(t,T):
    p=t-.95; scene(t,on=('sheet','bags'),rain=1,fr=1,L=(0,0,800,190)); level(out=-.10+.03*t,t=t); k=min(1,pop(p,.4)); sheet.hide_render=p<=0; sheet.scale=(1,1,max(.01,k)); sheet.location.z=.87-.45*k
    for i,o in enumerate(bags):
        q=t-2.4-i*.17; o.hide_render=q<=0; o.location.z=BZ[i]+max(0,1-q/.2)*1.2 if q>0 else BZ[i]
    who((1.98,-.8,-.1),-.85,(-.22,-.95,-.1),.9); you.pose(la=(1.4*(int(t*6)%2)*(2.3<t<4.4),0),ra=(1.4*(int(t*6+1)%2)*(2.3<t<4.4),0),blink=blink(t)); kid(t,peck=.5*(int(t*4)%3==0))
    camera(mix((.9,-8.2,1.5),(.88,-7.0,1.3),smooth(t/T)),(.85,-.2,.92),42,5)
def s_toilet(t,T):
    b=1.9<t<4.4; q=t-4.6; scene(t,on=('lid',)+(('burp',) if b else ())+(('tbag',) if q>0 else ()),room='bath',L=(85,30,90,110))
    for i,o in enumerate(burp): u=((t*1.6+i*.37)%1); o.location=(TX+.16*sin(i*2.4)*(1+u),1.62+.1*math.cos(i*3),.72+.55*u*(1-u)*2.2); o.scale=(.05*(1+.4*sin(i)),)*3
    tbag.location=(TX,1.7,.80+max(0,1-q/.25)*1.2); 
    late=t>T-1.3; who((1.05,1.25,.06),-.75 if t<T-1.3 else -.95,(-.30,1.02,.06),2.2 if not late else 2.5); you.pose(la=(1.6*(4.2<t<5.4),0),ra=(0,1.6*b),brow=.4*b,wide=1.25 if b else 1,blink=blink(t)); kid(t,head=(.5 if late else 0,0,.2),hop=.1*b*abs(sin(t*9)),wide=1.5)
    camera(mix((.35,-3.6,2.0),(.34,-2.9,1.8),smooth(t/T)),(.32,1.6,.86),42,4)
def s_carry(t,T):
    scene(t,on=('items','table'),L=(60,75,260,130)); level(out=None,inn=.06+.05*t/T,t=t)
    for i,(o,a,b) in enumerate(zip(items,SRC,DST)): u=smooth((t-(1.55+i*.85))/.5); m=mix(a,b,u); o.location=(m[0],m[1]-1.6*sin(pi*u),m[2]+.7*sin(pi*u)); o.rotation_euler=(0,2*pi*u,0)
    u=smooth((t-(T-1.35))/.6); k=mix((.5,.6,.06),(.45,.7,Z),u); who((-.3,.8,Z),.1,(k[0],k[1]-1.6*sin(pi*u),k[2]+.8*sin(pi*u)),-.2); kid(t,flap=1.3*abs(sin(t*30))*(0<u<1),wide=1.7 if u>0 else 1); you.pose(la=(1.2*(int(t*3)%2),.6),ra=(1.2*(int(t*3+1)%2),.6),head=(.25*(u<1),0,.1),blink=blink(t))
    camera(mix((-.3,-9.6,3.0),(0,-9.0,2.9),t/T),(0,1,2.55),42)
def s_wade(t,T):
    no=t>2.3; w=.28+.06*t/T; scene(t,L=(35,45,170,120)); level(inn=w,t=t); u=smooth((t-2.6)/.9); x=.15+.5*u
    who((-.72,.8,.06),1.1,(x,.75,.1+.16*u),1.4); kev.root.rotation_euler=(.0,1.35*u+.12*sin(t*7)*u,.6); kid(t,flap=1.2*abs(sin(t*24)) if t>1.6 else 0,wide=1.7 if u else 1.1); you.pose(la=(1.6*no,0),ra=(1.9*no,0),wide=1.3 if no else 1,brow=.4*no,blink=blink(t))
    camera(mix((0,-4.6,1.75),(.05,-4.0,1.5),t/T),(.05,.8,.98),42,4)
def s_attic(t,T):
    no=t>1.35; scene(t,on=('hatch','table'),L=(0,75,140,120)); inn=.7; level(inn=inn,t=t); who((-.45,.7,Z),.3,(.55,.6,Z),-.3); you.pose(ra=(2.7*(no and t<3),0),la=(0,1.8*(t>2.4)),head=(-.25*no,0,.1),blink=blink(t)); kid(t,head=(-.45*no,0,-.2),wide=1.3)
    camera(mix((0,-6.6,3.6),(0,-5.4,3.9),smooth(t/T)),(0,.9,3.78),42,5)
def s_signal(t,T):
    scene(t,on=('flag','low'),rain=1,L=(0,85,500,130)); level(out=.95,t=t); a=.75*sin(t*5); who((-.35,.35,Z),.15,(.75,.3,Z),-.15); flag.location=(.12,.02,Z+1.52); flag.rotation_euler=(0,a*.55,0)
    for i,o in enumerate(fm): o.location=(.12+.14*i,.05*sin(t*9-i*.9),.06*sin(t*9-i*.9)+.1); 
    you.pose(ra=(2.7,a*.4),blink=blink(t)); kid(t,hop=.2*abs(sin(t*8)),flap=1.2*abs(sin(t*25))); camera(mix((.1,-8.2,3.4),(-.2,-9.8,3.3),smooth(t/T)),(0,.5,3.05),42)
def boatpos(x,t): boat.location=(x,-2.0,1.12+.05*sin(t*3)); boat.rotation_euler=(.03*sin(t*2.3),-.05+.03*sin(t*2.9),pi)
def s_boat(t,T):
    scene(t,on=('low','boat','cap'),rain=1,L=(0,85,560,150)); level(out=.95,t=t); x=4.6-4.1*smooth(t/(T*.85)); boatpos(x,t); who((-.35,.25,Z),.35,(x-.02,-2.0,1.22+.05*sin(t*3)),-pi/2+.6); kev.root.scale=(1.5,)*3; late=t>2.3
    you.pose(la=(0,2.3*(t<1.6)),ra=(0,2.3*(t<1.6)),wide=1.4 if late else 1,brow=.5*late,head=(.25*late,0,.2),blink=blink(t)); kev.pose(wide=1.3,flap=.25); camera(mix((.2,-11,3.1),(.1,-10,2.9),smooth(t/T)),(.05,0,2.6),42)
def s_end(t,T):
    scene(t,on=('low','boat','cap'),rain=1,L=(0,85,600,220)); level(out=.95,t=t); boatpos(.35,t); who((-.72,.3,Z),.35,(.33,-2.0,1.22+.05*sin(t*3)),-pi/2+1.0); kev.root.scale=(1.5,)*3; you.pose(brow=.5,wide=1.4); wheel.rotation_euler=(sin(t*7)*.8,pi/2-.35,0)
    kev.pose(wide=1.75,flap=1.1*abs(sin(t*20)),head=(0,.1*sin(t*8),.2)); camera(mix((-.15,-8.4,2.4),(-.1,-7.4,2.3),t/T),(-.05,-2.0,2.12),42,5)
if __name__=='__main__': run({k[2:]:v for k,v in list(globals().items()) if k.startswith('s_')})
