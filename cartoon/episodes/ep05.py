"""Episode 5: falling elevator. The car stays put; the shaft scrolls."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H,'..','kit')]
from stage import *
wall=mat('lw',(.74,.52,.30),.45,bump=.1); panelm=mat('lp',(.86,.68,.42),.4,bump=.1); carpet=mat('carp',(.55,.12,.14),1,bump=.7,scale=30); brick=mat('brick',(.30,.33,.40),.9,bump=.6,scale=5); brick2=mat('brick2',(.22,.24,.31),.9,bump=.5); lamp=mat('llamp',(1,.92,.75),.4,emit=5,bump=0); led=mat('led',(1,.22,.12),.3,emit=5,bump=0); black=mat('blk2',(.05,.05,.07),.4,bump=0)
W2,HT,DP=1.35,2.75,1.9
lift=empty(); box((0,0,-.10),(2*W2+.24,DP+.2,.2),steel,lift); box((0,0,.012),(2*W2,DP,.03),carpet,lift); box((0,DP/2+.05,HT/2),(2*W2+.2,.1,HT),wall,lift)
for x in(-1,1): box((x*(W2+.06),0,HT/2),(.12,DP+.2,HT),wall,lift)
box((0,0,HT+.08),(2*W2+.24,DP+.2,.16),steel,lift); box((0,.1,HT-.03),(1.6,.9,.05),lamp,lift)
for x in(-.86,0,.86): box((x,DP/2-.01,1.75),(.74,.04,1.35),panelm,lift); box((x,DP/2-.01,.5),(.74,.04,.75),panelm,lift)
cyl((0,DP/2-.12,1.0),.035,2.3,brass,lift,rot=(0,pi/2,0))
pan=empty((W2-.02,-.25,1.25),lift); box((0,0,0),(.05,.42,.95),steel,pan)
btn=[]
for i in range(8): btn.append(cyl((-.03,-.09+.18*(i%2),.30-.17*(i//2)),.055,.03,mat('btn',(.95,.95,.9),.4),pan,rot=(0,pi/2,0)))
alarm=cyl((-.035,0,-.38),.085,.05,redm,pan,rot=(0,pi/2,0))
disp=empty((0,-DP/2-.02,HT-.28),lift); box((0,0,0),(.95,.10,.42),black,disp); bpy.ops.object.text_add(location=(0,-.06,0),rotation=(pi/2,0,0)); num=C.object; num.data.align_x='CENTER'; num.data.align_y='CENTER'; num.data.size=.36; num.data.extrude=.005; num.data.materials.append(led); num.parent=disp
# shaft
rows=[]; RH=1.1
for i in range(18):
    e=empty((0,0,-6+i*RH)); 
    for j in range(8): box((-4.2+1.2*j+(.6 if i%2 else 0),1.75,0),(1.14,.25,RH-.07),brick if (i*3+j)%4 else brick2,e,bev=.03)
    rows.append(e)
floors=[]
for i in range(3): e=empty(); box((2.55,1.55,0),(1.0,.1,.5),black,e); box((-2.6,1.5,0),(1.0,.12,.12),lamp,e); floors.append(e)
rails=[box((x,.0,3),(.12,.22,22),steel,bev=0) for x in(-1.72,1.72)]
cab=[cyl((-.5+.2*i,0,HT+5.1),.035,10,mat('cable',(.55,.57,.62),.35,metal=.8,bump=0),bev=0) for i in range(6)]; curl=[]
for i in range(6):
    e=empty((-.5+.2*i,0,HT+.2)); [cyl((.10*sin(k*.9+i),.08*cos(k*.7+i),.12+.22*k),.035,.25,mat('cable',(0,0,0)),e,rot=(.4*cos(k),.4*sin(k+i),0),bev=0) for k in range(4)]; curl.append(e)
block=box((0,0,HT+.3),(1.5,.6,.24),mat('yblk',(.95,.75,.12),.5)); brk=[box((x*1.53,0,HT-.1),(.26,.5,.55),redm) for x in(-1,1)]
sparks=[ball((0,0,0),.04,mat('spark',(1,.72,.2),.4,emit=14,bump=0)) for _ in range(34)]
stars=[]; 
for i in range(5):
    vs=[(.12*(1 if k%2==0 else .45)*sin(k*pi/5),0,.12*(1 if k%2==0 else .45)*cos(k*pi/5)) for k in range(10)]; stars.append(poly(vs,[tuple(range(10))],mat('starb',(1,.85,.15),.4,emit=2,bump=0),solid=.04))
ground=box((0,0,-.3),(9,3.4,.3),brick2); doors=[box((x*.68,-DP/2-.05,1.32),(1.34,.08,2.64),steel) for x in(-1,1)]
ALL+=[*curl,*brk,*sparks,*stars,ground,*doors,block,*cab]
def base(t,v,n,cables=1,L=1):
    """v = fall speed for shaft scroll, n = floor shown"""
    sky((.05,.06,.09),1); key.data.energy=230*L; fill.data.energy=230*L; rim.data.energy=60; glow.data.energy=75*L; glow.data.color=(1,.88,.7); glow.location=(0,-.1,2.45)
    for i,e in enumerate(rows): e.location.z=-6+((i*RH+v*t)%(18*RH))
    for i,e in enumerate(floors): e.location.z=-5+((i*5.5+v*t)%16.5)
    num.data.body=str(n); [show(c) for c in cab] if cables else None; show(block)
def floaty(t,k=1): who((-.5,-.1,.42*k+.12*sin(t*3)*k+.03),.15,(.52,-.2,.75*k+.14*sin(t*3.7+1)*k+.03),-.2); you.root.rotation_euler=(.18*k*sin(t*2.2),.20*k*sin(t*1.7),.15); kev.root.rotation_euler=(.5*k*sin(t*2.7),.7*k*sin(t*2.1),-.2)
def floor(t,a=40,v=7): return max(1,int(a-v*t))
def s_fall(t,T):
    b=cue('fall',1); base(t,3 if t<b else 16,41 if t<b else floor(t-b,41,5),cables=1)
    if t<b: who((-.5,-.1,.03),.15,(.52,-.2,.03),-.2); panic(t); you.pose(wide=1.1,head=(0,0,.35),blink=blink(t))
    else: k=smooth((t-b)/.25); floaty(t,k); panic(t,hop=0); you.pose(la=(0,2.4+.3*sin(t*14)),ra=(0,2.4-.3*sin(t*14)),wide=1.5,brow=.5)
    cams(t,[(0,(.03,-4.9,1.25),(.03,-4.4,1.15),(.02,0,.95),42,0),(b,(0,-7.8,1.7),(0,-7.2,1.6),(0,0,1.5),42,0)],roll=.03*sin(t*30)*(t>b))
def s_jump(t,T):
    n,c,d=cue('jump',1),cue('jump',2),cue('jump',3); base(t,16,floor(t,30,3))
    if t<n: who((-.35,-.1,.03),.05,(.65,-.2,.03),-.2); sq=.18*abs(sin(t*6)); you.pose(la=(-.6,.1),ra=(-.6,.1),squash=sq,brow=-.3,wide=1.1); panic(t,hop=.03)
    elif t<d: who((-.35,-.1,.03),.05,(.65,-.2,.03),-.2); you.pose(la=(0,.9),ra=(0,.9),wide=1.3,brow=.45,head=(0,0,.35*sin(t*9)),blink=blink(t)); panic(t,hop=.05)
    else:
        q=t-d; z=.03+(1.22*min(1,q/.16) if q<.34 else max(0,1.22-9*(q-.34)**2)); who((-.35,-.1,z),.05,(.65,-.2,.03),-.2); you.pose(la=(0,2.6) if q<.4 else (0,.5),ra=(0,2.6) if q<.4 else (0,.5),wide=1.5 if q<.5 else .8,squash=.3*(.14<q<.36),brow=.5,blink=q>.75); kid(t,head=(-.4,0,.2),wide=1.7)
        if q>.16: 
            for i,s_ in enumerate(stars): a=t*5+i*1.257; show(s_); s_.location=(-.35+.5*cos(a),-.1+.4*sin(a),z+1.75+.05*sin(a*2)); s_.rotation_euler=(0,a,0)
    cams(t,[(0,(-.1,-5.4,1.4),(-.1,-4.8,1.3),(.05,0,1.1),42,0),(n,(-.1,-4.4,1.2),(-.1,-4.0,1.15),(.0,0,.95),42,5),(d,(-.05,-6.4,1.6),(-.05,-6.0,1.6),(0,0,1.45),42,0)])
def s_cable(t,T):
    b=cue('cable',1); s2=cue('cable',2); base(t,1.5,18); who((-.5,-.1,.03),.15,(.52,-.2,.03),-.2); you.pose(ra=(0,2.7),head=(-.45,0,0),wide=1.2,blink=blink(t)); kid(t,head=(-.6,0,.1),wide=1.4)
    if t>=s2:
        for i in range(6):
            if i!=2 and t>s2+.15+.16*(i if i<2 else i-1): show(cab[i],0); show(curl[i])
        block.rotation_euler=(0,.05*sin(t*9),0)
    cams(t,[(0,(.1,-6.6,1.7),(.1,-7.2,2.3),(0,0,2.0),42,0),(b,(.5,-5.6,4.1),(.4,-4.7,3.9),(0,0,3.75),42,0)])
def s_brake(t,T):
    b=cue('brake',1); q=t-b; v=16 if q<0 else max(0,16*(1-q/.9)); base(t,16,floor(t,15,3),cables=0)
    s_=16*t if q<0 else 16*b+16*min(q,.9)-16*min(q,.9)**2/1.8
    for i,e in enumerate(rows): e.location.z=-6+((i*RH+s_)%(18*RH))
    for i,e in enumerate(floors): e.location.z=-5+((i*5.5+s_)%16.5)
    [show(c) for c in curl]
    if q<0: floaty(t); panic(t,hop=0)
    else: who((-.5,-.1,.03),.15,(.52,-.2,.03),-.2); panic(t,hop=.03,flap=.8*(q<1))
    you.pose(la=(0,2.4 if q<0 else 1.2),ra=(0,2.4 if q<0 else 1.2),wide=1.5,brow=.45,squash=.25*max(0,1-abs(q-.12)/.12))
    if q>=0:
        for i,x in enumerate((-1,1)): show(brk[i]); brk[i].location.x=x*(1.38+.17*min(1,q/.12))
        if q<1.3:
            for i,o in enumerate(sparks): u=(t*2.6+i*.137)%1; x=1 if i%2 else -1; show(o); o.location=(x*(1.62+.5*u*sin(i*7)),-.25-.5*u,HT-.3+2.2*u-1.2*u*u+.3*sin(i*3)); o.scale=(.05*(1-u)+.008,)*3
    cams(t,[(0,(0,-7.6,1.7),(0,-7.2,1.7),(0,0,1.5),42,0),(b,(.9,-5.4,2.6),(.8,-4.8,2.55),(.55,0,2.1),42,0),(b+1.0,(0,-6.6,1.7),(0,-6.0,1.6),(0,0,1.45),42,0)],roll=.02*sin(t*40)*(q<1))
def lie(t,x=-.30): who((x,-.25,.30),0,(.72,-.55,.12),0); you.root.rotation_euler=(-pi/2,0,pi/2*0+1.25); 
def s_flat(t,T):
    a,c,d=cue('flat',1),cue('flat',1,.55),cue('flat',2); base(t,16,floor(t,9,1)); 
    if t<a: floaty(t); panic(t,hop=0); you.pose(la=(0,2.2),ra=(0,2.2),wide=1.5,brow=.5)
    else:
        u=smooth((t-a)/.35); who((.72*u-.5*(1-u),.28,.42*(1-u)+.34*u),0,(.45,-.85,.13),0); you.root.rotation_euler=(-pi/2*u,0,pi/2*u); cov=t>c; you.pose(la=(2.7*cov,.0-.25*cov),ra=(2.7*cov,-.25*cov),wide=1.1,blink=cov and t>d); kev.root.rotation_euler=(-1.35*u,0,.5); kev.pose(flap=1.3,wide=1.5)
    cams(t,[(0,(0,-5.6,1.6),(0,-5.2,1.5),(0,0,1.05),42,0),(a,(.1,-4.9,2.35),(.1,-4.3,2.2),(.0,-.1,.35),42,0)],roll=.02*sin(t*31))
def s_stuck(t,T):
    b,c=cue('stuck',1),cue('stuck',2); base(0,0,5)
    who((.55,-.15,.03),1.15 if t<c else .1,(-.5,-.25,.03),.4); p=b<t<b+1.0; you.pose(la=(0,0),ra=(1.35*(b-.2<t<c),-.1) if t<c else (0,2.0),head=(0,0,0),wide=1.1 if t<c else 1.25,brow=0 if t<c else -.3,blink=blink(t)); alarm.scale=(1.35,1.35,1) if p and int(t*8)%2 else (1,1,1)
    if t>=c: kev.root.location=(-.5,-.2,1.45+.05*sin(t*8)); kev.z0=kev.root.location.z; kev.pose(flap=1.4*abs(sin(t*30)),wide=1.7,head=(-.4,0,.3))
    else: kid(t)
    cams(t,[(0,(0,-5.2,1.35),(0,-4.8,1.3),(.05,0,1.0),42,0),(b,(-.1,-3.5,1.5),(0,-3.0,1.45),(.55,-.1,1.05),42,0),(c,(0,-5.6,1.5),(0,-5.0,1.4),(0,0,1.25),42,0)])
def s_ding(t,T):
    base(0,0,40); show(ground); u=smooth((t-.15)/.5); 
    for x,d in zip((-1,1),doors): show(d); d.location.x=x*(.68+1.32*u)
    who((-.45,-.3,.03),.1,(.5,-.4,.03),-.15); you.pose(la=(0,2.6),ra=(0,2.6),hop=.2*abs(sin(t*9)),wide=1.2,blink=blink(t)); panic(t,hop=.25*abs(sin(t*9+1)),wide=1.4); camera(mix((0,-6.6,1.5),(0,-5.8,1.4),t/T),(0,0,1.25),42)
def s_end(t,T):
    b=cue('end',1); base(0,0,40); show(ground); who((-.45,-.3,.03),.55 if t>.3 else .1,(.5,-.4,.03),-.15); you.pose(brow=-.35,wide=1.05,head=(.1,0,.15),blink=blink(t) or .5<t<.62,la=(0,0),ra=(0,0) if t<b else (.9,.2)); kid(t,wide=1.5,head=(0,0,.0) if t>.5 else (0,0,-.6))
    cams(t,[(0,(.05,-3.9,1.05),(.05,-3.6,1.0),(.05,-.2,.85),42,5),(b,(0,-5.4,1.7),(0,-4.7,1.7),(0,0,1.5),42,0)])
if __name__=='__main__': run(globals())
