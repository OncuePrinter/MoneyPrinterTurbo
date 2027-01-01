"""Episode 16: dog attack."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H,'..','kit')]
from stage import *; from extras import *
rg=random.Random(6); dog=Dog(); W_=empty()
cyl((0,6,-.5),45,1,grass,W_,bev=0,v=64); box((0,-.2,-.02),(60,2.6,.06),mat('path',(.80,.72,.60),.9,bump=.4,scale=9),W_,bev=0)
for i in range(46): box((-11.5+.5*i,3.0,.45),(.16,.05,.9),white,W_,bev=.02); cyl((-11.5+.5*i,3.0,.95),.08,.13,white,W_,r2=.005,bev=0,v=4,rot=(0,0,pi/4))
[box((0,3.04,z),(24,.04,.09),white,W_,bev=0) for z in(.28,.68)]
HC=[(.93,.72,.42),(.55,.75,.82),(.90,.60,.55),(.70,.80,.60)]
for i,x in enumerate((-9,-3.6,2.2,8)):
    h=empty((x,9,0),W_); box((0,0,1.3),(3.6,2.6,2.6),mat('hs%d'%i,HC[i],.8),h); poly([(-2.1,-1.6,2.55),(2.1,-1.6,2.55),(2.1,1.6,2.55),(-2.1,1.6,2.55),(-2.1,0,4.0),(2.1,0,4.0)],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5)],mat('roof%d'%(i%2),((.62,.26,.22),(.30,.34,.44))[i%2],.8),h); box((.8,-1.32,.8),(.75,.08,1.6),dwood,h); [box((xx,-1.32,1.4),(.8,.08,.8),mat('wn',(.70,.88,1),.2,emit=.5,bump=0),h) for xx in(-.9,)]
for x,y,k in((-6.3,6,.95),(5.2,6.2,1.05),(-.8,5.6,.85),(11,6,1)): bigtree((x,y,0),k).parent=W_
[ball((x,4.0+.4*(i%2),.25),(.55,.45,.40),mat('leafy',(0,0,0)),W_) for i,x in enumerate((-8,-5,-2,1.2,4,7,10))]; cl=[ball((-20+7*i,38,12+3*sin(i*3)),(2.8,1.4,1.2),mat('cld',(1,1,1),.9,emit=.35,bump=0),W_) for i in range(7)]
SCR=[W_]
bone=empty(); bm=mat('bone',(.98,.95,.86),.5,bump=.1); cyl((0,0,0),.05,.42,bm,bone,rot=(0,pi/2,0)); [ball((sx*.22,0,sz*.05),(.075,.06,.07),bm,bone) for sx in(-1,1) for sz in(-1,1)]
kbone=empty((0,-.30,.10),kev.head); cyl((0,0,0),.032,.34,bm,kbone,rot=(0,pi/2,0)); [ball((sx*.17,0,sz*.035),(.05,.042,.048),bm,kbone) for sx in(-1,1) for sz in(-1,1)]
bub=[ball((0,0,0),.1,mat('bbl',(1,1,1),.8,emit=.6,bump=0)) for _ in range(3)]; big_b=empty(); [ball((x,0,z),(r_,.12,r_*.8),mat('bbl',(0,0,0)),big_b) for x,z,r_ in((0,0,.55),(-.42,.05,.36),(.42,.02,.38),(-.2,.25,.36),(.22,.26,.36),(.0,-.2,.4))]
toy=empty(); ball((0,0,0),.26,mat('ty',(.95,.25,.25),.3,bump=0),toy); torus((0,0,0),.262,.035,mat('ty2',(1,.85,.2),.3,bump=0),toy,rot=(.5,0,0))
twigs=[]
for a in you.arms:
    e=empty((0,0,-.46),a); [seg((0,0,.05),(.16*cos(j*1.6),.16*sin(j*1.6),-.26),.022,dwood,e) for j in range(4)]; [ball((.20*cos(j*1.05),.20*sin(j*1.05),-.28-.05*(j%2)),(.11,.11,.08),mat('leafy',(0,0,0)),e) for j in range(6)]; twigs.append(e)
crown=empty((0,.02,.58),you.head); [ball((.26*cos(j*1.05),.24*sin(j*1.05),.03+.05*(j%2)),(.17,.16,.13),mat('leafy',(0,0,0)),crown) for j in range(6)]; ball((0,0,.12),(.2,.2,.14),mat('leafy',(0,0,0)),crown)
bird=empty((.0,-.05,.86),you.head); ball((0,0,0),(.09,.12,.09),mat('brd',(.25,.55,.95),.8),bird); ball((0,-.09,.09),.07,mat('brd',(0,0,0)),bird); cyl((0,-.17,.09),.022,.06,mat('beak',(0,0,0)),bird,rot=(pi/2,0,0),r2=.003,bev=0); [ball((s*.035,-.145,.11),.014,dark,bird) for s in(-1,1)]
bag=empty(); bgm=mat('bag',(.20,.55,.65),.8,bump=.4,scale=20); box((0,0,0),(.44,.28,.56),bgm,bag,bev=.10); box((0,-.16,-.10),(.32,.10,.24),mat('bag2',(.95,.70,.20),.8),bag,bev=.05); torus((0,.0,.32),.08,.02,dark,bag,rot=(pi/2,0,0))
jack=empty(); [ball((0,0,.24-.15*i),(.27,.16,.10),mat('jacket',(0,0,0)),jack) for i in range(4)]; [ball((s*(.30+.06*i),0,.20-.12*i),(.10,.10,.09),mat('jacket',(0,0,0)),jack) for s in(-1,1) for i in range(3)]
dust=[ball((0,0,0),.1,mat('dst',(.86,.80,.68),1,alpha=.6,bump=0)) for _ in range(12)]
zzm=[box((0,0,0),(.05,.05,.24),redm,bev=.01) for _ in range(6)]
# sink
bath=empty(); box((0,1.3,1.6),(9,.12,4.4),mat('tile',(.72,.88,.90),.35,bump=.05),bath,bev=0); [box((0,1.23,.2+.45*i),(9,.02,.02),white,bath,bev=0) for i in range(9)]; [box((-4+.45*i,1.23,1.6),(.02,.02,4.4),white,bath,bev=0) for i in range(18)]; box((0,-1,-.05),(9,6,.1),mat('flb',(.90,.88,.82),.4),bath,bev=0)
sink=empty((.30,-.25,0),bath); cyl((0,.1,.35),.14,.7,white,sink); ball((0,0,.78),(.46,.36,.17),white,sink); ball((0,-.0,.86),(.37,.28,.12),mat('basin',(.55,.80,.90),.1,bump=0),sink); cyl((0,.33,1.05),.035,.4,steel,sink); cyl((0,.20,1.24),.032,.32,steel,sink,rot=(pi/2,0,0)); stream=cyl((0,.06,1.04),.03,.36,mat('wtr',(.6,.85,1),.1,alpha=.7,emit=.3,bump=0),sink,bev=0)
soap=[ball((0,0,0),.05,mat('sp',(1,1,1),.2,emit=.35,bump=0,alpha=.92)) for _ in range(22)]; clock=empty((-.75,1.15,2.15),bath); cyl((0,0,0),.33,.08,redm,clock,rot=(pi/2,0,0)); cyl((0,-.05,0),.28,.03,white,clock,rot=(pi/2,0,0)); hnd=box((0,0,.10),(.035,.02,.22),dark,empty((0,-.08,0),clock)); hnd2=box((0,0,.07),(.045,.02,.15),redm,empty((0,-.09,0),clock)); [box((.23*sin(a),-.07,.23*cos(a)),(.03,.01,.03),dark,clock,bev=0) for a in(0,pi/2,pi,1.5*pi)]
clinic=empty(); box((0,0,1.3),(2.8,1.2,2.6),white,clinic); box((0,-.62,.75),(.8,.06,1.5),mat('drc',(.45,.75,.90),.3),clinic); [box((0,-.64,2.05),s,redm,clinic,bev=.01) for s in((.6,.06,.2),(.2,.08,.6))]
hearts=[]
for i in range(5): e=empty(); hm=mat('hrt',(1,.25,.38),.4,emit=.6,bump=0); [ball((s*.055,0,.03),.075,hm,e) for s in(-1,1)]; ball((0,0,-.045),(.075,.06,.085),hm,e,rot=(0,pi/4,0)); hearts.append(e)
ALL+=[dog.root,W_,bone,kbone,*bub,big_b,toy,*twigs,crown,bird,bag,jack,*dust,*zzm,bath,*soap,clinic,*hearts]
def day(): sky((.42,.68,1),.58); lights(760,170,300,kc=(1,.90,.72)); show(W_)
def kbn(v=1): show(kbone,v)
def dst(t,x,y,s=1):
    for i,o in enumerate(dust): u=(t*2+i/12)%1; show(o); o.location=(x+.9*u+.1*sin(i*3),y+.3*sin(i*2.2),.08+.3*u); o.scale=(s*(.035+.085*u),)*3
def s_dog(t,T):
    b=cue('dog',1,.46); day(); kbn()
    if t<b:      # Kevin sprints at us with the bone, the giant dog right behind him
        W_.location=(0,-2.2+4.6*t,0); who(None,0,(-.12+.10*sin(t*5),-2.05,0),.10*sin(t*5)); panic(t,hop=.10*abs(sin(t*19)),run=t*19,step=1.05,head=(0,0,.12*sin(t*9))); dog.root.scale=(1.45,)*3; dog.at(.24,.15-.30*smooth(t/b),0,pi/2+.10+.05*sin(t*5)); dog.pose(run=t*17,mouth=.55+.45*abs(sin(t*8)),hop=.20*abs(sin(t*8.5)),tong=.3)
        for i,o in enumerate(dust): u=(t*2+i/12)%1; show(o); o.location=((-.12 if i%2 else .35)+.8*sin(i*2.4)*(.3+u),(-1.7 if i%2 else .9)+1.3*u,.08+.35*u); o.scale=(.04+.09*u,)*3
        show(you.root,0); cams(t,[(0,(-.30,-5.7,.62),(-.22,-5.35,.58),(.06,0,1.08),36,0)],.03)
    else:        # he dives behind you, and now it is coming for you
        q=t-b; k=smooth(q/.30); z=1.78*k+.55*sin(pi*k); who((-.30,-.9,0),.15,(1.0-1.30*k,-1.7+.82*k,z),.1); dog.root.scale=(1.3,)*3; dog.at(.68,4.2-3.6*(q/(T-b)),0,pi/2-.12+.05*sin(t*5)); dog.pose(run=t*19,mouth=.6+.4*sin(t*9),hop=.16*abs(sin(t*9.5)),tong=.3); dst(t,.2,2.2,1.5)
        you.pose(la=(0,2.3+.3*sin(t*19)),ra=(0,2.3-.3*sin(t*19)),wide=1.7,brow=.6,hop=.04*abs(sin(t*15)),head=(0,0,.10*sin(t*13))); panic(t,hop=.03*abs(sin(t*15)))
        cams(t,[(0,(-.45,-5.6,1.15),(-.35,-5.0,1.1),(.05,0,1.24),38,0)],-.03)
def s_run(t,T):
    b=cue('run',1); day(); d=t*3.2; W_.location=((d%.5)*1.0,0,0); who((-.62,-.6,0),-pi/2+.25,(-1.05,-.05,0),-pi/2+.3); kbn(); you.pose(la=(1.4*sin(t*20),.1),ra=(-1.4*sin(t*20),.1),lean=.28,hop=.13*abs(sin(t*20)),wide=1.6,brow=.55,head=(0,0,.25*sin(t*8))); you.legs.rotation_euler=(.65*sin(t*20),0,0); panic(t,hop=.12*abs(sin(t*18))); gx=.95-.22*smooth(t/T); dog.at(gx,-.5,0,.08); dog.pose(run=t*20,mouth=.5+.5*abs(sin(t*10)),hop=.12*abs(sin(t*10)),tong=.2)
    dst(t,.9,-.6)
    if t>b: q=pop(t-b); show(big_b); big_b.location=(.45,-.35,2.28); big_b.scale=(q*1.05,)*3; show(toy); toy.location=(.45,-.62,2.30+.06*abs(sin(t*10))); toy.rotation_euler=(0,t*3,0); toy.scale=(q*1.05,)*3; [(show(o),setattr(o,'location',((.40,.32,.26)[i],-.4,(1.72,1.60,1.50)[i])),setattr(o,'scale',((.10,.07,.045)[i]*q,)*3)) for i,o in enumerate(bub)]
    cams(t,[(0,(-1.5,-5.9,.85),(-1.2,-5.5,.9),(.03,0,1.12),42,0)],.03)
def tree_(v=1): [show(o,v) for o in(*twigs,crown,bird)]
def s_tree(t,T):
    b,c=cue('tree',1),cue('tree',1,.45); day(); tree_(t>.35); u=smooth((t-b)/.35); who((-.42,-.6,0),-.25-1.15*u*0+(1.05*u)); you.pose(la=(0,1.5+.35*(t>.35)),ra=(0,1.5+.35*(t>.35)),wide=1.05 if t<c else 1.0,head=(-.05,0,.18*u*(t>b)),brow=.25,blink=(t>c and (t-c)%1.2<.75),squash=-.03)
    k=pop(t-.35,.3); crown.scale=bird.scale=(k,)*3; [setattr(o,'scale',(k,)*3) for o in twigs]; who(None,0,(-1.0,-.1,0),.1); kbn(); kev.pose(wide=1.3,flap=1.35 if t>.35 else .2,head=(0,0,0)); dog.at(.98-.08*sin(t*2),-.55,0,.05); dog.pose(mouth=.10+.25*abs(sin(t*9)),mad=1 if t<b else .4,head=(.12*sin(t*3),.15*sin(t*8),0))
    cams(t,[(0,(.5,-5.8,.75),(.4,-5.3,.8),(.10,0,1.08),42,0),(b,(.10,-5.5,1.4),(.10,-5.1,1.35),(.12,0,1.05),42,0)])
def s_back(t,T):
    b=cue('back',1); day(); u=max(0,(t-b))/(T-b); who((-.48-.42*u,-.6,0),.95+.2*sin(t*2)*0,(-1.0-.35*u,-.05,0),.8); kbn(); you.pose(la=(.4,.9),ra=(.4,.9),wide=1.15,brow=.25,hop=.035*abs(sin(t*7))*(t>b),blink=blink(t+1)); you.legs.rotation_euler=(.3*sin(t*7)*(t>b),0,0); kid(t,head=(0,0,.3),hop=.03*abs(sin(t*7))); dog.at(1.02,-.45,0,.05); dog.pose(mouth=0,mad=.2,head=(.28*sin(t*2.2),0,0),sit=smooth(t/.4))
    cams(t,[(0,(.9,-5.9,1.5),(1.2,-5.7,1.55),(.0,-.2,.95),42,0)])
def s_bag(t,T):
    b,c,d=cue('bag',1),cue('bag',2),cue('bag',3); day(); who((-.70,-.6,0),1.25,(-1.15,.05,0),.9); kbn(); 
    if t<b: q=t/b; you.pose(la=(.3,.8),ra=(.3,.8),wide=1.6,brow=.55,hop=.05*abs(sin(t*20))); panic(t); dog.at(1.35-.45*smooth(q),-.55,0,.05); dog.pose(run=t*17,mouth=.7,hop=.10*abs(sin(t*9)))
    else:
        p=bag if t<d else jack; t0=c-.25 if t<d else d; k=smooth((t-(b if t<d else d))/.3); bit=t>=t0; j=.10*sin(t*34)*bit; show(p); you.pose(la=(1.5,-.05),ra=(1.5,.05),wide=1.35,brow=-.35,lean=-.12*bit+.05*sin(t*30)*bit); p.location=(.02+.06*sin(t*17)*bit,-.62,.92+.05*sin(t*34)*bit); p.rotation_euler=(0,.35*sin(t*17)*bit,.5+pi/2*0+.3*sin(t*23)*bit); p.scale=(.95*k+.01,)*3; kid(t,wide=1.4); dog.at(1.12+.05*sin(t*17) if bit else 1.25,-.55,0,.05); dog.pose(mouth=.65 if bit else .35,mad=1,head=(.30*sin(t*17)*bit,-.02,.12*sin(t*23)*bit),pitch=.05*sin(t*17)*bit)
    cams(t,[(0,(.10,-5.6,1.4),(.10,-5.1,1.35),(.10,0,1.02),42,0),(b,(-.6,-5.6,1.0),(-.5,-5.2,1.0),(-.02,0,.98),42,0),(c,(.8,-5.5,1.3),(.7,-5.1,1.25),(-.02,0,.98),42,0)])
def s_ball(t,T):
    b,c=cue('ball',1),cue('ball',1,.5); day(); 
    if t<b: q=t/b; who((-.30,-.7,0),.9); you.root.rotation_euler=(-1.35*smooth(q*1.5),0,.5); you.z0=.28*smooth(q*1.5); you.pose(la=(0,2.2),ra=(0,2.2),wide=1.7,brow=.6); dog.at(.85-.10*q,-.45,0,.05); dog.pose(run=t*12,mouth=.7)
    else:
        u=smooth((t-b)/.35); who((-.45,-.75,0),1.05); you.root.rotation_mode='XYZ'; you.root.rotation_euler=(.55*u,0,1.05); you.z0=.02; h=smooth((t-c)/.3); you.pose(sit=1,lean=.85*u,head=(.75*u,0,0),la=(3.15*h+.5*(1-h),-.62*h),ra=(3.15*h+.5*(1-h),-.62*h),wide=1,blink=True,brow=.4,squash=.05*sin(t*20)); [setattr(a,'scale',(1,1,1.0)) for a in you.arms]; dog.at(.82,-.50,0,.05); dog.pose(mouth=.12,mad=.3,head=(.15*sin(t*3),-.55+.12*sin(t*9),0),pitch=-.08)
    who(None,0,(-1.0,.25,0),.5); kbn(); kev.pose(wide=.01 if t>c else 1.7,flap=.0,head=(.8*(t>c),0,0))
    cams(t,[(0,(.05,-5.3,1.35),(.05,-4.8,1.25),(.10,0,.80),42,0),(b,(-.4,-4.9,.75),(-.3,-4.5,.75),(.08,0,.62),42,0)])
def s_wash(t,T):
    b=cue('wash',1); show(kbone,0)
    if t<b:
        sky((.80,.88,.92),.6); lights(380,240,120); show(bath); [show(o,0) for o in SCR]; who((-.38,-.30,0),.75,(.95,.35,0),-.5); you.pose(la=(1.35,-.10+.25*sin(t*20)),ra=(1.35,-.10-.25*sin(t*20)),head=(.25,0,0),wide=1.1,brow=-.1); kid(t); hnd.parent.rotation_euler=(0,t*3.2,0); hnd2.parent.rotation_euler=(0,.25*t,0)
        for i,o in enumerate(soap): u=(t*.8+i/22)%1; show(o); a=i*2.4; o.location=(.20+.34*cos(a)*(.6+.6*u),-.40+.22*sin(a),.98+(1.1*u if i%3==0 else .08*(i%4))); o.scale=(.03+.022*(i%4),)*3
        L=[(0,(.0,-4.9,1.7),(.0,-4.4,1.6),(.03,0,1.10),42,0)]
    else: day(); show(clinic); clinic.location=(.5,2.0,0); q=(t-b)/(T-b); who((-.55+.7*q,-.9+1.4*q,0),pi-.7,(-1.0+.7*q,-1.1+1.4*q,0),pi-.7); you.pose(la=(.9*sin(t*14),0),ra=(-.9*sin(t*14),0),hop=.07*abs(sin(t*14)),wide=1.1); you.legs.rotation_euler=(.4*sin(t*14),0,0); kid(t,hop=.06*abs(sin(t*12))); L=[(0,(.1,-5.9,1.7),(.1,-5.6,1.6),(.1,.6,1.15),40,0)]
    cams(t if t<b else t-b,L)
def s_end(t,T):
    b,c=cue('end',1),cue('end',2); e_=cue('end',2,.80); day()
    if t<b: who((-.52,-.6,0),.35,(.10,-1.0,0),.0); you.pose(ra=(1.9,.35),la=(0,.4),wide=1.05,head=(0,.12,.1)); kid(t,wide=1.1); kbn(); dog.at(.95,.2,0,.55); dog.pose(mouth=.15,mad=1,head=(0,-.05,.2))
    elif t<e_:
        q=t-b; who((-.62,-.4,0),.75,(.05,-1.0,0),0); you.pose(la=(.35,.75),ra=(.35,.75),brow=-.5,wide=1.1,head=(.15,0,-.1),blink=.5<q<.6); kbn(); kev.pose(wide=1.7,head=(0,0,(.9*sin(q*4) if t<c else .15)),hop=.0); dog.at(.72,-.10,0,.62); dog.pose(mouth=.12+.1*sin(t*30),mad=1,head=(0,-.25,.1))
    else:
        q=t-e_; who((-.80,-.35,0),.8,(-.05,-1.0,0),pi*.5+.2*0); show(kbone,q<.18); show(bone,q>=.18); kev.root.rotation_euler=(0,0,pi/2-.3); hx=mix((.25,-1.05,.55),(-.03,-1.08,.98),smooth((q-.18)/.25)); bone.location=hx; bone.rotation_euler=(0,.1*sin(t*20),pi/2-.3); dog.at(.98,-.80,0,.22); dog.pose(mouth=.28,mad=-1,wag=t*26,sit=0,head=(.15*sin(t*7),.0,0),hop=.05*abs(sin(t*9)),tong=0); kev.pose(wide=1.2,head=(0,0,0),flap=.6*abs(sin(t*10))); you.pose(la=(0,.4),ra=(0,.4),wide=1,head=(0,.12*sin(t*5),0),blink=(t%.9)<.4)
        for i,o in enumerate(hearts): u=(q*.9-i*.16); show(o,0<u<1.2); o.location=(.30+.30*sin(i*2.4)+.05*sin(t*6+i),-.9,1.45+.8*u); o.scale=(.9*min(1,max(u,0)*4)+.01,)*3
    cams(t,[(0,(.10,-5.4,1.4),(.10,-5.0,1.35),(.12,0,1.0),42,0),(b,(.08,-4.6,1.1),(.08,-3.9,1.0),(.08,0,.85),42,0),(e_,(.0,-5.3,1.2),(.0,-4.9,1.1),(.04,-.2,.95),42,0)])
_r=reset
def reset2(): _r(); dog.root.scale=(1,1,1); W_.location=(0,0,0)
import stage; stage.reset=reset2
if __name__=='__main__': run(globals())
