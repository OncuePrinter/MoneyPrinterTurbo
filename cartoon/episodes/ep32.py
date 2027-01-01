"""Episode 32: a bat in the bedroom."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H,'..','kit')]
from home import *
cams=framed(.12); q_=random.Random(6)
R_=room((.50,.56,.80),(.50,.36,.30),seed=32,W=8); wi=window(night=1); pc=picture((.95,.78,.55)); bd=bed((.85,.42,.50)); pl=pillow(); dr,pan=door((.90,.60,.30)); lp=lamp(); moon=empty(); ball((0,0,0),(.13,.02,.13),mat('mn',(1,.95,.75),.4,emit=3,bump=0),moon); ceil=reg(box((0,1.0,3.25),(8,6,.14),mat('cei',(.80,.83,.95),.9),bev=0))
bm=mat('batm',(.25,.18,.22),.95,bump=.7,scale=18); wm_=mat('batw',(.34,.22,.28),.7,bump=.2)
def wing(par,sx,k=1,m=None):
    e=empty((sx*.10*k,0,.10*k),par); P=[(0,0,.10),(.26,0,.24),(.58,0,.16),(.50,0,-.04),(.40,0,-.14),(.33,0,-.03),(.22,0,-.18),(.14,0,-.06),(0,0,-.14)]; poly([(sx*x*k,y,z*k) for x,y,z in P],[tuple(range(9))],m or wm_,e,solid=.018*k); return e
class Bat:
    def __init__(s):
        s.root=empty(); ball((0,0,0),(.13,.12,.17),bm,s.root); s.head=empty((0,-.03,.20),s.root); ball((0,0,0),(.125,.12,.12),bm,s.head); [(ball((x,.01,.13),(.055,.03,.10),bm,s.head,rot=(0,x*3,0)),ball((x,-.015,.13),(.032,.02,.07),mat('bte',(.85,.55,.55),.7),s.head)) for x in(-.085,.085)]; [(ball((x,-.10,.02),(.035,.025,.042),white,s.head),ball((x,-.122,.015),(.016,.012,.022),dark,s.head)) for x in(-.048,.048)]; ball((0,-.125,-.03),(.022,.02,.016),mat('bte',(0,0,0)),s.head); [cone((x,-.11,-.05),(x,-.115,-.10),.014,.002,white,s.head) for x in(-.022,.022)]; s.w=[wing(s.root,-1),wing(s.root,1)]; [cyl((x,0,-.19),.014,.08,dark,s.root,bev=0) for x in(-.04,.04)]; ALL.append(s.root)
    def at(s,p,r=(0,0,0),k=1,flap=0,fold=0,head=(0,0,0)):
        put3(s.root,p,r,k); s.head.rotation_euler=head
        for w,sx in zip(s.w,(-1,1)): w.rotation_euler=(0,sx*(flap-fold*1.0),sx*fold*1.25)
bat=Bat(); big_=Bat()
bx=empty(); cb=mat('cbx',(.78,.58,.36),.9,bump=.3); [box((x,y,.20),(a,b,.40),cb,bx,bev=.005) for x,y,a,b in((-.27,0,.03,.56),(.27,0,.03,.56),(0,-.27,.56,.03),(0,.27,.56,.03))]; box((0,0,.40),(.57,.57,.03),cb,bx,bev=.005); box((0,-.288,.22),(.18,.01,.16),mat('tpe',(.95,.90,.70),.6),bx,bev=0); [box((0,-.29,.22),(.03,.012,.11),redm,bx,bev=0)]
card=reg(box((0,0,0),(.78,.66,.025),mat('crd',(.95,.88,.70),.8),bev=.004))
gv=[]; gm=mat('glv',(.62,.40,.20),.75,bump=.6,scale=14)
for a in you.arms: e=empty((0,0,-.42),a); ball((0,0,-.02),(.155,.145,.16),gm,e); cyl((0,0,.13),.15,.16,gm,e,r2=.12); ball((.10,-.06,-.02),(.06,.06,.09),gm,e); gv.append(e)
# skin and microscope-size bite, virus, lab, syringe
NV=backdrop((.12,.15,.34),32); ARM=empty(); seg((-2.4,0,1.05),(2.4,0,1.15),.42,mat('skin',(0,0,0)),ARM); BI=[ball((x,-.40,1.17),(.016,.012,.016),redm) for x in(-.03,.03)]; mg=empty(); torus((0,0,0),.40,.045,brass,mg,rot=(pi/2,0,0)); cyl((0,0,0),.38,.02,mat('mgl',(.80,.95,1),.02,alpha=.16,bump=0),mg,rot=(pi/2,0,0),bev=0); seg((.28,0,-.30),(.72,0,-.82),.055,dwood,mg); BI2=[ball((x,-.03,0),(.050,.03,.050),redm,mg) for x in(-.10,.10)]
vm=mat('vir',(.35,.85,.35),.4,emit=.5,bump=.2); VI=[]
for i in range(9): e=empty(); ball((0,0,0),(.09,.09,.12),vm,e); [cone((0,0,0),(.16*cos(a),.05*sin(a*2),.18*sin(a)),.02,.012,vm,e) for a in [k*pi/4 for k in range(8)]]; [ball((x,-.08,.03),.02,dark,e) for x in(-.03,.03)]; VI.append(e)
LAB=backdrop((.72,.88,.90),33); DK=table(2.2,.8,.80); mic=empty(); mt=mat('mct',(.92,.93,.96),.3,bump=0); box((0,0,.04),(.34,.40,.07),mt,mic); seg((0,.15,.06),(0,.12,.46),.05,mt,mic); seg((0,-.02,.24),(0,-.10,.62),.065,dark,mic); box((0,-.02,.18),(.26,.24,.03),dark,mic); doc=Pal((.95,.96,.98),(.35,.20,.12),(.72,.50,.36)); [torus((x,-.225,.20),.055,.012,dark,doc.head,rot=(pi/2,0,0)) for x in(-.085,.085)]
ck=empty(); ckm=mat('ckm',(.18,.85,.30),.4,emit=.8,bump=0); seg((-.28,0,.05),(-.06,0,-.20),.07,ckm,ck); seg((-.06,0,-.20),(.36,0,.34),.07,ckm,ck)
SY=empty(); cyl((0,0,0),.10,.52,mat('syg',(.75,.92,1),.05,alpha=.45,bump=0),SY,rot=(0,pi/2,0)); syl=cyl((-.03,0,0),.085,.40,mat('syl',(.25,.75,.95),.2,emit=.4,bump=0),SY,rot=(0,pi/2,0)); cyl((-.36,0,0),.012,.24,steel,SY,rot=(0,pi/2,0),bev=0); syp=empty((.30,0,0),SY); cyl((.05,0,0),.035,.30,white,syp,rot=(0,pi/2,0)); cyl((.20,0,0),.10,.03,white,syp,rot=(0,pi/2,0)); bnd=box((0,0,0),(.19,.05,.09),mat('bnd',(.98,.78,.60),.7),bev=.02); stool=empty(); cyl((0,0,.42),.30,.08,redm,stool); [cyl((x,y,.2),.03,.42,steel,stool) for x in(-.18,.18) for y in(-.15,.15)]; cal=[box((0,0,0),(.34,.03,.36),white,bev=.02) for _ in range(4)]; cdk=[box((0,-.02,0),(.34,.03,.09),redm,bev=.01) for _ in range(4)]
ph=phone(); kw=[wing(kev.body,s*1,.95) for s in(-1,1)]; [setattr(e,'location',(s*.16,.12,.24)) for e,s in zip(kw,(-1,1))]; kear=[]
for x in(-.085,.085): e=empty((x,.0,.27),kev.head); ball((0,0,.04),(.06,.03,.11),bm,e,rot=(0,x*3,0)); ball((0,-.02,.04),(.035,.02,.075),mat('bte',(0,0,0)),e,rot=(0,x*3,0)); kear.append(e)
ALL+=[moon,bx,card,*gv,ARM,*BI,mg,*VI,mic,doc.root,ck,SY,bnd,stool,*cal,*cdk,*kw,*kear]
def night(t,x=0,lampon=1): sky((.36,.42,.66),.34); lights(430,150,230,kc=(1,.86,.66) if lampon else (.7,.8,1)); show(R_); R_.location.x=x; put3(wi,(-.1+x,2.18,1.95)); put3(moon,(.12+x,2.12,2.12))
def fly(t,p,k=1.4,r=0,b=None): (b or bat).at((p[0],p[1],p[2]+.06*sin(t*22)),(.25,.15*sin(t*5),r),k,.75*sin(t*22))
def costume(t,on=1,fold=0,fl=0): [show(e,on) for e in kw+kear]; [setattr(e,'rotation_euler',(0,s*(fl-.3*fold),s*fold)) for e,s in zip(kw,(-1,1))]
def gloves(on=1): [show(e,on) for e in gv]
def s_bat(t,T):
    b=cue('bat',1); night(t); put3(bd,(-.05,.35,0),(0,0,0)); show(pc); pc.location=(1.35,2.17,2.1); k=smooth((t-.05)/.25); lie(t,(.50,.35,.70)); you.root.location=(-.35-.0*k,.45,.62); you.root.rotation_euler=(-pi/2*(1-k)*.0,0,.25*1); you.pose(sit=.9,la=(0,1.9+.4*sin(t*17)),ra=(0,1.9-.4*sin(t*17)),wide=1.75,brow=.6,head=(-.1,.1*sin(t*9),.5*sin(t*4)),hop=.04*abs(sin(t*15))); put3(pl,(-.86,.40,.70),(0,-.5,pi/2)); a=t*3.1; fly(t,(.35+.75*cos(a),-.1+.5*sin(a),2.05+.12*sin(t*4)),1.35,a*0+.3*sin(a)); who(None,0,(.72,.05,.60),-.2); costume(t,1,0,.25*sin(t*9)); kid(t,wide=1.2,hop=.08*abs(sin(t*9)))
    cams(t,[(0,(.1,-5.3,1.9),(.05,-4.9,1.8),(.03,0,1.36),38,0)],.015*sin(t*3))
def s_bite(t,T):
    b=cue('bite',1); m=b+.42*(T-b)
    if t<b: night(t); wi.location.x=.55; moon.location.x=.75; op=smooth(t/.4); who((-.35,.9,0),pi-.75); you.pose(la=(1.5,.1),ra=(1.8,.2),wide=1.3,brow=.1); fly(t,(.55,1.3-.0*t,1.75+.05*sin(t*3)),1.3,0); who(None,0,(-.95,-.2,0),.5); costume(t,1,0,.2*sin(t*8)); kid(t,wide=1.2); cams(t,[(0,(.05,-5.0,1.5),(.1,-4.6,1.5),(.05,0,1.30),38,0)],.01)
    else: q=t-b; studio((.14,.17,.36)); show(NV); show(you.root,0); show(ARM); [show(o) for o in BI]; k=smooth((t-m)/.4); put3(mg,(.85-.85*k,-1.0,1.50-.28*k),(0,0,0),1.15); show(mg,1); [show(o,k>.85) for o in BI2]; u=min(1,q/.5); bat.at((.55-.3*u+1.2*max(0,q-.9),-.55,1.72+.05*sin(q*9)+.9*max(0,q-.9)),(.3,0,0),1.1,.6*sin(q*22)) if q<1.6 else None; who(None,0,(.95,-.9,.0),-.35); costume(t,1,0,.15*sin(t*7)); kid(t,wide=1.6 if k>.5 else 1.1,head=(-.2,0,.3)); cams(q,[(0,(.05,-5.0,1.5),(.03,-4.3,1.4),(.03,0,1.20),38,0)],0)
def s_rab(t,T):
    b=cue('rab',1)
    if t<b:
        studio((.14,.17,.36)); show(NV); show(you.root,0); big_.at((-.18,.1,1.25+.05*sin(t*4)),(0,0,.1*sin(t*3)),2.9,.22*sin(t*7)); 
        for i,e in enumerate(VI): a=i*.7+t*1.6; k=smooth((t-.45-.05*i)/.25); put3(e,(-.18+1.0*k*cos(a),-.35-.1*(i%3),1.30+.75*k*sin(a)),(0,0,t*2+i),.9*k+.01)
        who(None,0,(.90,-.75,0),-.4); costume(t,0); kid(t,wide=1.6,hop=.05*abs(sin(t*13))); cams(t,[(0,(.05,-5.2,1.45),(.03,-4.8,1.4),(.03,0,1.26),38,0)],0)
    else:
        q=t-b; night(t,0,0); put3(bd,(-.05,.35,0)); put3(pl,(-.80,.35,.60),(0,0,pi/2)); who((-.35,.35,.62),.15); g=smooth(q/.3); you.pose(sit=.9,la=(.5,.1),ra=(.5,.1),wide=1.0-.25*g,brow=.55,head=(.22+.06*sin(q*5),.16,0),lean=.10); who(None,0,(.72,-.0,.60),-.5); kid(t,wide=1.5,head=(.25,0,.4)); 
        for i,e in enumerate(VI[:6]): a=i*1.05+t*2.0; put3(e,(-.35+.62*cos(a),.2+.35*sin(a),1.72+.16*sin(a*2)),(0,0,t*2),.85)
        cams(q,[(0,(.0,-4.9,1.75),(.0,-4.4,1.65),(.03,0,1.20),38,0)],.01)
def s_box(t,T):
    b,c=cue('box',1),cue('box',2); m=cue('box',2,.55); gloves(t>b-.05)
    if t<b: night(t); wi.location.x=.95; moon.location.x=1.1; put3(dr,(-.62,2.17,0)); pan.rotation_euler.z=-1.25*(1-smooth((t-.15)/.22)); k=smooth((t-.15)/.22); who((.15-.1*k,1.35,0),pi+.7); you.pose(la=(1.5,.1),ra=(1.5,.1),wide=1.2,brow=-.3,lean=.15*k); who(None,0,(.85,.2,0),-.2); costume(t,1,0,.2*sin(t*8)); kid(t,wide=1.2); fly(t,(.9+.2*sin(t*4),.8,1.8),1.2); cams(t,[(0,(.05,-4.9,1.5),(.05,-4.4,1.45),(.05,0,1.15),38,0)],.01)
    elif t<c: q=t-b; night(t); who((-.1,-.3,0),.05); g=smooth(q/.15); you.pose(la=(1.0,.95),ra=(1.0,.95),wide=1.15,brow=-.4,hop=.03*abs(sin(q*14))); [setattr(e,'scale',(.3+.95*g,)*3) for e in gv]; who(None,0,(.78,-.45,0),-.3); costume(t); kid(t,wide=1.1,hop=.05*abs(sin(t*10))); cams(q,[(0,(.05,-4.0,1.35),(.04,-3.7,1.3),(.06,0,1.12),38,0)],0)
    else:
        q=t-c; night(t); put3(tb_,(.28,.25,0)); z=1.03; d=smooth((q-.28)/.16); s_=smooth((t-m)/.45); bat.at((.28,.1,z+.20),(.2,0,0),1.0,0,.9,head=(0,0,.3*sin(t*9))) if d<1 else None; show(bx); bx.location=(.28+.012*sin(t*47)*(d>=1),.1,z+.035+.75*(1-d)); bx.scale=(1.15,)*3; show(card); card.location=(.28+1.0*(1-s_),.06,z+.022) if t>m-.1 else (1.5,.0,z+.022); who((-.58,-.15,0),1.05); you.pose(la=(1.55-.2*d,-.05),ra=(1.55-.2*d,-.15),wide=1.3,brow=-.35,lean=.12+.08*d,head=(.15,0,0)); who(None,0,(1.02+.0*(1-s_),-.45,.55*0),-.9); costume(t); kid(t,wide=1.3,flap=.9 if t>m else .1,head=(-.2,0,.2)); cams(q,[(0,(.15,-4.9,1.7),(.12,-4.4,1.6),(.12,0,1.22),38,0)],.01)
tb_=table(1.5,.9,.98)
def s_test(t,T):
    b,c=cue('test',1),cue('test',2); m=b*.42
    if t<m: night(t); put3(tb_,(.28,.25,0)); show(bx); bx.location=(.28+.015*sin(t*47),.1,1.06); bx.scale=(1.15,)*3; show(card); card.location=(.28,.06,1.052); who((-.60,-.2,0),.35); gloves(); show(ph); ph.location=(-.30,-.42,1.20); ph.rotation_euler=(.1,.2,.5); you.pose(la=(.4,.4),ra=(2.35,-.35),wide=1.2,brow=.2,head=(0,-.12,.1*sin(t*9))); who(None,0,(.98,-.55,0),-.3); costume(t); kid(t,wide=1.1); cams(t,[(0,(.1,-4.9,1.6),(.1,-4.6,1.55),(.08,0,1.20),38,0)],0)
    else:
        q=t-m; sky((.75,.85,.90),.45); lights(470,200,240,kc=(.98,1,1)); show(LAB); put3(DK,(.0,.25,0)); put3(mic,(-.12,.15,.85),(0,0,.5),1.25); show(bx); bx.location=(.66,.35,.88); bx.scale=(.95,)*3; show(you.root,0); doc.at(-.72,.0,.0,.9,1.28); ok=t>b; doc.pose(f=.9 if not ok else 0,la=0 if not ok else 2.3,ra=0 if not ok else 2.3,lean=.42 if not ok else 0,head=(.25 if not ok else 0,0,0 if not ok else -.7),hop=.07*abs(sin(t*11))*ok,mouth=1 if not ok else 2); show(ck,ok); ck.location=(.10,-.3,1.92); k=pop(t-b); ck.scale=(1.2*k,)*3; who(None,0,(.80,-.75,0),-.3); costume(t,1,0,.3*sin(t*9)); kid(t,wide=1.2,hop=.12*abs(sin(t*10))*ok,flap=.8*ok*abs(sin(t*14))); cams(q,[(0,(.05,-5.2,1.6),(.05,-4.8,1.55),(.03,0,1.24),38,0)],0)
def s_shot(t,T):
    b,c=cue('shot',1),cue('shot',2); sky((.75,.85,.90),.45); lights(470,200,240,kc=(.98,1,1)); show(LAB); put3(stool,(-.36,.05,0)); who((-.36,.0,.42),.12); J=cue('shot',1,.55); u=smooth((t-J+.25)/.22); dn=smooth((t-J)/.35); aft=t>c
    you.root.scale=(.92,)*3; you.pose(sit=.7,la=(.2,.4) if not aft else (0,2.3),ra=(.1,1.15) if not aft else (0,.7),wide=(1.7 if t<J else 1.1),brow=.5 if not aft else -.1,head=(0,0,(-.6 if t<J+.2 else .2)*(1 if t>b else .3)),blink=J-.05<t<J+.25,hop=.04*abs(sin(t*10))*aft)
    if t>b-.2 and not aft: put3(SY,(1.25-.68*u,-.10,1.26),(0,.0,-.05),1.35); syp.location.x=.30-.25*dn; syl.scale=(1,1,1-.85*dn); syl.location.x=-.03-.14*dn
    show(bnd,aft); bnd.location=(.06,-.20,1.06); bnd.rotation_euler=(0,.5,.3); doc.at(1.35,.45,0,-.9,1.25) if not aft else doc.at(1.05,.5,0,-.3,1.2); doc.pose(f=1.3 if not aft else 0,ra=0 if not aft else 0,la=2.2 if aft else 0,mouth=1.5)
    for i,(a,d) in enumerate(zip(cal,cdk)): k=pop(t-c-.12*i); p=(-.66+.42*i,1.2,2.16); show(a,aft); show(d,aft); a.location=p; d.location=(p[0],p[1]-.02,p[2]+.14); a.scale=d.scale=(k,)*3
    who(None,0,(.62 if aft else .55,-.85,0),-.1); costume(t,1,0,.2*sin(t*8)); kid(t,wide=1.9 if J-.3<t<J+.5 else 1.1,flap=.5*(J-.3<t<J+.5),hop=.08*abs(sin(t*9))*aft); cams(t,[(0,(.05,-5.0,1.55),(.05,-4.6,1.5),(.05,0,1.20),38,0)],.01)
def s_end(t,T):
    b,c,d,e_=cue('end',2),cue('end',3),cue('end',4),cue('end',5); Z=e_+.95; q=t-Z; night(t); put3(bd,(-.05,.45,0)); put3(pl,(-.80,.45,.60),(0,0,pi/2)); show(ceil); glow.data.energy=45; glow.location=(.6,-1.6,2.3); m=t>=c-.05; up=smooth((t-b)/.3)
    who((-.45,-.30,0),.1 if not m else .55); you.pose(la=(.1,.5) if t<b else (0,1.4+.9*m),ra=(.1,.5) if t<b else (0,1.4) if not m else (2.5,.1),wide=1.0 if t<b else 1.6 if not m else 1.8,brow=-.1 if t<b else .5,head=(-.34*up,0,.1*sin(t*5)),hop=.05*abs(sin(t*14))*m,lean=.12*(1-smooth(t/.3)))
    if q<0: kev.root.location=(.48,-.05,3.15); kev.z0=3.15; kev.root.rotation_euler=(pi+.0,0,pi-.1+.10*sin(t*2.2)); costume(t,1,1.15*(1-smooth((t-d)/.25)),.25*sin(t*9)*(t>d)); kev.pose(wide=1.1,head=(0,0,.25*sin(t*2)),flap=0)
    else: u=min(1,q/.42); z=3.15-.70-(2.45-.60)*u*u+.35*abs(sin((q-.42)*6))*max(0,1-(q-.42)*1.6)*(u>=1); who(None,0,(.48,.30*u,max(.60,z)),-.1); kev.root.rotation_euler=(pi*(1-min(1,q/.34)),0,-.1); costume(t,1,0,.9*sin(t*26)*(u<1)+.1); kid(t,flap=1.3*abs(sin(t*25))*(u<1),wide=1.9 if u<1 else 1.3); burst(WP,q-.42,(.48,.2,.68),.9,.6,1.2,.10,.6,14)
    cams(t,[(0,(.05,-5.6,1.45),(.05,-5.3,1.45),(.03,0,1.20),38,0),(b,(.0,-6.2,1.15),(.0,-5.9,1.2),(.03,0,1.72),38,0)],.01)
_r=stage.reset
def reset2(): _r(); glow.data.energy=0; you.root.rotation_euler=(0,0,0); R_.location=(0,0,0); [show(e,0) for e in [*gv,*kw,*kear]]; [setattr(e,'scale',(1.25,)*3) for e in gv]; pan.rotation_euler=(0,0,0)
stage.reset=reset2
if __name__=='__main__': run(globals())
