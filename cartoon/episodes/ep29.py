"""Episode 29: elephant charge."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H,'..','kit')]
from home import *
cams=framed(.10)
F_=field(g=(.86,.72,.38),hill=(.74,.60,.34),trees=(),flowers=0,cl=6,seed=7); lf=mat('aca',(.42,.56,.24),.9,bump=.7,scale=7)
for x,y,k in((-4.2,9,1.0),(5.2,11,1.2),(-8,17,1.5),(8.5,18,1.4),(1.5,21,1.3)): cyl((x,y,1.3*k),.13*k,2.6*k,dwood,F_,r2=.09*k); [ball((x+dx*k,y,2.75*k+dz*k),(r*k,r*.8*k,.28*k),lf,F_) for dx,dz,r in((0,.1,1.2),(-.9,-.1,.8),(.95,-.05,.8))]
q_=random.Random(3); gm=mat('dgr',(.80,.64,.28),.9,bump=0); [cone((x,y,0),(x+q_.uniform(-.06,.06),y,q_.uniform(.15,.34)),.03,.004,gm,F_) for x,y in [(q_.uniform(-4,4),q_.uniform(-2,6)) for _ in range(70)]]
el=Ele(); bb=Ele((.62,.60,.66)); BK=.27
bao=empty(); bm=mat('bao',(.60,.44,.33),.9,bump=.8,scale=5); cyl((0,0,1.8),.62,3.8,bm,bao,r2=.50); [ball((.55*cos(a),.5*sin(a),.15),(.26,.26,.30),bm,bao) for a in [k*1.05 for k in range(6)]]; [ball((x,.2,z),(.9,.7,.42),lf,bao) for x,z in((-.9,3.9),(.9,4.0),(0,4.3))]
SW=[torus((0,0,0),.20,.026,mat('snd',(1,.97,.80),.4,emit=1.5,bump=0)) for _ in range(5)]; meg=empty(); cone((0,0,0),(0,-.34,0),.05,.17,redm,meg); torus((0,-.34,0),.17,.02,white,meg,rot=(pi/2,0,0)); rock=ball((0,0,.3),(.55,.45,.48),mat('rck',(.55,.50,.48),.9,bump=.8)); ALL+=[bao,*SW,meg,rock]
HIDE=reg(poly([(0,0,0)]*3,[(0,1,2)],gm)); star=starz(4)
def sun(k=1): sky((.62,.72,.84),.60); lights(560*k,180,300,kc=(1,.90,.70)); show(F_)
def baby(t,x,y,r,z=0,k=BK,**kw): bb.at(x,y,z,r,k); bb.pose(t*1.6,**{**dict(ears=.9,flap=.3,mad=-1,trunk=.18,sway=.5),**kw})
def waves(t,p,d=(0,-1,0),k=1,on=1):
    for i,o in enumerate(SW): u=(t*1.9+i/5)%1; show(o,on); o.location=(p[0]+d[0]*1.3*u,p[1]+d[1]*1.3*u,p[2]+d[2]*1.3*u); o.rotation_euler=(pi/2,0,math.atan2(d[0],-d[1])); s_=k*(.5+2.2*u); o.scale=(s_,s_,1-.8*u)
def s_run(t,T):
    b=cue('run',1); sun(); y=9.5-2.0*t; el.at(.45,y,0,pi/2+.06,1.0); el.pose(t,run=t*13,amp=.55,ears=1,flap=.25,trunk=.16,mad=1,hop=.07*abs(sin(t*6.5)),head=(0,.1*sin(t*13),0)); stream(PF,t*1.2,(.4,y+.6,.1),(.3,1.4,1.0),1.5,.50,1,1.0)
    who((-.52,-.40,0),.15); you.pose(la=(0,2.2+.3*sin(t*17)),ra=(0,2.2-.3*sin(t*17)),wide=1.75,brow=.6,hop=.05*abs(sin(t*13)),head=(0,0,.35*sin(t*7))); who(None,0,(.46,-.75,0),-.15); kid(t,hop=.05*abs(sin(t*9)),wide=1.4,head=(0,0,.5*sin(t*5))); baby(t,.86,-.25,.95)
    cams(t,[(0,(.0,-6.3,1.45),(.0,-5.9,1.4),(.0,0,1.28),38,0),(b,(.1,-5.5,1.3),(.1,-5.0,1.25),(.06,0,1.30),37,0)],.02*sin(t*3))
def s_still(t,T):
    b,c=cue('still',1),cue('still',2); sun()
    if t<c:
        el.at(.55,6.8-1.5*t,0,pi/2+.06,1.0); el.pose(t,run=t*13,ears=1,flap=.2,trunk=.16,hop=.06*abs(sin(t*6.5))); stream(PF,t*1.2,(.5,7.4-1.5*t,.1),(.3,1.4,1.0),1.5,.45,1,1.0); fz=smooth((t-.35)/.15); who((-.40,-.45,0),.10); you.pose(la=(0,2.2*(1-fz)+.1),ra=(0,2.2*(1-fz)+.1),wide=1.6,brow=.4,head=(0,0,.25*sin(t*3)*fz)); you.legs.rotation_euler=(.6*sin(t*16)*(1-fz),0,0)
        rr=t>b-.1; kx=.50+(1.6*max(0,t-b+.1) if t<b+.55 else 1.04-1.3*max(0,t-b-.55)) if rr else .50; kx=max(.50,kx); who(None,0,(kx,-.75,0),-.1 if not rr else 1.3 if t<b+.55 else -1.3); kid(t,run=t*20 if rr and kx>.5 else None,wide=1.6,flap=.9*abs(sin(t*17)) if rr and kx>.5 else 0)
        cams(t,[(0,(.05,-5.4,1.4),(.05,-5.0,1.35),(.06,0,1.16),38,0)],.01)
    else: q=t-c; el.at(.10,1.9,0,pi/2,1.0); el.pose(t,ears=.5+.5*sin(q*7),flap=.05,trunk=.08,mad=.6,head=(.08*sin(q*3),0,0)); who((-.85,-1.1,0),pi-.5); you.pose(la=(.1,.1),ra=(.1,.1)); who(None,0,(.78,-1.1,0),pi+.5); kid(t,head=(-.3,0,.2*sin(t*6))); cams(q,[(0,(.05,-5.9,1.5),(.05,-5.2,1.6),(.0,0,1.62),38,0)],0)
def s_bluff(t,T):
    b,c=cue('bluff',1),cue('bluff',2); sun(); el.at(.18,1.6,0,pi/2+.05,.95); el.pose(t,run=t*9 if t<b else None,amp=.25,ears=1.05,flap=.28,trunk=.10+.14*max(0,sin(t*6)),sway=.9,mad=.5,head=(.16*sin(t*9),-.12,0),hop=.04*abs(sin(t*9))); stream(PF,t*1.2,(.1,.9,.05),(1.2*sin(t*2),-.2,.6),1.4,.26,1,.8)
    f=1.1+.4*sin(t*7); who(None,0,(-.60,-.95,0),.3 if t<c else .1); kid(t,flap=f,wide=1.3,hop=.07*abs(sin(t*7)),head=(.0,.2*sin(t*9),0)); who((.72,-.75,0),-.35); you.pose(la=(.1,.2),ra=(.1,.2) if t<c else (0,1.5),wide=1.3 if t<b else 1.05,brow=.2 if t<b else -.2,head=(0,0,.3*smooth((t-b)/.25)))
    cams(t,[(0,(.0,-5.9,1.5),(.0,-5.5,1.5),(.03,0,1.42),38,0)],.01)
def s_real(t,T):
    b,c=cue('real',1),cue('real',2); sun(); k=smooth(t/.35); q=max(0,t-c+.1); y=3.2-2.1*min(q,1.1); el.at(.12,y,0,pi/2+.04,1.0); el.pose(t,run=t*16 if q>0 else None,ears=1-k,flap=.03,trunk=.06+.34*k,base=-.25,sway=.05,mad=1,head=(0,.22*k-.05*sin(t*16)*(q>0),0),hop=.08*abs(sin(t*8))*(q>0)); stream(PF,t*1.3,(.1,y+.8,.1),(.2,1.5,.9),1.6,.42,1,1.0,q>0)
    who((-.72,-1.15,0),pi-.45 if t<b+.25 else .25); you.pose(la=(.1,.3) if t<b else (0,2.1),ra=(.1,.3) if t<b else (0,2.1),wide=1.85,brow=.6,hop=.05*abs(sin(t*15))*(t>b)); who(None,0,(.68,-1.2,0),pi+.4 if t<b+.25 else -.25); panic(t) if t>b else kid(t,wide=1.5)
    cams(t,[(0,(.05,-6.0,1.5),(.05,-5.2,1.55),(.0,0,1.45),38,0)],.03*sin(t*21)*(q>0))
def s_tree(t,T):
    b,c,d=cue('tree',1),cue('tree',2),cue('tree',3); sun()
    if t<b: k=smooth(t/(b*.9)); el.at(4.2-1.3*k,2.6,0,.15,1.0); el.pose(t,run=t*15,ears=.1,trunk=.36,base=-.2,hop=.06*abs(sin(t*7))); show(bao); bao.location=(.35,1.2,0); x=1.0-1.45*k; who((x,-.2-.1*k,0),-1.25); you.pose(la=(1.1*sin(t*14),.3),ra=(-1.1*sin(t*14),.3),wide=1.6,brow=.4,hop=.06*abs(sin(t*14)),lean=.15); you.legs.rotation_euler=(.85*sin(t*14),0,0); who(None,0,(x-.55,-.7,0),-1.3); kid(t,run=t*22,flap=.8*abs(sin(t*18)),wide=1.6); baby(t,x+.55,-.75,0,run=t*17); cams(t,[(0,(.1,-6.0,1.4),(.0,-5.7,1.4),(.0,0,1.20),38,0)],.01)
    else:
        n=1 if t<c else 2 if t<d else 3; q=t-(b if n==1 else c if n==2 else d); pk=sin(q*5)
        if n==1: show(bao); bao.location=(.10,.1,0)
        elif n==2: put3(rock,(.16,-.1,.35),(0,0,.3),(.66,.5,.74))
        else: put3(car,(.1,-.05,0),(0,0,0),.82)
        el.at(1.45,1.5,0,.5,.92); el.pose(t,ears=.35,trunk=.20,base=.25,sway=.6,mad=1,head=(0,0,.3*pk)); who((-.78,-.35,0),1.1); you.pose(la=(1.2,.1),ra=(1.2,.1),wide=1.6,brow=.4,lean=.10,head=(0,0,-.3+.3*pk),sit=.25); who(None,0,(-1.08,-.95,0),.9); kid(t,wide=1.5,hop=.03*abs(sin(t*11)))
        cams(q,[(0,(.05,-5.7,1.45),(.05,-5.4,1.4),(.02,0,1.22),38,0)],.01)
def s_yell(t,T):
    b,c=cue('yell',1),cue('yell',2); sun(); k=smooth((t-c+.1)/.5); el.at(1.15+.55*k,2.4+.5*k,0,.95,.95); el.pose(t,run=-t*9 if k>0 else None,amp=.3,ears=.3+.75*k,flap=.05+.2*k,trunk=.25-.2*k,mad=1 if k<.3 else -1,head=(0,-.25*k,.15*sin(t*12)*k)); hh=.05*abs(sin(t*19))
    who((-.55,-.35,0),.85); you.pose(la=(2.1,-.45),ra=(2.1,-.45),wide=1.3,brow=-.6,lean=-.05+.22*abs(sin(t*6)),hop=hh,head=(-.1,0,0)); waves(t,(-.30,-.62,1.18),(.75,.45,.12),.9,t<c+.6); who(None,0,(.32,-1.0,0),pi*.60); kid(t,wide=1.5,hop=.04*abs(sin(t*17)),flap=.5,head=(-.15,0,0)); show(meg); meg.location=(.50,-.90,.55); meg.rotation_euler=(-.25,0,pi*.60)
    cams(t,[(0,(.0,-5.7,1.45),(.0,-5.2,1.4),(.05,0,1.24),38,0)],.015*sin(t*23))
def s_end(t,T):
    b,c,d=cue('end',2),cue('end',3),cue('end',4); sun(); Z=d+.75; q=t-Z; m=t>=c-.05; el.at(.28,2.15,0,pi/2+.03,.95); lf_=smooth(q/.45)
    if q<0: el.pose(t,ears=.8,flap=.12,trunk=.07+(.05 if m else 0),base=.25*m,sway=.25,mad=-.3 if t<b else .7,head=(0,0,.1*sin(t*3)))
    else: el.pose(t,ears=1,flap=.2,trunk=.10+.13*lf_,base=.30+.35*lf_,sway=.05,mad=.8,head=(0,-.12*lf_,.0))
    who((-.58,-.35,0),.1 if t<b else .75); you.pose(la=(.1,.5) if not m else (0,2.1),ra=(.1,.5) if t<b else (0,1.3) if not m else (1.5,.4),wide=1.0 if not m else 1.8,brow=.1 if not m else .5,lean=.12*(1-smooth(t/.3)),head=(0,0,.15),hop=.05*abs(sin(t*15))*m)
    if q<.05: who(None,0,(.55,-.80,0),-.15); kid(t,wide=1.0 if not m else 1.3,flap=.9,head=(0,0,.35*sin(t*4)) if not m else (.1,0,0)); baby(t,.66,-1.02,pi/2-.2,.03,.20,run=t*9,amp=.4,trunk=.25)
    else:
        bpy.context.view_layer.update(); p=el.tip.matrix_world.translation; r_=2.8+.25*sin(t*6); flo(kev,(p.x+.12*sin(t*6),p.y-.12,max(.45,p.z-.10)),(0,r_,-.1),.10); kev.pose(flap=1.3*abs(sin(t*21)),wide=1.9,head=(0,0,.3*sin(t*13)),run=t*19); baby(t,.62,-.60,pi/2+.3*sin(t*3),0,.34,hop=.10*abs(sin(t*8)),trunk=.35)
    cams(t,[(0,(.05,-5.9,1.5),(.05,-5.6,1.5),(.0,0,1.34),38,0),(c-.05,(.15,-5.4,1.35),(.1,-5.1,1.4),(.02,0,1.30),38,0)],.01)
car=make_car(); ALL.append(car)
_r=stage.reset
def reset2(): _r(); you.root.rotation_euler=(0,0,0); show(HIDE,0)
stage.reset=reset2
if __name__=='__main__': run(globals())
