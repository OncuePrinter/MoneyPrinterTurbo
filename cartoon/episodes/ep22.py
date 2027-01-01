"""Episode 22: kitchen oil fire."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H,'..','kit')]
from stage import *; from extras import *
from math import sqrt
rg=random.Random(22); K=empty(); tile=mat('tileA',(.96,.90,.78),.35,bump=.02); cab=mat('cabA',(.30,.58,.62),.5,bump=.04); top=mat('topA',(.96,.95,.92),.25,bump=.02); flr=mat('flrA',(.80,.56,.36),.5,bump=.1)
box((0,1.75,2),(12,.15,4.6),mat('wal',(.98,.86,.62),.8,bump=.05),K,bev=0); [box((-3.3+.42*i,1.66,1.02+.30*j),(.40,.04,.28),tile,K,bev=.015) for i in range(17) for j in range(2)]; box((0,-1.2,-.05),(12,7,.1),flr,K,bev=0); [box((0,-4+.55*i,.002),(12,.02,.01),mat('gr',(.62,.40,.24),.8),K,bev=0) for i in range(11)]
[box((x,1.30,.40),(w,.74,.78),cab,K,bev=.03) for x,w in((-1.95,2.5),(2.35,2.5))]; [box((x,1.27,.83),(w,.84,.08),top,K,bev=.02) for x,w in((-1.95,2.5),(2.35,2.5))]; [(box((x,.91,.42),(.68,.04,.60),mat('cabB',(.38,.68,.70),.5),K,bev=.03),ball((x+.24,.87,.55),.035,brass,K)) for x in(-2.3,-1.42,1.52,2.3)]
box((-1.5,1.62,2.35),(1.3,.4,.9),cab,K,bev=.04); [box((-1.5+s*.32,1.40,2.35),(.58,.04,.78),mat('cabB',(0,0,0)),K,bev=.03) for s in(-1,1)]; box((1.75,1.66,2.2),(1.2,.05,1.0),white,K); box((1.75,1.63,2.2),(1.04,.05,.84),mat('winA',(.55,.82,1),.2,emit=.6,bump=0),K)
SX=.20; stv=empty((SX,1.28,0),K); box((0,0,.42),(1.06,.80,.84),mat('stvA',(.92,.92,.94),.25,bump=0),stv,bev=.04); box((0,-.41,.36),(.80,.04,.46),dark,stv,bev=.04); cyl((0,-.46,.62),.025,.78,steel,stv,rot=(0,pi/2,0)); box((0,0,.86),(1.08,.82,.05),mat('stvB',(.10,.10,.12),.3),stv,bev=.02); knobs=[]
for i in range(4): e=empty((-.36+.24*i,-.43,.75),stv); cyl((0,0,0),.055,.05,dark,e,rot=(pi/2,0,0)); box((0,-.03,.02),(.015,.02,.06),redm,e,bev=0); knobs.append(e)
# pan group: origin at base centre of pan
pan=empty(); pm=mat('panA',(.13,.13,.15),.3,bump=.02); cyl((0,0,.03),.34,.05,pm,pan,r2=.38,v=40); torus((0,0,.10),.375,.035,pm,pan); cyl((0,0,.075),.36,.03,mat('oilA',(1,.72,.12),.1,emit=.12,bump=0),pan,v=40); hd=empty((-.36,-.12,.10),pan); seg((0,0,0),(-.50,-.22,.05),.04,dwood,hd)
fO=mat('flO',(1,.36,.0),.6,emit=.40,bump=0); fY=mat('flY',(1,.70,.03),.6,emit=.6,bump=0); fR=mat('flR',(.95,.17,.0),.6,emit=.28,bump=0); FL=[ball((0,0,0),1,(fR,fO,fO,fY)[i%4]) for i in range(80)]
def flames(t,c,w,h,k=1,n=80,s0=.15):
    s0*=.66
    for i,o in enumerate(FL):
        if i>=n or k<=.02: show(o,0); continue
        u=(t*(1.5+.25*(i%3))+i*.618)%1; a=i*2.4; r_=w*sqrt((i*.37)%1)*(1-.55*u)*(.7 if i%4==3 else 1); s=s0*k*(1-u)**.7*(1.0 if i%4<3 else .75)*(.55+.9*min(1,u*5)); show(o); o.location=(c[0]+r_*cos(a)+.05*w*sin(t*9+i),c[1]+r_*sin(a)*.8-(.05 if i%4==3 else 0),c[2]+u*h*k); o.scale=(s,s,s*2.0); o.rotation_euler=(0,-.5*r_*cos(a)/max(w,.1)*.6+.25*sin(t*11+i),0)
smk=[ball((0,0,0),1,mat('smk',(.30,.29,.30),.95,bump=.2)) for _ in range(16)]
def smoke(t,c,w,h,k=1,m=.16):
    for i,o in enumerate(smk): u=(t*.7+i/16)%1; show(o,k>.02); o.location=(c[0]+w*sin(i*2.4+t)*(.4+u),c[1]+.2*w*cos(i*1.7),c[2]+u*h); o.scale=(m*k*(.3+u)*(1 if u<.8 else (1-u)*5),)*3
lid=empty(); lm=mat('lidA',(.80,.82,.86),.15,bump=0); cyl((0,0,.02),.41,.05,lm,lid,v=40); ball((0,0,.04),(.37,.37,.12),lm,lid); cyl((0,0,.19),.035,.07,dark,lid); ball((0,0,.24),(.08,.08,.05),dark,lid)
jug=empty(); cyl((0,0,.12),.09,.24,mat('jgA',(.80,.93,1),.05,alpha=.35,bump=0),jug,r2=.11); cyl((0,0,.10),.078,.18,mat('wtA',(.12,.50,1),.1,emit=.25,bump=0),jug,r2=.09); drops=[ball((0,0,0),.05,mat('wtA',(0,0,0))) for _ in range(14)]
egg=mat('eggA',(.96,.80,.64),.5,bump=.02); crt=empty(); cm=mat('crtA',(.60,.62,.68),.95,bump=.6,scale=30); box((0,0,.05),(.52,.28,.10),cm,crt,bev=.03); lidc=box((0,.15,.19),(.52,.05,.24),cm,crt,rot=(-.25,0,0),bev=.02); EG=[ball((-.17+.17*i,-.06+.13*j,.13),(.06,.06,.08),egg,crt) for i in range(3) for j in range(2)]; [show(EG[i],0) for i in ()]
fried=empty(); [(ball((x,y,.10),(.17,.14,.022),white,fried),ball((x+.07,y-.06,.10),(.10,.09,.02),white,fried),ball((x,y-.01,.125),(.062,.062,.045),mat('ylk',(1,.62,.05),.25,emit=.15,bump=0),fried)) for x,y in((-.14,.08),(.15,-.02),(-.06,-.19))]
fb=empty(); [ball((.80*sqrt(1-(1-2*(i+.5)/60)**2)*cos(i*2.4),.80*sqrt(1-(1-2*(i+.5)/60)**2)*sin(i*2.4),.80*(1-2*(i+.5)/60)),.20+.07*(i%3),(fO,fR,fY,fO,fO)[i%5],fb) for i in range(60)]
# cutaway pan
CP=empty(); cw=2.0; pl=mat('panC',(.62,.64,.70),.25,bump=0); box((0,.2,.05),(cw+.24,.9,.10),pl,CP,bev=.04); [box((s*(cw/2+.07),.2,.50),(.12,.9,.95),pl,CP,bev=.04) for s in(-1,1)]; box((0,.62,.50),(cw,.06,.9),pl,CP,bev=0); box((0,.32,.42),(cw,.54,.64),mat('oilC',(1,.70,.10),.3,emit=.25,bump=0),CP,bev=.02); WB=[ball((0,0,0),1,mat('wtA',(0,0,0))) for _ in range(9)]; ST=[ball((0,0,0),1,mat('stm',(.96,.98,1),.9,emit=.35,bump=0)) for _ in range(26)]; OD=[ball((0,0,0),1,(fO,fY)[i%2]) for i in range(30)]
back=box((0,2.4,1.4),(14,.1,10),mat('bckC',(.14,.34,.42),.9,bump=0),bev=0)
hob=empty(); fing=[ball((0,0,0),.03,mat('gasb',(.15,.45,1),.4,emit=1.6,bump=0),hob) for _ in range(14)]
KN=empty(); box((0,.25,-.45),(6,.3,2.4),mat('stvA',(0,0,0)),KN,bev=0); kn=empty((0,0,0),KN); cyl((0,-.05,0),.42,.30,dark,kn,rot=(pi/2,0,0),v=40,bev=.05); box((0,-.24,.0),(.13,.12,.80),mat('knb',(.22,.22,.25),.3),kn,bev=.04); box((0,-.31,.29),(.05,.02,.16),redm,kn,bev=0); DT=[ball((.66*sin(a),.08,.66*cos(a)),.045,mat('dt%d'%(i==0),((.95,.25,.1),(.2,.8,.35))[i==0],.4,emit=.6,bump=0),KN) for i,a in enumerate((0,.7,1.4,2.1,2.8))]; armk=empty(); ball((0,0,0),(.26,.24,.24),mat('scarf',(0,0,0)),armk); ball((-.18,-.12,.14),(.10,.12,.17),mat('scarf',(0,0,0)),armk); [ball((.22+.17*i,-.05*i,-.10-.13*i),.22,mat('jacket',(0,0,0)),armk) for i in range(8)]
LEDk=ball((-.78,.06,.56),.08,mat('ledr',(1,.15,.08),.4,emit=2,bump=0),KN)
clk=empty(); cyl((0,0,0),.36,.08,white,clk,rot=(pi/2,0,0),v=40); torus((0,-.03,0),.36,.04,redm,clk,rot=(pi/2,0,0)); hnd=empty((0,-.06,0),clk); box((0,0,.13),(.03,.02,.26),dark,hnd,bev=0); hnd2=empty((0,-.06,0),clk); box((0,0,.08),(.04,.02,.16),dark,hnd2,bev=0)
YD=empty(); cyl((0,6,-.5),40,1,mat('grsA',(.42,.72,.30),.95,bump=.6,scale=6),YD,bev=0,v=48); box((0,-1,.0),(1.0,5.6,.04),mat('pthA',(.86,.80,.70),.9),YD,bev=.01); hs=mat('hsA',(.98,.88,.66),.8,bump=.1); box((0,3.0,1.5),(4.4,2.4,3.0),hs,YD); poly([(-2.6,1.5,2.95),(2.6,1.5,2.95),(2.6,4.5,2.95),(-2.6,4.5,2.95),(-2.6,3,4.4),(2.6,3,4.4)],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5)],mat('rfA',(.80,.30,.24),.8,bump=.4),YD); box((0,1.79,.95),(.98,.06,1.9),mat('dkA',(.10,.06,.05),.9),YD,bev=0); [box((s*1.35,1.78,1.5),(.75,.06,.75),white,YD) for s in(-1,1)]; [box((s*1.35,1.74,1.5),(.62,.05,.62),mat('wnF',(1,.50,.10),.3,emit=1.3,bump=0),YD,bev=0) for s in(-1,1)]
dr=empty((-.47,1.72,0),YD); box((.47,0,.95),(.94,.08,1.86),mat('drA',(.20,.50,.75),.5),dr,bev=.03); ball((.82,-.07,.92),.05,brass,dr); [ball((x,y,.3),(.55,.45,.45),mat('bshA',(.26,.58,.26),.95,bump=1,scale=9),YD) for x,y in((-1.5,1.4),(1.5,1.4),(-2.4,1.3),(2.4,1.3))]
phone=empty(); box((0,0,0),(.13,.03,.24),dark,phone,bev=.02); box((0,-.018,0),(.11,.01,.20),mat('scA',(.35,1,.55),.3,emit=1.2,bump=0),phone,bev=0)
stool=empty(); cyl((0,0,.50),.24,.06,wood,stool); [seg((.08*cos(a),.08*sin(a),.48),(.20*cos(a),.20*sin(a),0),.025,dwood,stool) for a in(.8,2.4,3.9,5.5)]
ALL+=[K,pan,*FL,*smk,lid,jug,*drops,crt,fried,fb,CP,*WB,*ST,*OD,back,hob,KN,armk,clk,YD,phone,stool]
PZ=.91; PC=(SX,1.10,PZ); FT=(SX,1.10,PZ+.12); CR=(SX+.88,1.08,.87)
def kit(glow=0): sky((.95,.86,.72),.38); lights(600+80*glow,150,160+120*glow,kc=(1,.93-.12*glow,.82-.25*glow)); show(K); show(pan); pan.location=PC; show(crt); crt.location=CR; [setattr(k.rotation_euler,'y',0) for k in knobs]
HP=(-.52,.18,0)
def s_fire(t,T):
    b=cue('fire',1); f=cue('fire',1,.45); g=.80+.20*smooth((t-f)/.2)*(t>f); kit(g); flames(t,FT,.30,.55+.75*(g>.36)*g,.55+.45*g,s0=.15+.05*g); smoke(t,(SX,1.15,1.35+.5*(g>.36)*g),.18,1.2,.5+.5*g,.14)
    who(HP,.05 if t<b else .9); who(None,0,(.98,-.05,0),-.25)
    if t<b*.5: you.pose(la=(.4,.9),ra=(.4,.9),wide=1.6,head=(0,0,-.05)); panic(t)
    else: you.pose(la=(0,2.4+.3*sin(t*24)),ra=(0,2.4-.3*sin(t*24)),wide=1.8,brow=.6,hop=.12*abs(sin(t*10)),head=(-.1,0,-.6)); panic(t)
    cams(t,[(0,(.75,-5.0,1.15),(.60,-4.6,1.15),(.12,.4,1.06),40,0),(f,(-.25,-4.4,1.8),(-.15,-3.9,1.7),(.14,.5,1.14),42,0)],.015)
def s_water(t,T):
    b=cue('water',1); th=cue('water',1,.40); kit(1); who((-.62,.05,0),pi/2+.35); who(None,0,(1.0,-.05,0),-.25); 
    if t<th:
        flames(t,FT,.30,1.1,.9,s0=.18); sw=smooth((t-b)/.3); you.pose(la=(1.5,-.2),ra=(1.5,-.2),wide=1.4,brow=.3,lean=-.12+.30*sw,head=(0,0,-.2)); show(jug); jug.location=(-.12+.10*sw,-.10,.74+.16*sw); jug.rotation_euler=(0,.2+1.3*sw,.3); kid(t,wide=1.5)
        for i,o in enumerate(drops): u=(t-b-.12-.012*i)/.32; show(o,0<u<1); o.location=mix((-.02,.12,.92),(SX+.1*sin(i*2.4),1.05,1.02),max(0,min(1,u))); o.location.z+=.35*sin(pi*max(0,min(1,u))); o.scale=(.05+.02*(i%3),)*3
    else:
        q=t-th; k=smooth(q/.16); show(fb); s=1.25*k*(1+.05*sin(t*30)); fb.scale=(s,s*.9,s*1.15); fb.location=(SX,1.0,1.35+.45*k); fb.rotation_euler=(0,t*2,0); flames(t,FT,.7,1.9,1,s0=.34); r=smooth(q/.5); who((-.62-.05*r,.05-1.0*r,.55*sin(pi*min(1,q/.55))),.1); you.pose(la=(0,2.7),ra=(0,2.7),wide=2,brow=.7,lean=.25*(1-r)); who(None,0,(.80,-.75-.2*r,.4*sin(pi*min(1,q/.5))),0); kid(t,wide=1.9,flap=1.4*abs(sin(t*26)))
    cams(t,[(0,(.05,-4.9,1.7),(.05,-4.5,1.65),(.02,.4,1.05),42,0),(th,(.02,-5.8,1.8),(.02,-5.5,1.75),(.05,.2,1.12),40,0)])
def s_why(t,T):
    a2,a3=cue('why',0,.32),cue('why',0,.60); sky((.35,.3,.5),.5); lights(420,240,120); show(you.root,0); show(kev.root,0); show(back); show(CP)
    for i,o in enumerate(WB):
        x=-.72+.18*i; t0=.05+.05*(i*5%9); u=min(1,max(0,(t-t0)/.75)); z=1.75-.98*smooth(u*2) if u<.5 else .77-.57*smooth((u-.5)*2); k=1-smooth((t-a2-.03*i)/.35); show(o,k>.03 and t>t0); o.location=(x,-.02,z); o.scale=(.115*k,.10*k,(.125 if u<1 else .085)*k)
    for i,o in enumerate(ST):
        t0=a2+.05+.018*i; q=t-t0; show(o,q>0); x=-.85+1.7*((i*.618)%1); g=smooth(q/.45); up=max(0,t-a3-.01*(i%9)); o.location=(x*(1+.25*min(1,up)),-.02,.20+.42*g*((i*i*.37)%1)+up*2.6); o.scale=((.05+.075*g)*(1+1.2*min(1,up)),)*3
    if t<a3: flames(t,(0,.25,.76),.85,.42,.9,s0=.17)
    else:
        q=t-a3; flames(t,(0,.25,.76),1.0,1.6,1,s0=.30)
        for i,o in enumerate(OD): p=((q*1.35+i*.071)%1); v=(i*.618)%1*2-1; show(o,q*1.35+.3>i*.02); o.location=(v*1.5*p+.5*v,-.25-.3*(i%3)*p,.80+3.0*p-2.4*p*p); o.scale=(.075+.03*(i%3),)*3
    cams(t,[(0,(0,-4.6,1.25),(0,-4.1,1.15),(0,0,.80),42,0),(a3,(0,-5.2,1.6),(0,-5.4,1.6),(0,0,1.12),42,.0)])
def s_heat(t,T):
    f=cue('heat',0,.5); sky((.9,.88,.84),.55); lights(430,220,120); show(you.root,0); show(kev.root,0); show(KN); KN.location=(0,0,1.05); k=smooth((t-f)/.25); kn.rotation_euler=(0,2.1*(1-k),0); show(armk); a=2.1*(1-k); armk.location=(.40*sin(a)*.6+.12,-.42,1.05+.40*cos(a)*.6-.05); show(LEDk,k<.6)
    show(back); flames(t,(0,.35,1.80),.75,.62,.35+.65*(1-k),s0=.18)
    cams(t,[(0,(0,-4.3,1.3),(0,-3.9,1.25),(.02,0,1.15),42,0)])
def lidat(p,r=(0,0,0)): show(lid); lid.location=p; lid.rotation_euler=r
def s_lid(t,T):
    h=cue('lid',0,.62); b=cue('lid',1); u=smooth((t-.05)/(h-.05)); kit(1-u*.8); who((-.62,.30,0),pi/2+.45); who(None,0,(.98,-.05,0),-.25); kid(t,wide=1.3)
    L=mix((-.42,.55,1.02),(SX,1.10,PZ+.14),u); lidat(L,(0,-.12*(1-u),0)); you.pose(la=(2.05,-.1),ra=(2.05,-.2),lean=.10+.12*u,wide=1.3,brow=.2,head=(.05,0,-.1))
    if t<h: flames(t,(SX+.12*u,1.10,PZ+.12),.30*(1-.4*u),1.0,1-.35*u,s0=.17)
    else: q=t-h; [flames(t,(SX,1.0,PZ+.06),.42,.12,1-smooth(q/.3),s0=.08)]; smoke(t,(SX,1.05,PZ+.25),.30,.8,1-smooth((q-.5)/.8),.09); lid.rotation_euler=(0,.06*sin(q*40)*max(0,1-q*2),0)
    cams(t,[(0,(.0,-4.5,1.9),(.02,-4.0,1.8),(.0,.6,1.02),42,0),(h+.05,(.08,-2.9,1.75),(.10,-2.6,1.65),(.12,1.0,1.02),42,0)])
def s_wait(t,T):
    b=cue('wait',1); f=cue('wait',1,.48); kit(0 if t<f else 1); who(None,0,(.98,-.05,0),-.25)
    if t<b: who(HP,.1); you.pose(la=(.2,.9),ra=(.2,.9),blink=blink(t),head=(0,.06*sin(t*6),0),squash=.02*sin(t*12)); lidat((SX,1.10,PZ+.14)); show(clk); clk.location=(.22,.9,1.72); hnd.rotation_euler=(0,t*7,0); hnd2.rotation_euler=(0,t*1.2,0); kid(t,wide=1.0)
    else:
        q=t-b; u=smooth(q/(f-b)); who((-.60,.25,0),pi/2+.35)
        if t<f: you.pose(la=(1.95+.2*u,-.1),ra=(1.95+.2*u,-.2),lean=.18,wide=1.15,head=(.05,0,-.1)); lidat((SX-.10*u,1.08,PZ+.14+.10*u),(0,.45*u,0)); smoke(t,(SX+.25,1.0,PZ+.15),.15,.5,u,.07); kid(t,wide=1.2)
        else: r=t-f; k=smooth(r/.12); flames(t,FT,.42,1.6,k,s0=.27); who((-.62,.25-.55*smooth(r/.35),.3*sin(pi*min(1,r/.4))),.25); you.pose(la=(0,2.6+.2*sin(t*24)),ra=(0,2.6-.2*sin(t*24)),wide=1.95,brow=.7); lidat((-.1-1.1*r,.5-.9*r,1.2+2.2*r-3.2*r*r),(r*5,r*7,0)); kid(t,wide=1.9,flap=1.4*abs(sin(t*26)))
    cams(t,[(0,(.08,-4.9,1.75),(.08,-4.5,1.65),(.08,.4,1.06),42,0),(b,(.05,-3.9,1.75),(.08,-3.4,1.65),(.06,.7,1.02),42,0),(f,(.05,-4.8,1.75),(.05,-4.6,1.7),(.05,.4,1.10),42,0)])
def s_big(t,T):
    b=cue('big',1); d=cue('big',1,.36); c=cue('big',1,.66)
    if t<b: kit(1); flames(t,(SX,1.15,.9),.95,1.9,1,s0=.34); smoke(t,(SX,1.0,2.2),.8,.9,1,.30); who((-.55,-.25,0),.2); you.pose(la=(0,2.4+.3*sin(t*24)),ra=(0,2.4-.3*sin(t*24)),wide=1.9,brow=.7,head=(-.1,0,-.5)); who(None,0,(.80,-.3,0),-.25); panic(t); L=[(0,(.05,-5.2,1.75),(.05,-4.9,1.7),(.05,.4,1.12),42,0)]
    else:
        sky((.45,.70,1),.57); lights(760,170,300,kc=(1,.90,.70)); show(YD); q=t-b; r=min(1,q/(d-b)); y=1.35-1.75*r; shut=smooth((t-d)/.14); dr.rotation_euler=(0,0,-1.9*(1-shut)); smoke(t,(0,1.6,3.1),1.2,1.6,1,.26)
        if shut<1: flames(t,(0,1.9,.1),.4,1.3,1,n=24,s0=.22)
        you.root.location=(-.36,y,0); you.root.rotation_euler=(0,0,0); who(None,0,(.42,y-.15,0),0)
        if t<d: you.pose(la=(1.2*sin(t*18),.4),ra=(-1.2*sin(t*18),.4),hop=.12*abs(sin(t*18)),wide=1.7,brow=.6); you.legs.rotation_euler=(.6*sin(t*18),0,0); kid(t,wide=1.7,hop=.10*abs(sin(t*18)),flap=.8*abs(sin(t*20)))
        else: you.pose(la=(.3,.35),ra=(2.1,-.35),wide=1.3,brow=.3,head=(0,.12,-.05)); show(phone,t>c-.2); phone.location=(-.04,y-.42,1.0); phone.rotation_euler=(0,.2,-.2); kid(t,wide=1.3)
        L=[(0,(.0,-6.0,1.5),(.0,-5.6,1.45),(.02,.2,1.12),40,0)]
    cams(t if t<b else t-b,L)
def s_end(t,T):
    b,c,d,e,f=[cue('end',i) for i in(1,2,3,4,5)]; kit(0); show(fried); fried.location=PC; show(stool); stool.location=(.92,.05,0); kz=.53
    up=smooth((t-c-.1)/.4); L_=mix((SX,1.10,PZ+.14),(-.12,.66,1.10),up); lidat(L_,(0,-.4*up,0)); smoke(t,(SX,1.05,PZ+.2),.15,.7,up*.35,.08)
    who((-.55,.28,0),.2 if t<c else (1.6 if t<e else 1.15)); who(None,0,(.92,.05,kz),-.3)
    if t<b: you.pose(la=(.3,.4),ra=(1.9,-.45),head=(.10,.1,0),blink=1,squash=.05*sin(t*8))
    elif t<c: you.pose(la=(0,2.4),ra=(0,2.4),hop=.12*abs(sin(t*11)))
    elif t<e: you.pose(la=(1.4,-.1),ra=(1.4,-.2),lean=.10,wide=1.1,head=(.12,0,0))
    else: you.pose(la=(1.1,0),ra=(1.1,0),wide=1.8,brow=.6,head=(0,0,-.75))
    k=smooth((t-e)/.35); kid(t,wide=1.1) if t<d else kev.pose(wide=1.0+.95*k,head=(.12*(1-k) if t<e else 0,0,(.9 if t<e+.35 else .9*(1-smooth((t-e-.35)/.25)))*-1),hop=0)
    if t>=f: kev.pose(wide=1.95,head=(0,.10*smooth((t-f)/.3),.15)); 
    G2=(t>=e); show(crt); crt.location=CR if not G2 else (.90,-.24,kz+.02); crt.rotation_euler=(0,0,-.2 if G2 else 0); crt.scale=(.85,)*3 if G2 else (1,)*3
    if d<=t<e: show(lid,0); [show(o,0) for o in smk]; show(you.root,0); show(kev.root,0); show(stool,0)
    cams(t,[(0,(.10,-5.3,1.75),(.10,-4.9,1.65),(.12,.4,1.02),42,0),(c,(.12,-3.9,2.0),(.14,-3.3,2.05),(.12,.8,1.0),42,0),(d,(.20,-.55,2.25),(.20,-.45,2.15),(.18,1.05,.95),40,0),(e,(.45,-4.4,1.45),(.62,-3.5,1.30),(.50,.05,1.0),42,0),(f,(.80,-3.2,1.22),(.86,-2.4,1.12),(.88,0,.88),42,0)])
import stage; _r=stage.reset
def reset2(): _r(); [setattr(o,'rotation_euler',(0,0,0)) for o in(lid,jug,crt,fb,lid)]; crt.scale=(1,1,1)
stage.reset=reset2
if __name__=='__main__': run(globals())
