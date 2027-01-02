"""Episode 42: car dies in the desert."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H,'..','kit')]
from dry import *
cams=framed(.12); CA=[cactus(1.0),cactus(.8),cactus(1.2)]
CAR,LI,OF=autom((.90,.78,.30),42); WG=panes(CAR); whl=wheel_(CAR); hood=empty((-.78,0,.80),CAR); box((-.36,0,.02),(.72,1.15,.05),mat('au42',(0,0,0)),hood,bev=.02); eng=box((-1.12,0,.80),(.55,.9,.06),dark,CAR,bev=.02); sg=shades(kev.head)
# swim ring with a duck head
DUK=empty((0,0,.12),kev.body); dm=mat('dukm',(1,.80,.10),.35,bump=0); torus((0,0,-.10),.27,.085,dm,DUK); ball((0,-.36,.10),(.10,.10,.10),dm,DUK); ball((0,-.46,.085),(.06,.05,.025),mat('dukb',(1,.45,.08),.4),DUK); [ball((x,-.43,.135),.020,dark,DUK) for x in(-.045,.045)]
BOT=empty(); cyl((0,0,0),.10,.34,mat('btw',(.55,.82,1),.04,alpha=.45,bump=0),BOT); wat=empty((0,0,-.16),BOT); cyl((0,0,.14),.088,.28,mat('btl2',(.20,.60,.95),.1,emit=.25,bump=0),wat); cyl((0,0,.20),.05,.08,mat('btc',(.15,.35,.85),.4),BOT)
CUS=box((0,0,.10),(.72,.55,.20),mat('cus',(.80,.28,.26),.9,bump=.5),bev=.07); HEATW=pool(12,mat('shim',(1,.50,.15),.6,emit=1.1,alpha=.5,bump=0)); SOS=empty(); stm=mat('stw',(.97,.95,.90),.9,bump=.5)
def strokes(x0,L): [ball((x0+x,y,.05),(.13,.13,.07),stm,SOS) for x,y in L]
for x0,c in((-1.45,'S'),(0,'O'),(1.45,'S')):
    L=[(.45*cos(a),.60*sin(a)) for a in [i*2*pi/14 for i in range(14)]] if c=='O' else [(.40,.50),(.15,.62),(-.15,.62),(-.40,.48),(-.38,.22),(-.15,.06),(.15,-.06),(.38,-.22),(.40,-.48),(.15,-.62),(-.15,-.62),(-.40,-.50)]
    strokes(x0,L)
MIRR=empty((0,-.12,-.42),you.arms[1]); cyl((0,0,0),.16,.03,mat('mirg',(.85,.95,1),.02,emit=1.2,bump=0),MIRR,rot=(pi/2,0,0)); torus((0,-.0,0),.16,.025,brass,MIRR,rot=(pi/2,0,0)); BEAM=cone((0,0,0),(0,0,1),.05,.5,mat('mbm',(1,.97,.75),1,emit=1.6,alpha=.28,bump=0)); XX=starz(6)
HEL=empty(); hm=mat('helm',(.90,.20,.16),.3,bump=0); ball((0,0,0),(.75,.42,.45),hm,HEL); ball((-.42,-.05,.02),(.42,.38,.34),mat('helg',(.55,.80,.95),.05,emit=.15,bump=0),HEL); seg((.5,0,.08),(1.75,0,.25),.085,hm,HEL); box((1.75,0,.42),(.22,.05,.45),hm,HEL,bev=.03); [seg((-.6,y,-.56),(.55,y,-.56),.03,steel,HEL) for y in(-.3,.3)]; [seg((x,y*.7,-.3),(x,y,-.56),.02,steel,HEL) for x in(-.3,.3) for y in(-.3,.3)]; cyl((0,0,.50),.04,.18,steel,HEL); rot_=empty((0,0,.60),HEL); [box((0,0,0),(3.0,.12,.02),dark,rot_,rot=(0,0,a),bev=0) for a in(0,pi/2)]; cross_=[box((.12,-.43,.0),(.28,.02,.09),white,HEL,bev=0),box((.12,-.43,.0),(.09,.02,.28),white,HEL,bev=0)]
POOL=empty(); pm=mat('plr',(.25,.62,.95),.4,bump=0); [torus((0,0,z),.72,.10,m,POOL) for z,m in((.10,pm),(.27,mat('plr2',(1,.55,.70),.4,bump=0)))]; cyl((0,0,.20),.68,.16,mat('plw_',(.30,.80,.95),.05,emit=.2,bump=.4),POOL); umb=empty(); cyl((0,0,1.0),.03,2.0,white,umb); [poly([(0,0,2.2),(.85*cos(a),.85*sin(a),1.85),(.85*cos(b),.85*sin(b),1.85)],[(0,1,2)],redm if i%2 else white,umb,solid=.02) for i,(a,b) in enumerate([(k*pi/5,(k+1)*pi/5) for k in range(10)])]; DRK=empty(); cyl((0,0,0),.07,.16,mat('drk',(1,.60,.20),.1,emit=.3,bump=0),DRK,r2=.09); seg((.0,0,.05),(.06,0,.24),.012,redm,DRK)
SHD=box((.05,-.28,.022),(2.7,1.15,.012),mat('shdw',(.03,.03,.06),1,alpha=.55,bump=0),bev=0); ALL+=[SHD,sg,DUK,BOT,CUS,SOS,MIRR,BEAM,HEL,POOL,umb,DRK]; KS0=tuple(kev.root.scale)
def des(t,sun=(1.9,11,6.9)): desert(t,0,0); lights(600,170,230,kc=(1,.88,.68)); sunny(t,sun); put3(CA[0],(-2.3,3.2,0)); put3(CA[2],(2.9,4.2,0))
def car(t,p,rz=0,open_=0,k=1): put3(CAR,p,(0,0,rz),k); show(LI,0); hood.rotation_euler.y=1.05*open_
def duck(t,x,y,rz=0,z=0,**k): who(None,0,(x,y,z),rz); show(DUK); show(sg); kid(t,**{**dict(wide=1,head=(0,0,.25*sin(t*3)),hop=.03*abs(sin(t*6))),**k})
def s_lost(t,T):
    b=cue('lost',1,.45); des(t); car(t,(.45,.75,0),0,smooth((t-.05)/.2)); stream(SM,t,(-.62,.6,1.0),(-.1,-.1,1.2),1.1,.10,2.2,.2,1,20); who((-.62,-.60,0),.25); you.pose(la=(0,1.9+.35*sin(t*16)),ra=(0,1.9-.35*sin(t*16)),wide=1.7,brow=.55,head=(0,0,.5*sin(t*6)),hop=.06*abs(sin(t*13))); duck(t,.55,-.90,-.1); cams(t,[(0,(.05,-6.1,1.7),(.05,-5.5,1.65),(.03,0,1.25),38,0)],0)
def s_stay(t,T):
    b,c=cue('stay',1),cue('stay',2)
    if t<c-.05: des(t); car(t,(.55,.75,0),0,1); k=smooth((t-.1)/.35); u=.35*min(t,.45); who((-.55-u*(1-k)*1.0,-.55,0),-1.3 if t<b-.15 else .9); you.pose(la=(.2,.5) if t<b else (1.3,.6),ra=(.2,.5) if t<b else (1.4,.4),wide=1.2,brow=.1,head=(0,0,.45*sin(t*13)*(t<b))); duck(t,.55,-.90,-.3); cams(t,[(0,(.05,-6.0,1.7),(.05,-5.6,1.65),(.03,0,1.25),38,0)],0)
    else: q=t-c+.05; des(t,(9,30,20)); car(t,(1.0,2.2,0),.25,1,1); who((-1.35,.0,0),.3); you.root.scale=(.62,)*3; you.pose(la=(0,2.3+.3*sin(t*15)),ra=(0,2.3-.3*sin(t*15)),wide=1.4); duck(t,-.65,-.2,.2); kev.root.scale=tuple(x*.62 for x in KS0); put3(HEL,(1.4-.5*q,1.0,4.3),(0,.12,.15),.8); rot_.rotation_euler.z=t*26; cams(q,[(0,(.2,-5.6,8.6),(.2,-5.2,8.3),(.1,1.3,1.5),38,0)],0)
def s_shade(t,T):
    b,c,d=[cue('shade',i) for i in(1,2,3)] if 'z' in '' else (cue('shade',1),cue('shade',2),cue('shade',2)); des(t); lights(520,170,230,kc=(1,.88,.68)); car(t,(.10,.75,0),0,1); show(SHD); hot=c<=t; k=smooth((t-b+.15)/.3); jump=hot*(1-smooth((t-c-.9)/.3)); oncus=t>=c+1.0
    for i,o in enumerate(HEATW): u=(t*.7+i/12)%1; put3(o,(-1.5+.27*i,-1.05-.2*(i%2),.05+.7*u),(0,0,0),.055*sin(pi*u)+.001); show(o,hot)
    put3(CUS,(-.30,-.20,0),(0,0,0),1.1*pop(t-c-.95)+.01); show(CUS,oncus); 
    if not hot: who((-.30,-.20-.0,-.02),.15); you.pose(sit=.9*k,la=(.5*k,.5),ra=(.5*k,.5),wide=1.3-.3*k,brow=.3-.3*k,head=(-.1*k,0,.1*sin(t*3))); you.root.location.z=-.12*k; sweat(t,(-.3,-.5,1.3),.34,7)
    elif not oncus: q=t-c; who((-.30,-.20,0),.1); you.pose(la=(0,1.9),ra=(0,1.9),wide=1.8,brow=.6,hop=.38*abs(sin(q*9)),head=(-.1,0,.1*sin(t*20)))
    else: who((-.30,-.25,.10),.1); you.pose(sit=.9,la=(.5,.5),ra=(.5,.5),wide=.8,brow=-.1,head=(-.1,0,.15*sin(t*3)))
    duck(t,.62,-.95,-.25,wide=1 if not hot else 1.4,hop=.03 if not hot else .10*abs(sin(t*12))*(not oncus)); cams(t,[(0,(.05,-5.7,1.6),(.05,-5.2,1.55),(.03,0,1.15),38,0)],0)
def s_shirt(t,T):
    b=cue('shirt',1); des(t,(-1.5,8,5.6)); k=pop(t-b); who((-.30,-.35,0),.05); you.pose(la=(1.75,-.45),ra=(1.75,-.45),wide=1.1,brow=-.1,head=(0,0,.35*sin(t*11)*(t<b))); 
    for i,o in enumerate(HEATW): u=(t*.8+i/12)%1; a=i*2.4; put3(o,(-1.05+.62*u+.1*sin(a),-.5,2.35-.9*u+.5*sin(a)*.5),(0,0,0),.05*sin(pi*u)+.001); show(o,t>b)
    duck(t,.62,-.85,-.2,head=(-.05,0,.2*sin(t*4))); show(DUK); sweat(t,(.62,-1.1,.80),.24,8,.026) if t>b else None; cams(t,[(0,(.05,-5.1,1.5),(.05,-4.6,1.5),(.03,0,1.20),38,0)],0)
def s_water(t,T):
    b,c,d=cue('water',1),cue('water',2),cue('water',3) if 0 else cue('water',3); des(t); car(t,(.9,2.2,0),.15,1); dr=smooth((t-b+.1)/.2); wat.scale=(1,1,max(.05,1-.55*max(0,min(1,(t-b-.2)/1.3)))); who((-.35,-.45,0),.15); you.pose(la=(.2,.6),ra=(.9+1.35*dr,.15-.45*dr),wide=1.2 if t<b else .5,brow=.2-.4*dr,head=(-.35*dr,0,.0),hop=.03*abs(sin(t*9))*dr); hx,hz=-.14,1.12; put3(BOT,(.02-.10*dr,-.86,1.00+.42*dr),(.0,-1.95*dr,0),1.0)
    duck(t,.60,-.85,-.35,wide=1.3,head=(-.15,0,-.1+.1*sin(t*4))); cams(t,[(0,(.05,-5.0,1.55),(.03,-4.5,1.55),(.03,0,1.24),38,0)],0)
def s_sign(t,T):
    b,c=cue('sign',1),cue('sign',2)
    if t<b-.05:
        des(t,(9,30,20)); put3(SOS,(0,.0,0),(0,0,0),1.0); [show(o,t>.15+.022*i) for i,o in enumerate(SOS.children)]; car(t,(.9,2.9,0),.2,0,.9); who((-1.35,1.9,0),.5); you.root.scale=(.8,)*3; you.pose(la=(0,2.1),ra=(0,2.1),wide=1.1,hop=.08*abs(sin(t*10))); duck(t,-.5,1.7,.1); cams(t,[(0,(.05,-5.3,6.4),(.05,-5.0,6.2),(.0,.9,.85),38,0)],0)
    else:
        q=t-b+.05; des(t); car(t,(.75,.95,0),0,smooth(q/.35)); m=t>=c-.05; who((-.55,-.55,0),.1); you.pose(la=(.2,.5) if m else (1.4,.3),ra=(.3,2.55+.10*sin(t*9)) if m else (1.5,.3),wide=1.2,brow=.1,head=(-.25*m,0,.15)); show(MIRR,m); ft=m and sin(t*16)>-.3; p=(-.10,-.75,2.30); BEAM.location=p; BEAM.rotation_euler=(.1,.35+.1*sin(t*3),0); BEAM.scale=(.5,.5,1.9); show(BEAM,ft); duck(t,.60,-.95,-.2,head=(-.25*m,0,.2*sin(t*4))); cams(q,[(0,(.05,-5.9,1.7),(.05,-5.5,1.7),(.03,0,1.30),38,0)],0)
def s_end(t,T):
    b,c,d=cue('end',1),cue('end',2),cue('end',3); e=cue('end',3); rev=t>=e-.08; q=t-e+.08; des(t,(-2.2,11,6.9)); car(t,(-1.9,3.0,0),.3,1)
    if not rev: put3(HEL,(1.5-.45*min(t,2.4),2.6,2.95-.15*t+.06*sin(t*3)),(0,.06*sin(t*2),.2),.85); rot_.rotation_euler.z=t*26; who((-.45,-.45,0),.15 if t<c else .1); you.pose(la=(0,2.2+.3*sin(t*13)) if t<c else (.2,.5),ra=(0,2.2-.3*sin(t*13)) if t<c else (1.7,-.25),wide=1.0,brow=-.15 if t<c else .1,hop=.12*abs(sin(t*11))*(t<c),head=(-.2*(t<c),0,.1)); (put3(BOT,(-.20,-1.02,1.18),(0,0,.0),.95),setattr(wat,'scale',(1,1,.06))) if t>c else None; show(kev.root,0); show(DUK,0); cams(t,[(0,(.05,-5.8,1.6),(.05,-5.4,1.6),(.0,0,1.25),38,0)],.01)
    else:
        put3(POOL,(.55,-.35,0),(0,0,0),.92); put3(umb,(1.15,.45,0),(0,-.15,0),1.0); duck(t,.55,-.40,-.12,.16,head=(-.12,.10*sin(t*3),.1*sin(t*2)),hop=.02*abs(sin(t*4)),flap=.1); put3(DRK,(.20,-.95,.62+.02*sin(t*4)),(0,-.1,0),1.15); who((-.62,-.35,0),.95); you.pose(la=(0,1.5),ra=(0,1.6),wide=1.9,brow=.6,head=(.1,0,.12*sin(t*14)),hop=.05*abs(sin(t*14)),lean=0); put3(BOT,arc((-.20,-.9,1.1),(-.15,-1.1,.10),min(1,q/.45),.15),(0,min(1,q/.45)*1.57,0),.95); wat.scale=(1,1,.06); stream(SWT,t,(.55,-.75,.35),(0,-.2,1),.8,.03,.6,.5,sin(t*3)>0,10); cams(q,[(0,(.05,-5.0,1.6),(.05,-4.4,1.5),(.02,0,1.05),38,0)],0)
_r=stage.reset
def reset2(): _r(); you.root.rotation_euler=(0,0,0); you.root.scale=(1,1,1); kev.root.scale=KS0; kev.root.rotation_euler=(0,0,0); hood.rotation_euler=(0,0,0); wat.scale=(1,1,1)
stage.reset=reset2
if __name__=='__main__': run(globals())
