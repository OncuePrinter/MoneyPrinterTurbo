"""Episode 38: dust storm."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H,'..','kit')]
from home import *
cams=framed(.12)
DS=empty(); sa=mat('dsrt',(.88,.58,.34),.95,bump=.5,scale=8); box((0,15,-.1),(90,60,.2),sa,DS,bev=0); rd=mat('road',(.20,.20,.23),.8,bump=.2); box((0,.1,.005),(90,2.5,.02),rd,DS,bev=0); ME=mat('mesa',(.80,.40,.24),.95,bump=.4)
for x,y,w,h in((-7,24,3.2,3.4),(8,27,4.0,2.6),(-15,30,5,4.5),(17,31,5,4.0)): box((x,y,h/2),(w*2,3,h),ME,DS,bev=.5)
cac=mat('cac',(.22,.52,.28),.7,bump=.5); DASH=[box((i*1.6,.1,.02),(.75,.09,.012),mat('dsh',(1,.85,.30),.6),bev=0) for i in range(-5,6)]
def cactus(k=1): e=empty(); seg((0,0,0),(0,0,1.3*k),.17*k,cac,e); seg((0,0,.55*k),(.42*k,0,.60*k),.10*k,cac,e); seg((.42*k,0,.60*k),(.42*k,0,1.0*k),.10*k,cac,e); seg((0,0,.75*k),(-.38*k,0,.78*k),.10*k,cac,e); seg((-.38*k,0,.78*k),(-.38*k,0,1.1*k),.10*k,cac,e); ball((0,0,1.47*k),.08*k,mat('cfl',(.95,.35,.60),.6),e); return reg(e)
CA=[cactus(1.0),cactus(.8),cactus(1.2)]
def autom(c,n):
    """toy car facing -X, two side windows: front for you, back for Kevin"""
    e=empty(); m=mat('au%d'%n,c,.28,bump=0); box((0,0,.55),(3.0,1.35,.52),m,e,bev=.17); box((-1.13,0,.585),(.75,1.25,.42),m,e,bev=.16); r=box((.18,0,1.80),(1.75,1.20,.10),m,e,bev=.05)
    for x in(-.66,.24,1.02):
        for y in(-.56,.56): seg((x-(.18 if x<-.5 else 0),y,.78),(x,y,1.78),.05,m,e)
    [(cyl((x,y,.28),.30,.20,dark,e,rot=(pi/2,0,0)),cyl((x,y*1.16,.28),.14,.06,steel,e,rot=(pi/2,0,0))) for x in(-.92,.92) for y in(-.62,.62)]; L=empty((0,0,0),e); [ball((-1.52,y,.62),(.07,.15,.13),mat('hlt',(1,.95,.7),.3,emit=6,bump=0),L) for y in(-.42,.42)]; [ball((1.50,y,.66),(.06,.16,.11),mat('tlt',(1,.05,.03),.3,emit=5,bump=0),L) for y in(-.42,.42)]; O=empty((0,0,0),e); [ball((-1.51,y,.62),(.065,.145,.125),white,O) for y in(-.42,.42)]; [ball((1.49,y,.66),(.055,.155,.105),mat('tof',(.35,.04,.04),.4),O) for y in(-.42,.42)]
    box((-1.53,0,.36),(.08,1.25,.12),steel,e,bev=.03); box((1.53,0,.36),(.08,1.25,.12),steel,e,bev=.03); return reg(e),L,O
CAR,LI_,OF_=autom((.18,.62,.66),1); CR2,L2,O2=autom((.88,.28,.20),2); gm_=mat('awin',(.70,.88,.98),.04,alpha=.07,bump=0); WG=[box((-.24,-.60,1.28),(.86,.02,.94),gm_,CAR,bev=0),box((.63,-.60,1.28),(.74,.02,.94),gm_,CAR,bev=0)]; whl=empty((-.62,-.25,1.02),CAR); torus((0,0,0),.19,.03,dark,whl,rot=(0,1.2,0)); BLT=empty(); belm=mat('blt',(.15,.15,.18),.7)
blt=seg((-.26,-.30,.98),(.26,-.335,.50),.045,belm,you.body); blt2=seg((-.30,-.28,.52),(.30,-.28,.48),.045,belm,you.body); sandp=empty(); ball((0,0,0),(.52,.50,.50),sa,sandp); [ball((x,y,z),r,sa,sandp) for x,y,z,r in((-.35,-.15,-.10,.25),(.33,-.2,-.05,.26),(.1,-.3,-.2,.30))]
DW=pool(64,mat('dwl',(.72,.46,.25),1,emit=.12,bump=.7,scale=3)); DP=pool(40,mat('dpf',(.80,.56,.33),1,emit=.20,alpha=.55,bump=.4)); qd=random.Random(8); DWP=[(qd.uniform(-9,9),qd.uniform(0,2.5),qd.uniform(0,1)**1.3*6.2,qd.uniform(1.0,1.9),qd.uniform(0,6)) for _ in DW]; DPP=[(qd.uniform(-3,3),qd.uniform(-1.9,2.5),qd.uniform(.1,3.2),qd.uniform(.07,.17),qd.uniform(.8,1.5)) for _ in DP]; VEIL=reg(box((0,1.9,4),(40,.02,12),mat('veil',(.76,.52,.30),1,emit=.35,alpha=.55,bump=0),bev=0))
NV=backdrop((.50,.30,.18),38); SHO=empty(); cyl((0,0,.48),.20,.75,mat('jn',(.16,.25,.48),.9,bump=.5),SHO); ball((0,-.18,.05),(.23,.42,.17),mat('bt_',(.30,.17,.10),.7,bump=.3),SHO); PED=empty(); box((0,0,0),(.55,.10,.72),dark,PED,bev=.05); [box((0,-.06,z),(.44,.04,.05),steel,PED,bev=.01) for z in(-.22,-.08,.06,.20)]; BTL=empty(); ball((0,0,0),(.52,.20,.30),mat('btof',(.36,.05,.04),.25,bump=0),BTL); btn=ball((0,-.03,0),(.53,.21,.31),mat('bton',(1,.06,.03),.3,emit=5,bump=0),BTL); torus((0,-.05,0),.50,.05,steel,BTL,rot=(pi/2,0,0)).scale=(1.06,.62,1); LEV=empty(); seg((0,0,0),(0,0,.75),.05,steel,LEV); ball((0,0,.80),(.10,.10,.16),dark,LEV); ball((0,0,.97),.05,redm,LEV); LVB=empty(); box((0,0,0),(.5,.4,.24),dark,LVB,bev=.06); GV=empty(); ball((0,0,0),(.17,.15,.16),redm,GV); seg((0,0,.10),(.35,.10,.75),.15,MATS['jacket'],GV); torus((.05,.01,.17),.14,.05,MATS['jacket'],GV); guy=Pal((.30,.55,.35),(.15,.10,.08),(.55,.36,.25))
ALL+=[DS,*DASH,sandp,SHO,PED,BTL,LEV,LVB,GV,guy.root,blt,blt2]
def desert(t,dusk=0,v=0): sky(mix((.50,.70,.92),(.66,.44,.26),dusk),.60-.12*dusk); lights(530-180*dusk,180,230,kc=(1,.90,.76)); show(DS); [(show(o),setattr(o,'location',((i*1.6+8+v*t)%17.6-8.8,.1,.02))) for i,o in enumerate(DASH)]
def wall(t,y,k=1,x=0):
    for o,(a,b,c,r,f) in zip(DW,DWP): r2=r*(1+.10*sin(t*2.2+f)); o.location=(x+a*k+.25*sin(t*1.4+f),y+b,c*k); o.scale=(r2*k,)*3; o.rotation_euler=(t*.8+f,f,0); show(o)
def dust(t,v=5,n=40,d=-1,k=1,y0=0):
    for i,o in enumerate(DP): x,y,z,r,s=DPP[i]; o.location=(((x+d*t*v*s+3)%6)-3,y+y0,z+.10*sin(t*4+i)); r=r if y>-.2 else r*.45; o.scale=(r*2.6*k,r*.5*k,r*.42*k); o.rotation_euler=(0,0,0); show(o,i<n)
def drive(t,p,rz=0,lights_=1,bump=1,win=0,wh=1.5,hands=1,kx=1,belt=1):
    """you in front window, Kevin in the back. win: 1 = Kevin's window shut"""
    b=.02*abs(sin(t*17))*bump; put3(CAR,(p[0],p[1],p[2]+b),(0,0,rz)); show(LI_,lights_); show(OF_,not lights_); show(WG[1],win>.02); WG[1].location.z=1.28-.94*(1-win); c,s=cos(rz),sin(rz); X=lambda x,y:(p[0]+c*x-s*y,p[1]+s*x+c*y)
    a=X(-.20,-.05); you.root.scale=(.80,)*3; who((a[0],a[1],.42+p[2]+b),-.45+rz); show(blt,belt); show(blt2,0); you.pose(sit=1,la=(1.35+.1*sin(t*9),-.1),ra=(1.35-.1*sin(t*9),-.1),wide=wh,brow=.45,head=(0,0,.10*sin(t*8)))
    if kx: q=X(.63,-.12); who(None,0,(q[0],q[1],.84+p[2]+b),-.15+rz)
