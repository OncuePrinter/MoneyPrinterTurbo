"""Episode 2: flood. usage: ep2.py still NAME:0.5 | render"""
import sys,os
H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,os.path.join(H,'..','kit'),os.path.join(H,'..')]
import house; from house import *; from kit import *
rain_look(); make_rain()
DARK=((.10,.14,.19),1.0)
wm=mat('flood',(.36,.36,.27),.08,bump=.35,scale=2.2,alpha=.86); wm2=mat('flood2',(.36,.38,.30),.1,bump=.35,scale=3,alpha=.8)
def slab(x0,x1,y0,y1,m): return box(((x0+x1)/2,(y0+y1)/2,-.5),(x1-x0,y1-y0,1),m,bev=0)
outer=[slab(-8,-1.93,-14,9,wm),slab(1.93,8,-14,9,wm),slab(-1.93,1.93,-14,-.16,wm),slab(-1.93,1.93,2.96,9,wm)]; inner=slab(-1.74,1.74,-.02,2.8,wm2)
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
TM={n:q for n,_,q in json.load(open(os.environ['OUT']+'/timing.json'))}
def cue(n,i,f=0): q=TM[n][i]; return q[1]+f*(q[2]-q[1])
def cams(t,L):
    """L: (start, pos0, pos1, look, lens, fstop). Later entries cut in; slow push inside each."""
    k=max(i for i,x in enumerate(L) if t>=x[0]-1e-6); x=L[k]; u=min(1,(t-x[0])/2.5); camera(mix(x[1],x[2],u),x[3],x[4],x[5])
toaster=empty(); box((0,0,.13),(.36,.20,.24),mat('toast',(.80,.83,.86),.2,metal=.7,bump=0),toaster,bev=.05); 
for y in(-.045,.045): box((0,y,.27),(.24,.05,.14),mat('bread',(.80,.52,.24),.9),toaster,bev=.03)
box((.19,0,.16),(.03,.05,.04),MATS['eye'],toaster); SPEC['toaster']=toaster
car=empty(); cm=mat('carm',(.95,.72,.12),.3); box((0,0,.32),(1.5,.7,.36),cm,car,bev=.1); box((-.05,0,.62),(.85,.62,.34),cm,car,bev=.1); box((-.05,-.0,.64),(.7,.66,.22),mat('darkwin',(0,0,0)),car,bev=.03)
for x in(-.45,.45): cyl((x,-.33,.16),.16,.12,MATS['eye'],car,rot=(pi/2,0,0)); cyl((x,-.40,.16),.07,.03,MATS['trim'],car,rot=(pi/2,0,0))
ball((-.76,-.2,.36),(.03,.08,.07),mat('scrl',(1,.95,.7),.3,emit=4,bump=0),car); SPEC['car']=car
def panic(t,**k): kid(t,**{**dict(flap=1.3*abs(sin(t*26)),hop=.14*abs(sin(t*13)),wide=1.75,head=(0,0,.25*sin(t*17))),**k})
def s_ext(t,T):
    scene(t,rain=1,fr=1,L=(0,0,800,190)); level(out=.02+.05*t/T,t=t); b=cue('ext',1)
    if t<b: who((-.42,-1.25,-.1),.3,(.40,-1.35,-.1),-.15); panic(t)
    else: a=(t-b)*4.5; who((-.42,-1.25,-.1),.9,(.55+.75*sin(a),-1.35,-.1),pi/2 if math.cos(a)>0 else -pi/2); panic(t,head=(0,0,0))
    you.pose(la=(.6*(t<b),0),ra=(0,2.5*(t>=b)),wide=1.35 if t>=b else 1,head=(.1,0,.35 if t<b else 0),blink=blink(t))
    cams(t,[(0,(.10,-4.9,.95),(.05,-4.3,.90),(.02,-1.2,.72),42,5),(b,(-.2,-10.6,2.2),(-.1,-8.8,1.8),(.1,0,1.75),42,0)])
def s_phone(t,T):
    g=cue('phone',1,.45); d=cue('phone',2); f=t>d+.55; scene(t,on=('phone','toaster')); who((-.48,.75,.06),.2,(.62,.55,.06),-.35); phone.location=(-.10,.24,.98+.02*sin(t*30)*(t%1<.4)); phone.rotation_euler=(-.15,0,.12)
    q=t-d-.55; toaster.location=(.60,.47,.93) if not f else (.60+.30*min(1,q/.25),.40-.25*min(1,q/.25),max(.06,.93-3.4*q*q*4)); toaster.rotation_euler=(0,0,-.35) if not f else (0,1.57*min(1,q/.3),-.35)
    you.pose(ra=(1.55,0),head=(.12,0,.1) if t<d else (.2,0,.55),la=(0,2.2*(g<t<d)),brow=.45*(t>d),wide=1.3 if g<t<d else 1,blink=blink(t)); kid(t,head=(.35*f,0,.2*(not f)),wide=1.6,flap=1.2*abs(sin(t*24))*(t>d)*(q<.4))
    cams(t,[(0,(.1,-4.0,1.7),(.05,-3.2,1.45),(.05,.8,1.02),42,4),(d,(.62,-3.0,1.2),(.6,-2.3,1.1),(.52,.6,.72),42,4)])
