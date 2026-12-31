"""Episode 7: lost in the woods."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H,'..','kit')]
from stage import *
gr=mat('forest',(.30,.42,.22),.98,bump=.7,scale=5); dirt=mat('dirt',(.46,.33,.22),1,bump=.6,scale=6); rockm=mat('rock',(.55,.54,.56),.9,bump=.6,scale=4); leafm=[mat(f'leaf{i}',c,.9) for i,c in enumerate(((.80,.45,.15),(.70,.28,.12),(.82,.62,.20)))]; green=mat('green',(.18,.52,.22),.8,bump=.4); fire1=mat('fire1',(1,.36,.03),.5,emit=2.6,bump=0); fire2=mat('fire2',(1,.72,.12),.5,emit=4,bump=0); smk=mat('smk',(.96,.96,.97),1,alpha=.80,emit=.35,bump=.4,scale=3)
base_=empty(); cyl((0,4,-.5),24,1,gr,base_,bev=0,v=64)
random.seed(8)
for i in range(46):
    a=random.uniform(-.2,pi+.2); r_=random.uniform(4.2,13); x,y=r_*cos(a),r_*sin(a)*.9+1.2
    pine((x,y,0),random.uniform(1.4,2.5)*(1+.02*r_))
for x,y,k in((-3.4,.6,1.5),(3.5,.9,1.7),(-2.9,2.6,1.7),(2.9,3.0,1.9),(-4.2,-1.2,1.3),(4.4,-1.0,1.4)): pine((x,y,0),k)
log=cyl((-1.55,1.6,.2),.2,1.5,wood,rot=(0,pi/2,.35)); 
stars=empty(); [ball((random.uniform(-24,24),40,random.uniform(8,34)),random.uniform(.05,.11),mat('star',(1,1,1),.5,emit=5,bump=0),stars) for _ in range(70)]
leaves=[]; 
for i in range(60): a=random.uniform(0,6.28); q=random.uniform(.1,1.5); leaves.append((ball((q*cos(a),q*sin(a)*.8,.02),(.09,.06,.012),leafm[i%3],rot=(0,0,a)),a))
LP=[o.location.copy() for o,_ in leaves]
pit=cyl((0,0,.012),.62,.02,dirt,v=40); stones=[ball((.62*cos(i*2*pi/11),.62*sin(i*2*pi/11),.07),(.17,.14,.12),rockm,rot=(0,0,i)) for i in range(11)]
tinder=[cyl((random.uniform(-.13,.13),random.uniform(-.13,.13),.05+.012*i),.008,.34,mat('straw',(.90,.76,.42),.9),rot=(pi/2+random.uniform(-.3,.3),0,random.uniform(0,3)),bev=0,v=6) for i in range(16)]
def tepee(n,R,L,r_,m): 
    out=[]
    for i in range(n): a=2*pi*i/n+.2; th=math.asin(R/L); out.append(cyl((R/2*cos(a),R/2*sin(a),L*cos(th)/2),r_,L,m,rot=(0,-th,a),bev=0,v=10))
    return out
sticks=tepee(8,.26,.55,.020,wood); logs=tepee(6,.44,.92,.065,dwood)
def fire(x,y,s=1):
    e=empty((x,y,0)); fl=[]
    for i in range(6): a=i*1.05; f=empty((.14*cos(a)*(i>0),.14*sin(a)*(i>0),.06),e); ball((0,0,.22),(.13,.13,.30),fire1,f); ball((0,-.03,.15),(.08,.08,.19),fire2,f); fl.append(f)
    e.scale=(s,)*3; return e,fl
F=[fire(0,0,1.15),fire(-2.1,1.0,.95),fire(2.1,1.0,.95)]; extra=[]
for x in(-2.1,2.1):
    e=empty((x,1.0,0)); [cyl((.2*cos(a),.2*sin(a),.33),.06,.8,dwood,e,rot=(0,-.5,a),bev=0) for a in(0,1.26,2.5,3.8,5.0)]; [ball((.55*cos(a*.7),.55*sin(a*.7),.06),(.15,.12,.1),rockm,e) for a in range(9)]; extra.append(e)
def flame(k,t,g=1):
    e,fl=F[k]; show(e); e.scale=(1.15*g,1.15*g,1.15*g*(1+.10*sin(t*17)))
    for i,f in enumerate(fl): f.scale=(1,1,.75+.35*abs(sin(t*(9+i)+i*2))); f.rotation_euler=(.12*sin(t*8+i),.14*sin(t*7+i*2),0)
puffs=[ball((0,0,0),1,smk) for _ in range(54)]
def smoke(t,k=0,x=0,y=0,H_=7,w_=1,st=1):
    for i in range(18): 
        u=(t*.32+i/18)%1
        if u>st: continue
        o=puffs[k*18+i]; show(o); o.location=(x+.35*w_*sin(i*2.3+u*3)*u+.5*u*u,y+.2*sin(i*1.7),.5+H_*u); o.scale=((.16+.75*u)*w_*(1 if u<.85 else (1-u)/.15+.05),)*3
branch=[]; 
for i in range(4):
    e=empty(); cyl((0,0,0),.02,.9,wood,e,rot=(0,pi/2,0),bev=0); [ball((-.35+.14*j,.09*(1 if j%2 else -1),.02),(.13,.09,.03),green,e,rot=(0,0,.6*(1 if j%2 else -1))) for j in range(6)]; branch.append(e)
match=empty(); cyl((0,0,0),.016,.34,mat('straw',(0,0,0)),match,bev=0); mf=ball((0,0,.21),(.04,.04,.08),fire2,match)
heli=empty(); hm=mat('hel',(.90,.20,.15),.35); ball((0,0,0),(.95,.55,.55),hm,heli); ball((-.42,-.08,.05),(.55,.48,.42),mat('hglass',(.35,.60,.75),.05,bump=0),heli); cyl((1.35,0,.15),.13,1.7,hm,heli,rot=(0,pi/2,0),r2=.07); box((2.15,0,.4),(.3,.06,.6),hm,heli); cyl((0,0,.68),.05,.35,steel,heli); rotor=empty((0,0,.85),heli); box((0,0,0),(3.4,.16,.03),steel,rotor,bev=0); box((0,0,0),(.16,3.4,.03),steel,rotor,bev=0)
for y in(-.4,.4): cyl((0,y,-.68),.035,1.7,steel,heli,rot=(0,pi/2,0)); [cyl((x,y,-.5),.025,.35,steel,heli,bev=0) for x in(-.4,.4)]
beam=light('SPOT',(0,0,5),0,(1,.97,.85),.2,(0,0,0)); beam.data.spot_size=.55
pan=empty(); cyl((0,0,0),.27,.05,dark,pan); torus((0,0,.03),.26,.022,dark,pan); cyl((.55,0,.02),.03,.6,wood,pan,rot=(0,pi/2,0)); ball((-.02,0,.035),(.18,.16,.02),white,pan); ball((-.02,0,.055),(.075,.075,.045),mat('yolk',(1,.70,.08),.3,emit=.4,bump=0),pan)
eggw=ball((0,0,0),(.085,.085,.11),mat('egg',(.98,.88,.76),.4)); bowls=[ball((0,0,0),(.09,.09,.06),mat('eggs',(.98,.88,.76),.4)) for _ in range(2)]
ALL+=[stars,*[o for o,_ in leaves],pit,*stones,*tinder,*sticks,*logs,*[e for e,_ in F],*extra,*puffs,*branch,match,heli,pan,eggw,*bowls]
def dusk(k=1,fg=0): 
    sky((.25*k+.02,.20*k+.03,.36*k+.05),1); lights(430*k+70,210*k+65,330*k+80,g=fg,gl=(0,-.12,.75),kc=(1,.70,.48)); show(stars,k<.5); beam.data.energy=0
def setup(l=2):
    for o in(*tinder,*sticks,*logs): o.delta_location=(0,0,0)
    [show(o) for o in(pit,*stones)]; l>0 and [show(o) for o in tinder]; l>1 and [show(o) for o in sticks]; l>2 and [show(o) for o in logs]
def s_lost(t,T):
    b,c=cue('lost',1),cue('lost',2); dusk(1-.45*(t>c)*smooth((t-c)/.8)); [show(o) for o,_ in leaves]; who((-.42,-.2,0),.12+(.9*sin(t*7) if b<t<c else 0),(.45,-.35,0),-.15); panic(t); you.pose(la=(0,2.4*(t>c)),ra=(0,2.4*(t>c)),wide=1.35,brow=.45,head=(0,0,.35*(t<b)+.6*sin(t*7)*(b<t<c)))
    cams(t,[(0,(.03,-4.9,1.1),(.03,-4.3,1.0),(.02,-.2,.78),42,5),(b,(0,-9.6,2.6),(0,-8.6,2.4),(0,0,1.9),42,0),(c,(.03,-4.6,1.0),(.03,-4.0,.95),(.02,-.2,.8),42,5)])
def s_stop(t,T):
    b=cue('stop',1); dusk(.85); [show(o) for o,_ in leaves]
    if t<b: who((-.42,-.2,0),.15,(.45,-.35,0),-.15); you.pose(ra=(1.5,.1),wide=1.2,brow=-.35,blink=blink(t)); kid(t,wide=1.6)
    else: a=(t-b)*2.6; who((.2+1.5*cos(a),.2+1.0*sin(a),0),a+pi,(.2+1.5*cos(a-.7),.2+1.0*sin(a-.7),0),a-.7+pi); you.pose(la=(.8*sin(t*14),0),ra=(-.8*sin(t*14),0),hop=.06*abs(sin(t*14)),wide=1.2,brow=.4); panic(t,hop=.08*abs(sin(t*15)))
    cams(t,[(0,(.03,-4.4,1.0),(.03,-3.9,.95),(.02,-.2,.75),42,5),(b,(.2,-7.6,4.6),(.2,-7.0,4.3),(.15,.1,.45),42,0)])
def s_ring(t,T):
    b=cue('ring',1); dusk(.75); q=t-b; show(pit,q>.2)
    for i,(o,a) in enumerate(leaves): show(o); u=max(0,min(1,(q-.02*(i%8))/.5)); d=LP[i]; o.location=(d.x*(1+1.4*u),d.y*(1+1.4*u),.02+.5*sin(pi*u)*(i%3+1)/3)
    for i,o in enumerate(stones): z=q-cue('ring',1,.5)+b-i*.07; show(o,z>0); o.location.z=.07+max(0,1-z/.15)*.9
    who((-1.05,.15,0),.75,(1.05,.05,0),-.75); w=q>0; you.pose(la=(1.0+.6*sin(t*16)*w,.1),ra=(1.0-.6*sin(t*16)*w,.1),lean=.2*w,wide=1.1,blink=blink(t)); kid(t,peck=.5*(int(t*5)%2)*w,flap=.8*abs(sin(t*20))*w)
    cams(t,[(0,(0,-4.9,1.5),(0,-4.6,1.4),(0,0,.65),42,5),(b,(0,-4.9,2.5),(0,-4.4,2.4),(0,0,.32),42,0)])
def drop_in(L,t,t0,gap): 
    for i,o in enumerate(L): z=t-t0-i*gap; show(o,z>0); o.delta_location=(0,0,max(0,1-z/.16)*.8)
def s_build(t,T):
    b,c=cue('build',1),cue('build',2); dusk(.65); setup(0); drop_in(tinder,t,.05,.05); drop_in(sticks,t,b+.05,.07); drop_in(logs,t,c+.05,.09); who((-1.05,.25,0),.75,(1.0,.15,0),-.75); you.pose(la=(1.1+.4*sin(t*18),.1),ra=(1.1-.4*sin(t*18),.1),lean=.15,wide=1.1,blink=blink(t)); kid(t,wide=1.3,head=(.3,0,-.1))
    cams(t,[(0,(0,-2.9,1.5),(0,-2.6,1.4),(0,0,.18),42,0),(b,(0,-3.3,1.6),(0,-3.0,1.5),(0,0,.27),42,0),(c,(0,-4.6,1.6),(0,-4.1,1.5),(0,0,.45),42,0)])
def s_light(t,T):
    c=cue('light',0,.35); g=smooth((t-c)/1.6); dusk(.6-.3*g,fg=95*g); setup(3); who((-1.05,.15,0),.75,(1.05,.15,0),-.75); m=t<c+.4; you.pose(ra=(1.0,-.1) if m else (0,2.3),la=(.3,.2) if m else (0,2.3),lean=.45*m,wide=1.15,blink=blink(t)); kid(t,wide=1.5,flap=1.1*abs(sin(t*20))*(not m))
    if m: show(match); match.location=mix((-.62,-.35,.35),(-.22,-.18,.10),smooth(t/c)); match.rotation_euler=(0,1.2,0)
    if g>.02: flame(0,t,max(.12,g))
    cams(t,[(0,(-.1,-3.1,1.0),(-.1,-2.6,.9),(-.1,0,.25),42,0),(c+.45,(0,-5.0,1.4),(0,-4.5,1.3),(0,0,.75),42,0)])
def s_smoke(t,T):
    b,c=cue('smoke',1),cue('smoke',1,.45); dusk(.5,fg=100); setup(3); flame(0,t); q=t-b
    for i,e in enumerate(branch): z=q-.12-i*.16; show(e,z>0 or i==0); u=min(1,max(0,z/.3)); p=mix((-.75,-.2,1.0),(.06*(i-1.5),-.08+.08*(i%2),.55+.09*i),u); e.location=(p[0],p[1],p[2]+.6*sin(pi*u)); e.rotation_euler=(0,.2*(i-1.5),i*.8)
    if t>c-.1: smoke(t-c+3.1,0,0,0,7,1,st=min(1,(t-c+.1)/1.1))
    who((-1.15,.05,0),.75 if t<c else .3,(1.15,.0,0),-.75 if t<c else -.2); you.pose(la=(1.4,.2) if t<c else (0,2.5),ra=(1.4,.2) if t<c else (0,2.5),wide=1.2,head=(-.35*(t>c),0,0),blink=blink(t)); kid(t,wide=1.6,head=(-.5*(t>c),0,0))
    cams(t,[(0,(0,-4.7,1.4),(0,-4.3,1.3),(0,0,.72),42,0),(c,(0,-8.2,1.5),(0,-9.8,1.6),(0,0,2.9),42,0)])
def s_three(t,T):
    b=cue('three',0,.45); dusk(.4,fg=90); setup(3); [show(e) for e in extra]
    for k in range(3): 
        z=t-.05-.28*k
        if z>0: flame((1,0,2)[k],t+k,.95*pop(z,.3)); smoke(t+k*1.3+3,k,(-2.1,0,2.1)[k],(1,0,1)[k],8,.75)
    who((-1.0,-1.0,0),.2,(.95,-1.1,0),-.2); you.pose(la=(0,2.4),ra=(0,2.4+.3*sin(t*12)),wide=1.15,blink=blink(t)); kid(t,wide=1.4,flap=1.0*abs(sin(t*18)))
    cams(t,[(0,(0,-9.5,3.6),(0,-10.6,3.8),(0,0,1.9),42,0)])
def s_heli(t,T):
    b=cue('heli',1); dusk(.4,fg=90); setup(3); flame(0,t); smoke(t+3,0,0,0,8,.8); show(heli); u=smooth(t/1.0); heli.location=mix((5.5,.5,5.6),(.25,-.5,3.35),u); heli.location.z+=.08*sin(t*5); heli.rotation_euler=(.04*sin(t*3),.16*(1-u)+.03*sin(t*4),.25); rotor.rotation_euler=(0,0,t*31); beam.location=(.6,1.2,3.2); beam.data.energy=900*u; beam.rotation_euler=(Vector((0,-.7,0))-beam.location).to_track_quat('-Z','Y').to_euler()
    who((-.75,-.8,0),.15,(.75,-.9,0),-.2); you.pose(la=(0,2.6+.3*sin(t*15)),ra=(0,2.6-.3*sin(t*15)),head=(-.3*(t<b),0,.2),hop=.2*abs(sin(t*9))*(t>b),wide=1.25,blink=blink(t)); panic(t,hop=.25*abs(sin(t*9+1))*(t>b),wide=1.4)
    cams(t,[(0,(0,-8.6,1.6),(0,-8.0,1.6),(.1,0,2.45),42,0)])
def s_end(t,T):
    b,c=cue('end',1),cue('end',2); dusk(.45,fg=80); setup(3); flame(0,t,.8); who((-.85,.35,0),.75,(.80,-.35,0),-.55); show(pan); pan.location=(.12,-.38,.62+.015*sin(t*9)); pan.rotation_euler=(0,.05*sin(t*7),-.2); you.pose(brow=.5 if t>c else 0,wide=1.0+.55*(t>c),head=(.2,0,0),la=(0,0) if t<c else (0,1.9),ra=(0,0) if t<c else (0,1.9),blink=blink(t) and t<c); kid(t,head=(.15,0,0) if t<c else (0,0,.55),wide=1.2 if t<c else 1.9)
    cams(t,[(0,(.0,-4.6,1.3),(.0,-4.2,1.25),(.0,0,.72),42,0),(b,(.45,-3.3,1.35),(.45,-2.9,1.25),(.42,-.2,.58),42,0),(c,(0,-4.4,1.3),(0,-3.8,1.2),(.0,0,.72),42,0)])
if __name__=='__main__': run(globals())
