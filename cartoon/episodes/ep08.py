"""Episode 8: lightning."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H,'..','kit')]
from stage import *; from extras import *
ground=cyl((0,6,-.5),40,1,grass,bev=0,v=64); 
hills=empty(); [ball((-20+7*i,30+3*(i%2),-1),(6,3,random.uniform(2.4,4.4)),grass,hills) for i in range(7)]
for i in range(16): p=pine((-16+2.1*i,21+random.uniform(-2,2),0),random.uniform(1,1.7)); p.parent=hills
cm=mat('cloud',(.27,.29,.36),1,bump=.8,scale=2); clouds=empty()
for i in range(26): ball((random.uniform(-15,15),random.uniform(13,20),random.uniform(9.5,13)),(random.uniform(1.8,3.4),1.6,random.uniform(.9,1.6)),cm,clouds)
tree=bigtree((0,.9,0),1.05); tuft=[cyl((random.uniform(-5,5),random.uniform(-2.5,4),.06),.05,.16,mat('tuft',(.42,.66,.32),.9),r2=.004,bev=0,v=6) for _ in range(50)]
spikes=empty((0,.02,.17),kev.body); rg=random.Random(3); wm=mat('hen',(0,0,0))
for i in range(46):
    a=rg.uniform(0,6.28); u=rg.uniform(.05,.95); d=Vector((sin(a)*(1-u*u)**.5,cos(a)*(1-u*u)**.5,u)); o=cyl((0,0,0),.035,.22,wm,spikes,r2=.002,bev=0,v=7); o.location=(d.x*.27,d.y*.32,d.z*.26); o.rotation_mode='QUATERNION'; o.rotation_quaternion=(d+Vector((0,0,.5))).to_track_quat('Z','Y')
hsp=empty((0,0,.12),kev.head)
for i in range(12): a=i*.52; d=Vector((sin(a)*.7,.25+cos(a)*.4,.75)).normalized(); o=cyl((0,0,0),.028,.20,wm,hsp,r2=.002,bev=0,v=7); o.location=d*.20; o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Z','Y')
HC=tuple(wm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value)
def soot(k): 
    for n,c in(('hen',HC),('comb',None),('beak',None)):
        b=MATS[n].node_tree.nodes['Principled BSDF'].inputs['Base Color']; SV.setdefault(n,tuple(b.default_value)); b.default_value=(.018,.017,.02,1) if k and n=='hen' else tuple(x*(.25 if k else 1) for x in SV[n][:3])+(1,)
SV={}
eyew=[ball((x,-.080,.168),(.055,.022,.062),mat('eyew',(1,1,1),.4,emit=.5,bump=0),kev.head) for x in(-.085,.085)]
string=cyl((0,0,0),.009,1,trim,bev=0,v=6); kite=empty(); poly([(0,0,.8),(.55,0,0),(0,0,-1),(-.55,0,0)],[(0,1,2,3)],mat('kt',(.92,.22,.20),.5,emit=.25),kite,solid=.03); poly([(0,-.03,.8),(.55,-.03,0),(0,-.03,0)],[(0,1,2)],mat('kt2',(1,.80,.15),.5,emit=.25),kite); poly([(0,-.03,-1),(-.55,-.03,0),(0,-.03,0)],[(0,1,2)],mat('kt2',(0,0,0)),kite)
tails=[box((.12*sin(i*1.5),0,-1.15-.22*i),(.20,.03,.10),mat('kt2',(0,0,0)),kite,rot=(0,.5*(-1)**i,0)) for i in range(4)]
B1=[bolt((.3+.5*i,.9,12),(0,.9,4.2),seed=i) for i in range(2)]; B2=[bolt((.0,.6,1.5),(-1.15,-.15,1.25),5,.16,.035,seed=i+5,fork=0) for i in range(3)]
B3=[bolt((.6,1,12),(.15,0,2.4),seed=i+9) for i in range(2)]; far=[bolt((x,24,13),(x+1.5,24,1.0),seed=i+20,w=.9,r=.11) for i,x in enumerate((-4,3.5))]
sk=[torus((0,0,0),1,.022,zapb) for _ in range(5)]; arcs=[bolt((0,-2.4+0,.03),(1.6*cos(a),-2.4*0+1.6*sin(a),.03),6,.12,.02,seed=i,fork=0,m=zapb) for i,a in enumerate((0,1,2,3.1,4.2,5.2))]
car,wins=carcut(); PATH=[(.15,-.95,2.42),(1.55,-.98,2.30),(1.62,-.98,1.1),(2.2,-.98,.9),(1.5,-1.12,.12),(1.5,-1.12,-.02)]; PATH2=[(.15,-.95,2.42),(-1.3,-.98,2.30),(-1.36,-.98,1.1),(-2.2,-.98,.9),(-1.55,-1.12,.12),(-1.55,-1.12,-.02)]
flow=[]
for P in(PATH,PATH2):
    for a,b in zip(P,P[1:]):
        for k in range(3): p=Vector(a).lerp(Vector(b),k/3); q=Vector(a).lerp(Vector(b),(k+1)/3); q+=Vector((rg.uniform(-.06,.06),-.03,rg.uniform(-.06,.06))); flow.append((seg(p,q,.035,zap),len(flow)%15))
house=empty((-3.6,3.6,0)); box((0,0,1.2),(3.2,2.4,2.4),trim,house); poly([(-1.9,-1.5,2.35),(1.9,-1.5,2.35),(1.9,1.5,2.35),(-1.9,1.5,2.35),(-1.9,0,3.7),(1.9,0,3.7)],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5)],mat('roof',(.70,.26,.20),.7),house); box((.7,-1.22,.75),(.7,.1,1.5),wood,house); box((-.7,-1.22,1.3),(.9,.08,.7),mat('win',(1,.80,.40),.4,emit=4,bump=0),house)
rain=[cyl((0,0,0),.008,.42,mat('rain',(.8,.9,1),.3,alpha=.5,emit=.6,bump=0),bev=0,v=5) for _ in range(90)]; RP=[(rg.uniform(-4,4),rg.choice((rg.uniform(-3,-1.3),rg.uniform(1.3,6),rg.uniform(1.3,6))),rg.uniform(0,6)) for _ in rain]
puffs=[ball((0,0,0),.1,mat('puff',(.32,.32,.35),.9,alpha=.6,bump=0)) for _ in range(7)]
ALL+=[*eyew,*wins,tree,spikes,hsp,string,kite,*B1,*B2,*B3,*far,*sk,*arcs,car,*[f for f,_ in flow],house,*rain,*puffs]
def storm(f=0,k=1): sky((.13+.35*f,.16+.38*f,.26+.45*f),1); lights(430*k+500*f,230*k,300,kc=(.90,.93,1)); soot(0)
def fl(q): return max(0,1-q/.35)*(1 if q<.09 or .16<q<.24 else .35) if q>=0 else 0
def wet(t):
    for o,p in zip(rain,RP): show(o); o.location=(p[0],p[1],(p[2]-t*11)%6); 
def st(x=.62,y=-.2,z=.45,to=(3.2,1.2,7)): show(string); wire(string,(x,y,z),to)
def spiky(): show(spikes); show(hsp)
def s_hair(t,T):
    b,c=cue('hair',1),cue('hair',2); q=t-c; storm(.5*fl(q-.3)+.4*fl(q-.9)); who((-.45,-.2,0),.15,(.5,-.35,0),-.1); st(.68,-.35,.4); spikes.scale=hsp.scale=(pop(t-b+.35,.3),)*3; [show(o,t>b-.35) for o in(spikes,hsp)]; panic(t,hop=.05*abs(sin(t*13))); you.pose(head=(.1,0,.45*(t>=b)*(t<c)) if t<c else (-.4,0,0),wide=1.35,brow=.4,la=(0,2.3*(t>c)),ra=(0,2.3*(t>c)),blink=False)
    for i,x in enumerate(far): show(x,.3+.6*i<q<.55+.6*i)
    cams(t,[(0,(.05,-4.5,1.1),(.05,-4.0,1.0),(.03,-.2,.78),42,5),(b,(.5,-2.7,.8),(.5,-2.3,.75),(.48,-.3,.50),42,5),(c,(0,-9.5,1.2),(0,-8.8,1.2),(0,0,2.9),36,0)])
def s_tree(t,T):
    b=cue('tree',1); h=b+.45*(cue('tree',1,1)-b); q=t-b; storm(fl(q)+.8*fl(t-h)); show(tree); st(.55,-.4,.4,(3.2,-.4,7)); wet(t)
    who((-1.05,-.1,0),.25,(.55,-.35,0),-.3); you.pose(la=(.3,.4) if t<h else (0,2.6+.4*sin(t*60)),ra=(.3,.4) if t<h else (0,2.6-.4*sin(t*60)),head=(0,0,.1) if t<h else (0,.2*sin(t*70),0),wide=1.1 if t<b else 1.6,brow=.4,blink=blink(t) and t<b,hop=.18*(t>h)*abs(sin(t*20))); panic(t,hop=.04 if t<b else .15*abs(sin(t*13)))
    for i,o in enumerate(B1): show(o,0<=q<.42 and int(t*12)%2==i)
    for i,o in enumerate(B2): show(o,h<=t<h+.7 and int(t*12)%3==i)
    cams(t,[(0,(0,-7.0,1.4),(0,-6.4,1.4),(0,.3,1.7),40,0),(b,(0,-9.0,1.4),(0,-8.4,1.4),(0,.3,2.5),40,0),(h,(-.4,-4.6,1.2),(-.4,-4.2,1.15),(-.45,.1,1.0),42,0)])
def s_ground(t,T):
    b=cue('ground',1); storm(.9*fl(t-b)); wet(t); q=t-b; who((-.35,-.55,0),0,(.75,-.3,0),-.3); pose_flat(you.root,.32,.25); you.root.location=(-.35,-1.0,.32); j=.10*abs(sin(t*50))*(q>.25); you.root.location.z+=j; you.pose(la=(0,.7+.5*sin(t*55)*(q>.25)),ra=(0,.7-.5*sin(t*55)*(q>.25)),wide=1.1 if q<0 else 1.7,head=(.25,0,0),blink=q<0 and blink(t)); you.root.location.z=.32+j; panic(t,hop=.25*abs(sin(t*14))*(q>.2)); st(.93,-.3,.4)
    for i,o in enumerate(arcs): show(o,0<q and (int(t*12)+i)%2==0); o.location=(0,.2,.02); o.scale=(1.0+.25*(i%3),1.0,1); o.rotation_euler=(0,0,int(t*6)*.5)
    for i,o in enumerate(sk): u=(q*1.1-i*.2); show(o,0<u<1); o.location=(0,.2,.03); o.scale=(.3+3.4*max(0,u),)*2+(.8,)
    cams(t,[(0,(.15,-4.6,2.4),(.15,-4.2,2.3),(.1,-.2,.25),42,0),(b,(.1,-5.6,2.9),(.1,-5.0,2.7),(.1,-.1,.3),42,0)])
def s_run(t,T):
    b,c=cue('run',1),cue('run',1,.52); storm(.4*fl(t-b-.5)); wet(t)
    if t<b: who((-.4,-.2,0),-pi/2+.5,(.55,-.1,0),-pi/2+.4); L=[(0,(.1,-4.2,1.0),(.1,-3.9,1.0),(.1,0,.72),42,0)]; 
    else:
        show(house); show(car); car.location=(2.7,2.6,.1); car.scale=(.72,)*3; car.rotation_euler=(0,0,.15); u=min(1,(t-b)/(T-b)); L=[]
        if t<c: v=(t-b)/(c-b); who((-.6-1.8*v,-1.2+2.6*v,0),pi+.6,(.3-1.7*v,-1.4+2.3*v,0),pi+.6)
        else: v=(t-c)/(T-c); who((-.8+2.4*v,-.9+1.9*v,0),pi-.8,(-1.5+2.4*v,-1.2+1.8*v,0),pi-.8)
        L=[(0,(-1.7,-5.6,2.3),(-1.7,-5.0,2.2),(-1.7,1.8,1.15),36,0) if t<c else (0,(1.2,-5.4,2.2),(1.2,-4.8,2.1),(1.3,1.6,.95),36,0)]
    you.pose(la=(1.2*sin(t*17),.1),ra=(-1.2*sin(t*17),.1),lean=.25,hop=.12*abs(sin(t*17)),wide=1.3,brow=.4); you.legs.rotation_euler=(.5*sin(t*17),0,0); panic(t); k=kev.root.location; st(k.x+.1,k.y,k.z+.4,(k.x+2,k.y+1,7))
    cams(t if t<b else t-(b if t<c else c),L)
def incar(t,flap=0): show(car); [setattr(o.location,'z',1.66) for o in wins]; car.location=(0,0,0); car.scale=(1,1,1); car.rotation_euler=(0,0,0); who((.88,-.05,.36),.0,(-.42,-.12,.60),0); you.pose(sit=1,wide=1.1,blink=blink(t),la=(.5,.1),ra=(.5,.1)); kid(t,wide=1.2); st(-.30,.2,1.0,(.0,4.2,7.5))
def s_car(t,T):
    b,c=cue('car',1),cue('car',2); q=t-c; storm(.9*fl(q-.05)+.3*fl(q-1.0)); wet(t); incar(t); 
    if t<b: you.pose(sit=1,wide=1.2,la=(0,1.2),ra=(0,1.2),head=(0,0,.4*sin(t*4)),blink=False)
    if q>0:
        for i,o in enumerate(B3): show(o,0<=q<1.7 and int(t*12)%2==i)
        for o,i in flow: show(o,.12+i*.055<q and (int(t*12)+i)%3>0)
        you.pose(sit=1,wide=1.5,la=(.6,.1),ra=(.6,.1),head=(-.25,0,.2*sin(t*5)),brow=.3); panic(t,hop=0)
    cams(t,[(0,(.1,-5.6,1.7),(.1,-5.1,1.6),(.1,0,1.25),36,0),(b,(1.3,-3.4,.7),(1.4,-2.9,.55),(1.4,-1,.25),42,0),(c,(.1,-9.4,1.9),(.1,-8.6,1.9),(.1,0,1.9),40,0)])
def s_touch(t,T):
    b=cue('touch',0,.48); storm(.3*fl(t-b-.4)); wet(t); incar(t); u=smooth((t-.2)/.7)
    for o in wins: o.location.z=.75+.91*u
    n=smooth((t-b)/.4); you.root.rotation_euler=(0,0,-pi*.62*n*(t<b+1.0)); you.pose(sit=1,wide=1.2+.3*(t>b),ra=(1.35*n,.2) if t<b+1.1 else (0,1.6),la=(.4,.1) if t<b+1.1 else (0,1.6),brow=.35*(t>b)); 
    cams(t,[(0,(.25,-4.7,1.7),(.25,-4.3,1.6),(.2,0,1.35),38,0),(b,(.55,-3.5,1.7),(.55,-3.0,1.6),(.50,.1,1.22),40,0)])
def s_wait(t,T):
    b=cue('wait',1); q=t-b; storm(.55*fl(q-.25)); wet(t); show(car); car.location=(0,0,0); car.scale=(1,1,1); car.rotation_euler=(0,0,0); incar(t); you.pose(sit=1,la=(1.2,-.35),ra=(1.2,-.35),wide=.9,blink=t<b and (t%1.2)<.7,head=(.25*(t<b),0,.12*sin(t*2))); kid(t,wide=1.1)
    for i,x in enumerate(far): show(x,.2+.55*i<q<.5+.55*i)
    cams(t,[(0,(.1,-5.4,1.6),(.1,-5.0,1.5),(.1,0,1.3),38,0),(b,(.1,-10.5,1.8),(.1,-10.0,1.8),(.1,0,2.7),36,0)])
def s_end(t,T):
    b,c=cue('end',2),cue('end',3); z=cue('end',3,1)+.05; q=t-z; storm(1.0*fl(q)); incar(t); wet(t)
    if t<c: you.pose(sit=1,la=(.2,2.0),ra=(.2,2.0),wide=.95 if t<b else 1.4,head=(-.1,0,0) if t<b else (.05,0,-1.0),blink=t<b); kid(t,wide=1.1); 
    elif t<z+.42: 
        show(kite); kite.location=(1.0+.2*sin(t*3),1.5,6.2+.15*sin(t*5)); kite.rotation_euler=(0,.25*sin(t*3),0); st(-.30,.2,1.0,(kite.location.x,1.5,6.2)); you.pose(sit=1,wide=1.6,head=(-.4,0,-.3),brow=.4)
        if q>0: string.scale.x=string.scale.y=5; string.data.materials[0]=zap; B1[int(t*12)%2].location=(1.0,.6,2.2); show(B1[int(t*12)%2])
    else:
        show(string,0); soot(1); spiky(); [show(o) for o in eyew]; key.data.energy=620; fill.data.energy=330; spikes.scale=hsp.scale=(1.1,)*3; kev.pose(wide=1.0,flap=.9,head=(0,.12*sin(t*3),0)); you.pose(sit=1,wide=1.0,brow=-.4,head=(.05,0,-.95),blink=.95<q<1.05)
        for i,p in enumerate(puffs): u=(t*.7+i/7)%1; show(p); p.location=(-.42+.12*sin(i*2+u*4),-.15,1.28+.75*u); p.scale=(.05+.10*u,)*3
    if q<=0 or q>.42: string.data.materials[0]=trim
    if not(0<q<.42): [setattr(o,'location',(0,0,0)) for o in B1]
    cams(t,[(0,(.25,-4.7,1.7),(.25,-4.4,1.6),(.2,0,1.3),38,0),(b,(.25,-4.4,1.6),(.25,-4.0,1.55),(.2,0,1.25),38,0),(c,(.2,-13.5,2.4),(.2,-12.8,2.5),(.3,0,3.9),38,0),(z+.42,(-.1,-3.1,1.5),(-.1,-2.6,1.4),(-.08,-.1,1.10),42,0)])
if __name__=='__main__': run(globals())
