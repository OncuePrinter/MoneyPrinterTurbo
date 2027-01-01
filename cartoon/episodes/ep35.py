"""Episode 35: knocked-out tooth."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H,'..','kit')]
from home import *
cams=framed(.12)
F_=field(seed=35); fn=fence(); en=mat('enm',(.98,.97,.92),.12,bump=0); rt=mat('root',(.93,.78,.50),.5,bump=.2); gum=mat('gum',(.92,.38,.42),.35,bump=.2); gm2=mat('gum2',(.80,.25,.30),.4,bump=.2)
def tooth(root=1,face=1,k=1):
    e=empty(); ball((0,0,.16),(.20,.17,.20),en,e); [ball((s*.085,0,.30),(.105,.13,.10),en,e) for s in(-1,1)]
    if root: [cone((s*.085,0,.06),(s*.135,0,-.36),.095,.022,rt,e) for s in(-1,1)]; [ball((s*.135,0,-.36),.024,rt,e) for s in(-1,1)]
    if face: [(ball((x,-.165,.17),(.040,.022,.052),dark,e),ball((x+.012,-.185,.19),(.012,.01,.014),white,e)) for x in(-.07,.07)]; seg((-.03,-.168,.075),(.03,-.168,.075),.010,dark,e)
    return reg(e)
TO=tooth(); BT=tooth(0); AT=tooth(1,0)
NV=backdrop((.10,.36,.42),35); stk=empty(); seg((0,0,0),(0,0,1.0),.030,wood,stk); seg((0,0,0),(-.30,0,-.03),.035,wood,stk); puck=reg(cyl((0,0,0),.10,.055,dark))
# big mouth
MG=empty(); [ball((.20*i,.08*abs(i)**1.4*.5,.0+.035*abs(i)**1.5),(.17,.22,.20),gum,MG) for i in range(-5,6)]; 
for i in range(-4,5): box((.27*i*.82,.05*abs(i)*.6-.06,-.26+.035*abs(i)**1.4),(.205,.15,.34-.02*abs(i)),en,MG,bev=.06)
slot=ball((0,-.13,-.10),(.085,.05,.07),gm2,MG); cloth=reg(box((0,0,0),(.62,.34,.16),mat('clt',(.35,.65,.95),.95,bump=.6,scale=16),bev=.07)); MG2=empty(); [box((.27*i*.82,.05*abs(i)*.6-.06,.26-.035*abs(i)**1.4),(.20,.15,.30-.02*abs(i)),en,MG2,bev=.06) for i in range(-4,5)]; [ball((.20*i,.08*abs(i)**1.4*.5,-.02-.035*abs(i)**1.5),(.17,.22,.20),gum,MG2) for i in range(-5,6)]
gls=empty(); cyl((0,0,.36),.34,.72,mat('gls',(.85,.95,1),.02,alpha=.20,bump=0),gls,r2=.38); cyl((0,0,.02),.33,.04,mat('glb',(.7,.85,.95),.1,alpha=.5,bump=0),gls); mlk=cyl((0,0,0),.325,.50,mat('mlk',(.98,.97,.94),.35,bump=0),r2=.35); wtr=cyl((0,0,0),.325,.50,mat('wgl',(.35,.70,.98),.05,alpha=.45,bump=0),r2=.35); crt=empty(); box((0,0,.36),(.44,.44,.72),white,crt,bev=.02); poly([(-.22,-.22,.72),(.22,-.22,.72),(.22,.22,.72),(-.22,.22,.72),(-.22,0,1.0),(.22,0,1.0)],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5)],mat('mcb',(.25,.50,.90),.5),crt); box((0,-.225,.34),(.45,.01,.30),mat('mcb',(0,0,0)),crt,bev=0); ball((0,-.235,.34),(.11,.01,.11),white,crt); [ball((x,-.24,y),(.035,.01,.03),dark,crt) for x,y in((-.04,.37),(.05,.31))]
TBL=table(2.4,.9,.62); R_=room((.55,.82,.84),(.78,.80,.84),seed=35); wi=window(); pc=picture((.98,.80,.50)); ch=empty(); cmt=mat('dch',(.25,.60,.75),.4,bump=.1); box((0,0,.55),(.75,.72,.18),cmt,ch,bev=.08); box((0,.36,1.05),(.72,.18,1.0),cmt,ch,bev=.08,rot=(-.18,0,0)); cyl((0,0,.25),.10,.5,steel,ch); cyl((0,0,.03),.38,.06,steel,ch); doc=Pal((.95,.97,.98),(.12,.10,.10),(.90,.68,.52)); box((0,-.235,-.10),(.30,.05,.17),mat('msk',(.55,.85,.95),.8),doc.head,bev=.05); mir=empty((0,0,-.36),doc.a[0]); seg((0,0,0),(0,-.34,0),.016,steel,mir); cyl((0,-.38,0),.07,.015,steel,mir); dlp=empty(); seg((0,.4,2.6),(0,-.25,2.35),.03,steel,dlp); ball((0,-.30,2.28),(.22,.16,.08),white,dlp); ball((0,-.30,2.23),(.16,.11,.05),mat('dlg',(1,.97,.85),.3,emit=5,bump=0),dlp)
clk=empty(); cyl((0,0,0),.42,.08,white,clk,rot=(pi/2,0,0)); torus((0,-.02,0),.42,.045,redm,clk,rot=(pi/2,0,0)); [box((.34*sin(i*pi/6),-.05,.34*cos(i*pi/6)),(.025,.02,.07),dark,clk,rot=(0,i*pi/6,0),bev=0) for i in range(12)]; hnd=empty((0,-.06,0),clk); seg((0,0,0),(0,0,.30),.018,dark,hnd); ball((0,-.06,0),.035,dark,clk); pie=empty((0,-.045,0),clk); [box((.13*sin(a),0,.13*cos(a)),(.03,.008,.27),mat('pie',(.35,.85,.40),.6,emit=.3,bump=0),pie,rot=(0,a,0),bev=0) for a in [i*pi/40 for i in range(41)]]
pac=empty(); torus((0,0,0),.10,.022,mat('pcf',(.95,.45,.65),.4),pac,rot=(pi/2,0,0)); ball((0,.10,0),(.12,.03,.09),mat('pcf',(0,0,0)),pac); XX=starz(7)
# Kevin's human teeth
KT=empty((0,-.16,.0),kev.head); [box((x,-.075-.0*abs(x),.022),(.052,.035,.072),en,KT,bev=.012) for x in(-.11,-.055,0,.055,.11)]; [box((x,-.075,-.052),(.052,.035,.062),en,KT,bev=.012) for x in(-.11,-.055,0,.055,.11)]; ball((0,-.05,.055),(.155,.05,.035),gum,KT); ball((0,-.05,-.088),(.15,.05,.03),gum,KT)
hl=ball((.05,-.335,.04),(.02,.01,.02),dark,you.head)
KS=empty((.19,-.05,.17),kev.body); seg((0,0,0),(.10,-.10,-.42),.018,wood,KS); seg((.10,-.10,-.42),(-.10,-.20,-.44),.022,wood,KS)
ALL+=[stk,MG,cloth,MG2,gls,mlk,wtr,crt,ch,doc.root,dlp,clk,pac,KT,hl,KS]
def yard(t): day(); show(F_); fn.location=(0,3.5,0); show(fn)
def shine(t,p,r=.5,n=7):
    for i,o in enumerate(XX[:n]): a=i*2*pi/n+t*.8; o.location=(p[0]+r*cos(a),p[1]+.1,p[2]+r*sin(a)); o.scale=(.07+.035*sin(t*7+i*2),)*3; o.rotation_euler=(0,t+i,0); show(o)
def s_tooth(t,T):
    b=cue('tooth',1); yard(t); hit=.42; who((-.42,-.30,0),.15); k=t>hit; who(None,0,(.60,-.75,0),.45 if t<1.0 else .0); show(KS); KS.rotation_euler=(-1.3*smooth((t-.02)/.16)+.5*smooth((t-.4)/.3),0,.3)
    if t<hit: put3(puck,arc((.45,-1.0,.10),(-.38,-.72,1.35),smooth((t-.10)/.32),.05),(t*20,0,0)); you.pose(la=(.2,.5),ra=(.2,.5),wide=1.1,brow=-.05)
    else:
        q=t-hit; put3(puck,arc((-.38,-.72,1.35),(-1.5,-1.3,.03),min(1,q/.6),.3),(q*15,0,0)); show(puck,q<.6); z=(1.35+2.1*q-1.05*q*q); put3(TO,(-.30+.33*min(q,1.6),-.95,max(.45,z)),(q*2.5,q*5.5,0),.62); shine(t,(-.30+.33*min(q,1.6),-.90,max(.45,z)),.42); show(hl); you.pose(la=(0,1.9),ra=(0,1.9) if q<.5 else (2.35,-.45),wide=1.9,brow=.6,head=(-.5*max(0,1-q*2.2)-.08,0,.1*sin(t*15)),lean=-.2*max(0,1-q*2),hop=.15*sin(pi*min(1,q/.4)))
    kid(t,wide=1.3 if k else .9,hop=.10*abs(sin(t*9))*k,head=(-.25*k,0,0)); cams(t,[(0,(.05,-5.3,1.5),(.05,-4.9,1.5),(.03,0,1.20),38,0)],.06*sin(t*45)*max(0,1-abs(t-hit-.1)*6)*(t>hit))
def table2(t,c=0): studio((.14,.44,.50)); show(NV); show(you.root,0); put3(TBL,(0,.3,0))
def glove(p,r=(0,0,0),k=1): put3(GV,p,r,k)
GV=empty(); ball((0,0,0),(.17,.15,.16),MATS['mitt'] if 'mitt' in MATS else redm,GV); ball((-.13,-.03,-.10),(.055,.055,.11),MATS['mitt'] if 'mitt' in MATS else redm,GV,rot=(0,.3,0)); ball((.10,-.03,-.13),(.06,.06,.11),MATS['mitt'] if 'mitt' in MATS else redm,GV,rot=(0,-.25,0)); seg((.0,0,.10),(.25,.15,.60),.15,MATS['jacket'],GV); torus((.03,.02,.16),.14,.05,MATS['jacket'],GV); ALL.append(GV)
def s_top(t,T):
    b,c=cue('top',1),cue('top',2); table2(t); k=smooth((t-.15)/.35); l=smooth((t-.55)/.4); z=1.08+.55*l; put3(TO,(-.12,-.25,z),(0,pi*0+.05*sin(t*6),.15*sin(t*2)),1.35); glove((-.12+.02,-.25,z+.72+.9*(1-k)),(0,0,0),1.15); who(None,0,(.72,-.85,0),.3); kid(t,wide=1.1,head=(-.3,0,.2*sin(t*5))); shine(t,(-.12,-.1,z+.2),.62) if b<t<c else None
    cams(t,[(0,(.05,-5.0,1.5),(.03,-4.4,1.5),(.03,0,1.34),38,0)],0)
def s_rinse(t,T):
    b,c,d=[cue('rinse',i) for i in(1,2,3)]; table2(t); sc=t>=c; x=-.12+(.06*sin(t*42) if sc and t<d+.3 else 0); put3(TO,(x,-.25,1.42),(0,.2+.2*sin(t*42)*sc*(t<d+.3),0),1.3); dt=t<b+.55; [show(o,dt or (sc and 0)) for o in DT]; DTE.location=TO.location; DTE.rotation_euler=TO.rotation_euler; DTE.scale=TO.scale
    if b<=t<c: stream(WD,t*1.4,(-.12,-.3,2.5),(0,0,-1.0),2.0,.085,1.0,.04,1,24); burst(WD2,(t*2.2)%.8,(-.12,-.35,1.72),.5,.7,2.2,.05,.7)
    if sc:
        put3(BR,(x*-1+.18,-.55,1.45+.10*sin(t*42)),(0,.5,0),1.25); show(BR,t<d+.3)
        for i,o in enumerate(CE): a=i*1.9; u=max(0,t-d+.1-.03*i); ok=t>=d-.1; put3(o,(-.12+.30*cos(a)+.5*u*cos(a),-.55,1.25+.22*sin(a)+(.9*u-1.6*u*u)),(0,0,u*5),.95*pop(t-d+.1) if ok else .01); show(o,ok)
    who(None,0,(.74,-.85,0),.3); kid(t,wide=1.6 if sc else 1.0,head=(-.25,0,.3*sin(t*(14 if sc else 4))),flap=.7*abs(sin(t*18))*sc); cams(t,[(0,(.05,-4.9,1.5),(.03,-4.5,1.5),(.03,0,1.34),38,0)],0)
dm=mat('dirt',(.35,.22,.12),.95,bump=.6); DTE=empty(); DT=[ball(p,r,dm,DTE) for p,r in(((-.12,-.13,.27),.05),((.13,-.12,.10),.045),((-.11,-.05,-.15),.05),((.12,-.06,-.22),.045),((.02,-.17,.33),.035),((.0,-.15,-.0),.04))]; WD=pool(24,mat('wdr',(.45,.78,1),.05,emit=.25,alpha=.7,bump=0)); WD2=pool(14,MATS['wdr']); BR=empty(); seg((0,0,0),(.75,0,.35),.045,mat('brh',(.95,.35,.65),.4),BR); box((-.03,0,.10),(.30,.10,.12),white,BR,rot=(0,-.44,0),bev=.02); CE=[]
for i in range(9): e=empty(); ball((0,0,0),(.065,.04,.065),mat('cel',(1,.55,.62),.4,emit=.3,bump=.2),e); [ball((x,-.04,.012),(.013,.008,.017),dark,e) for x in(-.022,.022)]; CE.append(e)
ALL+=[DTE,BR,*CE]
def s_back(t,T):
    b,c=cue('back',1),cue('back',2); studio((.14,.44,.50)); show(NV); show(you.root,0); k=smooth((t-.10)/.5); up=smooth((t-c)/.3); dn=.35*(1-up) if t>=c-.1 else 0; put3(MG2,(-.02,.0,.90-.0*dn),(0,0,0),1.25); [show(o,0) for o in GAP]; e=.02*sin(t*40)*(1-k); z=2.0-.85*k
    put3(AT,(-.02+e,-.10,z),(0,0,0),(1.0,.9,.95)); put3(GV,(-.02+e,-.22,z+.66+1.2*smooth((t-b-.3)/.3)),(0,0,0),1.0); show(GV,t<b+.6); shine(t,(-.02,-.25,1.38),.62) if b<t<c else None
    if t>=c-.1: put3(MG,(-.02,-.02,2.06+1.1*(1-up)),(0,0,0),1.25); show(slot,0); put3(cloth,(-.02,-.34,1.50+.9*(1-up)),(0,0,0),(1.5,1,1.0-.25*up*abs(sin(t*6))))
    who(None,0,(.88,-.95,0),.4); kid(t,wide=1.3 if t<b else 1.8,head=(-.3,0,.15*sin(t*6)),hop=.07*abs(sin(t*9))*(b<t<c)); cams(t,[(0,(.05,-5.2,1.5),(.03,-4.8,1.5),(.05,0,1.30),38,0)],0)
def s_milk(t,T):
    b,c,d=[cue('milk',i) for i in(1,2,3)]; table2(t); G=(-.22,-.05,.68); wat=c<=t<d-.02; put3(gls,G,(0,0,0),1.25); put3(mlk,(G[0],G[1],G[2]+.38),(0,0,0),1.22); show(mlk,not wat); put3(wtr,(G[0],G[1],G[2]+.38),(0,0,0),1.22); show(wtr,wat); put3(crt,(.62,.25,.68),(0,0,-.25),.95)
    dr=b+.18; u=(t-dr)/.28
    if t<dr: put3(TO,(G[0],-.15,2.02),(0,.1*sin(t*8),0),.95)
    elif t<c: z=max(1.40,2.02-.62*min(1,u)**2)+.03*sin(t*6)*(u>1); put3(TO,(G[0],-.10,z),(0,.15*sin(t*4),0),.95); burst(WP,t-dr-.22,(G[0],-.1,1.45),.5,.9,2.4,.06,.8,16)
    elif wat: put3(TO,(G[0],-.10,1.20-.10*smooth((t-c)/.3)),(0,.5,0),.95)
    else: put3(TO,(G[0],-.10,1.42+.05*abs(sin(t*6))),(0,.25*sin(t*6),0),.95); shine(t,(G[0],-.25,1.5),.60)
    who(None,0,(.74,-.95,0),.35); kid(t,wide=1.2 if not wat else 1.6,head=(-.2,0,.25*sin(t*6) if not wat else .6*sin(t*16))); cams(t,[(0,(.05,-5.1,1.5),(.03,-4.7,1.5),(.03,0,1.30),38,0)],0)
def s_dent(t,T):
    indoor(1,0); show(R_); put3(wi,(-.5,2.18,2.0)); put3(ch,(-.35,.35,0),(0,0,.15),1.1); put3(dlp,(-.35,.35,.05)); who((-.37,.15,.30),.1); you.pose(sit=1,la=(.3,.3),ra=(.3,.3),wide=1.5,brow=.4,head=(-.25,0,.12*sin(t*12))); doc.at(.48,.35,0,-.75,1.15); doc.pose(la=1.55+.08*sin(t*9),ra=.4,head=(.15,0,.1),mouth=1); put3(clk,(.70,2.1,2.42),(0,0,0),1.0*pop(t-.1)+.01); a=pi*smooth((t-.2)/1.4); hnd.rotation_euler=(0,a,0); [show(o,i*pi/40<=a) for i,o in enumerate(pie.children)]; who(None,0,(.45,-.85,0),-.1); kid(t,wide=1.1,head=(0,0,.3*sin(t*4)))
    cams(t,[(0,(.05,-5.3,1.55),(.05,-4.9,1.5),(.05,0,1.26),38,0)],0)
def s_baby(t,T):
    b,c=cue('baby',1),cue('baby',2); studio((.14,.44,.50)); show(NV); show(you.root,0); put3(MG2,(-.02,.0,.95),(0,0,0),1.25); [show(o,0) for o in GAP]; 
    if t<c: z=1.62+.04*sin(t*5); put3(BT,(-.02,-.25,z+.05),(0,.15*sin(t*5),0),.95*pop(t-.05)+.01); put3(pac,(-.02,-.52,z+.12),(0,.15*sin(t*5),0),.01); shine(t,(-.02,-.1,z+.2),.45,5) if t<b else None
    else: k=smooth((t-c-.05)/.5); show(BT,0); put3(AT,(-.02,-.10,.62+.58*k),(0,0,0),(1.0,.9,.95)); shine(t,(-.02,-.25,1.4),.5) if k>.9 else None
    who(None,0,(.88,-.95,0),.4); kid(t,wide=1.1 if t<c else 1.7,head=(-.2,0,.2*sin(t*5)),hop=.07*abs(sin(t*9))*(t>c)); cams(t,[(0,(.05,-5.2,1.5),(.03,-4.8,1.5),(.05,0,1.28),38,0)],0)
GAP=[MG2.children[4]]
def s_end(t,T):
    b,c,d,e,f=[cue('end',i) for i in(1,2,3,4,5)]; yard(t); m=t>=c-.05; g=t>=e-.12; q=t-e+.12
    who((-.50,-.55,0),.1 if t<c else .8); you.pose(**(dict(la=(0,2.1),ra=(0,2.1),hop=.08*abs(sin(t*11))) if t<c else dict(la=(.1,.4),ra=(1.5,.35)) if not g else dict(la=(0,1.9),ra=(0,1.9),hop=.18*max(0,sin(pi*min(1,q/.3))))),wide=1.0 if t<c else 1.2 if not g else 1.9,brow=-.1 if t<c else 0 if not g else .6,head=(-.2 if t<c else .12 if not g else -.15,0,.12*sin(t*18)*g),lean=-.15*g)
    who(None,0,(.55,-.75,.0),-.1 if not m else -.15); show(KS,t<c); kid(t,wide=1.0 if not g else 1.7,head=(-.15*(d<t<e),0,.25*sin(t*3) if not g else .12*sin(t*5)),hop=.03*abs(sin(t*6))); show(KT,g); KT.scale=(1.25*max(.05,pop(q,.2)),)*3; shine(t,(.50,-1.05,.78),.36,5) if g else None
    cams(t,[(0,(.05,-5.5,1.5),(.05,-5.2,1.5),(.0,0,1.17),38,0),(c-.05,(.12,-4.9,1.4),(.1,-4.6,1.4),(.02,0,1.12),38,0),(e-.12,(.42,-3.9,1.15),(.45,-3.3,1.1),(.28,-.4,1.02),38,0)],.01)
_r=stage.reset
def reset2(): _r(); you.root.rotation_euler=(0,0,0); KT.scale=(1,1,1)
stage.reset=reset2
if __name__=='__main__': run(globals())