def s_wall(t,T):
    desert(t,.10+.25*min(1,t/2),5); k=min(1,t/T); wall(t,10.5-3.6*k,1.0+.10*k,0); [put3(c,(((x+5*t)%12)-6,1.9+.3*i,0)) for i,(c,x) in enumerate(zip(CA,(0,4.5,8)))]; drive(t,(.05,.05,0),0,1,1,0,1.75); kid(t,wide=1.2,head=(0,0,.35*sin(t*5)),flap=.3*abs(sin(t*12))); stream(PF,t*1.5,(1.6,-.5,.15),(1,-.1,.25),1.6,.07,2,.15,1,14)
    cams(t,[(0,(.05,-6.9,1.9),(.05,-6.2,1.85),(.03,0,1.50),38,0)],.01*sin(t*23))
def s_off(t,T):
    b,c=cue('off',1),cue('off',2); desert(t,.5,0); wall(t,6.8-1.2*min(1,t/T),1.12); u=smooth((t-b+.1)/1.0); put3(CA[0],(-1.75,1.9,0)); put3(CA[2],(2.1,2.3,0)); st=t<b-.1; drive(t,(.45-.55*u,.10-2.05*u,0),.50*sin(pi*u),1,u<1,0,1.6); kid(t,wide=1.5,head=(0,0,.3*sin(t*11)),flap=.7*abs(sin(t*16))*(0<u<1)); stream(PF,t*1.5,(1.4-.5*u,.1-2*u,.12),(.8,.6,.3),1.3,.09,2,.2,0<u<1,16); dust(t,4,14,-1,.7)
    cams(t,[(0,(.2,-8.4,2.9),(.15,-8.3,2.8),(.0,-.5,1.36),38,0)],.01)
