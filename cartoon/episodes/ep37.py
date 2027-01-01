"""Episode 37: jellyfish sting."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H,'..','kit')]
from home import *
cams=framed(.12)
B_=empty(); sa=mat('snd_',(.93,.80,.55),.95,bump=.5,scale=10); box((0,-2,-.1),(30,10.4,.2),sa,B_,bev=0); box((0,23,-.06),(70,40,.16),mat('sea_',(.06,.50,.66),.12,bump=.5,scale=2),B_,bev=0); FO=[box((0,3.05,.03),(30,.35,.03),white,B_,bev=.01)]; q_=random.Random(7)
def cloud(x,y,z,k): e=empty((x,y,z),B_); [ball((dx*k,0,dz*k),(r*k,r*k*.6,r*k*.7),mat('cld',(1,1,1),1,emit=.25),e) for dx,dz,r in((-.8,0,.6),(0,.2,.85),(.8,0,.6))]
[cloud(*c) for c in((-5,24,8.5,1.5),(3.5,26,10,1.7),(9,24,7.5,1.3),(-11,26,10.5,1.6))]
plm=empty((3.1,4.0,0),B_); [cyl((.10*i,0,.35*i+.15),.11-.006*i,.40,dwood,plm,rot=(0,.2,0)) for i in range(8)]; [poly([(0,0,0),(.55*cos(a)-.12*sin(a),.55*sin(a)+.12*cos(a),.16),(1.15*cos(a),1.15*sin(a),-.30),(.55*cos(a)+.12*sin(a),.55*sin(a)-.12*cos(a),.16)],[(0,1,2,3)],mat('plf',(.16,.55,.22),.8),empty((.78,0,2.95),plm),solid=.03) for a in [i*2*pi/7 for i in range(7)]]; [ball((.78+.12*cos(a),.12*sin(a),2.80),.10,dwood,plm) for a in(0,2,4)]
ALL.append(B_); umb=empty(); cyl((0,0,1.1),.03,2.2,white,umb); um=[poly([(0,0,2.45),(1.05*cos(a),1.05*sin(a),2.0),(1.05*cos(b),1.05*sin(b),2.0)],[(0,1,2)],redm if i%2 else white,umb,solid=.02) for i,(a,b) in enumerate([(k*pi/5,(k+1)*pi/5) for k in range(10)])]; ALL.append(umb)
jm=mat('jel',(.96,.42,.78),.15,alpha=.80,emit=.30,bump=0); jt=mat('jlt',(.98,.62,.88),.3,emit=.35,bump=0)
class Jelly:
    def __init__(s,nt=7,L=5):
        s.root=empty(); s.bell=empty((0,0,0),s.root); ball((0,0,.10),(.34,.34,.27),jm,s.bell); torus((0,0,.0),.30,.065,jm,s.bell); [ball((.31*cos(a),.31*sin(a),-.03),.06,jt,s.bell) for a in [i*pi/5 for i in range(10)]]; s.eo=empty((0,0,0),s.bell); s.ex=empty((0,0,0),s.bell); s.T=[]
        for x in(-.11,.11): ball((x,-.305,.12),(.062,.035,.08),white,s.eo); ball((x,-.335,.11),(.030,.02,.042),dark,s.eo); [seg((x-.045,-.34,.12-.05*k),(x+.045,-.34,.12+.05*k),.012,dark,s.ex) for k in(-1,1)]
        for i in range(nt):
            a=i*2*pi/nt-pi/2+.2; p=empty((.20*cos(a),.20*sin(a),-.02),s.root); ch=[p]
            for j in range(L): seg((0,0,0),(0,0,-.15),.030-.004*j,jt,p); ball((0,0,-.15),.030-.004*j,jt,p); p=empty((0,0,-.15),p); ch.append(p)
            s.T.append((a,ch[:-1]))
        ALL.append(s.root)
    def at(s,t,p,k=1,r=(0,0,0),w=.25,dead=0,sp=5,flat=0,out=0):
        put3(s.root,p,r,k); show(s.eo,not dead); show(s.ex,dead); s.bell.scale=(1+.05*sin(t*sp),1+.05*sin(t*sp),(1-.07*sin(t*sp))*(1-.35*flat))
        for a,ch in s.T:
            for j,e in enumerate(ch): v=w*sin(t*sp-j*.9+a*2)+(out if j==0 else -.12*out); e.rotation_euler=(-v*sin(a)*-1,-v*cos(a),0)
J=Jelly(); J2=Jelly()
bk1=empty(); cyl((0,0,0),.17,.30,mat('bkt',(.15,.45,.90),.35,bump=0),bk1,r2=.21); cyl((0,0,.14),.19,.03,mat('wsea',(.10,.60,.75),.1,emit=.2,bump=0),bk1); torus((0,0,.17),.20,.018,white,bk1); bk2=empty(); cyl((0,0,0),.17,.30,mat('bky',(.95,.95,.97),.35,bump=0),bk2,r2=.21); cyl((0,0,.14),.19,.03,mat('wpee',(1,.85,.10),.1,emit=.4,bump=0),bk2); torus((0,0,.17),.20,.018,white,bk2); ball((0,-.20,0),(.07,.02,.09),mat('wpee',(0,0,0)),bk2)
NV=backdrop((.08,.40,.52),37); LEG=empty(); seg((-2.4,.05,1.18),(2.4,.05,1.02),.44,MATS['skin'],LEG); WEL=[ball((-.75+.17*i,-.36-.0*i,1.30+.07*sin(i*1.3)-.0057*i),(.075,.03,.045),mat('wlt',(.95,.20,.18),.5,emit=.25),LEG) for i in range(9)]
STR=empty(); SP=[(-.75+.17*i,-.44,1.30+.07*sin(i*1.3)-.0057*i) for i in range(9)]; [(seg(SP[i],SP[i+1],.035,jt,STR)) for i in range(8)]; CPS=[]; ND=[]
for i,(x,y,z) in enumerate(SP): ball((x,y-.03,z),(.060,.055,.075),mat('cps',(1,.80,.25),.3,emit=.35,bump=0),STR); [ball((x+s*.02,y-.082,z+.018),.010,dark,STR) for s in(-1,1)]; e=empty((x,y-.02,z),STR); cone((0,0,0),(0,0,.40),.034,.003,mat('ndl',(1,.30,.15),.4,emit=.8,bump=0),e); ND.append(e)
WA=pool(30,mat('wdrp',(.20,.65,.90),.05,emit=.25,alpha=.75,bump=0)); WB=pool(20,mat('wfr',(.80,.93,1),.05,emit=.35,alpha=.6,bump=0)); BT=empty(); cyl((0,0,0),.14,.42,mat('btl',(.75,.92,1),.05,alpha=.45,bump=0),BT); cyl((0,0,.27),.06,.14,white,BT); cyl((0,0,0),.143,.16,mat('btlb',(.95,.95,1),.5),BT)
TWZ=empty(); tw=[seg((0,0,0),(s*.05,0,.45),.028,steel,empty((0,0,0),TWZ)) for s in(-1,1)]; [seg((s*.05,0,.45),(0,0,1.0),.030,steel,TWZ) for s in(-1,1)]
GV=empty(); ball((0,0,0),(.17,.15,.16),MATS['skin'],GV); [seg((x,-.02,-.06),(x*1.2,-.04,-.26),.045,MATS['skin'],GV) for x in(-.11,-.037,.037,.11)]; seg((0,0,.10),(.20,.10,.9),.14,MATS['skin'],GV)
tb=tub(); tw2=box((0,0,.52),(1.72,.80,.06),mat('wtub',(.35,.75,.92),.08,emit=.1,bump=.3),None); ALL.append(tw2); clk=empty(); cyl((0,0,0),.42,.08,white,clk,rot=(pi/2,0,0)); torus((0,-.02,0),.42,.045,redm,clk,rot=(pi/2,0,0)); [box((.34*sin(i*pi/6),-.05,.34*cos(i*pi/6)),(.025,.02,.07),dark,clk,rot=(0,i*pi/6,0),bev=0) for i in range(12)]; hnd=empty((0,-.06,0),clk); seg((0,0,0),(0,0,.30),.018,dark,hnd); ball((0,-.06,0),.035,dark,clk); pie=empty((0,-.045,0),clk); [box((.13*sin(a),0,.13*cos(a)),(.03,.008,.27),mat('pie',(.35,.85,.40),.6,emit=.3,bump=0),pie,rot=(0,a,0),bev=0) for a in [i*pi/40 for i in range(41)]]
pokes=empty((.17,-.10,.15),kev.body); seg((0,0,0),(0,-.55,-.06),.018,wood,pokes); LW=[ball((.055*(i%2)-.02,-.115,-.16-.08*i),(.030,.02,.022),mat('wlt',(0,0,0)),you.legs) for i in range(0)]
ALL+=[bk1,bk2,LEG,STR,BT,TWZ,GV,clk,pokes]
def beach(t,u=0): sky((.42,.72,.95),.62); lights(540,170,240,kc=(1,.93,.80)); show(B_); FO[0].location.y=3.05-.25*sin(t*1.3); show(umb,u); umb.location=(-1.9,2.4,0); umb.rotation_euler=(0,-.12,0)
def s_sting(t,T):
    b=cue('sting',1); beach(t); hp=abs(sin(t*9)); who((-.36,-.35,.0),.12); you.pose(la=(0,1.9+.4*sin(t*18)),ra=(0,1.9-.4*sin(t*18)),wide=1.8,brow=.6,hop=.20*hp,head=(-.1,0,.2*sin(t*12)),lean=-.05); J.at(t,(-.20,-.68,.52+.20*hp),.80,(.15,.35+.1*sin(t*18),-.1),.35,sp=9,out=.15); who(None,0,(.66,-.75,0),-.35); kid(t,wide=1.1,head=(0,0,.25*sin(t*4)),hop=.04*abs(sin(t*6))); J2.at(t,(1.0,.3,.12),.75,(0,0,-.2),.1,flat=.3,out=1.1)
    cams(t,[(0,(.05,-5.2,1.5),(.03,-4.6,1.5),(.03,0,1.15),38,0)],.01)
def s_pee(t,T):
    b,c=cue('pee',1),cue('pee',2); beach(t); who((-.48,-.35,0),.45); you.pose(la=(.3,.6),ra=(1.55,.2),wide=1.5,brow=.45,head=(0,0,.45*sin(t*15))); J.at(t,(-.30,-.68,.50),.72,(.1,.35,-.1),.25,sp=7,out=.15); k=smooth(t/.35); bx_=1.5-.95*k; who(None,0,(bx_,-.65,0),-.9); kid(t,run=t*20 if k<1 else None,wide=1.2 if t<b else 1.6,head=(-.15,0,.2*sin(t*5))); put3(bk2,(bx_-.12,-.98,.34+.03*sin(t*8)),(0,-.12*(t>.5)*sin(t*6),0),.85)
    cams(t,[(0,(.05,-5.1,1.5),(.03,-4.7,1.5),(.03,0,1.17),38,0)],.01)
def leg(t): studio((.14,.50,.62)); show(NV); show(you.root,0); put3(LEG,(0,0,.22)); show(WEL[0],1)
def s_sea(t,T):
    b,c=cue('sea',1),cue('sea',2); leg(t); put3(STR,(0,0,.22)); fr=c+.55; sw=t<b
    if sw: k=smooth((t-.05)/.25); tip=smooth((t-.25)/.25); put3(bk1,(.0,-.35,2.35+.6*(1-k)),(0,-1.75*tip,0),1.5); stream(WA,t*1.3,(-.34,-.42,2.28),(-.05,-.05,-1.0),2.2,.12,.7,.12,t>.38,30)
    else: k=smooth((t-b)/.25); tip=smooth((t-b-.25)/.25); put3(BT,(.05,-.35,2.30+.6*(1-k)),(0,-2.2*tip,0),1.35); stream(WB,t*1.3,(-.38,-.45,2.05),(.12,-.05,-1.0),1.8,.07,.8,.10,t>b+.4,20)
    for i,e in enumerate(ND): on=t>fr+.05*i; e.scale=(1,1,max(.01,pop(t-fr-.05*i,.12)) if on else .01); show(e,on); e.rotation_euler=(.45,.55*sin(i*2.1),0)
    sh=.05*sin(t*50)*(0<t-fr<.6); LEG.location.z=.22+sh; STR.location.z=.22+sh; who(None,0,(.72,-1.0,0),.3); kid(t,wide=1.1 if t<fr else 1.9,head=(-.3,0,.2*sin(t*(5 if t<fr else 14))),hop=.12*abs(sin(t*12))*(0<t-fr<.6)); cams(t,[(0,(.05,-5.0,1.55),(.03,-4.6,1.55),(.03,0,1.30),38,0)],.02*sin(t*45)*(0<t-fr<.5))
def s_pick(t,T):
    b=cue('pick',1); leg(t); g=.45; u=smooth((t-g)/1.0); q=t-b; [show(e,0) for e in ND]
    put3(STR,(0,-.25*u,.22+.58*u),(0,-.18*u,0)); show(STR,t<b+.1 or 1); [show(e,0) for e in ND]; x0,y0,z0=SP[4]; k=smooth(t/.35)
    if t<b: put3(TWZ,(x0,y0-.14-.25*u,z0+.22+.58*u+1.0*(1-k)),(0,.15,0),.95); tw[0].parent.rotation_euler=(0,.11*(k<1),0)
    else: STR.location=(0,-.25,.80); put3(TWZ,(x0,y0-.39,z0+.80),(0,.15,0),.95)
    if t>=b: h=smooth(q/.3); put3(GV,(.85-.28*h,-.75,1.78+.5*(1-h)+.06*sin(t*30)*(q>.35)),(0,.5,0),.95)
    who(None,0,(.76,-1.05,0),.3); kid(t,wide=1.3,head=(-.3,0,.2*sin(t*6)),hop=.05*abs(sin(t*9))*(u>.9)); cams(t,[(0,(.05,-5.0,1.55),(.03,-4.6,1.55),(.03,0,1.30),38,0)],0)
def s_hot(t,T):
    b,c=cue('hot',1),cue('hot',2); beach(t,1); umb.location=(1.35,2.2,0); umb.rotation_euler=(0,.1,0); put3(tb,(-.05,-.2,0),(0,0,0),1.12); put3(tw2,(-.05,-.2,.06),(0,0,0),1.0); tw2.scale=(1.75,.80,.05); hot=t<c; who((-.45,-.12,.14),.15); you.pose(sit=.9,la=(0,1.3+(.25*sin(t*20) if hot else 0)),ra=(0,1.3-(.25*sin(t*20) if hot else 0)),wide=1.6 if hot else .25,brow=.45 if hot else -.25,head=(-.08+.06*sin(t*2.5)*(not hot),0,.12*sin(t*14)*hot))
    who(None,0,(.45,-.25,.38),-.1); kid(t,wide=1.2 if hot else .25,head=(0,0,.2*sin(t*3)),hop=.02*abs(sin(t*3))); stream(WP,t,(-.1,-.1,.75),(.1,.2,1.0),.55,.09,1.6,.75,1,22); put3(clk,(.72,.9,2.30),(0,0,0),1.0*pop(t-b-.1)+.01); show(clk,t>b); a=pi*smooth((t-b-.5)/1.6); hnd.rotation_euler=(0,a,0); [show(o,t>b and i*pi/40<=a) for i,o in enumerate(pie.children)]
    cams(t,[(0,(.05,-5.3,1.65),(.05,-4.9,1.6),(.05,0,1.22),38,0)],.01)
def s_dead(t,T):
    b=cue('dead',1); z=b+.95; q=t-z; beach(t); J2.at(t,(-.15,-.75,.10),1.15,(0,.10,0),.03,1,1,1,1.25); who((-.72,.45,0),.35); you.pose(la=(.1,.5),ra=(1.3,.6) if q<0 else (0,2.0),wide=1.1 if q<0 else 1.8,brow=-.3 if q<0 else .6,head=(.15,0,.3*sin(t*9)*(t<b))); show(pokes,q<.1); who(None,0,(.58,-.72,0) if q<0 else (.58+.25*min(1,q/.3),-.72,.7*max(0,sin(pi*min(1,q/.5)))),-1.25 if q<0 else -.3); pk=.10*max(0,sin(t*7)); pokes.location.y=-.10-pk
    if q<0: kid(t,wide=1.1,head=(.1,0,0))
    else: kid(t,wide=2.0,flap=1.3*abs(sin(t*22)),hop=.1*abs(sin(t*12)))
    starz_hit(t,q,(.15,-.85,.35)); cams(t,[(0,(.05,-4.9,1.5),(.03,-4.3,1.45),(.0,0,1.05),38,0)],.03*sin(t*50)*(0<q<.3))
XX=starz(8)
def starz_hit(t,q,p):
    for i,o in enumerate(XX):
        a=i*pi/4+.3; r=.12+.55*min(1,max(0,q)/.35); show(o,0<q<.55); o.location=(p[0]+r*cos(a),p[1]-.1,p[2]+r*sin(a)); o.scale=(.10*(1-max(0,q)/.6),)*3; o.rotation_euler=(0,a,0)
def s_end(t,T):
    b,c,d=[cue('end',i) for i in(1,2,3)]; z=d+1.0; q=t-z; beach(t,1); umb.location=(-1.7,2.6,0); m=t>=c-.05; who((-.52,-.50,0),.15 if t<b else .75); you.pose(**(dict(la=(0,2.1),ra=(0,2.1),hop=.10*abs(sin(t*11))) if t<b else dict(la=(.1,.4),ra=(1.2,.8)) if t<c else dict(la=(0,1.6),ra=(0,1.6)) if q<0 else dict(la=(0,2.2),ra=(0,2.2),hop=.08*abs(sin(t*13)))),wide=.95 if t<c else 1.8,brow=-.1 if t<c else .5,head=(.05*m,0,.1*sin(t*14)*(t>d)))
    f=max(0,q); up=1.5*f if f<.0 else 2.6*f-2.9*f*f; up=max(0,up); kx=.52+.25*min(f,.9); who(None,0,(kx,-.70,up),-.12+6*f*(q>0)*(up>0)); kid(t,wide=.9 if q<0 else 2.0,head=(-.05,.12*sin(t*3),0),flap=1.3*abs(sin(t*24))*(q>0)); op=t>=d-.1
    J.at(t,(kx-.0,-.72,up+.80),.66,(0,.12*sin(t*3),-.12+6*f*(q>0)*(up>0)),.14 if q<0 else .6,not op,6,.1,.18); starz_hit(t,q,(kx,-.95,.75)); J.ex.location=(0,0,0)
    cams(t,[(0,(.05,-5.4,1.5),(.05,-5.1,1.5),(.0,0,1.15),38,0),(c-.05,(.15,-4.7,1.4),(.15,-4.3,1.38),(.08,0,1.10),38,0)],.03*sin(t*50)*(0<q<.3))
_r=stage.reset
def reset2(): _r(); you.root.rotation_euler=(0,0,0); kev.root.rotation_euler=(0,0,0); tw[0].parent.rotation_euler=(0,0,0)
stage.reset=reset2
if __name__=='__main__': run(globals())
