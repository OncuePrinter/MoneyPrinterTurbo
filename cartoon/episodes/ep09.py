"""Episode 9: rip current. Camera looks from the sea (-Y) to the beach (+Y)."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H,'..','kit')]
from stage import *; from extras import *
SEA=(.05,.42,.58); sea=water('sea',SEA,-60,60,-40,9.4,alpha=.93); sandm=mat('sand',(.92,.79,.54),.95,bump=.5,scale=7); wet=mat('wets',(.74,.60,.40),.35,bump=.2); foam=mat('foam',(.93,.98,1),.6,emit=.25,bump=.5,scale=14); palm=mat('palm',(.20,.55,.30),.7,bump=.3); trunk=mat('trunk',(.56,.38,.22),.9,bump=.7,scale=10)
# beach: slopes up away from the water; group moves so the shore can drift off. shoreline at y=0 of the group
B=empty(); N=40
poly([(-60,-1.5,-.35),(60,-1.5,-.35),(60,2.0,.22),(-60,2.0,.22),(60,40,1.6),(-60,40,1.6)],[(0,1,2,3),(3,2,4,5)],sandm,B)
def mkpalm(x,y,h,l):
    e=empty((x,y,.3),B)
    for i in range(8): u=i/7; cyl((l*u*u,0,h*u),.15-.06*u,h/7+.08,trunk,e,rot=(0,l*u*.7/h*2,0),bev=0)
    for i in range(8):
        f=empty((l,0,h),e); f.rotation_euler=(0,0,i*pi/4)
        for j in range(4): ball((.28+.33*j,0,.10-.10*j*j*.55),(.24,.15-.02*j,.035),palm,f,rot=(0,.2+.28*j,0))
[mkpalm(*q) for q in((-4.2,7,4.4,.7),(4.6,8,5.0,-.8),(-7.5,10,5.2,.6),(8.5,9,4.4,.5),(1.2,12,5.4,-.6),(-11,8,4.6,.5),(12.5,9,5,.4))]
um=empty((-1.7,3.4,.35),B); cyl((0,0,1),.04,2.2,white,um)
for i in range(8):
    a=i*pi/4; b_=a+pi/4; poly([(0,0,2.25),(1.2*cos(a),1.2*sin(a),1.75),(1.2*cos(b_),1.2*sin(b_),1.75)],[(0,1,2)],redm if i%2 else white,um)
box((-1.2,3.0,.42),(.8,1.7,.05),mat('towel',(.25,.55,.85),.9),B)
tw=empty((2.6,4.6,.4),B); [seg((x*.7,y*.6,0),(x*.5,y*.4,1.7),.06,white,tw) for x in(-1,1) for y in(-1,1)]; box((0,0,1.8),(1.6,1.3,.12),wood,tw); box((0,.2,2.4),(1.3,.9,1.1),redm,tw); box((0,.05,3.05),(1.6,1.3,.12),white,tw); box((0,-.27,2.45),(.8,.06,.6),mat('winb',(.55,.80,.92),.1,bump=0),tw)
foamline=[ball((-30+1.55*i,-.75+.15*sin(i*2.1),.0),(1.0,.28+.1*sin(i*3),.07),foam,B) for i in range(40)]
clouds=empty(); [ball((-26+6.5*i+random.uniform(-2,2),60,random.uniform(12,24)),(random.uniform(3,5),1.5,random.uniform(1,1.7)),white,clouds) for i in range(9)]
strip=box((0,0,0),(3.0,26,.02),mat('ripm',(.02,.27,.43),.12,bump=.6,scale=3,alpha=.85),None,bev=0)
am=mat('arr',(1,.62,.05),.5,emit=.45,bump=0); arr=[]
for i in range(6): arr.append(poly([(-.16,.5,0),(.16,.5,0),(.16,-.1,0),(.42,-.1,0),(0,-.62,0),(-.42,-.1,0),(-.16,-.1,0)],[(0,1,2,3,4,5,6)],am,solid=.03))    # points to -Y (out to sea)
wav=[]
for i in range(12):
    e=empty(); [ball((-3.0+.62*k,.12*sin(k*1.7+i),.02),(.48,.22,.15+.05*sin(k*2.3)),foam,e) for k in range(10)]; wav.append(e)
swell=[ball((0,0,0),(9,1.0,.34),mat('swell',(.08,.50,.64),.10,bump=.3,alpha=.95)) for _ in range(3)]
rings=[torus((0,0,0),1,.03,mat('rf',(.9,.98,1),.5,emit=.4,bump=0)) for _ in range(6)]; drops=[ball((0,0,0),.05,mat('rf',(0,0,0))) for _ in range(26)]
gog=empty((0,0,0),you.head); torus((-.125,-.315,.225),.085,.022,dark,gog,rot=(pi/2,0,0)); torus((.125,-.315,.225),.085,.022,dark,gog,rot=(pi/2,0,0)); 
boat=empty(); bm=mat('boatm',(1,.45,.12),.35); torus((0,0,.14),.62,.20,bm,boat).scale=(1.35,.85,1); cyl((0,0,.06),.60,.10,mat('boati',(.98,.80,.35),.5),boat,bev=0).scale=(1.35,.85,1)
mast=cyl((.55,0,.75),.025,1.3,white,boat); flag=poly([(.57,0,1.38),(.57,0,1.02),(1.0,0,1.2)],[(0,1,2)],redm,boat,solid=.02); cup=empty((-.42,-.28,.34),boat); cyl((0,0,0),.07,.18,mat('cup',(.95,.35,.55),.3),cup,r2=.09); cyl((.02,0,.15),.012,.2,white,cup,rot=(0,.3,0),bev=0)
sh=Shades()
gull=empty(); ball((0,0,0),(.16,.34,.12),white,gull); 
ALL+=[strip,*arr,*wav,*swell,*rings,*drops,gog,boat,sh.o,gull,clouds]
def day(y=9,k=1): sky((.36,.64,.98),.80); lights(520,150,230,kc=(1,.94,.80)); B.location=(0,y,0); sea.location.z=-1; show(clouds); show(strip,0)
def ripple(t,i,x,y,s=.8): u=(t*.7+i*.5)%1; o=rings[i]; show(o); o.location=(x,y,.02); o.scale=(s*(.5+u),s*(.5+u),.6*(1-u)+.05)
def tread(t,x=-.45,y=0,k=(.55,-.1),d=.66,yaw=.1): who((x,y,-d+.05*sin(t*3)),yaw,(k[0],k[1],-.17+.05*sin(t*3+1)),-.15) ; [ripple(t,i,x,y) for i in(0,1)]; [ripple(t,i+2,k[0],k[1],.55) for i in(0,1)]
def flowarr(t,x=0,y0=6,n=6,gap=1.6,s=1,ang=0,sp=1.6,z=.05):
    for i in range(n): o=arr[i]; show(o); v=(t*sp+i*gap)%(n*gap); o.location=(x+v*sin(ang),y0-v*cos(ang),z+.02*sin(t*4+i)); o.rotation_euler=(0,0,ang); q=min(1,v/.8,(n*gap-v)/.8); o.scale=(s*q+.001,)*3
def s_small(t,T):
    b,c=cue('small',1),cue('small',2); y=5.5+5*smooth(t/c) if t<c else 13+4*(t-c); day(y); tread(t); panic(t,hop=0)
    you.pose(la=(0,1.5+.3*sin(t*8)),ra=(0,1.5+.3*sin(t*8)),wide=1.1 if t<b else 1.5,brow=.4*(t>b),head=(0,0,2.6*smooth((t-b)/.3)*(b<t<c)),blink=False)
    if t>c: you.pose(la=(0,2.6+.3*sin(t*18)),ra=(0,2.6-.3*sin(t*18)),wide=1.6,brow=.5); show(strip); strip.location=(0,2,.012); flowarr(t,0,7.5,6,1.7,1.1)
    cams(t,[(0,(.05,-4.5,1.35),(.05,-4.0,1.25),(.03,0,.50),42,0),(b,(.05,-4.2,1.5),(.05,-3.7,1.45),(.03,0,.75),38,0),(c,(.1,-7.2,4.2),(.1,-8.4,5.0),(0,1.6,.2),38,0)])
def s_under(t,T):
    b=cue('under',1); day(8+3*max(0,t-b)); tread(t); panic(t,hop=0,wide=1.4)
    if t<b: you.pose(la=(0,2.0),ra=(0,2.0),head=(.4,0,.25*sin(t*6)),wide=1.3,brow=.3)
    else: v=1.8*smooth((t-b)/(T-b)); you.root.location.y=-v; kev.root.location.y=-.1-v; [ripple(t,i,-.45 if i<2 else .55,-v,.8 if i<2 else .5) for i in range(4)]; you.pose(la=(1.9,.3),ra=(1.9,.3),wide=1.5,brow=.5); show(strip); strip.location=(0,2,.012); flowarr(t,.05,6.5,6,1.6,1.0,sp=3)
    cams(t,[(0,(.05,-3.7,1.0),(.05,-3.2,.9),(.03,0,.42),42,0),(b,(1.2,-7.8,2.8),(1.2,-8.2,2.9),(.1,.2,.2),38,0)])
def prone(x,y,yaw,t,sp=11,back=0,z=.04):
    who((x,y,z),0,None); you.root.rotation_mode='XYZ'; o=you.root; o.rotation_euler=((pi/2-.12) if not back else (-pi/2+.10),0,yaw); 
    if back: you.pose(la=(0,1.3+.15*sin(t*2)),ra=(0,1.3-.15*sin(t*2)),head=(.35,0,0),blink=(t%2.2)<.5,wide=1)
    else: you.pose(la=(t*sp,.0),ra=(t*sp+pi,.0),head=(-.75,.25*sin(t*sp),0),wide=1.1,brow=-.3); you.legs.rotation_euler=(.25*sin(t*22),0,0)
    you.root.location.z=z+.04*sin(t*3)
def spray(t,x,y,s=1):
    for i,d in enumerate(drops[:16]): v=(t*2.2+i*.37)%1; a=i*2.4; show(d); d.location=(x+.55*s*cos(a)*(.4+v),y+.45*s*sin(a)*(.4+v),.9*v-1.0*v*v); d.scale=(.07*(1-v)+.012,)*3
def s_race(t,T):
    b,c=cue('race',1),cue('race',2); day(12+.5*t); show(kev.root,0); show(strip); strip.location=(0,2,.012)
    if t<c:
        y=-.4-.5*max(0,t-b)-.15*t; prone(-.1,y,pi,t,15); show(gog,t>b); spray(t,-.1,y+.4); flowarr(t,-.1 if t<b else .95,6,6,1.6,.9,sp=2.2 if t<b else 4.5)
        if t>b: [setattr(o,'location',(o.location.x,o.location.y,.06)) for o in arr]
    else:
        who((-.0,0,-.70+.06*sin(t*3)),.05,None); you.pose(la=(.4,.5+.1*sin(t*4)),ra=(.4,.5-.1*sin(t*4)),head=(.35+.1*sin(t*5),.12*sin(t*2.5),0),wide=.75,brow=.5,blink=(t%.9)<.25); [ripple(t,i,0,0) for i in(0,1)]
        for i in range(5): u=((t-c)*1.2+i*.2)%1; d=drops[16+i]; show(d); a=i*1.26; d.location=(.45*cos(a)*(.7+u*.6),-.25,.65+.5*sin(pi*min(1,u))-.35*u); d.scale=(.055*(1-u)+.012,)*3
    cams(t,[(0,(1.4,-4.4,2.1),(1.4,-4.7,2.1),(-.05,1.2,.25),36,0),(b,(-.1,-6.4,4.4),(-.1,-6.8,4.6),(.2,.6,.1),40,0),(c,(.05,-3.5,1.1),(.05,-2.9,1.0),(0,0,.32),42,0)])
def s_float(t,T):
    b=cue('float',1); day(13); show(kev.root,0); u=smooth((t-.15)/.5); prone(0,-.75,0,t,back=1,z=.05)
    if u<1: you.root.rotation_euler=((-pi/2+.10)*u,0,0); you.root.location=(0,-.75*u,-.66*(1-u)+.05*u)
    [ripple(t*.6,i,0,-.1,1.0) for i in(0,1)]; cams(t,[(0,(.3,-5.0,2.4),(.3,-4.6,2.3),(0,0,.2),42,0),(b,(1.8,-2.6,2.3),(1.6,-2.3,2.2),(0,.05,.05),38,0)])
def s_side(t,T):
    b=cue('side',1); day(10.5); show(kev.root,0); show(strip); strip.location=(0,-1,.012); x=-.2+3.6*smooth(t/T*1.05); flowarr(t,0,6.5,6,1.75,1.15,sp=1.8); prone(x,-.6,pi/2,t,13); spray(t,x+.3,-.6,.7); 
    for i,e in enumerate(wav[:8]): show(e); s_=(-1)**i; e.location=(s_*5.2,8.6-((t*1.0+i*1.0)%8),.02); e.scale=(.95,1,1)
    cams(t,[(0,(.2,-6.0,5.0),(.9,-5.8,5.2),(.6,.8,0),36,0),(b,(1.2,-7.2,10.0),(1.4,-7.0,10.4),(1.0,1.6,0),36,0)])
def s_in(t,T):
    b=cue('in',1); day(8.5-3.4*smooth(t/T)); show(kev.root,0); y=.2; bob=.16*sin((t*1.3)*2*pi*.6)
    if t<b: who((0,0,-.66+.05*sin(t*3)),.1); you.pose(la=(0,1.4),ra=(1.5,1.2),wide=1.1,brow=-.1,head=(0,0,.3)); [ripple(t,i,0,0) for i in(0,1)]
    else: prone(0,y,pi-.35,t,13,z=.12+bob); spray(t,0,y+.4,.7)
    for i,e in enumerate(swell): show(e); v=(t*2.2+i*3.6)%10.8; e.location=(0,-6+v,-.10); 
    for i,e in enumerate(wav[:3]): v=(t*2.2+i*3.6)%10.8; show(e); e.location=(0,-5.4+v,.18); e.scale=(1.5,1,1)
    cams(t,[(0,(.05,-3.9,1.2),(.05,-3.5,1.1),(0,0,.45),42,0),(b,(1.6,-5.4,2.6),(1.5,-4.8,2.4),(0,1.4,.3),36,0)])
def s_wave(t,T):
    b=cue('wave',1); day(11); show(kev.root,0); who((-.35,0,-.62+.05*sin(t*3)),.1); [ripple(t,i,-.35,0) for i in(0,1)]
    if t<b: prone(-.35,-.6,0,t,back=1)
    else: you.pose(la=(0,1.1),ra=(0,2.5+.55*sin(t*11)),wide=1.25,head=(-.1,0,.15),blink=blink(t))
    if t>b: q=(t-b)/(T-b); show(boat); boat.location=(3.2-3.6*q,4.0,.02+.04*sin(t*4)); boat.rotation_euler=(.05*sin(t*3),0,pi); show(kev.root); show(sh.o); who(None,0,(boat.location.x,4.0,.12),0); kid(t,flap=.4*abs(sin(t*6)))
    cams(t,[(0,(.6,-3.9,2.1),(.6,-3.5,2.0),(-.3,0,.15),42,0),(b,(.15,-4.6,1.5),(.15,-4.2,1.4),(.1,0,.62),40,0)])
def s_spot(t,T):
    b=cue('spot',1); day(4.0); show(kev.root,0); show(you.root,0); show(strip); strip.location=(0,-9.2,.012); 
    for i,e in enumerate(wav): show(e); s_=(-1)**i; k=i//2; v=(t*.7+k*1.15)%6.9; e.location=(s_*4.7,-3.8+v,.03); e.scale=(1.02,1,min(1,v,(6.9-v)*2)+.05)
    if t>b: flowarr(t,0,3.0,6,1.35,1.2,sp=2.2)
    else: who((1.6,6.0,.42),pi-.2); show(you.root); you.pose(ra=(1.7,.0),wide=1.1)
    if t>b: who((1.6,6.0,.42),0); show(you.root); you.pose(la=(0,1.9),ra=(0,1.9),wide=1.3)
    cams(t,[(0,(0,-8.6,9.0),(0,-8.0,8.6),(0,.9,0),34,0),(b,(0,-6.4,7.0),(0,-5.9,6.7),(0,.5,0),36,0)])
def s_end(t,T):
    b,c,d=cue('end',2),cue('end',3),cue('end',4); y=2.4; day(y); g=.22
    who((-.55,y-.2-0,-.12),.1,None); show(kev.root,0); you.root.location.y=y+1.2; you.z0=.10; you.root.location.z=.10
    if t<b: you.pose(la=(0,2.6),ra=(0,2.6),hop=.25*abs(sin(t*9))*(t>cue('end',1)),wide=1.2,lean=.0)
    elif t<d: you.pose(la=(0,.3),ra=(1.5,-.5) if t>c else (0,.3),wide=1.35,head=(0,0,.9*sin((t-b)*5)),brow=.35)
    else: you.pose(brow=-.45,wide=1.1,la=(0,.9),ra=(0,.9),head=(.05,0,.75),blink=1.0<t-d<1.12)
    if t>d-.15: u=smooth((t-d+.15)/.6); show(boat); boat.location=(2.6-2.1*u,y+.35,.10); boat.rotation_euler=(.03*sin(t*5),0,0); show(kev.root); show(sh.o); who(None,0,(boat.location.x+.0,y+.35,.20),-.1); kev.pose(flap=.2,head=(.1*sin(t*5),0,.25*sin(t*3)),wide=1)
    cams(t,[(0,(-.4,y-3.4,1.25),(-.4,y-3.1,1.2),(-.45,y+1.2,.85),42,0),(d-.1,(.1,y-3.6,1.3),(.1,y-3.0,1.2),(.08,y+.7,.70),42,0)])
if __name__=='__main__': run(globals())