def s_light(t,T):
    b=cue('light',0,.72); desert(t,.85,0); show(VEIL); wall(t,5.0,1.1); on=t<b; drive(t,(-.05,-1.0,0),.0,on,0,0,1.5); kid(t,wide=1.3 if on else 1.7,head=(0,0,.5*sin(t*(5 if on else 12)))); dust(t,5,34,-1,1.0,-.6)
    if t>cue('light',2)-.1: you.pose(sit=1,la=(1.35,-.1),ra=(.3,1.2),wide=1.3,brow=.2,head=(0,.15*sin(t*6),.2))
    cams(t,[(0,(.05,-6.9,1.9),(.05,-6.5,1.85),(.03,0,1.42),38,0)],.006*sin(t*30))
def s_why(t,T):
    b=cue('why',0,.48); hit=cue('why',0,.78); desert(t,.9,0); show(VEIL); wall(t,5.5,1.1); q=t-hit; k=smooth((t-.2)/(hit-.2)); j=max(0,q); x1=-1.05-.55*min(1,j/.25); drive(t,(x1,-.45,0),-.10*min(1,j/.2),1,0,0,1.6 if q<0 else 2.0); CAR.rotation_euler=(0,-.10*max(0,1-j*2.5)*(q>0),CAR.rotation_euler[2]); kid(t,wide=1.1 if q<0 else 2.0,flap=1.2*abs(sin(t*22))*(0<q<.8),hop=.2*max(0,sin(pi*min(1,j/.35)))); x2=6.5-4.45*k**1.5 if q<0 else 2.05-.12*min(1,j/.1)+.1*min(1,j/.5); put3(CR2,(x2,-.35,.02*abs(sin(t*19))*(q<0)),(0,.08*max(0,1-j*2.5)*(q>0),0)); show(L2,1); show(O2,0); guy.at(x2-.2,-.42,.50,-.5,.80); guy.pose(la=1.3,ra=1.3,sit=1,mouth=1 if q<-.35 else 2.4); dust(t,5,26,-1,.9,-.4); starz_(t,q,(.40,-1.25,1.0)); stream(SM,t,(.5,-.5,.9),(0,-.1,1),1.0,.13,1.6,.2,q>.15,12)
    cams(t,[(0,(-.10,-10.0,2.3),(-.10,-9.6,2.2),(-.10,0,1.22),38,0)],.05*sin(t*50)*(0<q<.35))