def s_power(t,T):
    a=cue('power',1); o=cue('power',2)+.25; q=cue('power',3); f=t>o; g=ramp(t,q+.15,q+.5); scene(t,on=('panel','gas'),L=(75*(not f)+16,30*(not f),150,170)); lever.location.z=.22-.13*f; gh.rotation_euler=(0,pi/2*g,0)
    if t<a: who((-.42,.75,.06),.15,(.45,.7,.06),-.2); you.pose(la=(0,2.5),ra=(0,2.5),wide=1.35,blink=False); panic(t)
    else: r=smooth((t-a)/.6); who(mix((-.42,.75,.06),(.42,1.75,.06),r),2.3 if r<.6 else -2.25,mix((.45,.7,.06),(-.85,1.25,.06),r),-1.6 if r<1 else 2.6); you.pose(la=(2.35*(o-.4<t<q)+1.2*(t>=q),0),ra=(1.2*sin(t*20)*(r<1),0),blink=blink(t)); panic(t,hop=.18*abs(sin(t*15))*(r<1),wide=1.6)
    cams(t,[(0,(0,-3.6,1.3),(0,-3.2,1.2),(.0,.8,.85),42,4),(a,(-.1,-3.6,1.8),(-.1,-2.9,1.6),(-.1,1.8,1.05),42,3),(o-.25,(-.15,-1.2,1.5),(-.18,-.8,1.45),(-.15,2.4,1.2),42,3)])
def s_bags(t,T):
    p=t-cue('bags',1); ha=cue('bags',2); scene(t,on=('sheet','bags'),rain=1,fr=1,L=(0,0,800,200)); level(out=-.12+.03*t/T,t=t); k=min(1,pop(p,.35)); sheet.hide_render=p<=0; sheet.scale=(1,1,max(.01,k)); sheet.location.z=.87-.45*k; b0=cue('bags',1,.32)
    for i,o in enumerate(bags):
        q=t-b0-i*.12; o.hide_render=q<=0; o.location.z=BZ[i]+max(0,1-q/.17)*1.2 if q>0 else BZ[i]
    w=b0<t<b0+1.5; h=t>ha; who((1.98,-.8,-.1),-.85 if not h else -.4,(-.22,-.95,-.1),.9 if not h else .25); you.pose(la=(1.4*(int(t*7)%2)*w,2.5*h),ra=(1.4*(int(t*7+1)%2)*w,2.5*h),wide=1.2 if h else 1,blink=blink(t)); kid(t,peck=.5*(int(t*4)%3==0)*(not h),hop=.2*h*abs(sin(t*10)),flap=1.2*h*abs(sin(t*22)))
    cams(t,[(0,(.9,-8.0,1.5),(.88,-6.9,1.3),(.85,-.2,.92),42,5),(ha,(.9,-6.4,.8),(.88,-5.6,.8),(.86,-.5,.72),42,5)])
def s_toilet(t,T):
    b1,b2,bg,nl=(cue('toilet',i) for i in(1,2,3,4)); b=b1-.1<t<bg+.5; q=t-bg-.5; scene(t,on=('lid',)+(('burp',) if b else ())+(('tbag',) if q>0 else ()),room='bath',L=(85,30,90,110))
    for i,o in enumerate(burp): u=((t*2.2+i*.37)%1); o.location=(TX+.22*sin(i*2.4)*(1+u),1.62+.1*math.cos(i*3),.72+.75*u*(1-u)*2.4); o.scale=(.065*(1+.4*sin(i)),)*3
    tbag.location=(TX,1.7,.80+max(0,1-q/.2)*1.2); late=t>nl
    if t<b1: who((.95,.75,.06),.1,(-.35,.7,.06),.1); you.pose(head=(0,0,.4*sin(t*5)),wide=1.3,blink=False); kid(t,head=(0,0,.6*sin(t*6)),wide=1.6)
    else: who((1.08,1.25,.06),-.75 if not late else -1.0,(-.32,1.02,.06),2.2 if not late else .25+1.9*smooth((t-nl-.45)/.35)); you.pose(la=(1.8*(bg<t<bg+1),0),ra=(0,2.3*b),brow=.45*b,wide=1.4 if b else 1,blink=blink(t)); kid(t,head=(.6 if late else 0,0,.2),hop=.16*b*abs(sin(t*13)),flap=1.2*b*abs(sin(t*25)),wide=1.7)
    cams(t,[(0,(.3,-3.6,1.2),(.3,-3.3,1.15),(.3,.8,.82),42,4),(b1,(.35,-2.6,1.9),(.34,-2.0,1.7),(.33,1.6,.88),42,4),(bg,(.35,-3.3,2.0),(.34,-2.8,1.8),(.32,1.6,.86),42,4),(nl,(-.05,-2.1,1.5),(-.02,-1.7,1.45),(.0,1.3,.74),42,4)])
