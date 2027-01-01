"""Episode 43: volcano."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H,'..','kit')]
from dry import *
cams=framed(.12); qv=random.Random(43)
F_=field((.36,.55,.28),(.26,.44,.30),seed=43,flowers=0); VO=empty(); vm=mat('vrk',(.27,.20,.20),.95,bump=.8,scale=3); cone((0,0,-.4),(0,0,5.0),5.2,1.05,vm,VO); torus((0,0,5.0),1.0,.18,vm,VO); lm=mat('lava',(1,.20,.01),.5,emit=2.0,bump=.4); cyl((0,0,4.98),.95,.12,lm,VO)
for a,w in((-1.9,.17),(-1.25,.22),(-.7,.14)):
    L=[(a+.08*sin(i*1.7+a*3),5.05-.55*i,1.05+.47*i) for i in range(7)]; [seg((r0*cos(a0)*.97,r0*sin(a0)*.97,z0),(r1*cos(a1)*.97,r1*sin(a1)*.97,z1),w*(1-.05*i),lm,VO) for i,((a0,z0,r0),(a1,z1,r1)) in enumerate(zip(L,L[1:]))]
ALL.append(VO); PL=pool(44,mat('plume',(.22,.19,.20),1,emit=.02,bump=.7)); PLP=[(qv.uniform(0,6.3),qv.uniform(0,1)**.6,i/44) for i in range(44)]; BM_=pool(10,mat('bomb',(1,.30,.05),.7,emit=1.2,bump=.5)); ASH=pool(70,mat('ashf',(.62,.60,.60),1,emit=.05,bump=0)); ASP=[(qv.uniform(-2.6,2.6),qv.uniform(-2.0,2.6),qv.uniform(0,3.6),qv.uniform(.6,1.1),qv.uniform(.018,.034)) for _ in ASH]
GRY=reg(box((0,6,-.085),(60,40,.2),mat('gash',(.55,.53,.53),1,bump=.4),bev=0))
def plume(t,p,k=1,g=1):
    for o,(a,r,u0) in zip(PL,PLP): u=(u0+t*.16)%1; R=(.45+2.1*u**1.3)*r*k; show(o); o.location=(p[0]+R*cos(a+t*.2)+.8*u*k,p[1]+.5*R*sin(a),p[2]+4.2*u*k*g); o.scale=((.35+.95*u)*k*.8,)*3; o.rotation_euler=(t*.5+a,a,0)
def bombs(t,p,k=1):
    for i,o in enumerate(BM_): u=(t*.55+i*.37)%1; a=i*2.4; d=1.3+1.7*((i*.61)%1); put3(o,(p[0]+d*k*cos(a)*u*1.5,p[1]-1.5*k*u,p[2]+k*(4.0*u-4.6*u*u)*1.1),(t*5,t*3,0),.11*k)
def ash(t,n=70):
    for o,(x,y,z,v,r) in zip(ASH[:n],ASP): show(o); o.location=(x+.2*sin(t+z*3),y,(z-t*.8*v)%3.6); o.scale=(r,r,r*.5)
def vday(t,d=0,ac=0): sky(mix((.55,.62,.80),(.50,.46,.46),d),.55-.10*d); lights(470-120*d,210,250,kc=mix((1,.86,.72),(1,.80,.66),d)); show(F_) ; show(GRY,ac)
def volc(t,p=(1.2,14,0),k=.72,pl=1): put3(VO,p,(0,0,0),k); plume(t,(p[0],p[1],p[2]+5.0*k),k*1.25) if pl else None
TOW=empty((0,0,0),kev.body); box((.0,-.02,.17),(.36,.38,.07),mat('towl',(.35,.70,.95),.95,bump=.6),TOW,bev=.03); CAPP=empty((0,0,.155),kev.head); ball((0,0,.02),(.155,.165,.10),mat('shcp',(1,.60,.78),.4,bump=.1),CAPP); torus((0,0,-.02),.150,.022,white,CAPP)
# pyroclastic cloud, toy valley
PY=pool(40,mat('pyro',(.38,.31,.29),1,emit=.04,bump=.8)); PYG=pool(12,mat('pyg',(1,.28,.04),.8,emit=1.1,bump=.5)); PYP=[(qv.uniform(-.8,.8),qv.uniform(-.8,.8),qv.uniform(0,1),qv.uniform(.25,.5)) for _ in PY]; CAR,LI,OF=autom((.25,.60,.85),43); WG=panes(CAR); whl=wheel_(CAR); RDV=box((0,.1,.006),(60,2.3,.02),mat('rdv',(.24,.24,.27),.85,bump=.3),bev=0)
VAL=empty(); gm_=mat('vgr',(.34,.56,.28),.9,bump=.5); [ball((s*2.15,1.5,-.35),(1.75,3.2,1.75),gm_,VAL) for s in(-1,1)]; box((0,-2,-.06),(16,12,.12),gm_,VAL,bev=0); rv=box((0,0,.012),(.55,12,.02),mat('rvr',(.20,.55,.80),.1,emit=.1,bump=.3),VAL,bev=0)
GOG=empty((0,-.30,.19),you.head); glm=mat('ggl',(.35,.75,.95),.05,emit=.1,alpha=.55,bump=0); [(torus((x,0,0),.115,.028,mat('ggf',(.95,.55,.10),.4),GOG,rot=(pi/2,0,0)),ball((x,0,0),(.105,.03,.105),glm,GOG)) for x in(-.125,.125)]; MSK=ball((0,-.30,.035),(.17,.085,.115),mat('n95',(.96,.96,.95),.8,bump=.2),you.head); KM=ball((0,-.17,-.005),(.10,.10,.075),mat('n95',(0,0,0)),kev.head)
GLS=empty(); shm=mat('shrd',(.70,.90,.95),.05,emit=.15,alpha=.75,bump=0); rkm=mat('rksh',(.30,.27,.28),.8,bump=.6); SHR=[]
for i in range(11): e=empty(); a=i*2.4; cone((0,0,-.16),(0,0,.20),.10,.01,shm if i%2 else rkm,e); cone((0,0,-.16),(.02,0,-.30),.10,.01,shm if i%2 else rkm,e); SHR.append(e)
NV=backdrop((.34,.26,.34),43); MAG=empty(); torus((0,0,0),.80,.07,brass,MAG,rot=(pi/2,0,0)); cyl((0,.02,0),.78,.02,mat('mgl2',(.85,.92,1),.02,alpha=.12,bump=0),MAG,rot=(pi/2,0,0),bev=0); seg((.56,0,-.58),(1.05,0,-1.15),.09,dwood,MAG)
R_=room((.60,.72,.84),(.56,.40,.30),seed=43); wi=window(); wgl=wi.children[1]; fan=empty(); cyl((0,0,.03),.22,.06,dark,fan); cyl((0,0,.65),.035,1.2,steel,fan); fh=empty((0,-.08,1.35),fan); torus((0,-.08,0),.38,.025,steel,fh,rot=(pi/2,0,0)); bl=empty((0,-.06,0),fh); [ball((.17*cos(a),0,.17*sin(a)),(.17,.02,.085),mat('fbl',(.30,.65,.95),.4),bl,rot=(0,-a,0)) for a in [i*2*pi/3 for i in range(3)]]; ball((0,-.10,0),.06,dark,fh); CUR=[box((0,0,0),(.66,.05,1.20),mat('cur',(.95,.45,.40),.95,bump=.5),bev=.02) for _ in range(2)]
hs,hd=house((.97,.84,.60),(.62,.30,.24)); ASL=empty(); am=mat('ashl',(.50,.48,.49),1,bump=.7); [ball((x,y,z),(.50,.42,.20),am,ASL,rot=(.0,0,0)) for x in(-1.0,-.35,.35,1.0) for y,z in((-.62,2.38),(.1,2.92))]; RUB=[box((0,0,0),(.55,.12,.40),mat('hsr',(0,0,0)),bev=.02) for _ in range(6)]
CRT=empty(); [ball((1.02*cos(a),1.02*sin(a)*.85,.16+.04*sin(a*5)),(.34,.32,.34),vm,CRT,rot=(a,a*2,0)) for a in [i*2*pi/13 for i in range(13)]]; lvp=cyl((0,0,.26),.95,.10,mat('lavp',(1,.24,.01),.4,emit=1.6,bump=.8,scale=3),CRT); BUB=pool(12,mat('lavp',(0,0,0))); STMM=18
ALL+=[GRY,TOW,CAPP,*PY,*PYG,RDV,VAL,GOG,MSK,KM,*SHR,MAG,fan,*CUR,ASL,*RUB,CRT]; KS0=tuple(kev.root.scale)
def spa(t,x,y,rz=0,z=0,m=0,**k): who(None,0,(x,y,z),rz); show(CAPP); show(TOW); show(KM,m); kid(t,**{**dict(wide=1,head=(0,0,.25*sin(t*3)),hop=.03*abs(sin(t*6))),**k})
def s_boom(t,T):
    vday(t); s=max(0,1-abs(t-.35)*3); volc(t+2,pl=t>.15); bombs(t+.2,(1.2,13,3.6),1.0); who((-.48,-.55,0),.3); you.pose(la=(0,1.9+.35*sin(t*16)),ra=(0,1.9-.35*sin(t*16)),wide=1.8,brow=.6,head=(-.15,0,.45*sin(t*6)),hop=.07*abs(sin(t*14))); spa(t,.58,-.85,-.15); cams(t,[(0,(.05,-5.6,1.6),(.05,-5.1,1.55),(.03,0,1.36),38,0)],.03*sin(t*41)*max(0,1-t*.7))
def s_lava(t,T):
    b=cue('lava',1); c=cue('lava',1,.55)
    if t<b-.05: vday(t); volc(t,(.1,12,0),.72); who((-.50,-.55,0),pi-.4); you.pose(la=(.2,.5),ra=(.2,.5),wide=1.1); spa(t,.58,-.85,pi+.3,head=(0,0,.2)); cams(t,[(0,(.05,-5.2,1.6),(.05,-4.6,1.6),(.03,0,1.34),38,0)],0)
    else:
        q=t-b+.05; vday(t,.5); show(RDV); k=q/(T-b); put3(CAR,(-.25-.30*k,-.05,.03*abs(sin(t*19))),(0,.02*sin(t*19),0)); show(OF,0); [setattr(o.location,'z',1.28) for o in WG]; you.root.scale=(.80,)*3; who((-.45-.30*k,-.10,.42),-.45); you.pose(sit=1,la=(1.35+.1*sin(t*9),-.1),ra=(1.35-.1*sin(t*9),-.1),wide=1.9,brow=.6,head=(0,0,.9 if int(t*2.2)%2 else 0)); who(None,0,(.38-.30*k,-.17,.84),1.0+.3*sin(t*6)); show(CAPP); kid(t,wide=1.8,flap=.8*abs(sin(t*17))); fr=3.4-1.8*k
        for o,(x,y,z,r) in zip(PY,PYP): u=(z+t*.9)%1; o.location=(fr+1.2+x*1.6+1.6*(1-abs(y)),y*1.5+.5,.3+3.1*((x+.8)/1.6)**1.0*abs(sin(z*9+t))+.3*sin(t*3+z*8)); o.scale=(r*2.1*(1+.15*sin(t*5+z*9)),)*3; o.rotation_euler=(t*2+z*6,t,0); show(o)
        for i,o in enumerate(PYG): put3(o,(fr+.55+.35*sin(i*2.1+t*3),-.9+.16*i,.25+.20*i*.6+.15*sin(t*6+i)),(t*3,i,0),.20+.06*sin(t*8+i)); 
        cams(q,[(0,(.15,-7.2,2.0),(.15,-6.9,1.95),(.12,0,1.50),38,0)],.02*sin(t*33))
def s_valley(t,T):
    b,c=cue('valley',1),cue('valley',2); vday(t,.3); show(F_,0); show(VAL); put3(VO,(0,15,0),(0,0,0),.72); plume(t,(0,15,3.6),.9); k=(t/T); up=smooth((t-c+.25)/.8); hd_=7.5-7.2*min(1,k*1.15)
    for i,(o,(x,y,z,r)) in enumerate(zip(PY,PYP)): o.location=(x*.55,hd_+2.6*z*1.3-.2,.18+.35*abs(y)+.1*sin(t*5+z*9)); o.scale=(r*.85,)*3; o.rotation_euler=(t*3+z*6,t,0); show(o)
    for i,o in enumerate(PYG): put3(o,(.30*sin(i*2.1+t*3),hd_-.25+.12*(i%4),.18+.05*i*.5),(t*3,i,0),.13)
    x=-.05-1.30*up; zz=.0+1.02*up; who((x,-.55+.25*up,zz),.2 if up<.1 else -.3 if up<1 else .55); you.root.scale=(.80,)*3; mv=0<up<1; you.pose(la=(1.0*sin(t*16)*mv+.2,.4),ra=(1.3 if up>=1 else .2-1.0*sin(t*16)*mv,.5),wide=1.5,brow=.4,hop=.05*abs(sin(t*16))*mv,head=(0,0,.0)); you.legs.rotation_euler=(.8*sin(t*16)*mv,0,0); u2=smooth((t-c-.05)/.8); spa(t,.40+.85*u2,-.95+.45*u2,-.1,1.0*u2); cams(t,[(0,(.05,-7.6,2.5),(.05,-7.0,2.4),(.0,0,1.38),38,0)],0)
def s_ash(t,T):
    b,c,d=cue('ash',1),cue('ash',2),cue('ash',3)
    if t<b or t>=d-.05: vday(t,1,1); volc(t,(1.2,14,0),.72); ash(t); g=pop(t-d-.15) if t>d else 0; who((-.42,-.45,0),.1); show(GOG,g>0); show(MSK,g>0); GOG.scale=(max(.05,g),)*3; you.pose(**(dict(la=(.2,1.0),ra=(.2,1.0),wide=1.1,brow=-.05,head=(-.35,0,.2*sin(t*3))) if t<b else dict(la=(2.3*(1-smooth((t-d-.5)/.3))+.2,-.4+.8*smooth((t-d-.5)/.3)),ra=(2.3*(1-smooth((t-d-.5)/.3))+.2,-.4+.8*smooth((t-d-.5)/.3)),wide=1.0,brow=-.1))); spa(t,.58,-.80,-.15,0,g>0); cams(t,[(0,(.05,-5.1,1.5),(.05,-4.8,1.5),(.03,0,1.22),38,0)],0)
    else: q=t-b; studio((.38,.30,.38)); show(NV); show(you.root,0); put3(MAG,(-.10,-.45,1.52),(0,0,0),1.12); [put3(o,(-.10+.55*((i*.618)%1*2-1)*.95,-.05,1.52+.52*((i*.47+.1)%1*2-1)),(t*.8+i,t*.6+i*2,i),.85*(.7+.5*((i*.29)%1))*pop(q)+.01) for i,o in enumerate(SHR)]; spa(t,.80,-.85,.4,0,0,wide=1.6,head=(-.3,0,.15*sin(t*8))); cams(t,[(0,(.05,-5.2,1.5),(.03,-4.8,1.5),(.03,0,1.25),38,0)],0)
def s_home(t,T):
    b,c=cue('home',1),cue('home',2); sky((.55,.50,.48),.34); lights(470,150,210,kc=(1,.86,.68)); show(R_); put3(wi,(-.75,2.18,1.70),(0,0,0),1.05); k=smooth((t-b-.05)/.35); [put3(o,(-.75+s*(.34+.55*(1-k)),2.05,1.70)) for s,o in zip((-1,1),CUR)]; ash(t,30); [setattr(o.location,'y',2.10) or setattr(o.location,'x',-.75+.5*((i*.618)%1*2-1)) or setattr(o.location,'z',1.3+((ASP[i][2]-t*.5)%.85)) for i,o in enumerate(ASH[:30])]; [show(o,k<.9) for o in ASH[:30]]
    put3(fan,(.82,1.15,0),(0,0,-.25),1.05); sp=max(0,1-max(0,t-c-.35)*1.6); bl.rotation_euler.y=20*t if t<c+.35 else 20*(c+.35)+20*((t-c-.35)-.8*(t-c-.35)**2 if t-c-.35<.62 else .31); 
    if t<c: who((-.72,1.35,0),pi+.05); you.pose(la=(1.8,.6*(1-k)),ra=(1.8,.6*(1-k)),wide=1.2,brow=.2)
    else: u=smooth((t-c)/.3); who((-.72+.95*u,1.35-.35*u,0),pi-1.6+.3*u); you.pose(la=(.2,.4),ra=(1.5*smooth((t-c-.15)/.2),.2),wide=1.1,brow=0,lean=.05)
    spa(t,.62,.0,-.2,wide=1.1,flap=.25*sp,head=(-.1,.05*sin(t*15)*sp,.2*sin(t*3))); cams(t,[(0,(.05,-4.5,1.5),(.05,-4.0,1.5),(.03,1,1.16),38,0)],0)
def s_roof(t,T):
    b=cue('roof',1); cr=cue('roof',1,.78); q=t-cr; vday(t,1,1); volc(t,(-1.6,15,0),.6); ash(t); f=min(1,max(0,q)/.28)**2; put3(hs,(.35,1.7,0),(0,0,.0),1.12); g=min(1,t/max(.1,cr)); sag=.03*sin(t*34)*(t>cr-.5)*(q<0); put3(ASL,(.35,1.7,sag-.95*f-.22*(1-g)),(0,0,0),1.12); RF.location.z=ROOF0+sag-.95*f
    [(put3(o,(.35+(-1.1+.44*i)+.4*(i-2.5)*.2*f,1.7-1.4*min(1,max(0,q)/.4)-.2,max(.1,2.2-2.1*min(1,max(0,q)/.4)**2)),(q*4+i,i,q*3) if q<.4 else (1.3,i,.4*i),1),show(o,q>0)) for i,o in enumerate(RUB)]; None
    who((-.55-.0,-.60,0),.35 if q<0 else .1); show(GOG); show(MSK); you.pose(la=(.3,.5) if q<0 else (0,1.9),ra=(1.9,.35) if q<0 else (0,1.9),wide=1.3 if q<0 else 1.9,brow=.2 if q<0 else .6,head=(-.15,0,.1),hop=.15*max(0,sin(pi*min(1,max(0,q)/.35)))); spa(t,.58,-.90,-.2,0,1,wide=1.1 if q<0 else 1.9,hop=.03 if q<0 else .2*max(0,sin(pi*min(1,q/.35)))); cams(t,[(0,(.05,-6.2,1.7),(.05,-5.7,1.65),(.03,0,1.33),38,0)],.04*sin(t*50)*(0<q<.4))
RF=next(o for o in hs.children if o.type=='MESH' and o.data.materials and o.data.materials[0].name.startswith('hsr')); ROOF0=RF.location.z
def s_end(t,T):
    b,c,d=[cue('end',i) for i in(1,2,3)]; rev=t>=d-.08; z=d+1.25; q=t-z; vday(t,.25,1); volc(t,(-1.3,15,0),.62,0); stream(PL,t,(-1.3,14.6,3.3),(.3,0,1),.6,.25,2.2,.3,1,10)
    if not rev: who((-.10,-.50,0),.1); m=t>c; you.pose(la=(.2,.6) if not m else (.2,.5),ra=(.2,.6) if not m else (2.25,-.35),wide=.6 if t<b else 1.3,brow=-.15 if t<b else .2,head=(-.1,0,.75*sin(t*4.5)*(t>b))); show(GOG,0); show(kev.root,0); show(CAPP,0); cams(t,[(0,(.05,-5.2,1.55),(.05,-4.9,1.5),(.0,0,1.22),38,0)],0)
    else:
        put3(CRT,(.52,-.35,0),(0,0,0),.82); show(TOW,0); who(None,0,(.50,-.42,.10),-.15); show(CAPP); show(TOW,0); kev.pose(wide=.25 if q<0 else 1.9,flap=.15 if q<0 else 1.2*abs(sin(t*23)),head=(-.15,.12*sin(t*2.5),0) if q<0 else (-.2,0,.3*sin(t*25)),hop=.02*abs(sin(t*3)) if q<0 else 0); show(TOW,0)
        if q>0: kev.root.location.z=.10+max(0,3.4*q-3.6*q*q)*.9; stream(FL,t*1.5,(.50,-.35,kev.root.location.z-.0),(0,.1,-1),1.0,.10,.3,.12,1,12); burst(BUB,q,(.5,-.4,.30),.6,1.3,2.6,.07,.7,12)
        else: [put3(o,(.52+.62*cos(i*2.4)*((i*.37)%1),-.40+.45*sin(i*2.4)*((i*.37)%1),.26),(0,0,0),.11*max(0,sin(pi*((t*1.3+i*.27)%1)))+.001) for i,o in enumerate(BUB)]
        stream(WP,t,(.5,-.2,.45),(.05,.1,1),.6,.07,1.8,.5,q<0,12); lo=1-max(0,q); who((-.62,-.45,0),.95); show(GOG,0); you.pose(la=(0,1.7),ra=(0,1.7),wide=1.9,brow=.6,hop=.07*abs(sin(t*13)),head=(.05,0,.12*sin(t*15))); cams(max(0,t-d),[(0,(.05,-4.9,1.65),(.05,-4.4,1.6),(.0,0,1.10),38,0)],0)
_r=stage.reset
def reset2(): _r(); you.root.rotation_euler=(0,0,0); you.root.scale=(1,1,1); kev.root.scale=KS0; kev.root.rotation_euler=(0,0,0); RF.location.z=ROOF0; GOG.scale=(1,1,1); hd.rotation_euler=(0,0,0); [setattr(o,'rotation_euler',(0,0,0)) for o in PL+PY+PYG+BM_]; show(GOG,0); show(MSK,0); show(KM,0); show(CAPP,0); show(TOW,0)
stage.reset=reset2
if __name__=='__main__': run(globals())