XX=starz(9)
def starz_(t,q,p):
    for i,o in enumerate(XX): a=i*2*pi/9; r=.2+1.0*min(1,max(0,q)/.35); show(o,0<q<.6); o.location=(p[0]+r*cos(a),p[1],p[2]+r*sin(a)); o.scale=(.17*(1-max(0,q)/.65),)*3; o.rotation_euler=(0,a,0)
def s_brake(t,T):
    b,c=cue('brake',1),cue('brake',2); off=.55; studio((.52,.32,.20)); show(NV); show(you.root,0); k=smooth((t-off+.15)/.22)
    if t<c-.05: put3(BTL,(-.10,.1,1.98),(0,0,0),1.25); show(btn,t<off); put3(PED,(-.22,.1,.86+.05*k),(.35-.20*k,0,0),1.1); put3(SHO,(-.20+.0*k,-.22-.25*k,.92+.42*k),(-.25*k,0,0),1.05)
    else: q=t-c; p=smooth((q-.25)/.3); put3(LVB,(.02,0,.85),(0,0,0),1.5); put3(LEV,(.02,-.05,.90),(0,-.95+1.0*p,0),1.45); a=-.95+1.0*p; put3(GV,(.02+1.16*sin(a)+.02,-.18,.90+1.16*cos(a)+.10),(0,a*.4,0),1.25)
    who(None,0,(.66,-.90,0),.35); kid(t,wide=1.3,head=(-.25,0,.2*sin(t*6))); dust(t,3,12,-1,.45,.5); cams(t,[(0,(.05,-5.2,1.5),(.03,-4.8,1.5),(.03,0,1.28),38,0)],0)
def s_belt(t,T):
    b,c=cue('belt',1),cue('belt',2); desert(t,1,0); show(VEIL); wall(t,4.2,1.1); drive(t,(-.05,-.9,0),0,0,0,0,1.5 if t<c else .8); you.pose(sit=1,la=(.35,.35) if t>.7 else (.9,-.5),ra=(.35,.35) if t>.7 else (1.0,-.45),wide=1.4 if t<c else .8,brow=.3 if t<c else -.1,head=(0,.06*sin(t*3),.3*sin(t*2)*(t>c)));  CAR.rotation_euler.y=.012*sin(t*19); kid(t,wide=1.6,head=(0,0,.25*sin(t*9)),flap=.5*abs(sin(t*18))); dust(t,7,40,-1,1.0,-.6); WG[0].location.z=1.28-.94*(1-smooth((t-b)/.35))
    cams(t,[(0,(-.05,-5.9,1.75),(-.05,-5.3,1.7),(.02,0,1.45),38,0)],.008*sin(t*31))
