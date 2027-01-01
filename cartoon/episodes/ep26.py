"""Episode 26: in space with no suit."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H,'..','kit')]
from world import *
cams=framed(.12); q_=random.Random(9)
# ---- space
SP=empty(); sm=mat('strs',(1,1,1),.5,emit=9,bump=0); [ball((q_.uniform(-26,26),q_.uniform(36,44),q_.uniform(-22,30)),q_.choice((.05,.07,.11)),sm,SP) for _ in range(150)]
EA=empty((-3.5,26,-12.5),SP); R_=12.5; ball((0,0,0),R_,mat('sea',(.10,.36,.78),.35,emit=.28,bump=.1),EA); ball((0,.4,0),R_*1.03,mat('atm',(.45,.75,1),.5,emit=.9,alpha=.16,bump=0),EA)
for i in range(13):
    a,b=q_.uniform(-.95,.95),q_.uniform(.15,1.35); d=Vector((sin(a)*cos(b),-cos(a)*cos(b),sin(b))); o=ball(tuple(d*R_*.985),(q_.uniform(1.0,2.6),q_.uniform(.8,1.9),.35),mat('land%d'%(i%2),((.28,.58,.26),(.62,.56,.32))[i%2],.9,bump=.6,scale=2,emit=.22),EA); o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Z','Y')
for i in range(16):
    a,b=q_.uniform(-1,1),q_.uniform(.15,1.35); d=Vector((sin(a)*cos(b),-cos(a)*cos(b),sin(b))); o=ball(tuple(d*R_*1.012),(q_.uniform(.9,2.4),q_.uniform(.3,.7),.15),mat('ecl',(1,1,1),.9,emit=.3,bump=.4),EA); o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Z','Y')
ball((7.5,34,13),1.5,mat('moon',(.82,.82,.80),.95,emit=.25,bump=.9,scale=1.5),SP)
# ---- station with a round hatch facing the camera
ST=empty(); hull=mat('hull_',(.90,.91,.94),.35,bump=.05); gr=mat('hgr',(.55,.58,.64),.4,bump=0); ink=mat('hink',(.10,.10,.14),.9,bump=0); warm=mat('hwm',(1,.78,.45),.5,emit=1.6,bump=0)
cyl((0,.95,0),1.25,1.5,hull,ST,rot=(pi/2,0,0),bev=.14,v=48); torus((0,.18,0),.80,.10,gr,ST,rot=(pi/2,0,0)); cyl((0,.22,0),.76,.06,warm,ST,rot=(pi/2,0,0),bev=0,v=40); [ball((1.02*cos(a),.22,1.02*sin(a)),.05,gr,ST) for a in [k*pi/6 for k in range(12)]]
cyl((0,3.4,0),1.55,3.6,hull,ST,rot=(pi/2,0,0),bev=.2,v=48); [box((s*3.9,3.2,.0),(4.0,.06,1.5),mat('sol',(.10,.20,.52),.2,metal=.4,bump=0),ST,rot=(.35,0,0),bev=.01) for s in(-1,1)]; [box((s*(2.1+.5*i),3.16,.0),(.03,.08,1.5),gr,ST,rot=(.35,0,0),bev=0) for s in(-1,1) for i in range(8)]
box((.0,.14,.98),(.5,.05,.16),redm,ST,bev=.02)
[setattr(o,'visible_shadow',False) for o in ST.children_recursive]
# ---- Kevin's helmet, tongue, popcorn
hel=empty((0,-.02,.17),kev.head); hb=ball((0,0,.02),(.30,.30,.32),mat('hglass',(.75,.90,1),.03,alpha=.09,bump=0),hel); torus((0,0,-.22),.20,.05,hull,hel); ball((.14,-.22,.16),(.05,.02,.07),mat('glint',(1,1,1)),hel,rot=(0,.5,.5)); pack=empty((0,.20,.28),kev.body); [cyl((s*.09,.06,.02),.08,.28,hull,pack) for s in(-1,1)]; [ball((s*.09,.06,.17),.08,redm,pack) for s in(-1,1)]
ton=empty((0,-.33,-.03),you.head); ball((0,-.05,-.06),(.11,.07,.17),mat('tng_',(.98,.42,.48),.25,bump=.1),ton,rot=(.35,0,0)); tb=mat('tbub',(.92,.97,1),.1,emit=.5,alpha=.8,bump=0); TB=pool(18,tb)
popc=empty(); [box((-.12+.06*i,0,.16),(.06,.22,.32),white if i%2 else redm,popc,bev=.01) for i in range(5)]; pcm=mat('pcn',(1,.93,.65),.8,emit=.1,bump=.8); [ball((q_.uniform(-.11,.11),q_.uniform(-.08,.08),.35+q_.uniform(-.02,.07)),.055,pcm,popc) for _ in range(14)]; CORN=pool(6,pcm)
# ---- studio for the lungs and the ice
NV=empty(); box((0,2.6,2),(16,.1,10),mat('nav3',(.12,.13,.34),.9),NV,bev=0); box((0,0,-.05),(16,6,.1),mat('nav4',(.17,.18,.42),.7),NV,bev=0)
LU=empty(); lm=mat('lung',(.96,.50,.54),.35,bump=.25,scale=5); cyl((0,0,1.62),.085,.62,mat('wpi',(.97,.86,.80),.5),LU); [torus((0,0,1.40+.11*i),.09,.022,mat('wpi2',(.90,.72,.66),.5),LU) for i in range(5)]; LL=[]
for s in(-1,1): e=empty((s*.10,0,1.28),LU); seg((0,0,.05),(s*.18,0,-.12),.055,mat('wpi',(0,0,0)),e); ball((s*.36,0,-.42),(.33,.25,.50),lm,e); ball((s*.30,0,-.05),(.22,.20,.25),lm,e); ball((s*.42,0,-.66),(.33,.24,.28),lm,e); LL.append(e)
SC=pool(22,lm); ice=empty(); box((0,0,.86),(1.10,1.0,1.76),mat('ice_',(.62,.86,1),.06,alpha=.36,bump=.5,scale=3),ice,bev=.10); [box((x,-.52,z),(.10,.02,.42),mat('icg',(1,1,1),.1,emit=.8,alpha=.7,bump=0),ice,rot=(0,.5,0),bev=.01) for x,z in((-.30,1.35),(-.16,1.28),(.34,.5))]
# ---- 1966 test room
TR=empty(); box((0,2.0,2),(12,.1,8),mat('trw',(.62,.66,.62),.8),TR,bev=0); box((0,0,-.05),(12,6,.1),mat('trf',(.45,.46,.44),.7),TR,bev=0); torus((0,1.86,1.35),1.15,.13,gr,TR,rot=(pi/2,0,0)); cyl((0,1.92,1.35),1.10,.05,mat('trd',(.20,.22,.25),.6),TR,rot=(pi/2,0,0),bev=0,v=48); [box((s*1.9,1.85,1.4+.35*i),(.55,.1,.22),(redm,brass,gr)[i%3],TR,bev=.02) for s in(-1,1) for i in range(-1,3)]
man=Pal((.86,.88,.92),(.30,.20,.12)); mh=empty((0,0,.24),man.head); ball((0,0,0),(.34,.33,.35),mat('hglass',(0,0,0)),mh); torus((0,0,-.25),.23,.06,hull,mh); box((0,.30,.28),(.42,.24,.52),hull,man.body,bev=.06); box((0,-.19,.30),(.22,.06,.16),gr,man.body,bev=.02)
hose=[ball((0,0,0),.045,mat('hos',(.95,.55,.12),.5),None) for _ in range(12)]
# ---- airlock room
AR=empty(); wl=mat('arw',(.88,.90,.93),.5,bump=.05); box((0,0,-.05),(5,5,.1),mat('arf',(.55,.60,.68),.5),AR,bev=0); [box((s*2.55,0,1.8),(.1,5,3.8),wl,AR,bev=0) for s in(-1,1)]
def ring(R1,y,m,n=32,out=4.2):
    V=[];F=[]
    for i in range(n): a=i/n*2*pi; V+= [(R1*cos(a),y,1.25+R1*sin(a)),(out*cos(a),y,1.25+out*sin(a))]
    for i in range(n): j=(i+1)%n; F.append((2*i,2*i+1,2*j+1,2*j))
    return poly(V,F,m,AR,solid=.1)
ring(.95,2.2,wl); torus((0,2.10,1.25),.98,.10,gr,AR,rot=(pi/2,0,0)); [box((s*1.55,2.1,1.9),(.34,.05,.9),mat('arl',(.55,.85,1),.4,emit=1.8,bump=0),AR,bev=.02) for s in(-1,1)]
dr=empty(); cyl((0,2.22,1.25),.96,.10,gr,dr,rot=(pi/2,0,0),bev=.02,v=40); [box((0,2.14,1.25),(1.5,.05,.16),brass,dr,rot=(0,a,0),bev=.02) for a in(.78,-.78)]; cyl((0,2.10,1.25),.20,.10,redm,dr,rot=(pi/2,0,0))
pan=empty(); box((0,0,.55),(.62,.34,1.1),hull,pan,bev=.05); box((0,-.05,1.13),(.66,.44,.10),gr,pan,rot=(.35,0,0),bev=.02); bg_=ball((-.15,-.08,1.20),(.105,.105,.07),mat('btg',(.15,.90,.30),.3,emit=1.4,bump=0),pan); br_=ball((.15,-.08,1.20),(.105,.105,.07),mat('btr',(1,.10,.08),.3,emit=1.6,bump=0),pan)
JK=[box((0,0,0),(.22,.16,.05),mat('jk%d'%i,c,.6),bev=.01) for i,c in enumerate(((.95,.75,.15),(.25,.55,.9),(.95,.95,.95),(.9,.3,.3)))]; mug=cyl((0,0,0),.09,.18,mat('mug',(.95,.55,.15),.4))
ALL+=[SP,ST,hel,pack,ton,popc,NV,LU,ice,TR,man.root,*hose,AR,dr,pan,*JK,mug]
def space(): sky((.012,.014,.035),1); lights(620,110,420,kc=(1,.97,.92)); show(SP)
def helmet(on=1): show(hel,on); show(pack,on)
def kicks(t,a=.6,sp=6): you.legs.rotation_euler=(a*sin(t*sp),0,.15*sin(t*sp*.7))
def s_out(t,T):
    b=cue('out',1); space(); helmet(); put3(ST,(.42,1.9,1.55),(.06,0,-.16)); k=smooth(t/.9)
    flo(you,(.30-.66*k,1.3-1.75*k,1.45-.12*k+.03*sin(t*2)),(-.35+.35*k+.1*sin(t*2),.9-1.15*k-.10*t,.35)); you.pose(la=(.2,2.3+.3*sin(t*15)),ra=(.2,2.3-.3*sin(t*15)),wide=1.75,brow=.6,head=(0,0,.2*sin(t*6))); kicks(t,.6,10)
    kflo(t,(.66,1.25-.0*t,1.18),(0,0,-.10),flap=.9*abs(sin(t*11)),wide=1.5)
    cams(t,[(0,(.2,-5.6,1.5),(.15,-5.1,1.5),(.06,0,1.46),38,0),(b,(-.05,-4.9,1.45),(-.05,-4.3,1.4),(.06,0,1.40),38,0)],.04*sin(t*1.5)-.03)
def studio(): sky((.14,.15,.34),.6); lights(540,230,360); show(NV)
def s_breath(t,T):
    b,c,d=cue('breath',1),cue('breath',2),cue('breath',3); helmet()
    if t<b: space(); flo(you,(-.28,-.2,1.25),(.05*sin(t*2),.10*sin(t*1.6),.15)); f=smooth(t/.35); you.pose(la=(.6,.9),ra=(.6,.9),wide=1.5+.3*f,brow=.35,squash=0); you.head.scale=(1+.14*f,1+.14*f,1+.05*f); kicks(t,.3); kflo(t,(.72,-.5,.95),(0,.2,-.3),head=(0,0,.4*sin(t*9))); put3(ST,(1.6,5,2.6),(.06,0,-.16)); cams(t,[(0,(.1,-4.9,1.35),(.05,-4.5,1.35),(.10,0,1.30),38,0)],.03)
    elif t<d:
        q=t-b; n=d-b; studio(); show(you.root,0); P=cue('breath',2,.80)-b; g=1+.62*smooth(q/P)+.03*sin(q*20)*(q/P); show(LU,q<P); LU.location=(-.02,0,.12); [setattr(e,'scale',(g,g,g)) for e in LL]; burst(SC,q-P,(-.02,-.1,1.0),1.9,1.3,1.6,.16,.7,22,.5); who(None,0,(1.02,-.75,0),-.35); kid(t,wide=1.1+.7*min(1,q/P),hop=0 if q<P else .5*sin(pi*min(1,(q-P)/.4)),flap=0 if q<P else 1.2)
        cams(q,[(0,(.05,-5.4,1.35),(.05,-4.9,1.3),(.06,0,1.12),38,0)],0)
    else:
        q=t-d; space(); flo(you,(-.30-.12*q,-.2,1.25),(-.1*q,.12+.2*q,.35)); you.pose(la=(.3,1.5),ra=(.3,1.5),wide=1.1,brow=-.2,head=(.05,0,.35)); kicks(t,.3); h=you.head.matrix_world.translation; stream(WP,t,(-.20-.12*q,-.62,1.52),(1.0,-.35,.0),2.2,.15,1.4,.10,q>.25,22); kflo(t,(.62+.16*smooth((q-.5)/.5),-.75,.95),(0,.9*smooth((q-.5)/.5),-.3),flap=1.1*abs(sin(t*20)),wide=1.7); put3(ST,(1.9,5,2.8),(.06,0,-.16)); cams(q,[(0,(.15,-4.9,1.35),(.1,-4.5,1.35),(.16,0,1.30),38,0)],-.03)
def s_ten(t,T):
    space(); helmet(); put3(ST,(.55,3.6,2.25),(.06,0,-.16)); u=t/T; flo(you,(-.45+.25*u,-.5+.3*u,1.05+.12*u),(.35,.20*sin(t*3),1.15)); you.pose(la=(2.4+.9*sin(t*13),.2),ra=(2.4-.9*sin(t*13),.2),wide=1.6,brow=.5,head=(-.2,0,-.35)); kicks(t,.8,14); kflo(t,(.62,.2,1.15+.04*sin(t*4)),(0,-.25,.5),flap=1.0*abs(sin(t*16)),wide=1.5); stream(PF,t*1.4,(.66,.35,.85),(.1,.3,-.8),1.8,.10,1,.06,1,12)
    cams(t,[(0,(-.1,-5.4,1.3),(.0,-4.9,1.35),(.08,0,1.35),38,0)],-.05+.03*t)
def fizz(t,p,on=1):
    for i,o in enumerate(TB): u=(t*1.9+i/len(TB))%1; show(o,on); a=i*2.4; o.location=(p[0]+.12*cos(a)*(.5+u),p[1]-.05-.06*u,p[2]-.03+.10*sin(a)+.07*u); o.scale=(.006+.020*sin(pi*u),)*3
def s_spit(t,T):
    b,c=cue('spit',1),cue('spit',2)
    if t<c: space(); helmet(); show(ton); z=1.40; flo(you,(-.14,-.1,1.05),(0,.06*sin(t*2),.12)); you.pose(la=(.4,1.7+.2*sin(t*14)),ra=(.4,1.7-.2*sin(t*14)),wide=1.75,brow=.45,head=(-.10,0,-.10)); ton.scale=(1.25,)*3; kicks(t,.3); fizz(t,(-.14,-.60,1.10),1); kflo(t,(.66,-.25,1.28),(0,.15,-.55),wide=1.3+.4*(t>b),head=(.1,.2*sin(t*5),0)); cams(t,[(0,(.05,-4.3,1.45),(.04,-3.7,1.45),(.07,0,1.36),38,0),(b,(.0,-3.5,1.42),(.0,-3.1,1.40),(.02,0,1.34),38,0)],.03*sin(t*2))
    else:
        q=t-c; sky((.50,.56,.56),.5); lights(560,180,240,kc=(1,.93,.80)); show(TR); show(you.root,0); f=smooth((q-.95)/.45); man.at(-.10,.1,0,.05,1.25); man.root.rotation_euler=(1.25*f*0,-1.35*f,.05); man.pose(la=.5+1.0*(q>.3)*(1-f),ra=.5+1.0*(q>.3)*(1-f),head=(.0,.1*sin(q*14)*(1-f),0),mouth=2); show(mh); off=smooth((q-.15)/.15)
        for i,o in enumerate(hose): u=i/11; show(o); w=off*.35*u*sin(q*19+i*.7); o.location=(.28+.55*u+w*.3-.1*f,-.15+w,.95+.55*sin(pi*u)*(1-.3*off)+w*.5-.55*f*(1-u))
        stream(WP,t,(.83,-.15,.97),(.75,-.3,.25),2.4,.15,1.3,.15,off>.5,20); who(None,0,(.72,-1.0,0),-.5); helmet(); kid(t,wide=1.7,flap=1.0*abs(sin(t*18)),hop=.06*abs(sin(t*10)))
        cams(q,[(0,(.0,-5.9,1.4),(.0,-5.3,1.35),(.02,0,1.20),38,0)],.01)
def s_ice(t,T):
    b,c=cue('ice',1),cue('ice',2); studio(); helmet(t<c); wb=empty if 0 else None; who(None,0,(.86,-.55,0),-.35)
    if t<b: f=smooth((t-.25)/.5); k=1+.35*f+.04*sin(t*24)*f; who((-.28,0,0),.1); you.pose(la=(0,1.5+.2*f),ra=(0,1.5+.2*f),wide=1.8,brow=.5,hop=.10*f); you.body.scale=(k*1.25 if f else 1,k*1.25 if f else 1,k); kid(t,wide=1.6,flap=.9*abs(sin(t*18))); cams(t,[(0,(.1,-5.4,1.35),(.08,-5.0,1.3),(.08,0,1.14),38,0)],0)
    elif t<c: q=t-b; who((-.28,0,0),.12); you.pose(la=(0,1.3),ra=(0,1.9),wide=1.8,brow=.5); z=1.6*(1-smooth(q/.16))**2; put3(ice,(-.28,0,z),(0,0,.12),1); kid(t,wide=1.3,peck=.75*max(0,sin(q*11)) if q>.5 else 0); kev.root.location.x=.72 if q>.45 else .86; kev.root.rotation_euler.z=-.35 if q<.45 else -1.2; cams(q,[(0,(.1,-5.4,1.35),(.08,-5.0,1.3),(.08,0,1.14),38,0)],0)
    else:
        q=t-c; who((-.38,0,0),.35); you.pose(la=(.1,.5),ra=(1.3,.5),wide=1.0,brow=-.35,head=(0,0,.35)); who(None,0,(.58,-.35,0),-.1); shad.o.location=(0,0,0); show(shad.o); kid(t,wide=1,head=(0,0,.1*sin(t*6)),peck=.25*max(0,sin(q*9))); put3(popc,(.34,-.75,.0),(0,0,.2),1.15)
        for i,o in enumerate(CORN): u=(q*1.5+i/6)%1; show(o); o.location=arc((.34,-.75,.45),(.50+.05*i,-.62,.62),u,.18); o.scale=(.05,)*3
        cams(q,[(0,(.1,-4.9,1.3),(.1,-4.5,1.25),(.10,0,1.06),38,0)],0)
def s_in(t,T):
    space(); helmet(); put3(ST,(.25,1.3,1.35),(.03,0,-.05),1.15); u=smooth(t/(.72*T)); g=t/T; kflo(t,(.78,.95,1.22),(0,-.1,-.25),flap=.8*abs(sin(t*9))*(1-u),wide=1.4)
    flo(you,(-.95+.95*u,-1.1+2.1*u,.95+.42*u),(.30*(1-u),.35*(1-u),pi*.80+.1*sin(t*3))); you.root.scale=(1-.12*u,)*3; you.pose(la=(2.7-.5*abs(sin(t*9)),.1),ra=(2.9-.5*abs(cos(t*9)),.1),wide=1.5,brow=.3,head=(-.2,0,-.2)); kicks(t,.7*(1-u),13)
    cams(t,[(0,(-.1,-5.6,1.35),(.05,-4.8,1.4),(.05,0,1.32),38,0)],.05*(1-u))
def s_end(t,T):
    b,c,d=cue('end',1),cue('end',2),cue('end',3); P=d+.30; q=t-P; space(); SP.location=(0,0,0); show(AR); helmet(); lights(520,200,260,g=30,gl=(0,-.5,3.2)); put3(pan,(.78,-.1,0),(0,0,-.25)); opn=smooth(q/.25); put3(dr,(2.1*opn,.06,0)); show(dr,1)
    br_.scale.z=.07*(1-.6*(0<q<.25)); bgz=0
    if q<0:
        who((-.42,-.15,0),.15+.6*smooth((t-b)/.3)); pt=smooth((t-b-.2)/.25)
        if t<b: you.pose(la=(.5,.3),ra=(.5,.3),wide=1.0,brow=.1,lean=.30*(1-smooth((t-.25)/.25)),head=(.15,0,0),blink=t<.3)
        elif t<c: you.pose(la=(.1,.3),ra=(1.5*pt,.5),wide=1.1,brow=-.15)
        else: you.pose(la=(1.3,.4+.3*sin(t*18)),ra=(1.5,.4-.3*sin(t*18)),wide=1.75,brow=.5,hop=.04*abs(sin(t*14)))
        who(None,0,(.98,-.55,0),-.15-.25*(t>b)); dw=.5*smooth((t-c+.3)/.3)+.5*smooth((t-d+.02)/.26); kid(t,hop=.52*dw,flap=.4,run=0,head=(0,0,.35*sin(t*5)) if t<c else (.35,0,.1),wide=1.0); kev.root.location.x=.98-.06*dw
        for i,o in enumerate(JK): put3(o,(-1.35+.05*i,.3,.05+.055*i),(0,0,i*.4))
        put3(mug,(-.98,-.55,.09))
    else:
        k=min(1,q/1.15); k=k*k*.9+.1*k; flo(you,(-.42+.42*k,-.15+5.2*k,.78+.5*k+.5*sin(pi*min(1,q/.9))),(q*3.2,q*1.3,.75+q*4)); you.pose(la=(2.6,.4),ra=(2.6,.4),wide=1.8,brow=.6); kicks(t,.9,20); k2=max(0,min(1,(q-.12)/1.15)); k2=k2*k2; kflo(t,(.92-.85*k2,-.55+6.0*k2,.9+.35*k2+.3*sin(pi*min(1,q/.8))),(q*5,0,q*6),flap=1.4*abs(sin(t*28)),wide=1.9)
        for i,o in enumerate([*JK,mug]): k3=min(1.2,(q+.05*i)/.8); k3*=k3; put3(o,(-1.3+1.3*min(1,k3)+.2*sin(i*2)*(1-min(1,k3)),.2+6*k3,.1+.07*i+1.15*min(1,k3)),(q*9+i,q*7,i))
        stream(WP,t,(.0,-1.5,1.25),(0,4.5,0),2.4,.05,.3,1.2,1,20)
    cams(t,[(0,(.15,-5.5,1.5),(.1,-5.1,1.45),(.14,0,1.16),38,0),(b,(.25,-4.9,1.5),(.22,-4.5,1.45),(.20,0,1.14),38,0)],.01 if q<0 else .05*sin(q*33)*max(.15,1-q))
shad=Shades(); ALL.append(shad.o); [setattr(o.data.materials[0] and o,'name',o.name) for o in shad.o.children]
_r=stage.reset
def reset2(): _r(); you.root.rotation_euler=(0,0,0); you.head.scale=(1,1,1); [show(x,0) for x in(hel,pack,ton,shad.o)]; LU.scale=(1,1,1)
stage.reset=reset2
if __name__=='__main__': run(globals())
