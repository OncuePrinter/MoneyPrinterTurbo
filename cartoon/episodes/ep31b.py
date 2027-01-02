"""Episode 31: earthquake."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H,'..','kit')]
from home import *
cams=framed(.12); q_=random.Random(4); cam0=stage.camera
R_=room(seed=31); wi=window(); pc=picture(); lp=lamp(); so=sofa(); dr,pan=door(); tb=table(); bd=bed(); pl=pillow()
wash=empty(); wm_=mat('wsh',(.93,.95,.98),.25,bump=0); box((0,0,.48),(.86,.74,.94),wm_,wash,bev=.05); torus((0,-.38,.44),.25,.045,steel,wash,rot=(pi/2,0,0)); drum=cyl((0,-.375,.44),.24,.04,mat('wgl',(.30,.55,.72),.08,bump=0),wash,rot=(pi/2,0,0),bev=0); CLO=[ball((0,0,0),(.075,.03,.06),m,wash) for m in(redm,mat('jacket',(0,0,0)),mat('hat',(0,0,0)))]; box((0,-.375,.86),(.74,.03,.13),mat('wpn',(.35,.40,.48),.4),wash,bev=.01); ball((.27,-.40,.86),.045,brass,wash); led=ball((-.27,-.40,.86),.028,mat('led',(1,.15,.1),.3,emit=5,bump=0),wash)
shelf=empty(); [box((0,0,z),(1.2,.34,.05),wood,shelf,bev=.01) for z in(0,.6)]; VA=[reg(cyl((0,0,.14),.09,.28,mat('vas%d'%i,c,.3,bump=0),r2=.12)) for i,c in enumerate(((.9,.35,.3),(.25,.6,.75),(.95,.75,.25),(.5,.7,.4)))]
DU=pool(26,mat('dust',(.82,.78,.72),1,bump=.5)); CH_=[reg(box((0,0,0),(q_.uniform(.06,.22),q_.uniform(.06,.16),.06),mat('pls',(.94,.92,.88),.9),bev=.01)) for _ in range(18)]; cr=[seg((x,2.19,z),(x2,2.19,z2),.014,dark,None) for x,z,x2,z2 in((.7,3.1,.95,2.7),(.95,2.7,.85,2.4),(.85,2.4,1.1,2.1),(.95,2.7,1.25,2.6))]; cre=empty(); [setattr(o,'parent',cre) for o in cr]
gls=mat('gls_',(.70,.90,.98),.05,alpha=.75,bump=0,emit=.2); GL=[reg(poly([(0,0,0),(.16,0,.05),(.05,0,.22)],[(0,1,2)],gls,solid=.015)) for _ in range(14)]
# elevator car
LF=empty(); pm=mat('lfp',(.72,.60,.46),.45,bump=.1); mt_=mat('lfm',(.70,.73,.78),.3,metal=.5,bump=0); box((0,-.5,-.05),(3.6,4.5,.1),mat('lff',(.40,.42,.50),.5),LF,bev=0); box((0,1.25,1.6),(3.6,.1,3.4),pm,LF,bev=0); [box((s*1.45,.2,1.6),(.1,2.2,3.4),mt_,LF,bev=0) for s in(-1,1)]; box((0,1.15,.95),(2.8,.06,.08),brass,LF); box((0,.3,3.2),(3,2.2,.1),white,LF,bev=0)
PB=empty(); box((0,0,0),(.62,.05,1.15),mt_,PB,bev=.02); BT=[]; BOn=mat('bon',(1,.80,.15),.3,emit=3.5,bump=0); BOf=mat('bof',(.90,.92,.95),.3,bump=0)
for i in range(10): x,z=(-.14,.14)[i%2],-.42+.20*(i//2); a=cyl((x,-.03,z),.075,.05,BOf,PB,rot=(pi/2,0,0),bev=.01); b=cyl((x,-.035,z),.080,.05,BOn,PB,rot=(pi/2,0,0),bev=.01); BT.append((a,b))
dL,dR=[reg(box((0,0,1.3),(1.35,.08,2.6),mt_,bev=.01)) for _ in range(2)]; hall=backdrop((.90,.84,.66),31)
# rubble
RU=empty(); cn=mat('con_',(.70,.68,.65),.95,bump=.7,scale=5); [box((x,y,z),(a,b,c),cn,RU,rot=(r1,r2,r3),bev=.05) for x,y,z,a,b,c,r1,r2,r3 in((-1.35,.5,.5,.9,1.0,1.1,.1,.3,.2),(1.35,.6,.6,.8,1,1.3,-.1,-.3,.1),(0,.5,2.02,3.3,1.5,.28,.05,.12,0),(-.2,1.6,1.0,3.5,.2,2.6,0,0,0),(1.0,-.55,.12,.6,.5,.35,.2,.2,.6),(-1.15,-.65,.12,.5,.5,.3,.1,.3,.2),(.2,-1.2,.05,.35,.3,.18,.3,.1,.9))]; box((0,-1,-.05),(9,9,.1),cn,RU,bev=0); pipe=empty(); cyl((0,0,1.1),.075,2.3,mat('cop',(.85,.48,.28),.25,metal=.7,bump=0),pipe); [torus((0,0,z),.085,.028,brass,pipe) for z in(.35,1.55)]
spn=empty(); cyl((0,0,.20),.028,.42,steel,spn); ball((0,0,.43),(.08,.03,.08),steel,spn)
SW=[torus((0,0,0),.20,.026,mat('snd',(1,.95,.70),.4,emit=1.8,bump=0)) for _ in range(4)]; zz=None
ALL+=[wash,shelf,cre,LF,PB,RU,pipe,spn,*SW]
def quake(t,a=1,f=1): return (a*.045*sin(t*41)+a*.03*sin(t*67+1),a*.03*sin(t*53+2))
def living(t,a=1):
    dx,dz=quake(t,a); indoor(); show(R_); R_.location=(dx,0,dz*.6); put3(wi,(-.15+dx,2.18,1.75+dz)); put3(pc,(1.48+dx,2.17,1.95+dz),(0,.35*sin(t*9)*a,0)); put3(lp,(1.95+dx,1.6,dz),(0,.10*sin(t*15)*a,0)); put3(so,(1.05+dx,1.55,dz)); put3(dr,(-1.72+dx,2.18,dz)); pan.rotation_euler.z=-.12-.10*abs(sin(t*19))*a; show(cre,a>0)
    for i,o in enumerate(CH_): u=(t*1.1+i*.618)%1; show(o,a>.3); o.location=(-2+4*((i*.377)%1),-.4+2.0*((i*.21)%1),max(.03,3.9-5*u*u)); o.rotation_euler=(t*5+i,t*4,i)
def washer(t,x,y,a=1,k=1):
    show(wash); wash.location=(x+.03*sin(t*49)*a,y,.03*abs(sin(t*37))*a); wash.rotation_euler=(0,.035*sin(t*43)*a,-.12)
    for i,o in enumerate(CLO): b=t*7+i*2.1; o.location=(.15*cos(b),-.40,.44+.15*sin(b))
def rider(t,x,y,a=1,**k): who(None,0,(x+.02*sin(t*49)*a,y,.965+.03*abs(sin(t*37))*a),-.1); kid(t,**{**dict(hop=.05*abs(sin(t*29))*a,flap=.3+.5*abs(sin(t*21))*a,wide=1.3+.3*a,head=(0,0,.2*sin(t*31)*a)),**k})
def s_shake(t,T):
    living(t,1.9); washer(t,.66,-.20,1.5); rider(t,.66,-.20,1.5); dx,dz=quake(t,1.8); cre.scale=(1,1,1); who((-.48+dx,-.55,.05*abs(sin(t*21))),.12); you.pose(la=(0,2.0+.5*sin(t*23)),ra=(0,2.0-.5*sin(t*23)),wide=1.9,brow=.65,head=(.08*sin(t*37),.12*sin(t*29),.3*sin(t*7)),hop=.07*abs(sin(t*21)),lean=.11*sin(t*19))
    lp.rotation_euler=(0,-.25-.20*sin(t*9),0); so.location.z=.14*abs(sin(t*15)); so.rotation_euler.y=.06*sin(t*15)
    for i,o in enumerate(VA): u=(t*.9+.18+i*.27)%1; show(o); o.location=(-1.5+1.05*i+.3*u,-.15-.2*(i%2),max(.1,2.75-3.0*u*u)); o.rotation_euler=(t*6+i,t*5,i)
    for i,o in enumerate(CH_[:9]): u=(t*1.25+i*.618)%1; o.location=(-1.5+3.0*((i*.377)%1),-.9,max(.03,3.3-3.6*u*u)); o.scale=(1.5,1.5,1.5)
    cams(t,[(0,(.0+dx,-5.3,1.45+dz),(.0+dx,-4.9,1.4+dz),(.03,0,1.20),38,0)],.035*sin(t*31))
def s_door(t,T):
    b,c=cue('door',1),cue('door',2); living(t,.9); dx,dz=quake(t,.9); washer(t,1.05,.9,.8); rider(t,1.05,.9,.8)
    if t<b:
        x=-.1-.55*smooth(t/.6); who((x+dx,.5,0),-1.0 if t<.75 else .2); you.pose(la=(1.1*sin(t*15),.3) if t<.6 else (0,2.2),ra=(-1.1*sin(t*15),.3) if t<.6 else (0,2.2),wide=1.7,brow=.4); 
        for i,o in enumerate(GL): u=(t*1.5+i*.618)%1; show(o); o.location=(-1.7+.9*((i*.37)%1),1.2,2.6-2.8*u); o.rotation_euler=(t*6+i,i,t*3)
        cams(t,[(0,(-.1+dx,-5.0,1.45),(-.15+dx,-4.7,1.4),(-.45,0,1.20),38,0)],.02*sin(t*29))
    else:
        q=t-b; pan.rotation_euler.z=-1.45; who((-1.28+dx*1.6,1.45,0),.15); you.pose(la=(0,1.55),ra=(0,1.55),wide=1.5,brow=.4,head=(0,0,.2*sin(t*9))); k=min(1,max(0,(t-c+.35)/.22)); k2=max(0,t-c-.0)
        pz=2.25-.55*k*k if k<1 else 1.70; H_=reg2[0]; show(H_,t>c-.4); H_.location=(-1.28+.25*min(k2,1)*(k>=1)+.0,1.22,(2.35-.62*k*k)+.25*sin(min(pi,k2*9))*(k>=1)); H_.rotation_euler=(0,.25+.9*min(k2*2,1)*0,.1); 
        if k>=1: you.pose(la=(0,1.1),ra=(0,1.1),wide=1.1,brow=.5,squash=.14*max(0,1-k2*3),head=(0,0,.3*sin(t*5))); [setattr(o,'location',o.location) for o in star]; dizzy(star,t,(-1.28,1.3,2.0),.45,.09)
        cams(q,[(0,(-.7+dx,-3.9,1.5),(-.75+dx,-3.5,1.45),(-.88,1,1.28),38,0)],.02*sin(t*29))
reg2=[reg(box((0,0,0),(1.5,.45,.16),skirt,bev=.03))]; star=starz(5)
def s_table(t,T):
    b,c=cue('table',1),cue('table',2); living(t,1); dx,dz=quake(t,1); mv=.0 if t<c else .30*sin((t-c)*4.2); tx=-.05+dx+mv; put3(tb,(tx,-.15,dz*.3),(0,0,.03*sin(t*11))); k=smooth(t/(b*.55)); x=-1.35*(1-k)+(-.38)*k+dx*.6+mv; gr=smooth((t-b)/.2); who((x,-.25,0),.25+.9*(1-k)); you.root.scale=(.80,)*3; you.pose(sit=1*k,la=(.5,.2+.0),ra=(.4,1.35*gr+.2),wide=1.5,brow=.3,lean=.10*k,head=(0,0,.15*sin(t*5)),hop=-.0)
    kx=(1.4*(1-smooth((t-.25)/(b*.6)))+.30*smooth((t-.25)/(b*.6)))+mv+dx*.6; who(None,0,(kx,-.35,0),-.25); kid(t,run=t*22 if t<b else None,wide=1.6,flap=.6*abs(sin(t*19))); 
    for i,o in enumerate(CH_[:9]): u=(t*1.6+i*.618)%1; o.location=(tx-.8+1.6*((i*.377)%1)+(.5*(u-.55) if u>.55 else 0)*(-1)**i,-.5+.5*((i*.3)%1),3.2-3.9*u if u<.55 else max(.03,1.06+.5*(u-.55)-4*(u-.55)**2))
    cams(t,[(0,(.05,-5.2,1.15),(.05,-4.7,1.05),(.0,0,.92),38,0)],.02*sin(t*33))
def s_bed(t,T):
    b,c=cue('bed',1),cue('bed',2); living(t,1); dx,dz=quake(t,1); show(so,0); show(lp,0); show(wash,0); put3(bd,(.10+dx,.05,dz*.8+.02*abs(sin(t*31))),(0,0,.05)); k=smooth((t-c-.15)/.22); lie(t,(.62+dx,.0,.66+dz),pi/2); you.root.rotation_euler=(-pi/2,0,pi/2+.05); you.root.location=(.66+dx,.0,.74+dz); you.pose(la=(2.4*k+.2,.3),ra=(2.4*k+.2,.3),wide=1.7,brow=.5,head=(0,.15*sin(t*23),0)); put3(pl,((-.82)*(1-k)+(-.52)*k+dx,-.16*k,.68*(1-k)+1.12*k+.25*sin(pi*k)+dz),(.5*k,.1,pi/2+.05)); who(None,0,(.98+dx,-.05,.60+dz),-.3); kid(t,hop=.10*abs(sin(t*23)),flap=.9*abs(sin(t*19)),wide=1.6)
    cams(t,[(0,(.05,-4.9,2.3),(.0,-4.5,2.15),(.05,0,.98),38,0)],.02*sin(t*33))
def s_lift(t,T):
    b,c=cue('lift',1),cue('lift',2); dx,dz=quake(t,.9); sky((.6,.66,.76),.35); lights(430,210,90,kc=(1,.93,.82)); show(LF); LF.location=(dx,0,dz); P0=cue('lift',1,.45)
    if t<c: show(PB); PB.location=(.58+dx,1.14,1.35+dz); n=int(max(0,(t-P0)/(c-P0)*12)) if t>P0 else 0; [(show(a,i>=n),show(b_,i<n)) for i,(a,b_) in enumerate(BT)]; who((-.35+dx,-.1 if t<P0-.2 else .45,0),.2 if t<P0-.2 else pi-.75); mash=t>P0-.1; you.pose(la=(0,1.5+.4*sin(t*21)) if not mash else (1.5+.5*sin(t*33),.1),ra=(0,1.5-.4*sin(t*21)) if not mash else (1.5-.5*sin(t*33),-.1),wide=1.6,brow=.4,lean=.1*mash,hop=.04*abs(sin(t*17))); who(None,0,(.72+dx,-.35,0) if not mash else (.60+dx,.72,.70+.25*abs(sin(t*9))),-.2 if not mash else pi); kid(t,wide=1.6,flap=1.2*abs(sin(t*23)) if mash else .3,hop=.05*abs(sin(t*15)),peck=.8*abs(sin(t*19)) if mash else 0); cams(t,[(0,(.05,-4.7,1.6),(.08,-4.2,1.55),(.05,0,1.20),38,0)],.02*sin(t*31))
    else: q=t-c; show(LF,0); show(hall); hall.location=(0,1,0); k=smooth(q/.3); [put3(o,(s*(.68+1.25*k),.3,0)) for o,s in((dL,-1),(dR,1))]; [put3(o,(s*2.75,.28,0),(0,0,0),(1.2,1,1.1)) for o,s in()]; x=.0; y=1.1-2.0*smooth((q-.2)/.8); who((-.30,y,0),.1); rn=.2<q<1; you.pose(la=(1.0*sin(t*15)*rn+(0 if rn else 0),.3 if rn else 2.2),ra=(-1.0*sin(t*15)*rn,.3 if rn else 2.2),wide=1.4,brow=.1,hop=.05*abs(sin(t*15))); you.legs.rotation_euler=(.8*sin(t*15)*rn,0,0); who(None,0,(.42,y-.2,0),-.1); kid(t,run=t*22 if rn else None,wide=1.4,flap=.7*abs(sin(t*17))); cams(q,[(0,(.05,-5.6,1.5),(.05,-5.3,1.45),(.03,0,1.15),38,0)],0)
def s_pipe(t,T):
    b,c,d=cue('pipe',1),cue('pipe',2),cue('pipe',3); sky((.45,.47,.52),.30); lights(300,130,60,g=18,gl=(.3,-1.2,1.6),kc=(1,.90,.75)); show(RU); put3(pipe,(.52,-.05,0),(0,.08,0)); who((-.42,-.10,0),.25 if t<d else .95); you.root.scale=(.88,)*3; show(spn,t>=d-.1)
    if t<b: you.pose(sit=.7,la=(0,1.6),ra=(0,1.6),wide=1.75,brow=.6,head=(0,0,.4*sin(t*7)))
    elif t<d: f=(t-b); you.pose(sit=.7,la=(1.9,-.5),ra=(1.9,-.5),wide=1.5,brow=.5,lean=.15*abs(sin(t*9))*(t>c),head=(.2*abs(sin(t*9))*(t>c),0,0)); stream(DU,t,(-.20,-.62,1.10),(.9,-.5,.35),1.3,.17,1.3,.28,t>b+.1,22)
    else:
        h=max(0,sin(t*15)); you.pose(sit=.6,la=(.3,.4),ra=(1.2+.5*(1-h),.45-.35*h),wide=1.2,brow=-.3,lean=.05); spn.location=(.18+.16*h,-.30,.86); spn.rotation_euler=(.2,.35+.55*h,0)
        for i,o in enumerate(SW): u=(t*2.0+i/3)%1; put3(o,(.52,-.15,1.15),(pi/2,0,0),.3+1.3*u); o.scale.z=.8*(1-u)+.02; show(o,i<3)
    who(None,0,(.98,-.55,0),-.5); kid(t,wide=1.4,peck=.9*max(0,sin(t*15+1.5)) if t>d else 0,head=(0,0,.3 if t<d else -.9),flap=.2)
    cams(t,[(0,(.05,-4.6,1.3),(.05,-4.2,1.25),(.08,0,1.0),38,0)],.01)
def s_end(t,T):
    a,b,c,d,e_=[cue('end',i) for i in(1,2,3,4,5)]; Z=e_+.95; q=t-Z; A=.55 if t>=b-.05 else 0
    if q>0: A=0
    living(t,A*.6); show(cre); [show(o,0) for o in CH_]; m=t>=d-.05; washer(t,.64,-.20 if 1 else 0,(1.2 if A else .25) if q<0 else 0); show(led,q<0)
    who((-.48+.02*sin(t*41)*A,-.50,0),.1 if t<c else .3 if not m else .8); you.pose(la=(.1,.4) if t<b else (0,1.3),ra=(.1,.4) if t<b else (0,1.3) if not m else (1.5,.3),wide=1.0 if t<b else 1.5 if not m else 1.8,brow=.0 if t<b else .4,lean=.14*(1-smooth(t/.3)),head=(0,0,.5*sin((t-b)*5)*(b<t<d)),hop=.03*abs(sin(t*21))*A)
    if not m and t<d-.3: show(wash,0) if 0 else None
    if q<0: rider(t,.64,-.20,1.2 if A else .2,wide=1.2 if t<b else 1.6)
    else: p=max(0,sin(min(1,q/.3)*pi)); who(None,0,(.64,-.20,.965),-.1); kid(t,peck=.9*p,wide=1.0 if q>.3 else 1.4,head=(0,0,.05)); 
    if q>.45: rider(t,.64,-.20,1.9 if 0 else 0,wide=1.9); wash.location.z=.10*abs(sin(q*23)); wash.rotation_euler=(0,.12*sin(q*29),-.12); show(led); kev.root.location.z=.965+.10*abs(sin(q*23))+.25*abs(sin(q*11)); R_.location.x=.05*sin(t*43); [show(o) for o in CH_[:8]]; burst(WP,(q-.45)%.5,(.64,-.6,.5),1.3,1.0,1.5,.12,.5,20); stream(WP,t,(.64,-.65,.45),(-.3,-.5,.6),2.4,.10,1.5,.5,1,26)
    sx=.03*sin(t*37)*A+(.05*sin(q*41) if q>.45 else 0); cams(t,[(0,(.0+sx,-5.7,1.5),(.0+sx,-5.3,1.45),(.03,0,1.16),38,0),(d-.05,(.15+sx,-5.2,1.45),(.12+sx,-4.9,1.4),(.06,0,1.14),38,0)],.01+.5*sx)
_r=stage.reset
def reset2(): _r(); you.root.rotation_euler=(0,0,0); R_.location=(0,0,0); hall.location=(0,0,0); RU.location=(0,0,0)
stage.reset=reset2
_r31=stage.reset
def reset31(): _r31(); [setattr(o,'scale',(1,1,1)) for o in CH_]; so.rotation_euler.y=0; lp.rotation_euler=(0,0,0)
stage.reset=reset31
if __name__=='__main__': run(globals())
