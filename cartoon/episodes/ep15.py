"""Episode 15: plane emergency. Cabin rows face -X, near side open."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H,'..','kit')]
from stage import *; from extras import *
rg=random.Random(4); pals=crowd(6)
seat=mat('seatb',(.16,.34,.62),.85,bump=.4,scale=18); head_=mat('hdr',(.92,.93,.95),.8); wal=mat('cabw',(.90,.92,.94),.5,bump=.03); carp=mat('carp',(.24,.28,.40),1,bump=.7,scale=24); skyb=mat('skyb',(.45,.75,1),.5,emit=1.6,bump=0)
def mkseat(x,y=0,p=None,yaw=0):
    e=empty((x,y,0),p); e.rotation_euler=(0,0,yaw); box((0,0,.30),(.62,.62,.16),seat,e,bev=.06); box((0,.30,.78),(.60,.15,.95),seat,e,bev=.06); box((0,.30,1.30),(.40,.17,.24),head_,e,bev=.05); box((0,0,.12),(.12,.5,.24),steel,e); [box((s*.34,0,.52),(.08,.52,.07),dark,e,bev=.02) for s in(-1,1)]; return e
cabin=empty(); box((0,-1.6,-.05),(24,6.9,.1),carp,cabin,bev=0); box((0,1.0,3.5),(24,1.7,2.2),wal,cabin,bev=0); box((0,.13,2.75),(24,.05,.14),mat('pb',(.95,.50,.15),.35,bump=0),cabin,bev=0); box((0,1.35,1.2),(24,.12,2.6),wal,cabin,bev=0); box((0,.75,2.36),(24,1.35,.14),wal,cabin,bev=0); box((0,.95,1.98),(24,.75,.42),wal,cabin,bev=.12)
RX=[-3.75+1.25*i for i in range(9)]
for x in RX: mkseat(x,.35,cabin,-pi/2)
wn=[]
for i in range(18):
    x=-7+.80*i
    if -5.6<x<-4.3: continue
    box((x,1.28,1.28),(.36,.06,.48),trim,cabin,bev=.10); wn.append(box((x,1.25,1.28),(.26,.04,.38),skyb,cabin,bev=.08))
door=empty((-4.95,1.26,0),cabin); box((0,0,1.0),(.95,.10,1.95),mat('drr',(.80,.84,.88),.4),door); box((0,-.06,1.35),(.26,.05,.36),skyb,door,bev=.08); box((.0,-.08,.85),(.55,.06,.10),redm,door); sign=box((-4.95,.55,2.12),(.85,.06,.26),mat('exg',(.10,.85,.35),.4,emit=3,bump=0),cabin,bev=.02)
masks=[]
for i,x in enumerate(RX): e=empty((x-.12,.05,2.0),cabin); cyl((0,0,-.25),.012,.5,trim,e,bev=0); cyl((0,0,-.55),.09,.13,mat('msk',(1,.80,.20),.5),e,r2=.06); masks.append(e)
stripe=box((0,-.80,.012),(24,.09,.012),mat('strp',(.25,1,.45),.4,emit=2.2,bump=0),cabin,bev=0)
case_=[]
def mkcase(c,w=.55,h=.62,d=.24):
    e=empty(); m=mat('cs%d'%c,((.85,.25,.30),(.20,.55,.60),(.95,.65,.20),(.50,.35,.70),(.35,.60,.30),(.90,.45,.60))[c],.5,bump=.1); box((0,0,h/2),(w,d,h),m,e,bev=.05); [box((x,-d/2-.005,h/2),(.04,.02,h*.96),dark,e,bev=0) for x in(-w*.28,w*.28)]; torus((0,0,h+.03),.08,.018,dark,e,rot=(pi/2,0,0)); return e
cases=[mkcase(i%6,(.75,.6,.9,.55,.7,.6,.5,.8)[i],(.55,.7,.6,.75,.5,.6,.45,.5)[i]) for i in range(8)]
smk=mat('smk',(.30,.30,.34),1,alpha=.55,bump=.2); smoke=[ball((0,0,0),.3,smk) for _ in range(26)]; SM=[(rg.uniform(-1.6,1.6),rg.uniform(-.6,1.0),rg.uniform(1.25,2.3),rg.uniform(.35,.6)) for _ in smoke]
flame=[ball((0,0,0),.2,mat('flm%d'%(i%2),((1,.35,.05),(1,.75,.15))[i%2],.5,emit=4,bump=0)) for i in range(8)]
# plane outside, nose -X
def mkplane(k=1,cut=0):
    e=empty(); wm=mat('pw',(.95,.96,.98),.3,bump=0); bl=mat('pb',(.95,.50,.15),.35,bump=0); cyl((0,0,0),1.0,7,wm,e,rot=(0,pi/2,0)); ball((-3.5,0,0),(1.7,1,1),wm,e); ball((3.5,0,.12),(2.4,.98,.86),wm,e); ball((-4.35,0,.38),(.62,.62,.34),dark,e); [ball((-3.0+.55*i,-.97,.22),(.13,.06,.17),dark,e) for i in range(12)]; box((0,-.99,-.12),(7,.05,.16),bl,e,bev=0)
    poly([(-.9,-.6,-.35),(1.3,-.6,-.35),(2.6,-5.2,.1),(1.8,-5.2,.1)],[(0,1,2,3)],wm,e,solid=.14); poly([(-.9,.6,-.35),(1.3,.6,-.35),(2.6,5.2,.1),(1.8,5.2,.1)],[(0,1,2,3)],wm,e,solid=.14); poly([(3.6,0,.7),(5.3,0,.7),(6.0,0,2.7),(5.1,0,2.7)],[(0,1,2,3)],bl,e,solid=.14); poly([(4.6,-.3,.4),(5.6,-.3,.4),(6.1,-2.0,.5),(5.6,-2.0,.5)],[(0,1,2,3)],bl,e,solid=.1); [cyl((.5,y,-.75),.42,1.4,bl,e,rot=(0,pi/2,0)) for y in(-2.3,2.3)]; return e
plane=mkplane(); clds=[]
for i in range(9): e=empty(); [ball((.9*j-1.3,.2*sin(j*2),.25*sin(j*3)),(.9,.6,.55),mat('cld',(1,1,1),.9,emit=.35,bump=0),e) for j in range(4)]; clds.append(e)
# outside, landed: near side of fuselage at y=2.3, slide comes to camera
outw=empty(); field=cyl((0,10,-.5),50,1,grass,outw,bev=0,v=64); [ball((-34+9*i,44,-2),(8,4,5+2*sin(i*2)),mat('hm',(.38,.55,.58),.9,bump=.4,scale=2),outw) for i in range(9)]; [setattr(p,'parent',outw) for p in [pine((-13+2.2*i,17+rg.uniform(-2,2),0),rg.uniform(1.4,2.2)) for i in range(13)]]
wm=mat('pw',(0,0,0)); big_=empty((0,4.3,2.35),outw); cyl((0,0,0),1.95,16,wm,big_,rot=(0,pi/2,0),v=48); box((0,-1.94,-.35),(16,.06,.28),mat('pb',(0,0,0)),big_,bev=0); [ball((-6+.9*i,-1.93,.45),(.17,.07,.24),dark,big_) for i in range(14) if abs(-6+.9*i)>.8]; box((0,-1.90,.15),(1.05,.14,1.75),dark,big_,bev=.12); box((-1.12,-2.02,.15),(1.0,.08,1.7),wm,big_,bev=.1)
SL0=Vector((0,2.35,1.62)); SL1=Vector((0,-.55,.10)); yel=mat('yel',(1,.80,.12),.35,bump=.05); slide_=empty((0,0,0),outw); poly([(-.5,2.35,1.62),(.5,2.35,1.62),(.5,-.55,.10),(-.5,-.55,.10)],[(0,1,2,3)],yel,slide_,solid=.16); [seg((x,2.35,1.72),(x,-.6,.2),.14,yel,slide_) for x in(-.55,.55)]; [seg((-.5,SL0.y+(SL1.y-SL0.y)*u,1.66+(SL1.z-SL0.z)*u),(.5,SL0.y+(SL1.y-SL0.y)*u,1.66+(SL1.z-SL0.z)*u),.02,mat('ora',(1,.45,.08),.4),slide_) for u in(.2,.4,.6,.8)]
# single front-facing seat
sset=mkseat(0,.12); strap=torus((0,0,0),.36,.035,mat('blt',(.22,.24,.30),.7,bump=.2)); strap.scale=(1.02,.98,1.5); buck=box((0,0,0),(.19,.05,.14),steel); tail_=box((0,0,0),(.06,.03,.30),mat('blt',(0,0,0)))
pawns=[]
for i in range(20): e=empty(); m=mat('pwn%d'%(i==13),((.20,.80,.42),(.45,.47,.52))[i==13],.5,emit=.25*(i!=13),bump=0); ball((0,0,.52),.17,m,e); cyl((0,0,.20),.20,.42,m,e,r2=.10); pawns.append(e)
panel=box((0,1.2,1.2),(9,.1,9),mat('pnl',(.10,.16,.30),.9,bump=0),bev=0)
vest=empty((0,0,0),you.body); vm=mat('vst',(1,.72,.05),.35,bump=.05); torus((0,-.02,.66),.27,.12,vm,vest,rot=(-.2,0,0)); [ball((x,-.27,.42),(.15,.12,.27),vm,vest) for x in(-.16,.16)]; box((0,-.36,.30),(.62,.05,.07),dark,vest,bev=.01)
kvest=empty((0,-.02,.22),kev.body); torus((0,-.06,.10),.20,.07,vm,kvest,rot=(.5,0,0))
sea=water('sea',(.05,.42,.58),-40,40,-20,1.25,alpha=.80); seain=box((0,9,.8),(30,20,5),mat('seain',(.10,.55,.75),.1,alpha=.30,bump=0),bev=0); ledge=box((0,1.45,1.36),(1.75,1.1,.20),yel,bev=.08); bubbles=[ball((0,0,0),.04,mat('bb',(.9,.98,1),.2,emit=.4,bump=0)) for _ in range(14)]
hand_=[]
ALL+=[*[p.root for p in pals],cabin,*cases,*smoke,*flame,plane,*clds,outw,sset,strap,buck,tail_,*pawns,panel,vest,kvest,sea,seain,ledge,*bubbles]
def cab(t,shake=0,ms=1,win=1): sky((.75,.80,.88),.55); lights(330,260,120); show(cabin); show(sign); [(show(m_,ms),setattr(m_,'rotation_euler',(.12*sin(t*9+i),.30*sin(t*11+i)*(shake*20+.2),0))) for i,m_ in enumerate(masks)]; cabin.location=(0,0,shake*sin(t*37)); 
def sit(h,x,y=.30,z=.30): h.location=(x,y,z)
def seated(t,sh=0,x=0): z=.12+sh*sin(t*37); you.root.location=(x,.33,z); you.z0=z; you.root.rotation_euler=(0,0,-pi/2+.35)
def others(t,sh=0,skip=(3,4),scared=1,xs=RX):
    for i,p in enumerate(pals): j=(0,1,2,5,6,7)[i]; p.at(xs[j],.33,.16+sh*sin(t*37+i),-pi/2+.3,1.05); p.pose(la=scared*(1.7+.4*sin(t*16+i)),ra=scared*(1.7-.4*sin(t*17+i)),head=(0,0,.2*sin(t*6+i)),mouth=1+1.6*scared,sit=1)
def s_down(t,T):
    b=cue('down',1)
    if t<b: 
        sky((.42,.68,1),.9); lights(560,220,240); show(plane); [show(o,0) for o in(you.root,kev.root)]; plane.location=(0,0,.15*sin(t*8)); plane.rotation_euler=(.12*sin(t*9),-.50,-.35); plane.scale=(.46,)*3
        for i,o in enumerate(clds): show(o); o.location=((-9+(i*2.7+t*9)%22),4+(i%3)*4-2*(i==4),-5+(i*3.1+t*6)%12); o.scale=(1.2,)*3
        for i,o in enumerate(smoke[:12]): u=(t*1.6+i/12)%1; show(o); o.location=(.45+2.8*u,-1.1+.1*sin(i),-.02+1.9*u+.12*sin(i*3)); o.scale=(.10+.38*u,)*3
        for i,o in enumerate(flame): show(o); o.location=(.46+.09*i,-1.08,-.03+.07*i+.03*sin(t*30+i)); o.scale=(.15-.014*i,)*3
    else:
        cab(t,.03); seated(t,.03); you.pose(sit=1,wide=1.7,brow=.6,la=(.4,1.5+.4*sin(t*20)),ra=(.4,1.5-.4*sin(t*20)),head=(0,.1*sin(t*21),.15)); others(t,.03); who(None,0,(1.25,.28,.40+.03*sin(t*37)),-pi/2+.55); panic(t,hop=.06*abs(sin(t*13)),wide=1.6); show(cases[2]); cases[2].location=(.93,-.12,.42); cases[2].rotation_euler=(0,.05*sin(t*15),.1); cases[2].scale=(.9,)*3
    cams(t,[(0,(-1.0,-9.5,1.8),(-.8,-8.6,1.6),(.1,0,.1),42,0),(b,(.25,-5.2,1.6),(.25,-4.6,1.5),(.30,0,1.10),42,0)],.10*sin(t*3)*(t>b))
def s_odds(t,T):
    b,c=cue('odds',1),cue('odds',1,.62)
    if t<b-.05: cab(t,.012); seated(t,.012); you.pose(sit=1,wide=1.3,ra=(1.9,.2),la=(.4,.3),head=(0,0,.30)); others(t,.012,scared=.4); who(None,0,(1.25,.28,.41),-pi/2+.6); kid(t,wide=1.2)
    else:
        sky((.5,.6,.8),.5); lights(420,260,0); show(panel); show(you.root,0); show(kev.root,0)
        for i,e in enumerate(pawns): show(e,t>b+.02*i); r_,k=divmod(i,4); e.location=(-.78+.52*k,0,2.35-.62*r_-.55); q=max(0,t-b-.02*i); e.scale=(.86*pop(q),)*3; e.rotation_euler=(0,(1.35*smooth((t-c)/.35) if i==13 else 0),0); e.location.z+=(.10*abs(sin((t-c)*8+i*.6)) if i!=13 and t>c else 0)
    cams(t,[(0,(.25,-4.8,1.55),(.25,-4.4,1.5),(.25,0,1.10),42,0),(b-.05,(0,-6.1,1.1),(0,-5.6,1.1),(0,0,1.0),42,0)])
def s_belt(t,T):
    b=cue('belt',1); sky((.75,.80,.88),.55); lights(360,240,150); show(cabin); cabin.location=(0,2.0,0); show(masks[0],0); [show(m_,0) for m_ in masks]; show(sset); show(kev.root,0); you.root.location=(0,.05,.12); you.z0=.12; you.root.rotation_euler=(0,0,0); u=smooth((t-b)/.4); z=.70-.24*u; tight=1-.06*u*abs(sin(max(0,t-b-.4)*9)); show(strap); show(buck); show(tail_); strap.location=(0,.03,z); strap.scale=((1.02+.02*u)*tight,(.93)*tight,1.6); buck.location=(0,-.35*tight,z); tail_.location=(.16+.10*u,-.36*tight,z-.10); tail_.rotation_euler=(0,-.9*u,0)
    you.pose(sit=1,wide=1.15 if t<b else 1.05,la=(.55,-.35),ra=(.55+.2*u,-.35+.5*u*abs(sin(t*9))),head=(.42,0,0),brow=.25*(1-u)-.2*u)
    cams(t,[(0,(.0,-3.8,1.35),(.0,-3.3,1.2),(0,0,.80),42,0),(b,(.0,-3.2,1.15),(.0,-2.7,1.0),(0,0,.66),42,0)])
def s_count(t,T):
    b=cue('count',1)
    if t<b: cab(t,.008,0); others(t,.008,scared=0); [p.pose(sit=1,head=(0,0,.1*sin(t*3+i))) for i,p in enumerate(pals)]; seated(t,.008,0); you.pose(sit=1,wide=1.1,ra=(1.5+.12*sin(t*16),-.1),la=(.4,.2),head=(-.05,0,-.1)); who(None,0,(1.25,.28,.41),-pi/2+.6); kid(t); show(sign); u=smooth(t/b*1.1); X=.1-3.6*u; camera((X,-5.4,1.7),(X-.15,0,1.15),42)
    else:
        q=t-b; cab(t,0,1); sky((.20,.22,.28),.35); lights(70,60,30); show(pals[0].root,0); x=-.9-1.7*q; who((x,-.62,0),-pi/2+.25); you.root.rotation_euler=(0,0,-pi/2+.2); you.pose(lean=.95,head=(-.65,0,0),hop=-.20+.04*abs(sin(t*9)),la=(1.5+.6*sin(t*9),.1),ra=(1.5-.6*sin(t*9),.9),wide=1.4,brow=.4); you.legs.rotation_euler=(.5*sin(t*9),0,0); who(None,0,(x+1.0,-.62,0),-pi/2); kid(t,hop=.05*abs(sin(t*12)),wide=1.4)
        for o,p in zip(smoke,SM): show(o); o.location=(x-.2+p[0]*1.2+.1*sin(t*2+p[3]*9),p[1]*.7+.1,p[2]+.25); o.scale=(p[3],p[3],p[3]*.7)
        camera((x-.2,-4.5,1.2),(x-.15,0,.95),42)
def s_brace(t,T):
    b,c=cue('brace',1),cue('brace',1,.85); j=.05 if t>.4 else .02; cab(t,j,1); others(t,j,scared=0); [p.pose(sit=1,lean=.75,f=1.6,head=(.3,0,0)) for p in pals]; seated(t,j); u=smooth((t-.05)/.35); you.pose(sit=1,lean=.62*u,head=(.42*u,0,0),la=(1.9*u,-.15),ra=(1.9*u,.0),wide=1.3,blink=u>.8,brow=.3); you.root.rotation_euler=(0,0,-pi/2+.18); who(None,0,(1.12,.22,.40+j*sin(t*37)),-pi/2+.4); kev.pose(peck=1.1*u,flap=.2,wide=1.2)
    show(cases[2]); cases[2].location=(1.55,-.55,.0); cases[2].rotation_euler=(0,.06*sin(t*30),.1)
    cams(t,[(0,(.05,-4.6,1.4),(.05,-4.0,1.3),(-.05,0,.98),42,0),(b,(-.1,-3.7,1.15),(-.1,-3.2,1.1),(-.12,0,.92),42,0)],.035*sin(t*41)*(t>.3))
def downslide(o,u,h=0): p=SL0.lerp(SL1,min(1,u)); return p+Vector((0,0,.12+h))
def outday(): sky((.50,.72,1),.8); lights(520,190,230,kc=(1,.95,.84)); show(outw)
def s_out(t,T):
    b,c,d=cue('out',1),cue('out',2),cue('out',3); outday(); show(kev.root,0)
    for i,o in enumerate(smoke[:9]): u=(t*.5+i/9)%1; show(o); o.location=(3.4+.6*u+.2*sin(i),4.2,4.2+3.2*u); o.scale=(.3+.7*u,)*3
    for i,p in enumerate(pals[:4]): u=(t*1.0-i*.55); s_=(-1)**i; q=u-.62; (p.at(0,0),setattr(p.root,'location',downslide(p,u/.62)),setattr(p.root,'rotation_euler',(-.45,0,0)),p.pose(la=2.0,ra=2.0,mouth=2.4,sit=1)) if 0<=u<.62 else (p.at(s_*1.6*min(q,1.2),-.6-1.1*q,0,s_*.9),p.pose(la=.3,ra=.3,f=.9*sin(t*16+i),run=t*16+i,hop=.06*abs(sin(t*16)))) if u>=.62 else show(p.root,0)
    if t<d: u=(t-c)/.62; k=u>=0; show(you.root,k); you.z0=0; who(tuple(downslide(you,max(0,u))),0); you.root.rotation_euler=(-.45,0,0); you.pose(sit=1,la=(0,2.4),ra=(0,2.4),wide=1.5,brow=.2)
    else:
        q=t-d; who((-.35,-1.2,0),.25); you.pose(la=(0,.2),ra=(0,1.4+.9*min(1,q*4)),wide=1.2,brow=-.35,head=(0,0,-.4)); show(cases[0]); cases[0].location=(.35+1.9*q,-1.25,.9+2.2*q-3.6*q*q); cases[0].rotation_euler=(q*3,q*6,0); cases[0].scale=(.85,)*3
    cams(t,[(0,(.9,-7.0,2.0),(.7,-6.3,1.9),(.1,1,1.65),40,0),(d,(.05,-5.3,1.5),(.05,-4.8,1.4),(.0,-1,.95),42,0)])
def s_vest(t,T):
    b,c=cue('vest',1),cue('vest',2); show(vest); show(kvest)
    if t<c:
        outday(); show(outw); field.hide_render=True; show(sea); sea.location=(0,1.0,-1+.02*sin(t*3)); show(slide_,0); show(ledge); q=t-b; k=.25+.95*pop(q,.35) if q>0 else .25; vest.scale=(1,.4+.6*min(k,1),1) if q<=0 else (1,min(1.15,k),1); who((-.25,1.55,1.45),0,(.42,1.75,1.45),-.2); you.pose(wide=1.2,la=(.3,.5+.9*(q>0)),ra=(.3,.5+.9*(q>0)),head=(.2*(q<=0),0,0),squash=-.06*(0<q<.3)); kid(t)
        [show(o) for o in(cases[3],)]; show(cases[3],0); poly_=slide_; L=[(0,(.05,-4.2,2.5),(.05,-3.5,2.4),(.05,1.6,2.15),42,0)]
    else:
        q=t-c; cab(t,0,0); sky((.45,.65,.80),.5); lights(420,330,120); show(seain); vest.scale=(1.15,1.1,1.1); z=min(1.0,.25+1.6*q)+.02*sin(t*5); who((-.05,-.45,z-.02),.1,(.85,-.35,min(1.62,.8+1.6*q)+.02*sin(t*5+1)),-.3); you.pose(la=(.2,1.7+.4*sin(t*12)),ra=(.2,1.7-.4*sin(t*12)),wide=1.6,brow=.55,head=(.35*min(1,q*2),.15*sin(t*4),0),squash=.10*(q>.45)*max(0,1-(q-.45)*4)); you.legs.rotation_euler=(.4*sin(t*11),0,0); panic(t,hop=0)
        for i,o in enumerate(bubbles): u=(t*.9+i/14)%1; show(o); o.location=(-1+.16*i,-.9,.2+1.3*u); o.scale=(.02+.01*(i%3),)*3
        L=[(0,(.25,-5.0,1.5),(.25,-4.5,1.45),(.25,0,1.35),42,0)]
    field.hide_render=field.hide_render or t<c
    cams(t if t<c else t-c,L)
def s_end(t,T):
    b,c=cue('end',1),cue('end',2); d=c-.10; q=t-d; outday(); show(vest,0)
    P=[(-1.05,.2),(-.55,.9),(1.0,.3),(.65,1.0)]
    for i,(p,(x,y)) in enumerate(zip(pals,P)): p.at(x*1.15,y-1.4,0,-.25*x); p.pose(la=2.0*(t<b),ra=2.0*(t<b),hop=.10*abs(sin(t*10+i))*(t<b),head=(0,0,(0 if t<b else -1.2*x+pi*0)),mouth=2 if t<b else 1.5)
    who((-.15,-1.9,0),0); show(kev.root,0)
    if t<b: you.pose(la=(0,2.6),ra=(0,2.6),hop=.12*abs(sin(t*10)),blink=(t%.6)<.35)
    elif q<-.15: you.pose(ra=(1.9,.5),la=(0,.3),wide=1.1,blink=blink(t),head=(0,.1,0))
    else:
        u=min(1,max(0,q)/.85)**1.4; p=SL0.lerp(SL1,u); base=p+Vector((0,0,.10)); show(kev.root)
        off=[(-.22,0,0),(.24,.05,0),(0,.0,.55),(-.26,.05,1.0),(.25,0,1.05),(.0,.05,1.5)]
        for i,o in enumerate(cases[:6]): show(o); w=max(0,q-.85); a=off[i]; o.location=base+Vector((a[0]+(a[0]*3.0*min(w,.5) if i>2 else 0),a[1]-.5*min(w,.4),max(0,a[2]*.92-(2.6*w*w*4 if i>2 else 0)))); o.rotation_euler=(-.2+.05*sin(t*18+i),.10*sin(t*15+i*2)+(w*2 if 2<i else 0)*(1 if i%2 else -1)*(w<.45),.2*i); 
        kk=max(0,q-.85); who(None,0,(base.x,base.y-.1*(kk>0),max(1.12,base.z+1.85-(1.5*kk if kk<.5 else .75))),0); kev.pose(flap=1.3*abs(sin(t*24)) if q<1.1 else .1,wide=1.7 if q<1.1 else 1.0,hop=0,head=(0,0,0 if q<1.1 else .2*sin(t*5)))
        who((-.92,-1.7,0),pi-1.1); you.pose(la=(0,.9),ra=(0,.9),wide=1.5,brow=-.3)
        for i,(p_,(x,y)) in enumerate(zip(pals,P)): p_.at((-1.2,-1.5,1.0,1.45)[i],(.1,.9,.0,.9)[i]-.6,0,(1.1,1.0,-1.1,-1.0)[i]); p_.pose(mouth=2.6,la=.8,ra=.8)
    cams(t,[(0,(.05,-6.6,1.7),(.05,-6.1,1.6),(.0,-1,1.05),42,0),(d-.05,(.1,-7.2,2.0),(.1,-6.4,1.8),(0,0,1.35),40,0)])
if __name__=='__main__': run(globals())
