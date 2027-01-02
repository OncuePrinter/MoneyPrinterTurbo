"""Episode 28: tornado."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H,'..','kit')]
from home import *
cams=framed(.14); q_=random.Random(8)
F_=field(g=(.38,.58,.28),hill=(.28,.48,.28),cl=0,seed=5); cm=mat('scl',(.34,.37,.42),1,emit=.05,bump=.6,scale=2); scl=empty(); [ball((q_.uniform(-15,15),20+q_.uniform(-2,3),9.5+q_.uniform(-1.2,2.5)),(q_.uniform(2,4),1.5,q_.uniform(.9,1.5)),cm,scl) for _ in range(22)]; ALL.append(scl)
tm=[mat('tw%d'%i,c,1,bump=.9,scale=3) for i,c in enumerate(((.42,.43,.47),(.54,.55,.58),(.34,.35,.40)))]; TW=empty(); TR_=[]; NR=17
for i in range(NR):
    z=.25+.52*i; r=.38+.030*i*i*.55+.07*i; e=empty((0,0,z),TW); [ball((r*.55*cos(a),r*.55*sin(a),q_.uniform(-.1,.1)),(r*.62,r*.5,.42),tm[(i+k)%3],e,rot=(0,0,a)) for k,a in enumerate([j*2*pi/5 for j in range(5)])]; TR_.append((e,r))
deb=[box((0,0,0),(q_.uniform(.15,.5),.07,q_.uniform(.08,.25)),(wood,redm,white,dwood)[i%4],bev=.01) for i in range(16)]; ALL+=[TW,*deb]
def twister(t,x,y,k=1,lean=.25,db=16):
    put3(TW,(x,y,0),(0,0,0),k)
    for i,(e,r) in enumerate(TR_): u=i/NR; e.rotation_euler=(.08*sin(t*5+i),.08*cos(t*4+i),t*(9-5*u)+i); e.location.x=lean*1.6*sin(t*1.5-u*2.4)*u; e.location.y=.3*sin(t*1.9-u*3)*u
    for i,o in enumerate(deb[:db]): a=t*(5-.1*i)+i*2.4; z=.4+.42*i+.3*sin(t*3+i); r=(.9+.13*i); put3(o,(x+k*(r*cos(a)+.2*sin(t*1.5-z*.3)),y+k*r*.8*sin(a),k*z),(t*6+i,t*5,i),1)
    stream(PF,t*1.2,(x,y-.3*k,.1),(0,0,.5*k),1.5,.5*k,1,1.3*k)
def gloom(): sky((.46,.54,.52),.50); lights(360,150,260,kc=(.95,1,.88)); show(F_); show(scl)
WL=[box((0,0,0),(.9,.012,.018),mat('wnl',(1,1,1),.6,emit=.5,alpha=.6,bump=0),bev=0) for _ in range(20)]; ALL+=WL
def windy(t,sp=3,y=-1.0,z0=.2,z1=2.6,d=1):
    for i,o in enumerate(WL): u=(t*sp*(.7+.5*((i*.37)%1))+i*.618)%1; show(o); o.location=(d*(-3+6*u),y+1.6*((i*.754)%1),z0+(z1-z0)*((i*.317)%1)+.08*sin(u*9+i))
hs=empty(); hw_=mat('hsw',(.98,.90,.74),.8); hr=mat('hsr',(.72,.28,.22),.8,bump=.4); box((0,0,.9),(2.4,1.8,1.8),hw_,hs,bev=.04); poly([(-1.4,-1.1,1.75),(1.4,-1.1,1.75),(1.4,1.1,1.75),(-1.4,1.1,1.75),(-1.4,0,2.9),(1.4,0,2.9)],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5)],hr,hs); box((-.5,-.92,.62),(.55,.06,1.2),mat('hsd',(.18,.45,.50),.5),hs); box((.55,-.92,1.0),(.7,.06,.6),mat('hsg',(1,.85,.5),.3,emit=1.2,bump=0),hs,bev=0); ALL.append(hs)
kt=empty(); poly([(0,0,.42),(.30,0,0),(0,0,-.50),(-.30,0,0)],[(0,1,2,3)],mat('kit1',(.98,.30,.20),.5,emit=.25),kt,solid=.03); box((0,-.03,-.04),(.03,.02,.88),dwood,kt,bev=0); box((0,-.03,0),(.58,.02,.03),dwood,kt,bev=0); KTT=[ball((0,0,0),(.07,.03,.05),mat('kit%d'%(2+i%2),((1,.80,.1),(.2,.6,.95))[i%2],.5,emit=.2)) for i in range(5)]; kst=cyl((0,0,0),.010,1,white,bev=0,v=6); ALL+=[kt,*KTT,kst]
def kite(t,p,r=0,s=1,hand=None):
    put3(kt,p,(0,r+.2*sin(t*5),.2*sin(t*3)),s); [(show(o),setattr(o,'location',(p[0]-.05*s*sin(t*9-i),p[1],p[2]-s*(.62+.17*i)))) for i,o in enumerate(KTT)]; show(kst); h=hand or (kev.root.location.x+.17,kev.root.location.y-.05,kev.root.location.z+.45); wire(kst,h,p)
car=make_car(); rd=mat('road',(.30,.31,.35),.9,bump=.4,scale=14); road=empty(); box((0,0,-.02),(40,3.4,.06),rd,road,bev=0); [box((-12+2.4*i,0,.015),(1.2,.13,.01),white,road,bev=0) for i in range(11)]
con=mat('conc',(.66,.66,.64),.9,bump=.5); br=empty(); box((0,1.0,2.95),(12,3.0,.55),con,br,bev=.05); box((0,-.55,3.35),(12,.14,.45),con,br); [cyl((x,.9,1.35),.30,2.9,con,br) for x in(-2.4,.95)]
# dollhouse
dh=empty(); pal=((.95,.80,.55),(.62,.80,.78),(.90,.66,.62),(.72,.78,.92),(.98,.90,.60),(.78,.86,.66)); 
for i in range(6): x=(-1.02,0,1.02)[i%3]; z=.62 if i<3 else 1.86; box((x,.55,z),(1.0,.06,1.20),mat('dh%d'%i,pal[i],.85),dh,bev=0); 
[box((x,0,1.22),(.07,1.15,2.5),skirt,dh,bev=.01) for x in(-1.55,-.51,.51,1.55)]; [box((0,0,z),(3.17,1.15,.08),wood,dh,bev=.01) for z in(0,1.24,2.48)]; poly([(-1.8,-.62,2.5),(1.8,-.62,2.5),(1.8,.62,2.5),(-1.8,.62,2.5),(-1.8,0,3.25),(1.8,0,3.25)],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5)],hr,dh); [box((x,.50,z+.1),(.44,.05,.44),mat('wnd0',(0,0,0)) if 0 else mat('dhw',(.60,.82,1),.3,emit=.8,bump=0),dh,bev=0) for x in(-1.02,1.02) for z in(.62,1.86)]+[box((0,.50,1.96),(.44,.05,.44),mat('dhw',(0,0,0)),dh,bev=0)]
glowb=box((0,.49,.63),(.98,.03,1.16),mat('glb',(.25,1,.35),.5,emit=1.3,alpha=.8,bump=0),bev=0)
B_=room((.62,.82,.84),(.80,.84,.86),seed=28); [box((-2.4+.5*i,2.19,.95),(.03,.02,1.7),white,B_,bev=0) for i in range(12)]; [box((0,2.19,.25+.5*j),(6,.02,.03),white,B_,bev=0) for j in range(4)]
tb=tub(); mt=box((0,0,0),(2.0,1.05,.24),mat('mtr',(.93,.92,.98),.95,bump=.3),bev=.10); [box((0,0,z),(2.02,1.07,.02),mat('mts',(.45,.60,.88),.9),mt,bev=.005) for z in(-.07,.07)]; mt.children[0].parent=mt
hm=helmet_(you.head); pot=empty((0,0,.26),kev.head); cyl((0,0,.05),.17,.17,steel,pot,r2=.15); cyl((0,-.25,.04),.022,.24,dark,pot,rot=(pi/2,0,0)); torus((0,0,-.03),.17,.015,steel,pot)
cow=empty(); cwm=mat('cwm',(.96,.94,.90),.9,bump=.3); ball((0,0,0),(.50,.27,.28),cwm,cow); [ball((x,y,z),(.16,.05,.13),dark,cow) for x,y,z in((-.15,-.24,.06),(.25,-.22,-.02))]; ball((-.55,0,.18),(.19,.17,.18),cwm,cow); ball((-.70,0,.12),(.10,.13,.10),mat('mts2',(.96,.66,.66),.5),cow); [ball((-.63,y,.25),.035,dark,cow) for y in(-.09,.09)]; [cyl((x,y,-.32),.05,.30,cwm,cow) for x in(-.3,.3) for y in(-.14,.14)]
gls=mat('gls_',(.70,.90,.98),.05,alpha=.75,bump=0,emit=.2); SH_=empty(); [poly([(x,y,.01),(x+q_.uniform(.06,.2),y+q_.uniform(-.1,.1),.01),(x+q_.uniform(-.05,.1),y+.05,q_.uniform(.08,.26))],[(0,1,2)],gls,SH_,solid=.015) for x,y in [(q_.uniform(-1.7,1.7),q_.uniform(-1.6,1.1)) for _ in range(46)]]; RB=empty(); [box((q_.uniform(-1.8,1.8),q_.uniform(.2,1.9),.07),(q_.uniform(.3,.9),.12,.08),(dwood,hr,wood)[i%3],RB,rot=(0,q_.uniform(-.2,.2),q_.uniform(0,3)),bev=.01) for i in range(16)]
SN=sneakers(); KS=[]
for l in kev.legs: e=empty((0,-.04,-.175),l); ball((0,-.02,.02),(.075,.12,.055),mat('snr',(0,0,0)),e); box((0,-.02,-.02),(.14,.24,.03),white,e,bev=.01); KS.append(e)
hwal=empty(); [box((x,1.6,h/2),(.9,.12,h),hw_,hwal,bev=.02) for x,h in((-2.2,1.5),(-1.3,.9),(-.4,1.2),(.5,.5),(1.4,1.0),(2.3,1.6))]
ALL+=[car,road,br,dh,glowb,mt,hm,pot,cow,SH_,RB,hwal,*KS]
def s_tw(t,T):
    b=cue('tw',1); gloom(); twister(t,1.05-.10*t,7.2-.9*t,.80,.3); show(hs); hs.location=(-1.75+.06*sin(t*27),5.6,.30+.16*abs(sin(t*5.5))); hs.rotation_euler=(0,.16+.07*sin(t*7),-.10+.05*sin(t*5)); windy(t,3.6); sl=.10*sin(t*21)
    a=t*2.6+2.9; put3(cow,(.45+1.75*cos(a),4.2+1.0*sin(a),2.55+.25*sin(t*4)),(t*2.2,.4*sin(t*5),a),1.5)
    who((-.50+.3*sl,-.35,0),.15); you.pose(la=(0,2.3+.4*sin(t*23)),ra=(0,2.3-.4*sin(t*23)),wide=1.85,brow=.65,head=(0,.1,.3*sin(t*9)),hop=.06*abs(sin(t*17)),lean=.10*sin(t*11)); you.root.rotation_euler.y=.13+.04*sin(t*19)
    x,z=.52+.06*sin(t*7),.42+.14*sin(t*6+1); who(None,0,(x,-.60,z),-.1); kid(t,hop=0,flap=.9*abs(sin(t*19)),wide=1.8); kev.root.rotation_euler.y=.35+.18*sin(t*8); kite(t,(1.05+.08*sin(t*5),-.1,1.95+.1*sin(t*6)),.45,.85)
    cams(t,[(0,(.02,-5.7,1.15),(.05,-5.2,1.1),(.04,0,1.36),36,0)],.03*sin(t*9))
def s_car(t,T):
    b,c=cue('car',1),cue('car',2); gloom()
    if t<b: show(road); put3(car,(-.10+.1*sin(t*3),0,.02*abs(sin(t*19))),(0,0,pi),.95); twister(t,-2.1+1.1*t,3.2,.62,.3); who((.10+.1*sin(t*3),-.10,.45),1.0); you.root.scale=(.70,)*3; you.pose(la=(1.2,0),ra=(1.2,0),wide=1.7,brow=.5,head=(0,0,-1.1 if t>.5 else 0)); who(None,0,(-.55,-.05,1.28),-.1); kid(t,wide=1.6,flap=1.1*abs(sin(t*20))); windy(t,4,d=-1); stream(PF,t,(-1.3,-.3,.1),(-1.8,0,.5),2,.16,1); cams(t,[(0,(.1,-6.6,1.4),(.0,-6.3,1.35),(-.05,0,1.12),38,0)],.015*sin(t*9))
    else:
        q=t-b; show(road); show(br); k=smooth((t-c+.1)/.25); twister(t,-2.4+.3*q,11,.9); windy(t,3+5*k,-.6,.4,2.3); g=.05*sin(t*23)
        if k<.05: who((.40,.50,0),.4); you.pose(la=(1.6,.1),ra=(1.6,.1),wide=1.6,brow=.5,head=(0,0,-.3)); who(None,0,(-.35,.0,0),.3); kid(t,wide=1.5,hop=.05*abs(sin(t*15)))
        else: who((.62,.50,1.15),0); you.root.rotation_euler=(.15*sin(t*13),1.35+g,.0); you.root.location=(.62+.55,.45,1.35+g); you.pose(la=(0,2.9),ra=(0,2.9),wide=1.85,brow=.6); you.legs.rotation_euler=(.5*sin(t*19),0,0); who(None,0,(-.9+4.2*max(0,q-(c-b)-.35),.0,.3+1.0*k),.3); kev.root.rotation_euler=(t*9,t*6,0); kid(t,flap=1.4*abs(sin(t*25)),wide=1.9)
        if k>=.05: you.root.location=(.78,.35,1.20+g); you.root.rotation_euler=(.1*sin(t*13),-1.40+g,0); br.location.x=-.95-1.0; 
        cams(q,[(0,(.0,-6.0,1.5),(.0,-5.6,1.5),(.02,0,1.35),38,0)],.01+.02*sin(t*21)*k)
def s_low(t,T):
    b,c=cue('low',1),cue('low',2); gloom(); show(dh); windy(t,2.5,-1.2,.2,3); W=[(0,(1.02,1.28)),(.55,(-.30,1.28)),(b-.05,(-.95,1.28)),(b+.30,(-.95,.04)),(c+.55,(0,.04))]; x,z=W[-1][1]
    for (t0,p),(t1,r) in zip(W[:-1],W[1:]):
        if t0<=t<t1: u=smooth((t-t0)/(t1-t0)); x=p[0]+(r[0]-p[0])*u; z=p[1]+(r[1]-p[1])*u; break
    mv=t<c+.55; face=-1.2 if t<b else (0 if t<b+.3 else 1.2) if mv else 0; who((x,-.30,z),face); you.root.scale=(.60,)*3; you.pose(la=(1.0*sin(t*16)*mv+(.0 if mv else .5),.3),ra=(-1.0*sin(t*16)*mv+(0 if mv else .5),.3),wide=1.5,brow=.3,sit=0 if mv else .8,hop=.05*abs(sin(t*16))*mv); you.legs.rotation_euler=(.8*sin(t*16)*mv,0,0)
    i=0; kd=max(0,t-.25); xx,zz=(1.02,1.28) if kd<.3 else (x+.42,z); who(None,0,(xx-.05,-.42,zz),face); kev.root.scale=(.8,)*3; kid(t,hop=.06*abs(sin(t*12)),wide=1.4); show(glowb,t>c+.15 and (t>c+.9 or int(t*7)%2==0))
    cams(t,[(0,(.3,-7.6,1.9),(.1,-7.0,1.75),(.0,0,1.50),38,0),(c,(.15,-6.4,1.4),(.05,-5.6,1.3),(.0,0,1.22),38,0)],.01)
def bath(t,sh=0): sky((.55,.62,.72),.32); lights(480,170,150,kc=(1,.93,.82)); show(B_); show(tb); tb.location=(0,-.05,0); B_.location.x=sh*.03*sin(t*47)
def s_tub(t,T):
    b=cue('tub',1); bath(t,1); J=b*.55; k=smooth((t-.1)/(J)); l=arc((-1.15,-.9,0),(-.42,-.02,.10),k,.75); who(l,.25*(1-k)); D_=b+.55; m=smooth((t-D_+.22)/.22); you.pose(la=(.2,2.2*(1-k)+.6),ra=(.2,2.2*(1-k)+.6),wide=1.5,brow=.3,sit=.6*(k>=1)+.3*m); who(None,0,arc((1.2,-.9,0),(.42,-.05,.20),smooth((t-.3)/J),.8),-.2); kid(t,flap=1.1*abs(sin(t*20))*(t<J+.4),wide=1.5); z=3.1-1.72*m; show(mt); mt.location=(0,-.05,z if t>b-.1 else 9); mt.rotation_euler=(.05,.10*(1-m)+.03*sin(t*19),0); burst(WP,t-D_,(0,-.3,1.0),1.3,.5,.8,.10,.5,16)
    cams(t,[(0,(.2,-5.7,1.5),(.12,-5.3,1.45),(.0,0,1.08),38,0)],.01*sin(t*22))
def s_helm(t,T):
    b,c=cue('helm',1),cue('helm',2); bath(t,1); who((-.40,-.02,.12),.15); you.pose(sit=.5,la=(.2,.5) if t<b else (0,2.3*(1-smooth((t-b-.35)/.2))+.5),ra=(.2,.5) if t<b else (0,2.3*(1-smooth((t-b-.35)/.2))+.5),wide=1.3 if t<c else 1.6,brow=-.2 if t<c else .3,squash=.10*max(0,sin(min(1,max(0,(t-c-.45)/.25))*pi))); h=smooth((t-b-.05)/.22); show(hm,h>0); hm.location.z=.40+1.2*(1-h); who(None,0,(.42,-.05,.24),-.15); kid(t,wide=1.3); show(pot,t>b+.1); pot.location.z=.26+1.0*(1-smooth((t-b-.15)/.2))
    windy(t,5,-1.0,.6,2.6)
    for i,o in enumerate(deb[:10]): u=(t*1.25+i*.618)%1; show(o,t>c-.2); o.location=(-3+6*u,-.6+.15*(i%4),1.25+.16*(i%8)+.2*sin(u*7+i)); o.rotation_euler=(t*9+i,t*7,i)
    H_=c+.45; q=t-H_; put3(deb[10],arc((1.8,-.4,2.1),(-.38,-.18,2.02),min(1,1+q/.3),0) if q<0 else arc((-.38,-.2,2.0),(-2.2,-.5,2.6),min(1,q/.5),.5),(t*11,t*7,0),1.1) if q>-.3 else None; put3(cow,(2.6-5.2*((t-c)/(T-c)),.9,2.15+.2*sin(t*5)),(0,t*5,.1),1.0) if t>c+.1 else None
    cams(t,[(0,(.1,-4.9,1.6),(.05,-4.5,1.55),(.0,0,1.32),38,0)],.02*sin(t*19))
def s_shoe(t,T):
    b=cue('shoe',1)
    if t<b: studio((.16,.20,.36)); show(BD); show(you.root,0); k=pop(t); put3(SN,(-.05,-.2,.35*abs(sin(t*9))*max(0,1-t*1.3)),(0,0,.5+.4*t),1.3*k+.01); who(None,0,(1.0,-.6,0),-.4); [show(e) for e in KS]; kid(t,hop=.12*abs(sin(t*10)),wide=1.3); cams(t,[(0,(.05,-4.7,1.9),(.05,-4.3,1.7),(.10,0,.68),40,0)],0)
    else: q=t-b; gloom(); scl.location.z=1; show(SH_); show(RB); show(hwal); show(hm); show(pot); x=-.75+.50*q; who((x,-.35,0),.85); st=sin(t*9); you.pose(la=(.3*st,.9),ra=(-.3*st,.9),wide=1.5,brow=.2,head=(.3,0,-.3)); you.legs.rotation_euler=(.45*st,0,0); [show(e) for e in KS]; who(None,0,(x+.85,-.75,0),.5); kid(t,run=t*11,step=.6,head=(.35,0,0),flap=.5); cams(q,[(0,(.1,-5.1,1.9),(.2,-4.7,1.8),(.15,0,.86),38,0)],.01)
def s_end(t,T):
    b,c,d,e_=cue('end',1),cue('end',2),cue('end',4),cue('end',5); gloom(); show(RB); show(hwal); show(tb); tb.location=(-.05,0,0); show(hm); Z=e_+.95; q=t-Z
    up=smooth((t-.1)/.3); who((-.42,-.02,-.35+.47*up),.1); look=smooth((t-c)/.3); mm=smooth(t/.35); put3(mt,(-.1-1.1*mm,.2,1.0+.5*sin(pi*mm)-.55*mm),(0,-.9*mm,0)); you.pose(sit=.4*(1-up),la=(.1,.5) if t<c else (0,2.1),ra=(.1,.5) if t<c else (.3,2.1),wide=1.1 if t<d else 1.8,brow=.1 if t<d else .5,head=(-.42*look,0,.5*smooth((t-b)/.25)*(1-look) if t<c else -.3*look))
    twister(t,1.3,9.5+.6*t,.72,.25,10)
    if q<0:
        if t>=c+.6: a=t*2.1; x,y,z=.42+.38*cos(a),.15+.3*sin(a),2.18+.10*sin(t*3); who(None,0,(x,y,z),.3*sin(t*3)); kid(t,wide=1.3,flap=.9*abs(sin(t*12)),run=None); show(pot); kite(t,(x+.16,y,z+1.02),.15,.8)
        else: show(kev.root,0)
    else:
        u=min(1,q/.38); p=arc((.55,.1,2.2),(.42,-.05,.22),u*u,0); who(None,0,p,-.1); kid(t,wide=1.9,flap=1.5*(u<1)+.2); show(pot); put3(kt,(.42+.25*sin(q*3),-.1,2.3-.85*min(1,q/1.1)),(0,.5*sin(q*5),0),.8); burst(WP,q-.36,(.42,-.3,.8),.9,.7,1.2,.11,.6,16)
    cams(t,[(0,(.1,-5.8,1.5),(.05,-5.5,1.5),(-.02,0,1.15),38,0),(c+.45,(.15,-6.4,1.3),(.1,-6.0,1.3),(.06,0,1.72),38,0)],.01 if q<.36 else .02*sin(q*50)*max(0,1-q))
BD=backdrop((.14,.18,.38),28)
_r=stage.reset
def reset2(): _r(); you.root.rotation_euler=(0,0,0); [show(o,0) for o in(hm,pot,*KS)]; br.location=(0,0,0); scl.location=(0,0,0); B_.location=(0,0,0); hs.rotation_euler=(0,0,0); hm.location.z=.40; pot.location.z=.26
stage.reset=reset2
if __name__=='__main__': run(globals())