def s_carry(t,T):
    s2,c3=cue('carry',2),cue('carry',3); L_=TM['carry'][2]; du=(L_[2]-L_[1])
    if t<s2:
        w=.02+.16*t/s2; scene(t,L=(60,30,150,130)); level(inn=w,t=t); who((-.5,.8,.06),.2,(.5,.7,.06+.6*w),-.2); you.pose(la=(0,2.4),ra=(0,2.4),wide=1.4,brow=.4,head=(.25,0,0),blink=False); panic(t); cams(t,[(0,(0,-4.0,1.5),(0,-3.0,1.25),(0,.8,.82),42,4),(cue('carry',1),(-.45,-2.6,1.4),(-.45,-2.2,1.35),(-.35,.8,1.0),42,4)]); return
    scene(t,on=('items','table'),L=(60,75,260,130)); level(inn=.18+.06*(t-s2)/2,t=t)
    for i,(o,a,b) in enumerate(zip(items,SRC,DST)): u=smooth((t-(s2+du*(.10,.42,.68,.80)[i]))/.4); m=mix(a,b,u); o.location=(m[0],m[1]-1.6*sin(pi*u),m[2]+.7*sin(pi*u)); o.rotation_euler=(0,2*pi*u,0)
    u=smooth((t-c3-.05)/.55); k=mix((.5,.6,.2),(.45,.7,Z),u); who((-.3,.8,Z),.1,(k[0],k[1]-1.6*sin(pi*u),k[2]+.8*sin(pi*u)),-.2); kid(t,flap=1.3*abs(sin(t*30))*(0<u<1),wide=1.75); kev.root.rotation_euler.y=2*pi*u; you.pose(la=(1.4*(int(t*5)%2),.6),ra=(1.4*(int(t*5+1)%2),.6),head=(.25*(u<1),0,.1),blink=blink(t))
    cams(t,[(s2,(-.3,-9.6,3.0),(0,-8.8,2.9),(0,1,2.55),42,0)])
def s_wade(t,T):
    six,cr=cue('wade',2),cue('wade',3); 
    if t>=cr:
        q=t-cr; scene(t,on=('car',),rain=1,fr=1,L=(0,0,850,220)); level(out=.36,t=t); car.location=(-1.6+2.1*q,-1.9,.24+.06*sin(t*5)); car.rotation_euler=(.10*sin(t*4),.09*sin(t*3.1),.25*sin(q*1.6)); who((9,9,0),0,(car.location.x-.05,-1.9,1.02+.06*sin(t*5)),0); panic(t,hop=0); camera((0,-9.6,1.7),(0,-1,1.15),42); return
    w=.30; u=smooth((t-six-.7)/.7); x=.05+.45*smooth(t/six)*(t<six)+.45*(t>=six)-.30*u; scene(t,L=(60,45,210,160)); level(inn=w,t=t)
    who((-.72,.8,.06),1.1,(x,.75-.35*(t>=six),.12+.10*u),1.2 if t<six else 0); kev.root.rotation_euler=(0,(.85+.22*sin(t*7))*u,1.2 if t<six else .1); panic(t,hop=.05*(u<.1)*abs(sin(t*9)),head=(0,0,.2),flap=1.2*abs(sin(t*24))*(t>six)); you.pose(la=(1.6,0),ra=(1.9,.4),wide=1.4,brow=.45,head=(0,0,0),blink=blink(t))
    cams(t,[(0,(0,-4.0,1.5),(.0,-3.5,1.35),(.02,.8,.90),42,4),(six,(.30,-3.1,1.15),(.48,-2.6,1.05),(.50,.4,.62),42,4)])
