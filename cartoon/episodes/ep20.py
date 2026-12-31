"""Episode 20: car stuck on the train tracks. Rails run along X, road along Y. Train comes from +X, nose to -X."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H,'..','kit')]
from stage import *; from extras import *
rg=random.Random(20); G=empty(); cyl((0,6,-.56),60,1,mat('fld',(.72,.68,.36),.95,bump=.6,scale=5),G,bev=0,v=64); rd_=mat('road',(.22,.23,.27),.9,bump=.3,scale=14)
box((0,5,-.045),(2.9,40,.04),rd_,G,bev=0); [box((0,-9+1.6*i,-.02),(.10,.8,.012),trim,G,bev=0) for i in range(22) if not 4.6<i<6.7]; bal=mat('bal',(.55,.50,.46),1,bump=1,scale=16)
for s_ in(-1,1): box((s_*31.45,0,-.03),(60,2.2,.12),bal,G,bev=.02)
sl=[box((-20+.55*i,0,.05),(.20,1.7,.08),dwood,G,bev=0) for i in range(110) if abs(-20+.55*i)>1.5]; [box((10,y,.10),(110,.07,.12),steel,G,bev=0) for y in(-.55,.55)]; [box((0,y,-.0),(2.9,w_,.12),mat('plk',(.40,.34,.30),.9),G,bev=0) for y,w_ in((0,.86),(-.95,.55),(.95,.55))]
[ball((-32+8*i,42,-2),(8,4,5+2.4*sin(i*2)),mat('mnh',(.80,.50,.36),.9,bump=.5,scale=2),G) for i in range(10)]; [setattr(bigtree((x,y,0),k),'parent',G) for x,y,k in((-5.5,9,1),(5.6,11,1.2),(-11,13,1.2),(12,8,1.0),(2.8,16,1.2))]
[ball((x,y,.1),(.35,.3,.22),mat('bsh',(.45,.55,.25),.95,bump=.8,scale=9),G) for x,y in((-3.4,3,),(3.6,3.6),(-6,5),(6.8,4.4),(-2.6,6),(4.9,-2.0),(-4.6,-1.9))]; cl=[ball((-24+8*i,44,14+3*sin(i*3)),(3,1.4,1.2),mat('cld',(1,1,1),.9,emit=.35,bump=0),G) for i in range(7)]
def mkpost(x,y,f=1):
    e=empty((x,y,0),G); cyl((0,0,1.2),.06,2.4,steel,e); [box((0,-.08,2.25),(1.15,.05,.17),white,e,rot=(0,s*pi/4,0),bev=.01) for s in(-1,1)]; [box((s*.25,-.115,2.25-.25*0),(.0+.12,.01,.10),redm,e,rot=(0,s*0,0),bev=0) for s in()]; box((0,-.04,1.62),(.74,.05,.14),dark,e); L=[ball((s*.26,-.10,1.62),(.11,.05,.11),mat('rl%d'%s,(.9,.08,.06),.3,emit=1,bump=0),e) for s in(-1,1)]
    p=box((0,-.09,1.05),(.62,.04,.44),mat('blu',(.08,.28,.80),.4),e,bev=.02); [box((0,-.115,1.17-.11*i),((.46,.38,.42)[i],.01,.045),white,e,bev=0) for i in range(3)]; return e,L
pA,LA=mkpost(-1.85,-1.75); pB,LB=mkpost(1.85,1.75); 
def mkgate(x,y,d):
    e=empty((x,y,.95)); a=empty((0,0,0),e); [box((d*(.25+.36*i),0,0),(.36,.06,.11),(redm if i%2 else white),a,bev=.01) for i in range(8)]; box((0,0,-.45),(.26,.3,1.0),steel,e); return e,a
g1,a1=mkgate(-1.75,-2.05,1); g2,a2=mkgate(1.75,2.05,-1); snap=[box((0,0,0),(.36,.06,.11),(redm if i%2 else white),bev=.01) for i in range(5)]
car=make_car(); capm=mat('cap',(.12,.22,.50),.8); cap=empty((0,-.0,.26),kev.head); cyl((0,.01,.05),.135,.11,capm,cap,r2=.155); ball((0,-.12,.0),(.10,.09,.018),dark,cap); ball((0,-.135,.06),.028,brass,cap)
# train
TR=empty(); tm=mat('trn',(.86,.20,.16),.3,bump=0); ty=mat('trny',(1,.78,.18),.35,bump=0); tg=mat('trng',(.30,.33,.40),.5); eng=empty((0,0,0),TR)
box((2.6,0,1.35),(4.8,1.75,1.7),tm,eng,bev=.12); box((-.15,0,.95),(1.4,1.6,.95),tm,eng,bev=.25); box((.95,0,2.25),(1.5,1.7,1.0),tm,eng,bev=.12); box((.95,0,2.80),(1.7,1.85,.14),tg,eng,bev=.05); box((2.0,-.89,.90),(5.8,.03,.22),ty,eng,bev=0); box((-.86,0,.95),(.05,1.3,.22),ty,eng,bev=0)
gls=mat('tgl',(.10,.16,.24),.08,bump=0); cabw=box((.17,0,2.32),(.06,1.45,.58),gls,eng,bev=.02); swin=box((.95,-.86,2.32),(.85,.05,.60),gls,eng,bev=.02)
[ball((-.90,y,1.28),(.07,.14,.14),mat('hl_',(1,.95,.70),.3,emit=9,bump=0),eng) for y in(-.45,.45)]; box((-.80,0,.38),(.30,1.7,.40),tg,eng,bev=.06); poly([(-1.35,0,.12),(-.7,-.85,.12),(-.7,.85,.12),(-.75,-.8,.55),(-.75,.8,.55)],[(0,1,3),(0,3,4),(0,4,2)],tg,eng,solid=.03); cyl((3.4,0,2.35),.18,.35,tg,eng); wh=[cyl((x,y,.32),.30,.12,dark,eng,rot=(pi/2,0,0)) for x in(.2,.95,3.6,4.35) for y in(-.62,.62)]; [cyl((x,-.70,.32),.14,.05,trim,eng,rot=(pi/2,0,0)) for x in(.2,.95,3.6,4.35)]
for k in range(3):
    w_=empty((7.4+4.9*k,0,0),TR); box((0,0,1.35),(4.4,1.7,1.75),mat('wag%d'%k,((.20,.50,.62),(.90,.58,.22),(.35,.56,.36))[k],.5,bump=.1),w_,bev=.06); [box((-1.8+.6*i,-.87,1.35),(.06,.03,1.5),tg,w_,bev=0) for i in range(7)]; box((-2.45,0,.6),(.5,.2,.15),tg,w_); [cyl((x,y,.32),.30,.12,dark,w_,rot=(pi/2,0,0)) for x in(-1.5,-.8,.8,1.5) for y in(-.62,.62)]
drv=empty((.95,-.93,2.30),eng); box((0,0,0),(.95,.04,.70),ty,drv,bev=.03); box((0,-.02,0),(.83,.03,.58),mat('inn',(1,.90,.62),.6,emit=.35,bump=0),drv,bev=0)
box((0,-.24,-.42),(1.1,.50,.12),ty,drv,bev=.03); spark=[ball((0,0,0),.03,mat('spk',(1,.75,.25),.4,emit=7,bump=0)) for _ in range(34)]; smk=[ball((0,0,0),.1,mat('smk',(.72,.72,.76),1,alpha=.55,bump=0)) for _ in range(12)]; notes=[]
for i in range(4): e=empty(); m=mat('nte',(1,.85,.15),.4,emit=.5,bump=0); ball((0,0,0),(.085,.04,.065),m,e,rot=(0,-.4,0)); box((.07,0,.17),(.025,.03,.34),m,e,bev=0); box((.14,0,.31),(.15,.03,.05),m,e,rot=(0,.4,0),bev=0); notes.append(e)
arrw=poly([(-.16,0,-.62),(.16,0,-.62),(.16,0,-.05),(.42,0,-.05),(0,0,.42),(-.42,0,-.05),(-.16,0,-.05)],[(0,1,2,3,4,5,6)],mat('arr',(1,.62,.05),.5,emit=.15,bump=0),solid=.05)
bitsc=[box((0,0,0),(.22,.12,.16),(MATS['carm'],dark,steel)[i%3],bev=.02) for i in range(12)]; phone=empty(); box((0,0,0),(.17,.03,.30),dark,phone); box((0,-.018,0),(.14,.01,.26),mat('scr',(.3,.8,.45),.4,emit=1.3,bump=0),phone,bev=0)
ALL+=[G,g1,g2,*snap,car,cap,TR,*spark,*smk,*notes,arrw,*bitsc,phone]
def day(): sky((.58,.74,.98),.8); lights(500,190,230,kc=(1,.92,.76)); show(G)
def flash(t): 
    for k,L in enumerate((LA,LB)): 
        for i,s in enumerate((-1,1)): D.materials['rl%d'%s].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=9 if (int(t*3.4)%2==i) else .3
def gates(u=0,v=None): show(g1); show(g2); a1.rotation_euler=(0,-1.35*(1-u),0); a2.rotation_euler=(0,1.35*(1-(u if v is None else v)),0)
def carat(x=0,y=0,r=pi/2,z=.05,k=1): show(car); car.location=(x,y,z); car.rotation_euler=(0,0,r); car.scale=(k,)*3
def smoke(t,x,y,z,s=1,n=12):
    for i,o in enumerate(smk[:n]): u=(t*.8+i/n)%1; show(o); o.location=(x+.18*sin(i*2.3+u*3)*s,y,z+1.2*u*s); o.scale=((.07+.20*u)*s,)*3
def train(x): show(TR); show(drv,0); TR.location=(x,0,.12)
def runp(t,sp=20): you.pose(la=(1.4*sin(t*sp),.1),ra=(-1.4*sin(t*sp),.1),lean=.28,hop=.13*abs(sin(t*sp)),wide=1.55,brow=.5); you.legs.rotation_euler=(.65*sin(t*sp),0,0)
def seat(t): you.root.scale=(.62,)*3; you.root.location=(-.30,-.02,.42); you.z0=.42; you.root.rotation_euler=(0,0,0); kev.root.scale=(.80,)*3; who(None,0,(.27,-.05,.60),0); show(cap)
def s_stall(t,T):
    b=cue('stall',1); day(); flash(t); gates(smooth((t-b)/.5)); q=t-.35; carat(0,0 if q>0 else 2.2*(-q/.35)**1.0,pi/2,.05+.03*abs(sin(t*40))*(q<.2)); seat(t); 
    dy=car.location.y; you.root.location.y+=dy; kev.root.location.y+=dy
    if t<b: you.pose(sit=1,la=(1.1,-.2),ra=(1.1,.2),wide=1.1+.3*(q>0),head=(.1*max(0,sin(q*9))*(q>0),0,0)); kid(t,hop=0)
    else: you.pose(sit=1,la=(1.1+.2*sin(t*20),-.2),ra=(1.1-.2*sin(t*20),.2),wide=1.7,brow=.6,head=(0,0,.7*sin(t*5))); panic(t,hop=0)
    if q>0: smoke(t,0,-1.15,.72,.8)
    if t>b: train(26-3.0*(t-b))
    cams(t,[(0,(.05,-6.6,2.1),(.05,-6.2,2.0),(.05,0,.85),42,0),(b,(-1.3,-6.4,2.1),(-1.6,-6.0,2.0),(.35,0,.95),40,0)])
def s_out(t,T):
    b,c=cue('out',1),cue('out',2,.42); day(); flash(t); gates(1); carat(0,0); smoke(t,0,-1.15,.72,.7); train(22-2.4*t); show(cap)
    if t<c: u=min(1,t/.7); y=-1.55*u; who((-.62-.05*u,-1.0-.5*u,.0),.15); you.z0=.5*max(0,sin(u*pi)); runp(t); u2=min(1,max(0,t-.12)/.7); who(None,0,(.70,-.9-.75*u2,.45*max(0,sin(u2*pi))),-.1); panic(t,hop=.04)
    else: k=sin(t*22); who((-.05,-1.95,0),pi); you.pose(la=(1.5,-.05),ra=(1.5,.05),lean=.45+.05*k,wide=1.2,blink=True,brow=-.5,head=(-.2,0,0)); you.legs.rotation_euler=(.5*sin(t*12),0,0); who(None,0,(.85,-1.9,0),.6); kid(t)
    cams(t,[(0,(.05,-7.0,2.0),(.05,-6.6,1.9),(.05,0,.90),42,0),(c,(.9,-6.6,2.0),(.9,-6.2,1.9),(.15,-.5,.90),42,0)])
def s_stop(t,T):
    b,c=cue('stop',1),cue('stop',1,.5); day(); flash(t); show(you.root,0); show(kev.root,0); G.location=(-9+7.5*t-.9*t*t,0,0); [setattr(p,'location',(p.location.x,p.location.y,-20)) for p in(pA,pB)]
    train(-1.35+.05*sin(t*31)); TR.location.z=.12+.025*abs(sin(t*37)); eng.rotation_euler=(0,.012*sin(t*23),0)
    if t>b-.05:
        for i,o in enumerate(spark): u=(t*2.6+i/34)%1; w=(.2,.95,3.6,4.35)[i%4]; show(o); o.location=(-1.35+w+.25+1.5*u,-.85-.15*(i%3),.12+.9*u*(.3+.2*(i%4))-.8*u*u); o.scale=(.045*(1-u)+.008,)*3
        smoke(t*1.4,.2,-1.0,.15,.9)
    cams(t,[(0,(-3.4,-5.4,1.5),(-3.1,-5.0,1.4),(-1.0,0,1.35),40,0),(b,(-1.2,-6.6,1.3),(-.4,-6.2,1.2),(-.35,0,1.15),38,0)],.012*sin(t*39))
def s_toward(t,T):
    b=cue('toward',0,.42); day(); flash(t); gates(1); g1.location.z=.95; carat(0,0); smoke(t,0,-1.15,.72,.7,6); train(7.6-1.5*t); show(cap); u=max(0,t-.15)/(T-.15); X=.2+2.5*u; Y=-1.35-1.35*u; r_=pi/2-.45; who((X,Y,0),r_); runp(t); who(None,0,(X-.62,Y-.1,0),r_); panic(t,hop=.12*abs(sin(t*18)))
    show(arrw,t>b-.2); arrw.location=(X+.75,Y-.35,1.35+.05*sin(t*9)); arrw.rotation_euler=(0,pi/2+.35,-.35); arrw.scale=(1.1*pop(t-b+.2),)*3
    cams(t,[(0,(1.2,-9.6,4.6),(1.7,-9.6,4.6),(1.5+.5*u,-.8,.75),40,0)])
def s_why(t,T):
    b=cue('why',1); hit=cue('why',1,.62); day(); flash(t); gates(1); q=t-hit; show(cap)
    who((2.75,-2.75,0),1.9 if t>b else .1,(2.05,-2.95,0),1.7 if t>b else .1)
    if t<b: you.pose(la=(0,1.0),ra=(0,1.0),wide=1.1,brow=.2,head=(0,.12,0)); kid(t); train(9-4*t); L=[(0,(2.45,-6.6,1.4),(2.45,-6.3,1.35),(2.45,-2.7,.98),42,0)]; carat(0,0)
    else:
        train(.95+13*max(0,-q)-(5.0*q if q>0 else 0)); you.pose(la=(0,1.9),ra=(0,1.9),wide=1.7,brow=.5); kev.pose(wide=1.7)
        if q<0: carat(0,0)
        else:
            carat(-.8-5.4*q,-.6-2.2*q,pi/2+q*6,.4+4.6*q-5.0*q*q); car.rotation_euler=(q*7,q*9,pi/2+q*4)
            for i,o in enumerate(bitsc): a=i*.9; show(o); o.location=(-.6-(2+3*(i%3))*q,-.5+1.8*sin(a)*q-1.2*q,.6+(2.5+1.4*(i%4))*q-5.2*q*q); o.rotation_euler=(q*9+i,q*7,i)
            smoke(q*1.6+.2,-.5,-.6,.4,1.6)
        L=[(0,(-1.4,-8.0,2.6),(-1.7,-8.2,2.7),(-.55,-.5,1.05),40,0)]
    cams(t if t<b else t-b,L,.03*sin(t*50)*(0<q<.4))
def s_call(t,T):
    b,c=cue('call',1),cue('call',2); day(); flash(t); gates(1); who((-.92,-2.15,0),.30,(-.42,-2.3,0),.1); show(kev.root,0); 
    if t<c: you.pose(la=(0,.4),ra=(1.7,.05) if t<b+.9 else (2.2,.5),wide=1.05,head=(-.1,.1,.15)); 
    else: you.pose(la=(0,1.3),ra=(2.2,.5),wide=1.1,hop=.05*abs(sin(t*10)),head=(0,.1*sin(t*5),0))
    show(phone); phone.location=(-.72,-2.62,.98) if t<b+.9 else (-.53,-2.22,1.12); phone.rotation_euler=(0,0,.3) if t<b+.9 else (0,.2,1.0)
    pA.location=(-1.85,-1.75,0); 
    cams(t,[(0,(-1.28,-5.9,1.5),(-1.28,-5.6,1.45),(-1.28,0,1.16),42,0),(b-.05,(-1.80,-4.1,1.25),(-1.80,-3.5,1.2),(-1.80,0,1.13),42,0),(b+.95,(-1.28,-5.9,1.5),(-1.28,-5.5,1.45),(-1.28,0,1.18),42,0)])
def s_gate(t,T):
    b=cue('gate',0,.62); hit=b+.42; q=t-hit; day(); flash(t); gates(1); y=.35-1.0*smooth(t/b)*0-(0 if t<b else 4.6*(t-b)**1.2 if q<0 else 4.6*.42**1.2+2.6*q); carat(-.15,y,pi/2,.05); seat(t); kev.root.location.y+=y; you.root.location.y+=y; you.root.location.x-=.15; kev.root.location.x-=.15; you.pose(sit=1,la=(1.1,-.2),ra=(1.1,.2),wide=1.5 if t<b else 1.2,brow=.5 if t<b else -.5,head=(0,0,.9*sin(t*4)*(t<b))); kid(t,hop=0); show(kev.root,0)
    if q>0:
        [show(o,0) for o in a1.children[1:]]; show(a1.children[0])
        for i,o in enumerate(snap): a=i*1.25; show(o); o.location=(-1.0+.42*i+(.9*(i-2))*q,-2.1-3.2*q*(.6+.2*i%2),.95+3.0*q-4.2*q*q+.2*i*q); o.rotation_euler=(q*8+i,q*(6+i),q*4)
        smoke(q*1.5+.1,-.2,-1.6,.1,1.1,8)
    train(12-3.0*t)
    cams(t,[(0,(.25,-8.6,2.3),(.25,-8.2,2.2),(.05,-1,.85),42,0),(b,(.25,-8.8,2.3),(.25,-9.6,2.5),(.05,-1.5,.85),42,0)])
def s_end(t,T):
    b,c,d=cue('end',1),cue('end',2),cue('end',3); day(); flash(t); gates(1); show(kev.root,0); stopx=1.95; x=stopx+2.6*(1-smooth(min(1,t/(b*1.0))))**1.5; train(x); carat(-.35,0); 
    if t<b:
        for i,o in enumerate(spark): u=(t*2.6+i/34)%1; w=(.2,.95,3.6,4.35)[i%4]; show(o,t<b*.8); o.location=(x+w+.25+1.2*u,-.85-.15*(i%3),.12+.7*u*(.3+.2*(i%4))-.7*u*u); o.scale=(.04*(1-u)+.008,)*3
    who((.35,-2.0,0),1.3); 
    if t<c: you.pose(la=(0,.4),ra=(0,.4),wide=1.4 if t<b else 1.1,head=(0,0,.2)) if t<b else you.pose(la=(0,2.5),ra=(0,2.5),wide=1.1,hop=.12*abs(sin(t*10)),blink=(t%.6)<.35)
    elif t<d-.05: you.pose(ra=(1.9,.4),la=(0,.4),wide=1.05,head=(-.15,0,.25))
    else: you.pose(la=(0,.8),ra=(0,.8),wide=1.7,brow=.45,head=(-.25,0,.2))
    if t>=d-.05:
        q=t-d+.05; show(drv); show(kev.root); show(cap); kx=stopx+.95; who(None,0,(kx-.02,-1.16,1.96+.0*q),0); kev.root.scale=(1.05,)*3; kev.pose(flap=1.1*abs(sin(t*11)),wide=1.15,head=(0,.18*sin(t*7),.1*sin(t*5)),hop=.04*abs(sin(t*11))); smoke(t,stopx+3.4,0,2.65,1.0)
        for i,o in enumerate(notes): u=(q*.9+i/4)%1; show(o,q>.15); o.location=(kx+(.55+.35*u)*(-1)**i,-1.25,2.45+.9*u); o.rotation_euler=(0,.3*sin(t*8+i),0); o.scale=(.9*min(1,u*5)*(1 if u<.8 else (1-u)*5)+.01,)*3
    cams(t,[(0,(.6,-8.2,2.0),(.6,-7.8,1.9),(.7,0,1.15),40,0),(c,(1.2,-7.6,1.7),(1.5,-7.0,1.7),(1.3,0,1.4),40,0),(d-.05,(2.55,-6.4,1.9),(2.85,-4.4,2.2),(2.72,0,2.12),42,0)])
import stage; _r=stage.reset
def reset2():
    _r(); G.location=(0,0,0); pA.location=(-1.85,-1.75,0); pB.location=(1.85,1.75,0); eng.rotation_euler=(0,0,0); kev.root.rotation_euler=(0,0,0); [show(o) for o in()]
stage.reset=reset2
if __name__=='__main__': run(globals())