def s_foot(t,T):
    b=cue('foot',1); lo=cue('foot',1,.62); desert(t,1,0); show(VEIL); wall(t,4.5,1.1); k=smooth((t-lo)/.25); u=smooth((t-b+.1)/.25); who((-.35,-.55,-.02),-.35+.2*k); you.pose(sit=.0,la=(2.25*u+.2,-.55*u+.4*(1-u)),ra=(2.25*u+.2,-.55*u+.4*(1-u)),wide=1.4-1.1*u,brow=.4,lean=.18+.10*k,head=(.15+.15*k,.05*sin(t*20),0)); you.root.location.z=-.02-.30*k; you.legs.rotation_euler=(0,0,0)
    who(None,0,(.55,-.75,-.14*k),-.6); kid(t,wide=.5,flap=.0,head=(.3*k,.06*sin(t*22),0)); kev.root.rotation_euler.x=.0; dust(t,7,40,-1,1.0,-.5); put3(CA[2],(1.5,1.0,0),(0,-.10+.05*sin(t*8),0)); cams(t,[(0,(.05,-5.2,1.5),(.03,-4.7,1.45),(.0,0,1.10),38,0)],.008*sin(t*33))
def s_end(t,T):
    b,c,d,e=[cue('end',i) for i in(1,2,3,4)]; z=e+1.15; q=t-z; desert(t,0,0); put3(CA[0],(-1.9,2.1,0)); put3(CA[1],(2.0,2.6,0)); drive(t,(0,-.6,0),0,0,0,0,1.0,belt=t<.5); show(kev.root,1); [put3(o,p,(0,0,0),s) for o,p,s in((SD[0],(-.9,-.75,.95),(.55,.5,.13)),(SD[1],(.2,-.55,1.88),(.95,.62,.13)),(SD[2],(-1.2,-1.25,.05),(.8,.3,.16)),(SD[3],(1.2,-1.25,.05),(.7,.3,.20)))]
    put3(sandp,(.63,-.92,.92),(0,0,0),(.84,.72,.92)); who(None,0,(.63,-.98,.84 if q<0 else .84+.04*abs(sin(t*9))),-.10); m=t>=d-.05
    you.pose(sit=1,la=(0,1.9) if t<c else (.3,.5),ra=(0,1.9) if t<c else (.3,.5),wide=.95 if t<c else 1.0 if not m else 1.8,brow=-.1 if t<d else .5,head=(0,0,.10 if t<c else 1.0*smooth((t-c)/.3))); 
    kid(t,wide=.12 if t<d else 1.5,head=(0,0,0) if q<0 else (-.25*max(0,sin(min(1,q/.35)*pi)),0,.5*sin(q*34)*max(0,1-q*1.2)),flap=0); stream(DP,t,(.63,-1.25,1.50),(-.7,-.3,.35),1.5,.05,2.2,.15,0<q<.9,14); burst(PF,q,(.63,-1.15,1.5),.7,.9,2.2,.07,.8,16) if q>0 else None
    cams(t,[(0,(.05,-6.9,1.9),(.05,-6.5,1.85),(.03,0,1.45),38,0),(d-.05,(.35,-5.0,1.75),(.38,-4.5,1.72),(.28,-.5,1.45),38,0)],.01)
_r=stage.reset
def reset2(): _r(); you.root.rotation_euler=(0,0,0); kev.root.rotation_euler=(0,0,0); you.root.scale=(1,1,1); kev.root.scale=KS0; show(you.legs,1); [setattr(o,'rotation_euler',(0,0,0)) for o in PF+DP]; WG[0].location.z=1.28
SD=pool(4,sa); KS0=tuple(kev.root.scale)
stage.reset=reset2
if __name__=='__main__': run(globals())