def s_attic(t,T):
    n,w=cue('attic',1),cue('attic',2); no=t>n; scene(t,on=('hatch','table'),L=(0,75,150,125)); level(inn=.7+.15*t/T,t=t); u=smooth(t/.45); who((-.45,.7,mix((.6,),(Z,),u)[0]+.5*sin(pi*u)),.3,(.55,.6,mix((.6,),(Z,),u)[0]+.7*sin(pi*u)),-.3)
    you.pose(ra=(2.7*(no and t<w),2.4*(t<n)),la=(0,1.8*(t>w)+2.4*(t<n)),head=(-.3*(no and t<w),0,.1),brow=.4*(t>w),wide=1.3*(t>w) or 1,blink=blink(t)); kid(t,head=(-.5*(no and t<w),0,-.2),wide=1.7 if t>w else 1.3,flap=1.2*abs(sin(t*25))*(t<n or t>w))
    cams(t,[(0,(0,-9.4,3.0),(0,-8.8,2.9),(0,1,2.55),42,0),(n,(0,-5.6,3.6),(0,-4.7,3.8),(0,.9,3.78),42,5),(w,(.05,-3.4,3.7),(.05,-2.8,3.6),(.05,.7,3.38),42,4)])
def s_signal(t,T):
    c1=cue('signal',1); scene(t,on=('flag','low'),rain=1,L=(0,85,500,140)); level(out=.75+.4*t/T,t=t); a=.75*sin(t*7); who((-.35,.35,Z),.15,(.75,.3,Z),-.15); flag.location=(.12,.02,Z+1.52); flag.rotation_euler=(0,a*.55,0)
    for i,o in enumerate(fm): o.location=(.12+.14*i,.05*sin(t*12-i*.9),.06*sin(t*12-i*.9)+.1)
    show(flag,t>=c1); you.pose(ra=(2.7,a*.4) if t>=c1 else (0,2.4),la=(0,0) if t>=c1 else (0,2.4),wide=1.35,head=(.35*(t<c1),0,0),blink=blink(t)); panic(t,hop=.25*abs(sin(t*9)))
    cams(t,[(0,(0,-10.6,2.4),(0,-9.8,2.3),(0,.3,2.2),42,0),(c1,(.1,-7.0,3.5),(-.1,-8.2,3.5),(.05,.4,3.35),42,0)])
def boatpos(x,t): boat.location=(x,-2.0,1.12+.05*sin(t*3)); boat.rotation_euler=(.03*sin(t*2.3),-.05+.03*sin(t*2.9),pi)
def s_boat(t,T):
    k=cue('boat',2); scene(t,on=('low','boat','cap'),rain=1,L=(0,85,560,170)); level(out=.95,t=t); boatpos(4.3-1.75*smooth(t/(k+.1)),t); x=boat.location.x; late=t>=k; q=t-k
    who((-.35,.25,Z),.35,(x-.02,-2.0,1.22+.05*sin(t*3)),-pi/2+.6); kev.root.scale=(1.5,)*3; kev.pose(wide=1.3,flap=.25)
    you.pose(la=(0,2.5*(not late)),ra=(0,2.5*(not late)),wide=1.4 if late else 1.2,brow=.5*late,head=(.1*late,0,.75*sin(q*7)*late),blink=False); you.root.location.z=Z+.15*abs(sin(t*10))*(not late)
    cams(t,[(0,(.2,-10.6,3.1),(.1,-9.9,2.9),(.05,0,2.6),42,0),(k,(-.3,-3.2,3.7),(-.3,-2.7,3.65),(-.3,.3,3.5),42,4)])
def s_end(t,T):
    b,c_=cue('end',1),cue('end',2); scene(t,on=('low','boat','cap'),rain=1,L=(0,85,600,230)); level(out=.95,t=t); boatpos(.35,t); who((-.72,.3,Z),.35,(.33,-2.0,1.22+.05*sin(t*3)),-pi/2+1.0); kev.root.scale=(1.5,)*3; now=t>c_; you.pose(la=(0,2.6*now),ra=(0,2.6*now+.4*sin(t*25)*now),brow=.5,wide=1.5,blink=False); wheel.rotation_euler=(sin(t*9)*1.0,pi/2-.35,0)
    kev.pose(wide=1.8,flap=1.2*abs(sin(t*20)),head=(0,.12*sin(t*8),.2)); cams(t,[(0,(-.5,-3.2,3.7),(-.55,-2.9,3.65),(-.6,.3,3.5),42,4),(b,(.2,-6.4,2.2),(.15,-5.6,2.15),(.2,-2.0,1.95),42,5),(c_,(-.15,-8.6,2.6),(-.1,-7.8,2.6),(-.05,-1.4,2.45),42,0)])
if __name__=='__main__': run({k[2:]:v for k,v in list(globals().items()) if k.startswith('s_')})
