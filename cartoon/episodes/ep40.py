"""Episode 40: house fire and smoke."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H,'..','kit')]
from home import *
cams=framed(.12)
R_=room((.86,.70,.50),(.52,.36,.26),seed=40,W=8); wi=window(); pc=picture(); sf=sofa((.35,.55,.50)); dr,pan=door((.62,.30,.20)); F_=field(seed=41); hs,hd=house((.97,.86,.62),(.30,.34,.44)); HALL=room((.66,.80,.78),(.60,.46,.34),seed=42,W=8); dr2,pan2=door((.62,.30,.20))
SL=pool(46,mat('slay',(.13,.12,.13),1,bump=.6)); q_=random.Random(3); SLP=[(q_.uniform(-2.6,2.6),q_.uniform(-.9,2.0),q_.uniform(-.15,.25),q_.uniform(.35,.62),q_.uniform(0,6)) for _ in SL]
def smoke(t,z,n=46,x0=0,k=1,y0=0):
    for o,(x,y,dz,r,f) in zip(SL[:n],SLP): show(o); o.location=(x0+x*k+.15*sin(t*.9+f),y+y0,z+dz+.05*sin(t*1.3+f)); o.scale=(r*1.25,r,r*.62); o.rotation_euler=(0,0,t*.2+f)
GO_=mat('glowr',(1,.35,.06),.6,emit=3.5,bump=0); GAP_=reg(box((0,-.06,.03),(.86,.05,.05),GO_,bev=0)); HOLE=reg(box((0,.03,1.02),(.86,.02,2.0),mat('hole',(.95,.30,.05),.8,emit=1.1,bump=0),bev=0))
CL=empty(); [ball((x,y,z),s,m,CL) for x,y,z,s,m in((-.32,0,.09,(.22,.15,.10),mat('c1',(.25,.50,.90),.95,bump=.6)),(-.02,-.03,.10,(.24,.16,.11),mat('c2',(.95,.45,.60),.95,bump=.6)),(.30,0,.09,(.20,.15,.10),mat('c3',(.35,.75,.45),.95,bump=.6)),(.12,-.05,.20,(.16,.12,.07),mat('c4',(.95,.80,.30),.95,bump=.6)))]
MST=empty((.17,-.10,.16),kev.body); seg((0,0,0),(0,-.62,.10),.014,wood,MST); MM=[cyl((0,-.50-.085*i,.08+.014*i),.045,.07,mat('mmw',(.99,.97,.94),.7),MST,rot=(pi/2-.15,0,0)) for i in range(2)]; guy=Pal((.90,.25,.18),(.20,.14,.10),(.72,.50,.36)); fh=empty((0,0,.16),guy.head); ball((0,0,.05),(.30,.30,.20),mat('fhel',(.95,.78,.10),.3,bump=0),fh); cyl((0,.03,.0),.37,.04,mat('fhel',(0,0,0)),fh); box((0,-.29,.10),(.14,.03,.16),redm,fh,bev=.02); [box((0,-.01,z),(.60,.50,.06),mat('fst',(.90,.95,.35),.4,emit=.4),guy.body if hasattr(guy,'body') else guy.root,bev=.02) for z in()]
tedd=None; sun=0; ALL+=[CL,MST,guy.root]
def red(t,k=1): f=.75+.25*sin(t*17)*sin(t*7.3); sky((.55,.30,.18),.30); lights(330,230*k*f,300*k*f,kc=(1,.66,.40))
def inroom(t,x=0): red(t); show(R_); put3(wi,(-1.05+x,2.18,1.75)); put3(pc,(.95+x,2.17,1.75))
def prone(t,x,y,rz=pi/2,z=.34,mv=1,**k): you.pose(**{**dict(la=(2.6+.45*sin(t*9)*mv,.15),ra=(2.6-.45*sin(t*9)*mv,.15),wide=1.3,brow=.35,head=(-.75,0,0)),**k}); you.root.location=(x,y,z+.02*abs(sin(t*9))*mv); you.z0=you.root.location.z; you.root.rotation_euler=(1.42,0,rz); you.legs.rotation_euler=(.25*sin(t*9)*mv,0,0)
def s_fire(t,T):
    inroom(t); put3(sf,(-.35,1.35,0)); flames(t,(1.15,1.2,0),.75,2.0,.34,.5,0); k=min(1,t/T); smoke(t,2.75-.55*k,46); who((-.42,-.30,0),.15); you.pose(la=(0,1.9+.4*sin(t*18)),ra=(0,1.9-.4*sin(t*18)),wide=1.8,brow=.6,head=(-.2*abs(sin(t*3)),0,.5*sin(t*7)),hop=.05*abs(sin(t*14))); who(None,0,(.52,-.80,0),-.15); show(MST); MST.rotation_euler=(-.1,0,.75); kid(t,wide=1.0,head=(0,0,.5*sin(t*3)),hop=.03*abs(sin(t*6)))
    cams(t,[(0,(.05,-5.4,1.5),(.05,-4.9,1.5),(.04,0,1.22),38,0)],.01*sin(t*9))
def s_low(t,T):
    b,c,d=[cue('low',i) for i in(1,2,3)]; inroom(t); flames(t,(1.9,1.6,0),.5,1.6,.30,.4,0); smoke(t,1.95-.25*smooth(t/1.5),46); k=smooth((t-.10)/.30); mv=t>d-.15; x=-.30+.35*max(0,t-d+.15)
    if t<.12: who((-.15,-.2,0),.4); you.pose(la=(.3,.6),ra=(.3,.6),wide=1.6,brow=.5)
    else: prone(t,min(x,.08),-.10,mv=mv); you.root.rotation_euler=(1.42*k,0,.4+(pi/2-.4)*k); you.root.location.z=.34*k
    x2=.62+.35*max(0,t-d+.15); who(None,0,(min(x2,.95)-1.45,-.95,0),.3 if t<d-.15 else .9); show(MST); MST.rotation_euler=(-.1,0,.75); kid(t,wide=1,run=t*16 if mv else None,head=(0,0,.15*sin(t*4)))
    cams(t,[(0,(.10,-5.0,1.25),(.12,-4.6,1.2),(.06,0,1.02),38,0)],0)
def s_door(t,T):
    b,c=cue('door',1),cue('door',2); inroom(t); lights(430,210,260,kc=(1,.72,.48)); show(wi,0); show(pc,0); put3(dr,(.35,2.1,0),(0,0,0),1.05); put3(GAP_,(.35,2.02,0)); gf=.8+.2*sin(t*19); GAP_.scale=(1,1,1+.6*gf); smoke(t,2.75,46); k=smooth((t-.1)/.3); ho=t>b-.03; stream(SM,t,(.1,1.95,.08),(.3,-.35,.8),.6,.06,2.0,.25,1,14)
    who((-.18,1.25,0),pi-.75); pu=k*(1-smooth((t-b-.15)/.15)); you.pose(la=(.2,.5) if t<b+.1 else (.3,1.6),ra=(.3+1.55*pu,.2) if t<b+.15 else (.3,1.6),wide=1.5,brow=.4,hop=.22*max(0,sin(pi*min(1,max(0,t-b-.1)/.35))),head=(0,0,-.5 if t<b else -.9+.0),lean=.05)
    if t>b+.15: you.root.rotation_euler.z=pi-.75-2.1*smooth((t-b-.15)/.25); you.pose(la=(0,1.6),ra=(0,1.6),wide=1.8,brow=.6,hop=.05*abs(sin(t*15)),head=(0,0,.35*sin(t*16)*(t>c)))
    who(None,0,(.70,.35,0),-.2); show(MST); MST.rotation_euler=(-.1,0,.75); kid(t,wide=1.1 if t<b else 1.5); cams(t,[(0,(.10,-4.3,1.5),(.12,-3.8,1.5),(.10,1,1.20),38,0)],0)
def s_shut(t,T):
    b,c=cue('shut',0,.35),cue('shut',2); sc=cue('shut',0,.45) if cue('shut',1)>9 else cue('shut',2)-.05; red(t,.5); sky((.55,.50,.45),.34); lights(470,150,200,kc=(1,.86,.68)); show(HALL); op=1-smooth((t-sc-.25)/.16); put3(dr2,(-.30,2.1,0),(0,0,0),1.05); pan2.rotation_euler.z=-1.5*op; ho=op>.02; put3(HOLE,(-.30,2.10,0),(0,0,0),1.0); show(HOLE,ho); flames(t,(-.30,2.0,0),.34,1.7,.26,.02,0) if ho else None; smoke(t,2.35,16,-.3,.45,1.1) if ho else None; put3(GAP_,(-.30,2.02,0)); show(GAP_,not ho)
    u=smooth((t-.1)/.9); who((-.30+.55*u,1.55-1.15*u,0),.25 if t<sc else pi+.75); 
    if t<sc: you.pose(la=(1.1*sin(t*16),.3),ra=(-1.1*sin(t*16),.3),wide=1.6,brow=.35,hop=.05*abs(sin(t*16)),lean=.12)
    else: q=t-sc; you.root.rotation_euler.z=.25+(pi+.45-.25)*smooth(q/.2)*(1-smooth((q-.8)/.3))+.0; you.pose(la=(.2,.5),ra=(1.7,.2) if q<.7 else (0,1.3),wide=1.3 if q<.7 else 1.0,brow=.1,lean=.12*(q<.45))
    who(None,0,(.72,-.45,0),-.25); show(MST); MST.rotation_euler=(-.1,0,.75); kid(t,wide=1.1,head=(0,0,.3*sin(t*4)),hop=.1*max(0,sin(pi*min(1,max(0,t-sc-.4)/.25)))); cams(t,[(0,(.05,-4.6,1.5),(.05,-4.1,1.5),(.03,1,1.18),38,0)],.02*sin(t*50)*(0<t-sc-.38<.2))
def s_stuck(t,T):
    b,c,d=[cue('stuck',i) for i in(1,2,3)]; red(t,.3); sky((.55,.62,.72),.36); lights(470,150,200,kc=(1,.86,.68)); show(R_); put3(dr,(-.72,2.1,0),(0,0,0),1.0); put3(GAP_,(-.72,2.02,0)); show(GAP_,t<c+.5); put3(wi,(.72,2.18,1.62),(0,0,0),1.1); stream(SM,t,(-.9,1.95,.06),(.35,-.3,.8),.6,.05,2.0,.25,t<c+.5,12); k=smooth((t-c-.25)/.25); put3(CL,(-.72,1.86+.0*k,.02+1.0*(1-k)),(0,0,0),1.15); show(CL,k>0)
    if t<d-.1: who((-.55,1.05,0),pi+.15); bd=smooth((t-c)/.2); you.pose(la=(1.6-.6*bd,.1),ra=(1.6-.6*bd,.1),wide=1.3,brow=.3,lean=.35*bd,head=(.2*bd,0,.1*sin(t*9)))
    else: who((.55,1.05,0),pi-.15); you.pose(la=(.2,2.4+.45*sin(t*14)),ra=(.2,2.4-.45*sin(t*14)),wide=1.5,brow=.3,hop=.08*abs(sin(t*12)))
    who(None,0,(.78 if t<d-.1 else -.35,-.05,0),-.3 if t<d-.1 else .5); show(MST); MST.rotation_euler=(-.1,0,.75); kid(t,wide=1.2,head=(-.1,0,.25*sin(t*6)),flap=.6*abs(sin(t*15))*(t>d)); cams(t,[(0,(.03,-4.5,1.5),(.03,-4.1,1.5),(.02,1,1.20),38,0)],0)
def burn(t,x=-.3,y=2.2,k=1.25): day(); show(F_); put3(hs,(x,y,0),(0,0,.08),k); hd.rotation_euler.z=-1.6; flames(t,(x+.1,y-.0,2.75*k/1.25),1.1,1.7,.42,.5,1); stream(FL2,t,(x-.5*k,y-1.25,.5),(.0,-.1,1),1.0,.16,.6,.18,1,14)
def s_never(t,T):
    b,c,d=[cue('never',i) for i in(1,2,3)]; burn(t); who((-.48,-.55,0),.1); you.pose(la=(0,1.55),ra=(0,1.55) if t<c else (.6,1.3),wide=1.3,brow=-.45,head=(0,0,.45*sin(t*11)*(t>c))); guy.at(-1.25+.0,.35,0,.35,1.1); show(guy.root,0); who(None,0,(.62,-.75,0),-.2); show(MST); MST.rotation_euler=(-.1,0,.75); kid(t,wide=1.0,head=(0,0,(.9 if t>d else .3)*sin(t*3))); cams(t,[(0,(.05,-6.2,1.5),(.05,-5.6,1.5),(.02,0,1.15),38,0)],0)
def s_end(t,T):
    b,c,d=[cue('end',i) for i in(1,2,3)]; z=d+1.35; q=t-z; burn(t,.55,2.6,1.15); m=t>=c-.05; stream(FL2,t*1.3,(.98,.30,.10),(.02,0,1),.95,.20,.35,.34,1,16); who((-.55,-.55,0),.1 if t<b else .2 if t<c else .9); guy.at(-1.05,.55,0,.25,1.12); guy.pose(la=.3,ra=2.3 if t<b else .5,hop=.05*abs(sin(t*9))*(t<b),mouth=1.2 if t<c else 2.2); show(guy.root,t<c)
    you.pose(**(dict(la=(0,2.1),ra=(0,2.1),hop=.08*abs(sin(t*11))) if t<b else dict(la=(.2,.5),ra=(2.2,-.3)) if t<c else dict(la=(0,1.5),ra=(0,1.5),hop=.05*abs(sin(t*14)))),wide=.95 if t<b else 1.3 if t<c else 1.8,brow=-.1 if t<b else .2 if t<c else .5,head=(0,0,0 if t<b else .7*sin(t*5) if t<c else .1*sin(t*13)))
    show(kev.root,1); who(None,0,(.62,-.45,0),2.3 if t<c else 1.9 if q<0 else -.5+.0); show(MST); MST.rotation_euler=(.25 if q<0 else -.1,0,0 if q<0 else -.5); f=q>0; kid(t,wide=1.1 if not f else 1.5,head=(-.1,0,-.0 if t<d else -.9 if q<0 else 0)); stream(FL,t*1.5,(.72,-1.06,.66),(0,0,.8),1.2,.06,.4,.02,f,6) if 0 else None
    for o in MM: o.data.materials[0]=MATS['mmw' if t<d else 'mmb']
    cams(t,[(0,(.05,-5.9,1.5),(.05,-5.5,1.5),(.0,0,1.15),38,0),(c-.05,(.12,-4.9,1.4),(.1,-4.3,1.35),(.06,0,1.08),38,0)],0)
mat('mmb',(.55,.32,.14),.7,emit=.1)
_r=stage.reset
def reset2(): _r(); you.root.rotation_euler=(0,0,0); hd.rotation_euler=(0,0,0); pan.rotation_euler=(0,0,0); [o.data.materials.__setitem__(0,MATS['mmw']) for o in MM]; GAP_.scale=(1,1,1); MST.rotation_euler=(0,0,0)
stage.reset=reset2
if __name__=='__main__': run(globals())
