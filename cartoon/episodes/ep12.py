"""Episode 12: choking alone."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H,'..','kit')]
from stage import *; from extras import *
fl=mat('floor',(.70,.50,.32),.5,bump=.25,scale=5); wallm=mat('wallm',(.36,.62,.60),.9,bump=.1); rug=mat('rug',(.93,.80,.58),1,bump=.8,scale=22); sofa=mat('sofa',(.86,.38,.30),.9,bump=.5,scale=20); sofd=mat('sofd',(.72,.28,.24),.9,bump=.5,scale=20)
box((0,1,-.05),(14,9,.1),fl,None,bev=0); [box((0,-3+.55*i,.003),(14,.014,.01),dwood,None,bev=0) for i in range(12)]; box((0,3.4,2.5),(14,.2,5.2),wallm,None,bev=0); box((0,3.27,.14),(14,.06,.28),trim,None); cyl((-.1,.1,.012),1.75,.024,rug,None,v=48)
W_=empty((-1.9,3.27,2.15)); box((0,0,0),(1.7,.08,1.5),trim,W_); box((0,-.03,0),(1.5,.06,1.3),mat('sky',(.55,.80,1),.5,emit=1.3,bump=0),W_,bev=0); box((0,-.07,0),(.06,.05,1.3),trim,W_); box((0,-.07,0),(1.5,.05,.06),trim,W_)
pic=empty((.75,3.26,2.35)); box((0,0,0),(.9,.06,.7),wood,pic); box((0,-.03,0),(.76,.04,.56),mat('pc',(1,.86,.50),.7),pic); ball((0,-.05,-.05),(.16,.02,.17),white,pic); ball((0,-.06,.14),(.09,.02,.09),white,pic); ball((0,-.075,.24),(.05,.02,.04),redm,pic); ball((0,-.08,.12),(.03,.02,.02),mat('beak',(0,0,0)),pic)
lamp=empty((-3.4,2.4,0)); cyl((0,0,.9),.04,1.8,dark,lamp); cyl((0,0,1.95),.38,.45,mat('shade',(1,.85,.6),.8,emit=1.6,bump=0),lamp,r2=.24)
plant=empty((-.75,2.95,0)); cyl((0,0,.22),.2,.44,trim,plant,r2=.26); [ball((.16*cos(a),.12*sin(a),.75+.1*(i%3)),(.10,.06,.30),mat('leaf',(.22,.52,.30),.8),plant,rot=(.35*sin(a),.45*cos(a),a)) for i,a in enumerate(range(7))]
CX,CY=2.15,2.25; couch=empty((CX,CY,0)); box((0,0,.32),(1.9,.95,.40),sofa,couch,bev=.12); box((0,.42,.72),(1.9,.28,.80),sofa,couch,bev=.13); [box((x,-.02,.50),(.28,.95,.52),sofd,couch,bev=.12) for x in(-.95,.95)]; [box((x,-.06,.55),(.76,.78,.16),sofd,couch,bev=.07) for x in(-.4,.4)]
ROOM=[o for o in S.collection.objects if o.parent is None and o.type in('MESH','EMPTY') and o not in(you.root,kev.root)]; lawn=cyl((0,6,-.5),40,1,grass,bev=0,v=64)
bowl=empty(); cyl((0,0,.07),.13,.15,redm,bowl,r2=.21,bev=0); pcm=mat('pop',(1,.95,.78),.9,bump=.9,scale=30); rg=random.Random(2); [ball((.15*rg.uniform(-1,1),.15*rg.uniform(-1,1),.15+.05*rg.random()),.045,pcm,bowl) for _ in range(24)]
kern=[ball((0,0,0),.04,pcm) for _ in range(8)]
table=empty(); cyl((0,0,.62),.62,.07,wood,table,v=40); cyl((0,0,.3),.06,.6,dwood,table); cyl((0,0,.03),.32,.05,dwood,table); plate=empty((-.05,.05,.67),table); cyl((0,0,0),.26,.03,white,plate,r2=.30); mb=mat('mb',(.42,.22,.12),.55,bump=.8,scale=22); [torus((.04*cos(a),.04*sin(a),.05+.012*i),.13-.01*i,.022,mat('noo',(1,.84,.45),.5),plate,rot=(.15*sin(a),.15*cos(a),0)) for i,a in enumerate((0,1,2,3,4,5))]; [ball((.10*cos(a),.10*sin(a),.12),.075,mb,plate) for a in(.5,2.6,4.6)]
meat=ball((0,0,0),.075,mb)
chair=empty(); [cyl((x,y,.24 if y<0 else .55),.035,.5 if y<0 else 1.1,wood,chair) for x in(-.24,.24) for y in(-.24,.24)]; box((0,0,.48),(.58,.58,.07),wood,chair); [box((0,.24,z),(.5,.04,.11),wood,chair) for z in(.74,.92)]; box((0,.24,1.07),(.6,.08,.13),wood,chair)       # back at +Y
phone=empty(); box((0,0,0),(.20,.03,.36),dark,phone); box((0,-.018,0),(.17,.01,.31),mat('scr',(.3,.8,.45),.4,emit=1.3,bump=0),phone,bev=0); ball((0,-.03,-.09),(.035,.01,.035),redm,phone); cyl((0,-.026,.07),.045,.01,white,phone,rot=(pi/2,0,0),bev=0)
lm=mat('lung',(1,.52,.58),.5,emit=.15); lungs=[empty((x*.135,-.335,.50),you.body) for x in(-1,1)]; [ball((0,0,0),(.115,.055,.19),lm,e) for e in lungs]; pipe=[cyl((0,-.36,.66),.032,.30,mat('pipe',(.75,.90,1),.3,alpha=.75,emit=.2,bump=0),you.body,bev=0)]; stuck=ball((0,-.385,.66),.055,mb,you.body)
arrw=poly([(-.16,0,-.62),(.16,0,-.62),(.16,0,-.05),(.42,0,-.05),(0,0,.42),(-.42,0,-.05),(-.16,0,-.05)],[(0,1,2,3,4,5,6)],mat('arr',(1,.62,.05),.5,emit=.45,bump=0),solid=.05)
bott=empty(); bg_=mat('bot',(.10,.36,.20),.12,bump=0); cyl((0,0,.45),.24,.9,bg_,bott); cyl((0,0,1.02),.24,.28,bg_,bott,r2=.085,bev=0); cyl((0,0,1.30),.085,.32,bg_,bott); box((0,-.235,.45),(.30,.03,.36),trim,bott); cyl((0,0,1.33),.092,.18,brass,bott); cork=empty(); cyl((0,0,0),.075,.16,mat('crk',(.80,.60,.38),.9,bump=.5),cork); ball((0,0,.10),(.105,.105,.07),mat('crk',(0,0,0)),cork)
fizz=[ball((0,0,0),.06,mat('fz',(1,.97,.85),.5,emit=.5,bump=0)) for _ in range(24)]; puffs=[ball((0,0,0),.1,mat('puff',(1,1,1),.9,alpha=.55,emit=.4,bump=0)) for _ in range(6)]
clinic=empty(); box((0,0,1.3),(2.6,1.2,2.6),white,clinic); box((0,-.62,.75),(.8,.06,1.5),mat('dr',(.45,.75,.90),.3),clinic); [box((0,-.64,2.05),s,redm,clinic,bev=.01) for s in((.6,.06,.2),(.2,.08,.6))]
ALL+=[lawn,bowl,*kern,table,meat,chair,phone,*lungs,*pipe,stuck,arrw,bott,cork,*fizz,*puffs,clinic]
def arms(k=1,z=.52): [(setattr(a,'scale',(1,1,k)),setattr(a.location,'z',z)) for a in you.arms]
def day(): sky((.92,.84,.74),.55); lights(470,190,90,kc=(1,.94,.84)); [show(o) for o in ROOM]; arms()
def alone(t,x=0,y=0,r=0,z=0): who((x,y,z),r,(CX-.40,CY-.18,.60),-.35); kev.pose(head=(.05,0,-.15+.1*sin(t*2)),wide=1.15); show(bowl); bowl.location=(CX-.45,CY-.60,.62)
THR=dict(la=(2.0,.80),ra=(2.0,.95)); BEL=dict(la=(.75,-.95),ra=(.82,-.90))
def bel(p=0): arms(1.32,.62+.07*p); return dict(la=(.75+.22*p,-.95),ra=(.82+.22*p,-.90))
def s_choke(t,T):
    b,c=cue('choke',1),cue('choke',1,.52); day(); alone(t,-.1,.35,0); show(table); table.location=(-.1,-.55,0)
    if t<b: u=t/b; show(meat); you.pose(ra=(.9+1.1*u,-.35),la=(.5,.2),wide=1.1,blink=blink(t)); meat.location=mix((.05,-.62,.88),(-.02,-.02,1.12),smooth(u)); show(meat,u<.93)
    else: k=.05*sin(t*40); you.pose(wide=1.7,brow=.55,head=(-.12,0,k),hop=.02*abs(sin(t*25)),**((arms(1.15) or THR) if t>c else dict(la=(0,.9),ra=(0,.9))))
    cams(t,[(0,(-.05,-4.6,1.6),(-.05,-4.1,1.5),(-.08,0,.95),42,5),(c,(-.08,-3.5,1.35),(-.08,-2.9,1.3),(-.09,.3,1.05),42,5)])
def s_cough(t,T):
    b=cue('cough',1); day(); alone(t,-.1,0,.45); q=max(0,sin((t-.3)*2*pi*1.5))**2; p=q*(1.0 if t>b else .5); you.pose(lean=.55*p,head=(.25*p,0,0),la=(.5,.1),ra=(1.7,-.5),wide=1.35-.35*p,brow=.4,squash=.06*p,blink=p>.7)
    for i,o in enumerate(puffs): u=((t-.3)*1.5+.55-i*.05)%1; show(o,u<.5 and t>.3); v=u*2; o.location=(.20+.75*v+.05*i,-.55-.6*v,1.0+.12*sin(i*2)-.1*v); o.scale=(.04+.13*v,)*3
    cams(t,[(0,(.2,-4.3,1.35),(.2,-3.9,1.3),(.12,0,.82),42,5),(cue('cough',2),(.25,-3.4,1.2),(.25,-3.0,1.15),(.12,-.1,.95),42,5)])
def s_call(t,T):
    b,c,d=cue('call',1),cue('call',2),cue('call',3); day(); alone(t,-.1,0,.1)
    if t<c: you.pose(wide=1.6,brow=.5,head=(0,0,.35*sin(t*11)),**((arms(1.15) or THR) if t<b else dict(la=(0,1.0+.3*sin(t*14)),ra=(0,1.0-.3*sin(t*14)))))
    elif t<d: show(phone); you.pose(ra=(1.9,-.15),la=(1.2+.1*sin(t*25),-.65),wide=1.35,brow=.35,head=(.05,0,-.25)); phone.location=(.24,-.52,1.05); phone.rotation_euler=(0,0,.35)
    else: show(table); table.location=(.45,-.75,0); show(phone); phone.location=(.42,-1.02,.86); phone.rotation_euler=(-.12,.02*sin(t*30),.0); you.pose(wide=1.4,brow=.4,**(arms(1.15) or THR)); show(plate,0)
    cams(t,[(0,(-.08,-3.6,1.3),(-.08,-3.2,1.25),(-.08,0,1.0),42,5),(c,(.05,-3.7,1.35),(.05,-3.3,1.3),(.02,0,.98),42,5),(d,(.38,-3.6,1.35),(.38,-3.0,1.25),(.28,-.6,.92),42,0)])
def s_fist(t,T):
    b=cue('fist',1); day(); alone(t,-.1,0,.1)
    if t<b: you.pose(ra=(1.75+.1*sin(t*16),-.15),la=(0,.4),wide=1.15,brow=-.2,head=(0,0,-.2))
    else: u=smooth((t-b)/.45); you.pose(ra=(1.75-.93*u,-.15-.75*u),la=(0,.4),wide=1.1,head=(.35*u,0,-.05)); arms(1+.32*u,.52+.10*u); you.arms[0].scale.z=1; show(arrw,u>.9); arrw.location=(.52,-.45,.62+.05*sin(t*11)); arrw.rotation_euler=(0,-pi/2,0); arrw.scale=(.42,)*3
    cams(t,[(0,(.0,-3.3,1.3),(.0,-2.9,1.25),(.02,0,1.02),42,5),(b,(.04,-3.3,1.05),(.04,-2.8,.95),(.02,0,.76),42,0)])
def thrust(t,t0,f=1.9): return max(0,sin((t-t0)*2*pi*f))**1.5 if t>t0 else 0
def s_push(t,T):
    b=cue('push',0,.45); day(); alone(t,-.1,0,.45); p=thrust(t,b); you.pose(**bel(p),lean=.28*p,squash=.10*p,hop=.05*p,wide=1.1-.2*p,brow=-.4*(t>b),blink=p>.8,head=(-.1*p,0,0)); show(arrw,t>b); arrw.location=(.52,-.35,.72+.16*p); arrw.rotation_euler=(0,-.55,0); arrw.scale=(.5,)*3
    cams(t,[(0,(.15,-3.5,1.2),(.15,-3.1,1.15),(.08,0,.85),42,0),(cue('push',1)-.05,(.15,-3.2,1.1),(.15,-2.8,1.0),(.10,0,.85),42,0)])
def s_chair(t,T):
    b,c=cue('chair',1),cue('chair',1,.62); day(); show(chair); chair.location=(.72,-.1,0); chair.rotation_euler=(0,0,pi/2); u=smooth((t-b)/.45); p=thrust(t,c,1.7); alone(t,-.55+.42*u,-.1,1.35)
    if t<b: you.pose(wide=1.4,brow=.45,head=(0,0,-.3+.4*sin(t*7)),**bel())
    else: you.pose(**bel(p),lean=.80*u+.28*p,head=(-.5*u,0,0),hop=.16*u*(1-p)-.02,wide=1.2,brow=-.35,blink=p>.8)
    show(arrw,t>c-.1); arrw.location=(.10,-.75,1.75-.2*p); arrw.rotation_euler=(0,pi,0); arrw.scale=(.45,)*3
    cams(t,[(0,(.25,-5.0,1.5),(.25,-4.6,1.4),(.15,0,.85),40,0),(b,(.25,-4.4,1.3),(.25,-3.9,1.25),(.18,0,.88),40,0)])
def s_why(t,T):
    b,c=cue('why',1),cue('why',1,.60); day()
    if t<c:
        alone(t,0,0,0); p=thrust(t,b,1.5); [show(o) for o in(*lungs,*pipe,stuck)]; [setattr(o,'scale',(1-.18*p,1,1-.38*p)) for o in lungs]; stuck.location.z=.66+.07*p+.01*sin(t*30); you.pose(**bel(0),wide=1.1,squash=.05*p,brow=.2,head=(-.18,0,0)); arms(1.32,.57+.08*p)
        for i in range(6): o=fizz[i]; u=(t*2+i/6)%1; show(o,p>.15); o.location=((-1)**i*.10*(1-u),-.42,.80+.34*u); o.scale=(.022,)*3
        cams(t,[(0,(0,-3.5,1.15),(0,-3.1,1.1),(0,0,.88),42,0),(b,(0,-2.7,1.0),(0,-2.3,1.0),(0,0,.86),42,0)])
    else:
        show(you.root,0); kev.root.location=(CX-.4,CY-.18,.6); show(bott); show(cork); d=cue('why',1,.93); q=t-d; bott.location=(.0,0,0); j=.02*sin(t*60)*(q<0)*min(1,(t-c)*3); bott.rotation_euler=(0,.12+j,0); a=.12+j
        s_=1.49+(max(0,q)*9); cork.location=(sin(a)*s_,0,cos(a)*s_); cork.rotation_euler=(0,.12+max(0,q)*12,0)
        for i,o in enumerate(fizz): v=max(0,q-.012*(i%6)); show(o,v>0); w=i*2.4; o.location=(.18+v*(1.5*cos(w)*.6+.4),v*sin(w)*.6,1.5+v*(3.6+i%4*.7)-4.5*v*v); o.scale=(.05+.03*(i%3),)*3
        cams(t,[(0,(.05,-4.2,1.3),(.05,-3.6,1.3),(.05,0,1.15),42,0)])
    
def s_pop(t,T):
    b,c=cue('pop',1),cue('pop',2); day(); alone(t,-.1,0,.2)
    if t<b: q=t; you.pose(lean=-.1,head=(-.45,0,0),wide=1.6,la=(0,1.6),ra=(0,1.6)); show(meat); meat.location=(.0+.9*q,-.45-1.6*q,1.25+3.2*q-1.5*q*q); meat.rotation_euler=(t*20,t*9,0); [ (show(o),setattr(o,'location',(.0+.5*q*cos(i),-.5-.8*q,1.2+q*1.6+.2*sin(i*2))),setattr(o,'scale',(.03+.12*q,)*3)) for i,o in enumerate(puffs) if q<.4]
    elif t<c: k=.5+.5*sin((t-b)*7); you.pose(la=(0,1.5+.6*k),ra=(0,1.5+.6*k),head=(-.3*k,0,0),squash=-.08*k,wide=1.05,blink=k>.5)
    else: [show(o,0) for o in ROOM]; sky((.40,.66,.98),.85); show(lawn); show(clinic); clinic.location=(.55,2.4,0); u=(t-c)/(T-c); who((-.75+.9*u,-.6+1.6*u,0),pi-.75); you.pose(la=(.9*sin(t*13),0),ra=(-.9*sin(t*13),0),hop=.08*abs(sin(t*13)),wide=1.1); you.legs.rotation_euler=(.4*sin(t*13),0,0); show(kev.root,0); show(bowl,0)
    cams(t,[(0,(.0,-3.8,1.4),(.0,-3.4,1.4),(-.03,0,1.05),42,0),(b,(.0,-3.5,1.3),(.0,-3.1,1.25),(-.05,0,.98),42,5),(c,(.2,-5.6,1.7),(.2,-5.2,1.6),(.2,.6,1.15),40,0)])
def s_end(t,T):
    b,c,d=cue('end',1),cue('end',2),cue('end',2,1); day(); alone(t,-.1,0,.1)
    if t<b: you.pose(la=(.35,.75),ra=(.35,.75),wide=1,head=(-.15,0,.12*sin(t*3)),blink=(t%1.6)<.5,squash=-.03)
    elif t<c-.1: you.pose(la=(0,.2),ra=(0,.2),wide=1.35,brow=.3,head=(0,0,1.3*smooth((t-b-.1)/.35)),blink=False)
    else:
        q=t-d-.25; kev.root.rotation_euler.z=-.15; mun=int(t*7)%2 if q<0 else 0; kev.pose(peck=.42*mun,wide=1.2 if q<.12 else 1.9,head=(0,0,0),hop=.10*max(0,sin(pi*min(1,max(0,q-.12)/.25)))); bx=bowl.location
        if -.3<q: v=min(0,q-.12); show(meat); meat.location=(bx[0],bx[1],bx[2]+.20+max(0,-v)*7.5); meat.rotation_euler=(t*9*(v<0),0,0)
        for i,o in enumerate(kern): w=q-.12; show(o,0<w<.8); a=i*.8; o.location=(bx[0]+w*1.1*cos(a),bx[1]+w*.8*sin(a)-.1,bx[2]+.2+2.6*w-4.6*w*w); o.scale=(.04,)*3
        who((CX-1.50,CY-.7,0),1.05); you.pose(brow=-.45,wide=1.15,la=(.35,.75),ra=(.35,.75),head=(.05,0,.15),blink=.4<q<.5)
    cams(t,[(0,(.0,-3.8,1.4),(.0,-3.4,1.35),(-.05,0,.98),42,5),(c-.1,(CX-.95,CY-5.0,1.6),(CX-.90,CY-4.3,1.5),(CX-.88,CY-.3,.95),42,0)])
if __name__=='__main__': run(globals())
