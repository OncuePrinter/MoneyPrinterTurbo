"""Episode 39: locked in a hot car."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H,'..','kit')]
from dry import *
cams=framed(.12)
F_=field(seed=39,flowers=0); LOT=empty(); box((0,.4,.004),(40,5.6,.02),mat('lot',(.26,.27,.31),.85,bump=.3),LOT,bev=0); [box((x,.9,.018),(.10,3.4,.012),white,LOT,bev=0) for x in(-6,-2.15,2.15,6)]
CAR,LI,OF=autom((.92,.42,.22),39); WG=panes(CAR); whl=wheel_(CAR); CR2,L2,O2=autom((.30,.45,.85),40); WG2=panes(CR2); sg=shades(kev.head); HOT=pool(18,mat('hott',(1,.45,.18),.6,emit=.9,alpha=.22,bump=0)); KID=Pal((.95,.55,.75),(.30,.18,.10),(.96,.76,.60)); ph=phone()
TH=empty(); cyl((0,0,1.15),.20,1.75,mat('thg',(.90,.95,1),.05,alpha=.35,bump=0),TH); ball((0,0,.22),(.34,.34,.34),mat('thr',(.98,.10,.06),.2,emit=.9,bump=0),TH); mer=empty((0,0,.3),TH); cyl((0,0,.5),.105,1.0,mat('thr',(0,0,0)),mer); [box((.24,-.05,.55+.17*i),(.14 if i%2 else .22,.03,.022),white,TH,bev=0) for i in range(9)]; ball((0,0,2.03),(.20,.20,.20),mat('thg',(0,0,0)),TH); NV=backdrop((.60,.28,.14),39)
EGG=empty(); ball((0,0,.012),(.26,.22,.022),white,EGG); ball((.14,.08,.012),(.14,.12,.02),white,EGG); ball((-.02,0,.035),(.095,.095,.06),mat('ylk',(1,.66,.05),.15,emit=.2,bump=0),EGG); HN=box((0,0,0),(.10,.02,.10),redm,bev=.02); twl=empty(); box((0,0,.03),(1.05,.62,.03),mat('twl',(.20,.70,.80),.95,bump=.5),twl,bev=.01); [box((x,0,.047),(.10,.62,.012),white,twl,bev=0) for x in(-.3,0,.3)]
ALL+=[HN,LOT,sg,KID.root,TH,EGG,twl]
HD_=-1.13
def lot(t,s=1): sky((.55,.72,.90),.62); lights(590,170,230,kc=(1,.88,.70)); show(F_); show(LOT); sunny(t) if s else None
def car(t,p=(0,0,0),rz=0,w=(1,1),j=0): put3(CAR,(p[0],p[1],p[2]+j),(0,0,rz)); show(LI,0); [(show(o,k>.02),setattr(o.location,'z',1.28-.94*(1-k))) for o,k in zip(WG,w)]
def inside(t,x,rz=-.35,z=.42,**k): you.root.scale=(.80,)*3; who((x,-.05,z),rz); you.pose(**{**dict(sit=1,wide=1.5,brow=.45),**k})
def heat(t,n=16):
    return
    for i,o in enumerate(HOT[:n]): u=(t*.35+i*.381)%1; o.location=(-.55+1.5*((i*.618)%1),-.35+.3*((i*.29)%1),.95+.75*u); o.scale=(.20*sin(pi*u)+.001,)*3; show(o)
def tan(t,x=-.88,y=-1.25,**k): put3(twl,(x,y,0)); who(None,0,(x,y,.05),0); show(sg); kev.pose(**{**dict(wide=1,head=(-.15,0,.15*sin(t*2.5)),flap=.2),**k})
def s_hot(t,T):
    lot(t); car(t,j=.012*sin(t*28)); heat(t); inside(t,.63,.0,la=(1.5+.35*sin(t*17),.1),ra=(1.5-.35*sin(t*17),.1),wide=1.8,brow=.6,head=(0,0,.35*sin(t*9))); sweat(t,(.63,-.35,1.50),.30); tan(t)
    cams(t,[(0,(.05,-6.7,1.9),(.10,-6.0,1.85),(.08,0,1.40),38,0)],.008*sin(t*26))
def s_temp(t,T):
    studio((.62,.30,.16)); show(NV); show(you.root,0); put3(TH,(-.30,0,.60),(0,.03*sin(t*30)*(t>1),0),.98); k=.18+.72*smooth((t-.25)/1.9); mer.scale=(1,1,1.62*k); stream(WP,t,(-.3,-.1,2.65),(.1,0,1),.7,.06,1.5,.2,t>1.7,12); who(None,0,(.66,-.75,0),-.2); show(sg); kid(t,wide=1,head=(-.2,0,.15*sin(t*4)),flap=.9*abs(sin(t*14))*(t>1.2)); sweat(t,(.66,-.95,.78),.24,8,.026) if t>1.0 else None
    cams(t,[(0,(.05,-5.2,1.5),(.03,-4.8,1.5),(.05,0,1.28),38,0)],0)
def s_crack(t,T):
    b,c=cue('crack',1),cue('crack',2); lot(t); k=1-.16*smooth((t-.15)/.5); car(t,w=(1,k)); heat(t); m=t>b; inside(t,.63,-.05,la=(.4,.4),ra=(1.9,.35) if not m else (.4,.6),wide=1.1 if not m else .7,brow=.1 if not m else .55,head=(-.18 if not m else .2,0,.0 if not m else .25*sin(t*6))); sweat(t,(.63,-.35,1.50),.30,9); stream(WP,t,(.63,-.72,1.72),(.05,-.15,1),.5,.03,1.4,.2,t>.5,7); tan(t,x=-.50,head=(-.1,0,-.3+.3*sin(t*3)))
    cams(t,[(0,(.25,-5.8,1.85),(.35,-5.0,1.8),(.24,0,1.40),38,0)],0)
def s_front(t,T):
    b,c=cue('front',1),cue('front',2); lot(t); car(t,j=.02*sin(t*24)*(t<b)); heat(t,12); k=smooth((t-.35)/.85); x=.63-.83*k; h=sin(pi*k); pl=t>c; inside(t,x,-1.3*h-.05,.42+.22*h,sit=1,la=(1.5,.3) if 0<k<1 else (.4,.4),ra=(1.5,.3) if 0<k<1 else ((1.5+.3*sin(t*20),.1) if pl else (.4,.4)),wide=1.5,brow=.35,head=(.2*h,0,.2*sin(t*5)*(k>=1)),lean=.3*h); sweat(t,(x,-.35,1.5),.30,8)
    put3(HN,(-.02,-.70,.68+.02*sin(t*30)*pl),(0,0,0),pop(t-c)*1.0+.01 if pl else .01); show(HN,pl); tan(t,head=(-.1,0,.25*sin(t*3))); cams(t,[(0,(.05,-6.4,1.85),(.0,-5.6,1.8),(.05,0,1.38),38,0)],.01*sin(t*22)*(t<b))
def s_horn(t,T):
    b=cue('horn',1); lot(t); on=(t-b)%.75<.5 and t>b-.05; car(t,j=.025*sin(t*50)*on); heat(t,10); inside(t,-.20,-.75,la=(1.5 if on else 1.15,-.1),ra=(1.5 if on else 1.15,-.1),wide=1.4,brow=.1,lean=.2*on,head=(0,0,.25)); sweat(t,(-.2,-.35,1.5),.30,6)
    for i,o in enumerate(RG): u=((t-b)*1.4+i/5)%1; put3(o,(-1.30,-.3,.90),(pi/2,0,0),.2+1.5*u); show(o,t>b and i<4)
    q=t-b; tan(t,wide=1 if q<0 else 1.9,flap=.2 if q<0 else 1.2*abs(sin(t*22))*(q<1.2),hop=.35*max(0,sin(pi*min(1,q/.4)))+.05*abs(sin(t*15))*(q>.4),head=(-.1,0,0)); cams(t,[(0,(-.1,-6.3,1.85),(-.12,-5.8,1.8),(-.10,0,1.38),38,0)],.03*sin(t*55)*on)
def s_see(t,T):
    b,c=cue('see',1),cue('see',2); lot(t,0); sunny(t,(-2.6,9,6.6)); put3(CR2,(.55,1.0,0),(0,0,0),.95); show(L2,0); KID.at(1.15,.95,.45,0,.68); KID.pose(la=1.5+.5*sin(t*11),ra=1.5-.5*sin(t*11),sit=1,mouth=1.9); sweat(t,(1.15,.55,1.38),.26,8); who((-.45,-.75,0),.75 if t<b else .15); 
    if t<b: you.pose(la=(.2,.5),ra=(1.5,.3),wide=1.6,brow=.5,head=(0,0,.3))
    else: show(ph); ph.location=(-.15,-1.02,1.13); ph.rotation_euler=(.1,.2,.5); you.pose(la=(.3,1.2+.2*sin(t*12)),ra=(2.35,-.35),wide=1.5,brow=.35,head=(0,-.12,.15*sin(t*9)))
    who(None,0,(.48,-1.05,0),.25); show(sg,0); kid(t,wide=1.5,head=(-.1,0,.4+.2*sin(t*8)),flap=.4*abs(sin(t*14))); cams(t,[(0,(.10,-5.9,1.6),(.08,-5.4,1.6),(.08,0,1.20),38,0)],0)
def s_end(t,T):
    b,c,d=[cue('end',i) for i in(1,2,3)]; z=d+1.55; q=t-z; lot(t,0); sunny(t,(-1.9,9,6.2)); car(t,(1.35,.35,0),0); m=t>=c-.05; who((-.62,-.55,0),.05 if t<c else .95); you.pose(**(dict(la=(0,2.0),ra=(0,2.0)) if t<b else dict(la=(.2,.5),ra=(.2,.5)) if t<c else dict(la=(.1,.5),ra=(1.3,.5)) if t<d else dict(la=(0,1.5),ra=(0,1.5))),wide=.5 if t<b else 1.0 if t<c else 1.8,brow=-.25 if t<b else 0 if t<c else .5,head=(-.25 if t<b else 0,0,.12*sin(t*13)*m)); sweat(t,(-.62,-.9,1.45),.34,6) if not m else None
    hx=1.35+HD_; who(None,0,(hx+.22,.32,.80),-.35); show(sg); kid(t,wide=1,head=(-.0 if q<0 else -.12,0,.15*sin(t*3)),hop=.02*abs(sin(t*6)) if q<0 else .10*max(0,sin(q*9)),flap=.1 if q<0 else .5*abs(sin(t*12))); fl=arc((hx+.02,-.13,.815),(hx+.02,-.13,.815),min(1,max(0,q)/.5),.5); put3(EGG,fl,(0,2*pi*min(1,max(0,q)/.5),0),.95); stream(WP,t,(hx+.02,-.10,.86),(.25,.1,1),.4,.022,1.2,.10,1,6); tb_=.01*sin(t*40); EGG.scale=(.95+tb_,.95-tb_,1.6)*1 if 0 else (1.15+tb_,1.15-tb_,1.7)
    cams(t,[(0,(.10,-6.0,1.7),(.08,-5.6,1.7),(.05,0,1.25),38,0),(c-.05,(.0,-4.5,1.9),(.0,-3.9,1.9),(-.02,0,1.15),38,0)],0)
_r=stage.reset; KS0=tuple(kev.root.scale)
def reset2(): _r(); you.root.rotation_euler=(0,0,0); you.root.scale=(1,1,1); kev.root.scale=KS0; ph.scale=(1,1,1)
stage.reset=reset2
if __name__=='__main__': run(globals())
