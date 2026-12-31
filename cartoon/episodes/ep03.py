"""Episode 3: Titanic."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H,'..','kit')]
from stage import *; import stage
sea=water('sea',(.05,.17,.27),-30,30,-16,40); hullm=mat('hullb',(.09,.10,.14),.5); red_=mat('hullr',(.60,.16,.12),.5); buff=mat('buff',(.90,.62,.30),.5); win=mat('win',(1,.80,.40),.4,emit=6,bump=0); deckm=mat('deck',(.72,.52,.33),.6,bump=.3)
stars=empty(); sm=mat('star',(1,1,1),.5,emit=6,bump=0)
for i in range(90): ball((random.uniform(-22,22),38,random.uniform(3,34)),random.uniform(.04,.10),sm,stars)
ice=empty((5.5,14,0)); im=mat('icem',(.78,.90,.98),.35,bump=.6,scale=2,emit=.12)
for x,z,s,h in((0,1.6,2.6,5),(2.2,1,2.0,3.4),(-2,.8,1.8,2.8)): cyl((x,0,z),s,h,im,ice,r2=.25,bev=0,v=7)
# the whole ship, bow to the left
ship=empty(); n=24; vs=[]
for z,k in((-1.2,.86),(1.6,1)):
    for i in range(n+1):
        u=i/n; x=-9+18*u; w_=1.5*k*min(1,(u/.22)**.6 if u>0 else .02)*min(1,((1-u)/.10)**.5 if u<1 else .3); w_=max(.03,w_); vs+=[(x,-w_,z+(.5*(1-u/.2)**2 if u<.2 and z>0 else 0)),(x,w_,z+(.5*(1-u/.2)**2 if u<.2 and z>0 else 0))]
o1=2*(n+1); poly(vs,[(0,1,o1+1,o1)]+[f for i in range(n) for f in((2*i,2*i+2,o1+2*i+2,o1+2*i),(2*i+1,o1+2*i+1,o1+2*i+3,2*i+3),(o1+2*i,o1+2*i+2,o1+2*i+3,o1+2*i+1))]+[(2*n,2*n+1,o1+2*n+1,o1+2*n)],hullm,ship)
box((.6,0,1.95),(12,2.5,.7),white,ship); box((.8,0,2.6),(10,2.1,.6),white,ship); box((-4.5,0,3.0),(1.2,2.0,.5),white,ship)
for i in range(4): x=-3.2+2.6*i; cyl((x,0,3.9),.55,2.3,buff,ship,rot=(0,.12,0)); cyl((x+.15,0,5.05),.57,.5,hullm,ship,rot=(0,.12,0))
for z in(.4,1.0): 
    for i in range(26): ball((-6.6+.55*i,-1.5,z),(.09,.06,.09),win,ship)
for i in range(20): box((-4.8+.57*i,-1.27,1.98),(.26,.05,.26),win,ship,bev=0); 
for i in range(16): box((-3.6+.57*i,-1.07,2.62),(.26,.05,.24),win,ship,bev=0)
for x in(-7,7.4): cyl((x,0,4),.05,5,dwood,ship)
# close-up deck
deck=empty(); box((0,1.2,-.15),(12,4.2,.3),deckm,deck,bev=0)
for i in range(11): box((0,-.8+.4*i,.005),(12,.015,.012),dwood,deck,bev=0)
box((0,3.4,1.8),(12,.3,3.7),white,deck); box((0,3.22,.35),(12,.05,.5),trim,deck)
for x in(-2.4,0,2.4): cyl((x,3.2,1.9),.36,.12,brass,deck,rot=(pi/2,0,0)); cyl((x,3.12,1.9),.27,.1,win,deck,rot=(pi/2,0,0))
rail=empty((0,0,0),deck)
for i in range(13): cyl((-6+i,-.95,.45),.035,.95,white,rail)
for z in(.35,.62,.92): cyl((0,-.95,z),.03,12,white,rail,rot=(0,pi/2,0),bev=0)
hooks=empty((0,0,0),deck)                                                    # empty lifeboat davits
for x in(-1.6,1.6): cyl((x,2.9,1.3),.06,2.6,white,hooks); torus((x,2.55,2.6),.35,.06,white,hooks,rot=(0,pi/2,0))
side=box((0,.2,-7),(30,.2,14),hullm,None,bev=0); ports=empty()
for z in(-1.2,-2.6,-4.0):
    for i in range(15): ball((-7+i,-.0+.08,z),(.16,.06,.16),win,ports)
# coats
coats=[]; 
for i,c_ in enumerate(((.75,.18,.22),(.25,.45,.75),(.35,.6,.3))):
    e=empty(); m=mat(f'coat{i}',c_,.95,bump=.7,scale=26)
    for z,r_ in((0,.40+.05*i),(.16,.42+.05*i),(.32,.38+.05*i)): torus((0,0,z),r_-.09,.12,m,e)
    coats.append(e)
kc=empty((0,.02,.14),kev.body); km=mat('kcoat',(.92,.45,.65),.95,bump=.7,scale=26)
for z,r_ in((-.05,.24),(.06,.25),(.16,.21)): torus((0,0,z),r_-.02,.075,km,kc)
kh=empty((0,0,.26),kev.head); ball((0,0,.02),(.15,.15,.09),km,kh); ball((0,0,.12),.05,white,kh)
# the door
door=empty(); box((0,0,0),(2.5,1.25,.14),mat('doorw',(.55,.33,.17),.5,bump=.3),door)
for x in(-.62,.62):
    for y in(-.28,.28): box((x,y,.06),(.98,.42,.06),mat('doorp',(.66,.42,.23),.5,bump=.3),door,bev=.03)
ball((1.08,.0,.12),.07,brass,door)
shades=empty((0,0,0),kev.head)
for x in(-.075,.075): box((x,-.135,.165),(.12,.03,.085),dark,shades,bev=.012)
box((0,-.14,.19),(.12,.02,.02),dark,shades,bev=0)
puffs=[ball((0,0,0),.1,mat('puff',(1,1,1),.9,alpha=.45,emit=.5,bump=0)) for _ in range(5)]
rings=[torus((0,0,0),1,.03,mat('foam',(.85,.95,1),.5,emit=.4,bump=0)) for _ in range(6)]
drops=[ball((0,0,0),.05,mat('foam',(0,0,0))) for _ in range(26)]
ALL+=[sea,stars,ice,ship,deck,side,ports,*coats,kc,kh,door,shades,*puffs,*rings,*drops]
def coat(): show(kc); show(kh)
def night(k=260,f=170): sky((.012,.03,.085),1); lights(k,f,260,kc=(.75,.85,1)); show(sea); show(stars)
def onsea(t,z=0): level(sea,z,t)
def ripple(t,i,x,y,s=.9,z=.01):
    u=(t*.7+i*.5)%1; o=rings[i]; show(o); o.location=(x,y,z); o.scale=(s*(.5+u),s*(.5+u),.6*(1-u))
def s_ship(t,T):
    b,c=cue('ship',1),cue('ship',2); night()
    if t<b or t>=c:
        show(deck); level(sea,-9); who((-.42,.3,0),.15,(.45,.1,0),-.15); panic(t); you.pose(la=(0,2.4*(t>=c)),ra=(0,2.4*(t>=c)),wide=1.35,head=(0,0,.35*(t<b)),brow=.4,blink=False); lights(330,300,150)
        for o in [*hooks.children_recursive]: o.hide_render=False
        cams(t,[(0,(.05,-4.2,.95),(.05,-3.7,.9),(.02,.2,.75),42,5),(c,(0,-6.0,1.7),(0,-5.2,1.6),(0,.6,1.15),42,5)],roll=.05)
        for x in rail.children_recursive: x.hide_render=True
    else: show(you.root,0); show(kev.root,0); show(ship); show(ice); onsea(t); ship.location=(.6,6,-.7); ship.rotation_euler=(0,-.12,.95); camera(mix((-.5,-17,3.0),(0,-14.5,2.7),(t-b)/(c-b)),(0,3,2.6),40)
def s_coats(t,T):
    b=cue('coats',1); night(330,300); show(deck); show(rail,0); level(sea,-9); show(kc,t>.5); show(kh,t>.8)
    who((-.45,.3,0),.1,(.55,.15,0),-.15); you.pose(la=(0,1.3+.5*sin(t*16)) if t<1.7 else (0,.9),ra=(0,1.3-.5*sin(t*16)) if t<1.7 else (0,.9),wide=1.2,blink=blink(t)); kid(t,hop=.1*abs(sin(t*9))*(t<1.8),wide=1.5,flap=.5)
    for i,c in enumerate(coats): q=t-.35-i*.4; show(c,q>0); c.location=(-.45,.3,.42+max(0,1-q/.18)*1.5+.02*i)
    cams(t,[(0,(.05,-4.4,1.2),(.05,-3.7,1.05),(.05,.25,.78),42,5),(b,(.35,-3.3,.9),(.4,-2.7,.85),(.36,.2,.66),42,5)])
def s_jump(t,T):
    b=cue('jump',1); night(300,260); coat(); show(side); show(ports); show(deck); level(sea,-7,t); who((-.4,-.55,0),0,(.45,-.6,0),0); panic(t,hop=.05*abs(sin(t*13)),head=(.6,0,0)); you.pose(la=(.9,.3),ra=(.9,.3),head=(.45,0,.1*sin(t*5)),wide=1.4,brow=.45)
    cams(t,[(0,(1.2,-5.0,2.0),(1.0,-4.4,1.9),(0,0,.6),42,6),(b,(1.6,-11.0,-1.2),(1.3,-13.0,-1.8),(0,-.5,-3.0),42,0)])
def s_wait(t,T):
    night(300,260); coat(); show(deck); u=t/T; level(sea,-.9+1.3*u,t); who((-.4,.2,0),.1,(.42,.1,0),-.1); you.pose(la=(1.5,0),ra=(1.5,0),wide=1.3,brow=.45,head=(.2*sin(t*3),0,0)); panic(t,hop=.03)
    kev.root.location.z=max(0,.05+.45*u); camera(mix((0,-5.4,1.6),(0,-4.4,1.4),u),(0,.4,.75),42,5,roll=.10+.10*u)
def swim(t,x=-.45,y=0,kx=.5,ky=-.1,d=.62): who((x,y,-d+.05*sin(t*3)),.1,(kx,ky,-.16+.05*sin(t*3+1)),-.1)
def s_splash(t,T):
    b,o,c=cue('splash',1),cue('splash',2),cue('splash',3); night(320,240); coat(); onsea(t); swim(t); out=t>o
    if t<b:
        q=t/b
        you.root.location.z=2.2-3.0*q if q<.75 else -.62; kev.root.location.z=2.6-3.0*q if q<.85 else -.16; panic(t,hop=0)
        for i,d in enumerate(drops): v=max(0,t-b*.6); a=i*2.4; show(d,v>0); d.location=(-.1+(.4+1.8*v)*cos(a)*(.5+i%3*.3),(.3+v)*sin(a),max(-.2,(2.2+i%4*.7)*v-5*v*v))
    you.pose(la=(0,1.7+.3*sin(t*9)),ra=(0,1.7-.3*sin(t*9)),wide=1.5 if not out else 1.05,head=(-.15,0,0),blink=blink(t) and out); panic(t,hop=0,wide=1.8 if not out else 1.3)
    if t>=b: 
        for i in(0,1): ripple(t,i,-.45,0); ripple(t,i+2,.5,-.1,.6)
    if out:
        for i,p in enumerate(puffs): u=((t-o)*.8+i*.2)%1; show(p); p.location=(-.45+.25*u*(i%2*2-1),-.45-.9*u,.38+.45*u); p.scale=(.05+.09*u,)*3
    cams(t,[(0,(0,-5.0,1.5),(0,-4.6,1.3),(0,0,.55),42,0),(b,(-.1,-3.6,.95),(-.1,-3.0,.85),(-.05,0,.28),42,5)])
def s_door(t,T):
    b=cue('door',1); night(320,240); coat(); onsea(t); swim(t,-.9,-.35,-.25,-1.15); show(door); x=2.6-1.75*smooth(t/1.0); door.location=(x,.1,.03+.03*sin(t*3)); door.rotation_euler=(.03*sin(t*2),.04*sin(t*2.6),.12); g=t>.9
    you.pose(la=(1.5,-.3) if g else (0,1.8),ra=(1.7,-.2) if g else (1.3,.5),head=(0,0,.6 if t<b else 0),wide=1.35,blink=blink(t)); 
    if t>b: you.root.rotation_euler.z=.9
    panic(t,hop=0)
    for i in(0,1): ripple(t,i,-.9,-.35)
    cams(t,[(0,(.35,-6.2,2.0),(.3,-5.6,1.8),(.2,-.1,.25),42,0),(b,(-.1,-4.4,1.3),(-.1,-3.9,1.2),(-.15,-.3,.28),42,5)])
def s_climb(t,T):
    b=cue('climb',1); u=smooth((t-.1)/.6); night(320,240); coat(); onsea(t); show(door); door.location=(.0,0,.03+.03*sin(t*3)-.03*u); door.rotation_euler=(.03*sin(t*2),.05*sin(t*2.6),0)
    who((-.45,.0-.9*(1-u),-.6+.72*u+.5*sin(pi*u)),.1,(.55,-.05-.9*(1-u),-.15+.27*u+.6*sin(pi*u)),-.15); you.pose(sit=1*u,la=(.6,.5),ra=(.6,.5),wide=1.2,brow=.3,head=(.05*sin(t*40)*(t>b),0,.1),blink=blink(t)); kid(t,wide=1.4,flap=.9*abs(sin(t*24))*(t<1))
    for i in(0,1,2): ripple(t,i,0,0,1.6)
    cams(t,[(0,(0,-5.6,1.9),(0,-5.0,1.7),(0,0,.45),42,0),(b,(.05,-3.9,1.1),(.05,-3.3,1.0),(.05,0,.5),42,5)])
def kevlie(t):
    pose_flat(kev.root,.30,0); kev.root.location=(.15,-.22,.24); kev.root.rotation_euler=(-1.25,0,.5)
def s_room(t,T):
    b=cue('room',1); night(320,240); coat(); onsea(t); show(door); door.location=(0,0,.03*sin(t*3)); door.rotation_euler=(.02*sin(t*2),.03*sin(t*2.6),0)
    if t<b: who((-.55,0,.12),.1,(.5,0,.12),-.1); you.pose(sit=1,la=(0,2.2),ra=(0,1.0),wide=1.15,blink=blink(t)); kid(t,wide=1.2)
    else: who((-.75,-1.0,-.62+.04*sin(t*3)),.5,(.05,.35,.26),0); kevlie(t); kev.pose(flap=1.45,wide=1.1); you.pose(la=(1.7,-.2),ra=(1.7,0),wide=1.3,brow=-.35,head=(0,0,.35)); show(shades)
    for i in(0,1): ripple(t,i,-.7,-1.0)
    cams(t,[(0,(0,-4.6,1.4),(0,-4.1,1.3),(0,0,.48),42,5),(b,(-.1,-5.2,2.5),(-.1,-4.7,2.4),(-.1,-.1,.3),42,0)])
def s_end(t,T):
    night(320,260); coat(); onsea(t); show(door); door.location=(0,0,.03*sin(t*3)); show(shades); who((-.95,-.75,-.60+.04*sin(t*3)),.9,(.05,.35,.26),0); kevlie(t); kev.pose(flap=1.45+.1*sin(t*3)); you.pose(la=(1.6,-.2),ra=(1.7,.0+.2*sin(t*22)),brow=-.45,wide=1.1,head=(.06*sin(t*22),0,.2)); camera(mix((-.1,-3.9,1.9),(-.05,-3.4,1.75),t/T),(-.1,-.1,.36),42,5)
    for i in(0,1): ripple(t,i,-.95,-.75)
if __name__=='__main__': run(globals())
