"""Episode 44: parachute does not open."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H,'..','kit')]
from dry import *
cams=framed(.12); qp=random.Random(44)
SKY=empty(); CLD=[]
for i in range(11):
    e=empty((0,0,0)); [ball((dx,0,dz),(r,r*.6,r*.7),mat('cld2',(1,1,1),1,emit=.35),e) for dx,dz,r in((-.8,0,.6),(0,.2,.85),(.8,0,.6))]; CLD.append(e)
CP=[(qp.uniform(-8,8),qp.uniform(7,16),qp.uniform(0,14),qp.uniform(.7,1.5),qp.uniform(.8,1.2)) for _ in CLD]; LN=[cyl((0,0,0),.009,1.0,mat('spd',(1,1,1),1,emit=1.2,alpha=.5,bump=0),bev=0) for _ in range(18)]; LP=[(qp.uniform(-1.7,1.7),qp.uniform(-.8,2.5),qp.uniform(0,5),qp.uniform(.8,1.4)) for _ in LN]
GRD=reg(box((0,20,-7.2),(90,60,.2),mat('fg44',(.36,.60,.28),1,bump=.4),bev=0)); PAT=[box((-18+6*i,12+8*j,-7.08),(5.4,7.2,.03),mat('pt%d'%((i*2+j)%3),((.48,.68,.30),(.78,.70,.36),(.30,.52,.26))[(i*2+j)%3],1),bev=0) for i in range(7) for j in range(4)]
bpm=mat('bpk',(.20,.24,.50),.7,bump=.4); BP=empty((0,.30,.0),you.body); box((0,.04,.02),(.46,.26,.62),bpm,BP,bev=.09); [box((x,-.36 if 0 else -.60,.05),(.07,.03,.50),bpm,BP,bev=.01) for x in(-.19,.19)]; HR=ball((.19,-.64,-.02),(.065,.04,.065),redm,BP); HB=ball((-.19,-.64,-.02),(.065,.04,.065),mat('hbl',(.20,.75,.95),.4),BP); HEL=helmet_(you.head,(.95,.35,.20)) if 0 else None
kgg=empty((0,-.155,.085),kev.head); [(torus((x,0,0),.062,.015,mat('kgf',(.95,.55,.10),.4),kgg,rot=(pi/2,0,0)),ball((x,.0,0),(.055,.02,.055),mat('kgl',(.35,.75,.95),.05,alpha=.5,bump=0),kgg)) for x in(-.07,.07)]; KBP=box((0,.20,.12),(.20,.12,.24),bpm,kev.body,bev=.04)
def chute(c1,c2,k=1,n=7):
    """ram-air wing, n cells, lines to origin"""
    e=empty(); [box(((i-(n-1)/2)*.36*k,0,1.95*k-.055*(i-(n-1)/2)**2*k),(.37*k,.95*k,.17*k),mat('cc%d%d'%(int(c1[0]*99),i%2),c2 if i%2 else c1,.7,bump=.2),e,rot=(0,.11*(i-(n-1)/2)*2*.55,0),bev=.05) for i in range(n)]; lm_=mat('lin',(.93,.93,.95),.6); [seg(((i-(n-1)/2)*.36*k,y*k,1.86*k-.055*(i-(n-1)/2)**2*k),(.13*(1 if i>(n-1)/2 else -1),0,.0),.006,lm_,e) for i in range(0,n,2) for y in(-.35,.35)]; return reg(e)
GOOD=chute((.20,.70,.90),(1,.85,.25)); KCH=chute((1,.45,.60),(1,1,1),.62,5)
# the bad one: laundry on lines
BAD=empty(); wm=mat('undw',(.97,.97,.98),.9,bump=.3); hm_=mat('undh',(.95,.25,.35),.8)
def undies(k=1):
    e=empty(); ball((0,0,.20*k),(.42*k,.14*k,.24*k),wm,e); [ball((s*.20*k,0,-.02*k),(.21*k,.13*k,.20*k),wm,e) for s in(-1,1)]; torus((0,0,.36*k),.33*k,.035*k,hm_,e).scale=(1,.42,1); [ball((x*k,-.135*k,z*k),(.045*k,.02*k,.045*k),hm_,e) for x,z in((-.2,.18),(0,.10),(.2,.2),(-.18,-.05),(.2,-.04))]; return e
def sock(c,k=1): e=empty(); m=mat('sk%d'%int(c[0]*99),c,.9,bump=.3); seg((0,0,.25*k),(0,0,-.10*k),.085*k,m,e); seg((0,0,-.10*k),(.16*k,0,-.16*k),.085*k,m,e); torus((0,0,.28*k),.08*k,.025*k,white,e); return e
def tee(c,k=1): e=empty(); m=mat('te%d'%int(c[0]*99),c,.9,bump=.3); box((0,0,0),(.46*k,.10*k,.52*k),m,e,bev=.04); [seg((s*.18*k,0,.18*k),(s*.42*k,0,.02*k),.085*k,m,e) for s in(-1,1)]; return e
WASH=[undies(1.15),sock((.25,.65,.45)),sock((.95,.60,.20)),tee((.40,.50,.90)),sock((.80,.35,.70))]; ALL+=WASH; LNS=[seg((0,0,0),(0,0,1),.008,mat('lin',(0,0,0)),None) for _ in range(5)]; WP_=[(0,1.55,0),(-.55,1.15,.3),(.52,1.22,-.4),(.42,1.85,.3),(-.48,1.88,-.3)]; ALL+=LNS
NV=backdrop((.16,.36,.62),44); BIG=empty(); box((0,0,0),(1.05,.55,1.45),bpm,BIG,bev=.16); ba=box((0,-.27,.36),(.86,.10,.52),mat('bpa',(.55,.60,.80),.7,bump=.3),BIG,bev=.05); bb_=box((0,-.27,-.30),(.86,.10,.58),mat('bpb',(.20,.75,.50),.7,bump=.3),BIG,bev=.05); SPR=empty(); [ball((.17*((i*.618)%1*2-1),0,.10*((i*.37)%1*2-1)),(.16,.10,.10),mat('spc%d'%(i%2),((.25,.80,.55),(1,.90,.45))[i%2],.8,bump=.3),SPR) for i in range(8)]
CMP=empty(); box((0,0,0),(1.0,.26,.66),mat('cmp',(.14,.15,.18),.4),CMP,bev=.08); box((0,-.14,.06),(.78,.02,.38),mat('cms',(.20,.95,.50),.4,emit=.9,bump=0),CMP,bev=.01); dg=empty((0,-.16,.06),CMP)
GAP_=mat('cmd',(.02,.08,.04),.6)
def digit(x,c):
    e=empty((x,0,0),dg); sg_=[((0,.13),(.13,.022)),((.065,.065),(.022,.11)),((.065,-.065),(.022,.11)),((0,-.13),(.13,.022)),((-.065,-.065),(.022,.11)),((-.065,.065),(.022,.11)),((0,0),(.13,.022))]; return [box((a,0,b),(w,.01,h),GAP_,e,bev=0) for (a,b),(w,h) in sg_]
D7={0:'1111110',1:'0110000',2:'1101101',3:'1111001',4:'0110011',5:'1011011',6:'1011111',7:'1110000',8:'1111111',9:'1111011'}; DG=[digit(-.27+.18*i,0) for i in range(4)]
def number(n):
    for i,ds in enumerate(DG): v=int(n/10**(3-i))%10; [show(o,D7[v][j]=='1') for j,o in enumerate(ds)]
SCI=empty(); [(torus((s*.13,0,-.36),.10,.032,redm,SCI,rot=(pi/2,0,0)),seg((s*.10,0,-.27),(-s*.05,0,.38),.035,steel,SCI)) for s in(-1,1)]; F_=field(seed=44); TGT=empty(); [cyl((0,0,.02+.004*i),r,.01,m,TGT,bev=0) for i,(r,m) in enumerate(((1.25,redm),(.90,white),(.52,redm)))]; XX=starz(7); BSK=empty(); [torus((0,0,z),.30+.03*i,.035,wood,BSK) for i,z in enumerate((.05,.16,.27))]; cyl((0,0,.10),.29,.18,dwood,BSK)
ALL+=[*CLD,*LN,*PAT,BP,kgg,KBP,BIG,SPR,CMP,SCI,TGT,BSK]; KS0=tuple(kev.root.scale); BP.location=(0,.30,.18)
def air(t,v=7,lines=1,g=1): sky((.32,.58,.92),.66); lights(540,210,260,kc=(1,.96,.88)); show(GRD,g); [show(o,g) for o in PAT]; [(show(o),setattr(o,'location',(x,y,(z+t*v*.35*s)%15-7)),setattr(o,'scale',(k,)*3)) for o,(x,y,z,k,s) in zip(CLD,CP)]; [(show(o,lines),setattr(o,'location',(x,y,(z+t*v*1.6*s)%5-.9))) for o,(x,y,z,s) in zip(LN,LP)]
def me(t,p,r=(0,0,0),bp=1,**k): you.pose(**k); flo(you,p,r); show(BP,bp)
def kv(t,p,r=(0,0,0),open_=0,**k): kflo(t,p,r,**k); show(kgg); show(KBP); (put3(KCH,(p[0],p[1]+.05,p[2]+.05),(0,.06*sin(t*2),.15),1),None) if open_ else None
def wash(t,p,k=1,on=1,det=None,spin=1):
    for i,(o,l,(x,z,y)) in enumerate(zip(WASH,LNS,WP_)):
        w=.07*sin(t*11+i*2); q=(p[0]+(x+w)*k,p[1]+y*k,p[2]+(z+.06*sin(t*13+i*3))*k)
        if det is not None: q=(q[0]+(.5+.3*i)*det*(1 if i%2 else -.6),q[1]+.3*det,q[2]+3.6*det*det+.6*det)
        put3(o,q,(.15*sin(t*12+i),.35*sin(t*9+i*2)*spin,.3*sin(t*7+i)),k); v=Vector(q)-Vector(p); l.location=p; l.rotation_euler=v.to_track_quat('Z','Y').to_euler(); l.scale=(1,1,v.length); show(l,det is None); show(o,on)
def s_fall(t,T):
    air(t); me(t,(-.28,-.35,1.02+.05*sin(t*7)),(0,.10*sin(t*6),.15),la=(0,1.9+.5*sin(t*19)),ra=(0,1.9-.5*sin(t*19)),wide=1.9,brow=.6,head=(-.15,0,.45*sin(t*8))); you.legs.rotation_euler=(.5*sin(t*15),0,0); wash(t,(-.28,-.25,1.35),.80); kv(t,(.80,-.15,.62+.06*sin(t*3)),(0,0,-.3),1,wide=1,flap=.3); cams(t,[(0,(.05,-5.6,1.3),(.05,-5.1,1.35),(.03,0,1.42),38,0)],.03*sin(t*5))
def s_two(t,T):
    b,c=cue('two',1),cue('two',2)
    if t<b: air(t); me(t,(-.30,-.35,1.10+.04*sin(t*7)),(0,.08*sin(t*6),.15),la=(0,1.7+.3*sin(t*15)),ra=(0,1.7-.3*sin(t*15)),wide=1.4,brow=.3); wash(t,(-.30,-.25,1.42),.62); kv(t,(.72,-.3,.85+.05*sin(t*3)),(0,0,-.5),1,wide=1,flap=1.2*abs(sin(t*14))); cams(t,[(0,(.05,-5.2,1.5),(.05,-4.9,1.5),(.03,0,1.34),38,0)],.02*sin(t*5))
    else: q=t-b; studio((.22,.46,.74)); show(NV); show(you.root,0); put3(BIG,(-.16,0,1.42),(0,.03*sin(t*4),.25*sin(t*1.5)),1.12*pop(q)+.01); o=pop(t-c); bb_.location.z=-.30-.0*o; gl=t>c; BIG.children[2].scale=(1+.06*abs(sin(t*9))*gl,1,1+.06*abs(sin(t*9))*gl); put3(SPR,(-.16,-.42-.1*o,1.05+.02*sin(t*9)),(0,0,0),1.25*o+.01); show(SPR,gl); [(show(x_,gl),setattr(x_,'location',(-.16+.78*cos(i*.9+t),-.3,1.15+.55*sin(i*.9+t))),setattr(x_,'scale',(.08+.03*sin(t*8+i),)*3)) for i,x_ in enumerate(XX)]; who(None,0,(.72,-.85,0),.35); show(kgg); show(KBP); kid(t,wide=1.2,head=(-.2,0,.2*sin(t*5))); cams(q,[(0,(.05,-5.2,1.5),(.03,-4.8,1.5),(.03,0,1.24),38,0)],0)
def s_cut(t,T):
    b=cue('cut',0,.72); d=max(0,t-b); g=cue('cut',1); air(t); gr=smooth((t-.2)/.25); rl=t>b; me(t,(-.25,-.35,1.0+.04*sin(t*7)-.10*min(1,d*3)),(0,.05*sin(t*5),.05),la=(.2,1.6),ra=(1.5*gr*(1-rl)+1.0*rl,-.45*gr*(1-rl)+1.4*rl),wide=1.4,brow=.25 if not rl else .0,head=(.15*(not rl),0,.1)); wash(t,(-.25,-.25,1.32),.72,d<1.1,d if rl else None); HR.location.x=.19; put3(SCI,(.42,-.55,1.62),(0,-.5+.0*t,0),.8*(1-smooth((t-b-.25)/.2))*pop(t-.1)+.01); show(SCI,t<b+.45); [setattr(SCI.children[i],'rotation_euler',SCI.children[i].rotation_euler) for i in range(0)]
    kv(t,(.80,-.3,.80+.05*sin(t*3)),(0,0,-.5),1,wide=1.1,flap=.3); cams(t,[(0,(.05,-5.4,1.4),(.05,-5.0,1.4),(.05,0,1.36),38,0)],.02*sin(t*5))
def s_pull(t,T):
    b=.32; q=t-b; air(t,7 if q<.15 else 2.0,q<.2); k=pop(q,.3); up=.35*max(0,sin(pi*min(1,max(0,q)/.5))); z=.72+up; me(t,(-.22,-.30,z+.03*sin(t*2.5)),(0,.06*sin(t*2.5)*(q>.4),.05),la=(1.5*(q<.1)+.2,-.35*(q<.1)+2.35*(q>=.1)),ra=(.2,1.5*(q<.1)+2.35*(q>=.1)),wide=1.3 if q<.6 else .9,brow=.2 if q<.6 else -.15,head=(-.15,0,0)); put3(GOOD,(-.22,-.22,z+.30),(0,.06*sin(t*2.5),0),(max(.1,k)*.82,.82,.55+.27*min(1,k))); show(GOOD,q>0); burst(WP,q,(-.22,-.3,2.0),1.0,.3,.2,.12,.6,18) if q>0 else None; kv(t,(.86,-.75,.72+.05*sin(t*3)),(0,0,-.5),0,wide=1.1,flap=1.2*abs(sin(t*13))); cams(t,[(0,(.05,-5.7,1.3),(.05,-5.6,1.4),(.05,0,1.40),38,0)],0)
def s_comp(t,T):
    b,c,d=cue('comp',1),cue('comp',2),cue('comp',3); show(NV,t>=b)
    if t<b: air(t); me(t,(-.25,-.35,1.10),(-.9,.5*sin(t*2),.3+t*1.5),la=(0,1.5+.1*sin(t*9)),ra=(0,1.6),wide=.08,brow=-.1,head=(.2,.2*sin(t*5),0)); dizzy(XX,t,(-.25,-.9,1.85),.42,.09); kv(t,(.80,-.4,.85),(0,0,-.5),0,wide=1.8,flap=1.3*abs(sin(t*18))); cams(t,[(0,(.05,-5.2,1.5),(.05,-5.0,1.5),(.03,0,1.30),38,0)],.02*sin(t*5))
    else:
        studio((.22,.46,.74)); show(you.root,0); q=t-b; h=max(230,980-(q)*330) if t<d else 230; put3(CMP,(-.12,-.1,1.48),(0,.03*sin(t*40)*(t>c),.15*sin(t*1.5)),1.30*pop(q)+.01); number(h); al=t>c and sin(t*24)>0 and t<d; MATS['cms'].node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,.12,.08,1) if (al or t>=d) else (.20,.95,.50,1); MATS['cms'].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(1,.12,.08,1) if (al or t>=d) else (.20,.95,.50,1); o=pop(t-d,.3); put3(SPR,arc((-.12,-.35,1.80),(-.12,-.55,2.25),min(1,max(0,t-d)/.3),.1),(0,t*3,0),1.3*o+.01); show(SPR,t>d); [(put3(r_,(-.12,.0,1.48),(pi/2,0,0),.5+1.2*((t*1.3+i/3)%1)),show(r_,t>c and i<3)) for i,r_ in enumerate(RG)]; who(None,0,(.76,-.85,0),.35); show(kgg); show(KBP); kid(t,wide=1.5,head=(-.25,0,.15*sin(t*9)),flap=.5*abs(sin(t*15))*(t>c)); cams(q,[(0,(.05,-5.2,1.5),(.03,-4.8,1.5),(.03,0,1.26),38,0)],0)
def s_land(t,T):
    b,c,d=cue('land',1),cue('land',2),cue('land',3); h=d-.05; q=t-h; day(); show(F_); put3(TGT,(-.15,.1,.0),(0,0,0),1.0); z=max(0,1.9*(1-t/h)**1.0) if q<0 else 0; x=-.25
    if q<0: who((x,-.30,z),.05); kn=smooth((t-c+.1)/.2); you.pose(la=(0,2.35),ra=(0,2.35),wide=1.3,brow=.2,sit=.35*kn,head=(.2,0,0)); you.legs.scale=(1-.25*smooth((t-b+.1)/.2),1,1); put3(GOOD,(x,-.22,z+1.08),(0,.05*sin(t*3),0),.75)
    else:
        u=min(1,q/.75); a=2*pi*smooth(u); you.legs.scale=(1,1,1); xx=x-.0+.45*smooth(u); you.pose(la=(1.5*(u<1),.2+2.0*(u>=1)),ra=(1.5*(u<1),.2+2.0*(u>=1)),wide=1.2 if u<1 else .95,brow=.2 if u<1 else -.15,sit=.8*(u<1),hop=0 if u<1 else .07*abs(sin(t*11)))
        if u<1: flo(you,(xx-.0,-.35,.62+.12*sin(pi*u)),(0,a,.35))
        else: who((xx,-.35,0),0); you.root.rotation_euler=(0,0,0)
        put3(GOOD,(x-.3,.9,1.0-.85*min(1,q/.9)),(.5*min(1,q),.3*min(1,q),0),(.75,.75,.75*(1-.6*min(1,q/.9)))); show(GOOD,q<1.2); stream(PF,t*1.5,(x,-.5,.05),(.6,-.1,.4),1.2,.07,1.8,.3,q<.6,16)
    show(BP); kz=max(0,1.0*(1-t/max(.1,h*.9))); who(None,0,(.95-.05*t,-.75,kz),-.3); show(kgg); show(KBP); kid(t,wide=1.1,flap=1.3*abs(sin(t*16))*(kz>0)); cams(t,[(0,(.05,-5.8,1.6),(.05,-5.4,1.5),(.03,0,1.34),38,0)],.03*sin(t*50)*(0<q<.25))
def s_end(t,T):
    b,c,d=[cue('end',i) for i in(1,2,3)]; z=d+1.15; q=t-z; day(); show(F_); rev=t>=c-.08; f=b+.5; fl=smooth((t-f)/.55)
    if not rev: who((-.42,-.45,0),.1); show(BP); you.pose(**(dict(la=(0,2.1),ra=(0,2.1),hop=.10*abs(sin(t*11)),wide=.9,brow=-.15) if t<b else dict(la=(.2,.5),ra=(2.25,-.35),wide=1.1,brow=.1,head=(-.25,0,.3*sin(t*4))))); u=max(0,t-.3); put3(WASH[0],(.45+.25*sin(t*3.2),-.5,max(.9,3.6-1.15*u)),(.1,.45*sin(t*3.2),0),.9); show(WASH[0],1); show(kev.root,0); show(kgg,0); show(KBP,0); cams(t,[(0,(.05,-5.5,1.5),(.05,-5.1,1.5),(.0,0,1.24),38,0)],0)
    else:
        put3(BSK,(1.02,-.15,0),(0,0,0),1.0); [put3(o,(1.02+.13*cos(i*1.6),-.15+.12*sin(i*1.6),.36+.04*i),(.5,i,.4*i),.62) for i,o in enumerate(WASH[1:],1)]; [show(o,0) for o in LNS]; who(None,0,(.45,-.70,0),-.12); show(kgg,0); show(KBP,0); kid(t,wide=1.1 if q<0 else 1.5,head=(.08*(q<0),0,.15*sin(t*4)),hop=.03*abs(sin(t*6)),flap=0 if q<0 else .5*abs(sin(t*12)))
        who((-.58,-.45,0),.85); show(BP,0); you.pose(la=(.2,.6) if q<0 else (0,1.7),ra=(1.9,.35) if q<0 else (0,1.7),wide=1.3 if t<d else 1.8,brow=-.25 if t<d else .5,head=(0,0,.1*sin(t*13))); u=smooth(q/.35)
        if q<0: put3(WASH[0],(-.05,-.98,.93+.02*sin(t*9)),(0,.10*sin(t*8),.15),.72)
        else: show(WASH[0]); put3(WASH[0],arc((-.05,-.98,.93),(.45,-.76,.78),u,.35),(0,(1-u)*6,.0),.72-.16*u)
        cams(t-c+.08,[(0,(.10,-4.9,1.45),(.10,-4.3,1.4),(.06,0,1.08),38,0)],0)
_r=stage.reset
def reset2(): _r(); you.root.rotation_euler=(0,0,0); you.root.scale=(1,1,1); you.legs.scale=(1,1,1); kev.root.scale=KS0; kev.root.rotation_euler=(0,0,0); show(BP,0); show(kgg,0); show(KBP,0); BIG.children[2].scale=(1,1,1); [setattr(o,'rotation_euler',(0,0,0)) for o in LN]
stage.reset=reset2
if __name__=='__main__': run(globals())
