"""Episode 33: gas leak."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H,'..','kit')]
from home import *
cams=framed(.12)
R_=room((.96,.80,.58),(.58,.66,.70),seed=33); wi=window(); pc=picture(); sv=stove(); cab=empty(); cm=mat('cab',(.36,.62,.58),.5); [box((x,0,.46),(.88,.66,.90),cm,cab,bev=.02) for x in(-.92,0)]; box((-.46,-.02,.94),(1.86,.74,.06),mat('ctop',(.90,.86,.78),.3),cab,bev=.015); [ball((x,-.36,.72),.03,brass,cab) for x in(-.70,-.20,.2)]; bk=basket(); F_=field(seed=33); hs,hd=house(); ph=phone()
GA=pool(30,mat('gasv',(.55,.90,.55),.6,emit=.5,alpha=.35,bump=0)); BAD=empty(); [torus((0,0,0),.34,.03,mat('bdgr',(.95,.25,.2),.4,emit=.8,bump=0),BAD,rot=(pi/2,0,0))]; 
pan=empty(); lab_=mat('sklb',(.55,.80,.25),.4,emit=.6,bump=0); tank=empty(); cyl((0,0,.55),.38,1.0,mat('tnk',(.80,.84,.88),.3,metal=.4,bump=0),tank); ball((0,0,1.05),(.38,.38,.18),mat('tnk',(0,0,0)),tank); cyl((0,0,1.28),.07,.18,brass,tank); torus((0,0,1.40),.12,.025,redm,tank); noz=cyl((.20,0,1.28),.035,.30,brass,tank,rot=(0,pi/2,0))
bot=empty(); cyl((0,0,0),.13,.34,lab_,bot); cyl((0,0,.22),.055,.12,white,bot); ball((0,-.13,.02),(.07,.02,.08),white,bot); [ball((x,-.15,.03),.018,dark,bot) for x in(-.025,.025)]
NV=backdrop((.13,.17,.34),33); nose=0; sw=empty(); box((0,0,0),(.62,.05,.95),skirt,sw,bev=.04); swt=empty((0,-.03,0),sw); box((0,-.03,0),(.22,.09,.42),white,swt,bev=.03); candle=empty(); cyl((0,0,.14),.06,.28,redm,candle); ball((0,0,.34),(.035,.035,.07),MATS['flm2'],candle); match=empty(); cyl((0,0,0),.02,.44,wood,match); ball((0,0,.24),(.035,.035,.05),redm,match)
trk=empty(); tm=mat('trk',(.25,.55,.90),.3); box((.25,0,.72),(2.1,1.2,1.05),tm,trk,bev=.10); box((-1.15,0,.58),(.85,1.15,.78),tm,trk,bev=.14); box((-1.25,-.58,.75),(.5,.03,.32),mat('glass',(0,0,0)),trk,bev=0); [cyl((x,y,.24),.27,.2,dark,trk,rot=(pi/2,0,0)) for x in(-1.0,.85) for y in(-.55,.55)]; box((.25,-.61,.80),(1.1,.03,.5),white,trk,bev=.01); ball((.25,-.63,.78),(.10,.02,.15),MATS['flm1'],trk)
guy=Pal((.30,.50,.85),(.25,.15,.10),(.90,.68,.52)); ball((0,0,.40),(.28,.27,.13),mat('hhat',(1,.80,.10),.3,bump=0),guy.head); wand=empty((0,0,-.36),guy.a[1]); cyl((0,-.18,0),.025,.45,dark,wand,rot=(pi/2,0,0)); box((0,.02,0),(.12,.2,.10),mat('wnd_',(1,.55,.1),.4),wand)
soot2=None; SOOT=[MATS['skin'],MATS['jacket'],MATS['hat']]; S0=[tuple(m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value) for m in SOOT]
def dirty(k): [setattr(m.node_tree.nodes['Principled BSDF'].inputs['Base Color'],'default_value',tuple(a+(b-a)*k for a,b in zip(c,(.03,.03,.03,1)))) for m,c in zip(SOOT,S0)]; soot(k)
ALL+=[cab,BAD,tank,bot,sw,candle,match,trk,guy.root]
def kitchen(t,x=0): indoor(); show(R_); put3(wi,(-.35,2.18,1.95)); put3(pc,(1.45,2.17,2.1)); put3(cab,(-.2,1.75,0)); put3(sv,(.98,1.75,0))
def kbask(x,y,z=0): show(bk); bk.location=(x,y,z); bk.scale=(.95,)*3
def nosepinch(): return dict(la=(.2,.5),ra=(2.25,-.55))
def s_smell(t,T):
    b=cue('smell',1); kitchen(t); stink(t,(.60,-.40,.35),(-.75,.0,1.25),.15); stream(GA,t*.8,(1.0,1.5,1.0),(-.9,-.6,1.2),.9,.16,1.8,.35); who((-.48,-.40,0),.1 if t<b else .35); sn=.1*abs(sin(t*8)); 
    if t<b: you.pose(la=(.1,.4),ra=(.1,.4),wide=1.1,brow=-.1,head=(-.25-sn,0,.5*sin(t*4)))
    else: you.pose(**nosepinch(),wide=1.6,brow=.5,head=(-.05,0,.12*sin(t*13)),lean=-.08)
    kbask(.62,-.85); who(None,0,(.62,-.42,.12),-.05); kid(t,wide=1.0,head=(0,0,.3*sin(t*3)),hop=.03*abs(sin(t*6)))
    cams(t,[(0,(.05,-5.3,1.5),(.05,-4.8,1.45),(.05,0,1.12),38,0)],.01)
def s_gas(t,T):
    b,c=cue('gas',1),cue('gas',2); 
    if t<b: kitchen(t); show(pc,0); stream(GA,t,(1.0,1.45,1.0),(-1.2,-.5,1.3),1.1,.24,1.8,.45); who((-.50,-.20,0),.9); you.pose(la=(.1,.5),ra=(1.6,.4),wide=1.6,brow=.4,head=(0,0,.1*sin(t*9))); kbask(.45,-.95); who(None,0,(.45,-.50,.12),.5); kid(t,wide=1.3); cams(t,[(0,(.15,-5.2,1.5),(.25,-4.7,1.5),(.15,0,1.20),38,0)],.01)
    else:
        q=t-b; studio((.13,.17,.34)); show(NV); show(tank); tank.location=(-.52,.0,0); tank.scale=(1.05,)*3; p=smooth((t-c)/.3); show(you.root,0); pour=t>c; put3(bot,(-.05,-.2,2.15-.15*p),(0,-1.9*p,0),1.15); show(bot,t>c-.25)
        col=t>c+.35; clear=MATS['gasv']; stream(ST_,t,(-.12,-.05,1.38),(1.35,-.2,.25),1.3,.20,1.5,.2,col,26); stream(GA,t,(-.12,-.05,1.38),(1.35,-.2,.25),1.3,.13,1.0,.1,not col,16)
        if 0<t-c<1.0: stream(PF,t*2,(-.28,-.2,1.95),(0,.05,-.55),2,.06,.2,.02,1,8)
        who(None,0,(.72,-.55,0),.5); kid(t,wide=1.0 if not col else 1.8,head=(-.2,0,0) if not col else (.1,0,.4*sin(t*15)),hop=0 if not col else .06*abs(sin(t*17)),flap=0 if not col else 1.1*abs(sin(t*19)))
        cams(q,[(0,(.05,-5.3,1.5),(.03,-4.9,1.45),(.06,0,1.15),38,0)],0)
def s_light(t,T):
    b,c=cue('light',1),cue('light',2); B=cue('light',2,.80); q=t-B
    if q<0: kitchen(t); show(pc,0); show(wi,0); put3(sw,(.42,2.15,1.45),(0,0,0),.9); swt.rotation_euler.x=.30*(1 if t<c+.35 else -1); stream(GA,t,(1.0,1.5,1.0),(-.35,-.1,1.5),.9,.15,1.8,.3); k=smooth((t-.15)/.3); who((-.15,1.15,0),pi-.65); you.pose(la=(.1,.4),ra=((.4+2.0*k)+.06*sin(t*19),.55*k),wide=1.4,brow=.35,lean=.08,head=(0,0,-.35+.2*sin(t*5))); kbask(-.80,.35); who(None,0,(-.80,.80,.12),.6); kid(t,wide=1.5); cams(t,[(0,(.05,-4.5,1.5),(.06,-4.1,1.5),(.02,1,1.20),38,0)],.01*sin(t*13))
    else:
        day(.9); show(F_); k=min(1,q/.12); put3(hs,(.0,1.2,.25*sin(pi*min(1,q/.3))),(0,.05*sin(q*40)*max(0,1-q*2),0),1+.12*max(0,1-q*3)); r=pop(q,.25)*(1-.55*smooth((q-.25)/.5)); [(show(o,q<.9),setattr(o,'location',(1.25*cos(i*2.4)*r,.5-.3*r*((i*.37)%1),1.5+1.1*sin(i*2.4)*r*((i*.61)%1+.2))),setattr(o,'scale',(.52*r,)*3)) for i,o in enumerate(FL)]; [(show(o,q<.7),setattr(o,'location',(.8*cos(i*2.4)*r,-.1,1.5+.8*sin(i*2.4)*r)),setattr(o,'scale',(.34*r,)*3)) for i,o in enumerate(FL2)]; stream(SM,t,(0,.6,2.0),(.2,0,2.0),1.1,.40,1.3,.5,q>.2); dirty(.9); who((-.50,-.75,0),.05); you.pose(la=(0,1.3),ra=(0,1.3),wide=1.7,brow=.5,hop=.3*sin(pi*min(1,q/.3))); who(None,0,(.48,-.95,0),-.1); kid(t,wide=1.8,flap=1.1*(q<.4),hop=.35*sin(pi*min(1,q/.33))); cams(q,[(0,(.0,-6.2,1.5),(.0,-5.9,1.5),(.03,0,1.20),38,0)],.05*sin(q*47)*max(0,1-q*1.8))
def s_phone(t,T):
    b=cue('phone',1); studio((.13,.17,.34)); show(NV); show(you.root,0); k=pop(t); 
    if t<b: put3(candle,(-.62,0,.75+.03*sin(t*5)),(0,0,0),2.4*k+.01); put3(match,(.30,0,1.45),(0,.5+.1*sin(t*9),0),2.0*k+.01); stream(FL2,t*1.3,(.52,-.05,1.95),(0,0,.4),1.5,.10,.3,.03,1,10)
    else: q=t-b; put3(ph,(-.10,0,1.30),(0,.06*sin(t*25),.25),3.6*pop(q)+.01); sparks(t,(.35,-.2,1.75),.45,2)
    who(None,0,(.88,-.70,0),-.35); kid(t,wide=1.4,head=(0,0,.5*sin(t*13))); cams(t,[(0,(.05,-5.3,1.45),(.03,-4.9,1.4),(.04,0,1.16),38,0)],0)
def s_out(t,T):
    b,c=cue('out',1),cue('out',2); day(); show(F_); put3(hs,(-.35,1.3,0),(0,0,.12),1.25); hd.rotation_euler.z=-1.75*smooth((t-.05)/.18); stream(GA,t,(-.9,.1,.6),(.1,-.3,1.8),1,.20,1.6,.3); u=smooth((t-.15)/1.3); who((-.95+1.0*u,.0-.85*u,0),.55 if u<1 else .15); rn=u<.99; you.pose(la=(1.1*sin(t*15),.3) if rn else (0,2.3),ra=(-1.1*sin(t*15),.3) if rn else (.2,1.3),wide=1.6,brow=.35,hop=.06*abs(sin(t*15))*rn,lean=.14*rn); you.legs.rotation_euler=(.85*sin(t*15)*rn,0,0); u2=smooth((t-.45)/1.3); x,y=-.98+1.75*u2,-.05-1.0*u2; who(None,0,(x,y,0),.8 if u2<1 else -.1); kid(t,run=t*22 if u2<1 else None,wide=1.5,flap=.6*abs(sin(t*18))*(u2<1)); kbask(x+.02,y-.40,.16 if u2<1 else 0); stink(t,(x,y-.35,.5),(-.3,0,.9),.10,1,14)
    cams(t,[(0,(.1,-6.2,1.5),(.1,-5.8,1.5),(.02,0,1.15),38,0)],.01)
def s_call(t,T):
    b,c=cue('call',1),cue('call',2); day(); show(F_); far=1; put3(hs,(.75,12,0),(0,0,-.1),1.1); hd.rotation_euler.z=-1.75; stream(GA,t,(.3,11,.6),(.1,-.3,2.0),1,.25,1.6,.4); who((-.42,-.35,0),.15 if t>b else pi-.5); a=t>b
    if t<b: you.pose(la=(1.1*sin(t*15),.3),ra=(-1.1*sin(t*15),.3),wide=1.5,brow=.3,hop=.06*abs(sin(t*15)),lean=.1); you.root.location.y=-.35-.9*(t-b)*-.0; you.root.rotation_euler.z=.1
    elif t<c: show(ph); ph.location=(-.11,-.60,1.15); ph.rotation_euler=(.1,.2,.5); you.pose(la=(.3,.6),ra=(2.35,-.35),wide=1.2,brow=.15,head=(0,-.12,.1*sin(t*9)))
    else: you.pose(la=(1.5,.25),ra=(.1,.5),wide=1.2,brow=-.35,head=(0,0,.35*sin(t*9)))
    xk=.52; gx=.55*smooth((t-c)/.3)*(t>c); who(None,0,(xk,-.70-.0+gx*.9,0),-.1 if t<c else pi-.3 if t<c+.55 else .2); kid(t,wide=1.2 if t<c+.5 else 1.8,run=t*20 if c<t<c+.45 else None); kbask(.95,-.75); stink(t,(.95,-.72,.3),(.1,0,.9),.10,1,14)
    cams(t,[(0,(.05,-5.6,1.5),(.05,-5.2,1.45),(.05,0,1.15),38,0)],.01)
def s_end(t,T):
    b,c,d,e_=[cue('end',i) for i in(1,2,3,4)]; Z=e_+1.25; q=t-Z; day(); show(F_); put3(trk,(1.2,4.2,0),(0,0,.25),1.0); m=t>=d-.05
    gone=smooth((t-c-.1)/.5); guy.at(.05+.0,.65,0,-.05,1.18); guy.pose(la=.3 if t>c else .2,ra=(.5+.3*sin(t*6)) if t<c else 1.5,f=.9*(t<c),hop=.05*abs(sin(t*8))*(t<c),head=(0,0,.3 if t>c else 0),mouth=1.5 if t<c else 1.9 if q<0 else 2.5)
    who((-.68,-.45,0),.2 if not m else .85); you.pose(**(dict(la=(0,2.2),ra=(0,2.2)) if t<c-.1 else nosepinch()),wide=1.0 if t<c else 1.5 if not m else 1.8,brow=-.1 if t<c else .35 if not m else .5,hop=.09*abs(sin(t*11))*(t<c-.1),head=(0,0,.15),lean=-.08*m); 
    who(None,0,(.60,-.60,.14),-.08 if q<0 else -.1); kid(t,wide=1.0,head=(0,0,.3*sin(t*3)),hop=.03*abs(sin(t*6))) if q<0 else kid(t,wide=1.7,flap=1.1*abs(sin(t*19)),hop=.22*abs(sin(q*9))); kbask(.60,-1.05); stink(t,(.72,-.45,.55),(.12,.5,1.2),.10+.05*(q>0),1,18)
    if q>0:
        o=EGB; u=min(1,q/.30); show(o,u<1); o.location=arc((.60,-1.05,.45),(-.62,-.75,1.45),u,.25); burst(ST2,q-.28,(-.62,-.72,1.45),.7,.6,1.6,.13,.8,18,.5); you.pose(la=(0,1.9),ra=(0,1.9),wide=1.9,brow=.6,head=(-.25*max(0,1-q*.8),0,.2)); show(SPL,u>=1); SPL.location=(-.62,0,0)
    cams(t,[(0,(.05,-5.6,1.5),(.05,-5.2,1.5),(.0,0,1.15),38,0),(d-.05,(.12,-5.0,1.4),(.1,-4.7,1.4),(.0,0,1.12),38,0)],.01)
EGB=reg(ball((0,0,0),(.085,.085,.11),EGG_)); ST2=pool(18,mat('yolk',(.80,.78,.15),.3,emit=.3,bump=0)); SPL=empty((0,0,0)); [ball((x,-.315,z),(r,.03,r*1.2),mat('yolk',(0,0,0)),None) for x,z,r in()]; spl=empty((0,0,0),you.head); [ball((x,-.335,z),(r,.025,r*1.25),mat('yolk',(0,0,0)),spl) for x,z,r in((0.02,.34,.10),(.10,.27,.05),(-.08,.28,.04),(.04,.24,.03))]; ALL.append(SPL)
_sh=show
_r=stage.reset
def reset2(): _r(); you.root.rotation_euler=(0,0,0); dirty(0); show(spl,0); hd.rotation_euler=(0,0,0); swt.rotation_euler=(0,0,0); bot.scale=(1,1,1); ph.scale=(1,1,1)
stage.reset=reset2
_e=s_end
def s_end(t,T): _e(t,T); show(spl,t>cue('end',4)+1.25+.29)
if __name__=='__main__': run(globals())
