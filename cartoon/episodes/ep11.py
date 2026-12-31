"""Episode 11: shark. Same beach as episode 9."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H,'..','kit'),os.path.join(H,'..','ep09')]
from ep9 import *
sea.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.72
shark=Shark(); SR_=shark.root; deep=box((0,-10,-2.6),(120,60,.2),mat('deep',(.03,.22,.34),1,bump=0),None,bev=0)
fish=empty(); fm=mat('fishm',(1,.50,.15),.4); ball((0,0,0),(.30,.10,.19),fm,fish); poly([(.22,0,0),(.50,0,.20),(.50,0,-.20)],[(0,1,2)],fm,fish,solid=.05); ball((-.16,-.09,.05),(.045,.02,.05),white,fish); ball((-.165,-.105,.05),(.022,.02,.028),dark,fish); [box((.02+.10*i,-.095,.0),(.03,.02,.2),white,fish,bev=.005) for i in(0,1)]
think=empty(); [ball(p,s,mat('thk',(1,1,1),.9,emit=.35,bump=0),think) for p,s in(((0,.15,0),(.75,.10,.48)),((-.5,.15,-.12),(.36,.1,.30)),((.5,.15,-.12),(.36,.1,.30)),((-.25,.15,.25),(.4,.1,.3)),((.3,.15,.25),(.4,.1,.3)),((.45,.15,-.68),(.13,.08,.10)),((.62,.15,-.92),(.08,.06,.06)))]
sm=mat('star',(1,.85,.2),.5,emit=2,bump=0); stars=[ball((0,0,0),.06,sm) for _ in range(5)]
band=[torus((0,0,-.10-.055*i),.125,.045,mat('band',(.97,.96,.93),.9,bump=.6,scale=30),you.arms[0]) for i in range(4)]; plus=[box((0,-.165,-.18),s,redm,you.arms[0],bev=.005) for s in((.13,.03,.04),(.04,.03,.13))]
cm=mat('cloud',(.27,.29,.36),1,bump=.8,scale=2); cloud=empty(); [ball((x,y,z),(.75,.5,.42),cm,cloud) for x,y,z in((0,0,0),(-.8,0,-.1),(.8,0,-.1),(.35,.1,.3),(-.35,.1,.3))]
bl=[bolt((1.35,1.0,3.0),(1.3,1.0,.0),7,.28,.05,seed=i) for i in range(2)]
ALL+=[SR_,fish,think,*stars,*band,*plus,cloud,*bl]
def shk(t,x,y,h,z=-.60,**k): show(SR_); SR_.location=(x,y,z+.03*sin(t*3)); SR_.rotation_euler=(0,k.pop('pitch',0),h+pi); shark.pose(t,**k)
def wake(i,t,x,y): u=(t*1.1+i*.33)%1; o=rings[i]; show(o); o.location=(x,y,.02); o.scale=(.25+.6*u,.18+.4*u,.5*(1-u)+.05)
def s_fin(t,T):
    b=cue('fin',1); day(9); tread(t)
    if t<b: q=t/b; x=2.6-2.0*q; shk(t,x,2.2,pi,z=-.62); wake(4,t,x+.3,2.2); you.pose(la=(0,1.4+.2*sin(t*6)),ra=(0,1.4-.2*sin(t*6)),wide=1.1,blink=blink(t)); kid(t)
    else: q=(t-b)/(T-b); x=2.6-4.4*q; shk(t,x,-1.75,pi,z=-.55,sp=12); [wake(4+i,t,x+.3+.5*i,-1.75) for i in(0,1)]; you.pose(la=(0,2.3),ra=(0,2.3),wide=1.6,brow=.5,head=(0,0,.4-.8*q)); panic(t,hop=0)
    cams(t,[(0,(.05,-4.6,1.4),(.05,-4.2,1.3),(.05,0,.55),42,0),(b,(.05,-5.0,1.5),(.05,-4.5,1.4),(.03,-.3,.42),42,0)])
def s_splash(t,T):
    b=cue('splash',1); day(9)
    if t<b: tread(t); you.pose(la=(0,1.6+1.1*sin(t*22)),ra=(0,1.6-1.1*sin(t*22)),wide=1.5,brow=.5,head=(0,0,.3*sin(t*15))); panic(t,hop=.05*abs(sin(t*13))); spray(t*1.4,-.45,-.1,1.2); cams(t,[(0,(.05,-4.2,1.4),(.05,-3.7,1.3),(.0,0,.5),42,0)])
    else:
        show(you.root,0); show(kev.root,0); q=smooth((t-b)/.4); shk(t,.55,0,pi+.55,z=-.75+.82*q,pitch=.22,mouth=.5+.3*sin(t*5),mad=-.6); [wake(i,t,.3,-.1) for i in(0,1)]
        k=pop(t-b-.25,.35); show(think,t>b+.25); show(fish,t>b+.3); think.location=(-.35,.2,1.95); think.scale=(k,)*3; fish.location=(-.35,-.05,1.97); fish.scale=(k,)*3; fish.rotation_euler=(0,.25*sin(t*14),0)
        cams(t,[(0,(-.35,-5.4,1.5),(-.35,-4.9,1.45),(-.10,0,1.05),42,0)])
def s_face(t,T):
    b,c=cue('face',1),cue('face',2); day(11); a=-pi/2-.9+(t*1.35 if t<b else b*1.35+(t-b)*1.5); R_=1.75; x,y=R_*cos(a),R_*sin(a); show(kev.root,0)
    shk(t,x,y,a+pi/2+.12,z=-.55,sp=10); wake(4,t,x,y); d=-.62; 
    if b<=t<c: who((0,0,d+.04*sin(t*3)),.2,None); you.pose(la=(0,1.3),ra=(0,1.3),wide=.9,blink=blink(t),head=(0,0,.3*sin(t*3)))
    else: who((0,0,d+.04*sin(t*3)),a+pi/2,None); you.pose(la=(1.0,.5),ra=(1.0,.5),wide=1.25,brow=-.35)
    [ripple(t,i,0,0) for i in(0,1)]; show(kev.root); f=0 if b<=t<c else a+pi/2; who(None,0,(.42*sin(a+2.6),-.42*cos(a+2.6)+.25,-.15),f); kid(t,wide=1.5)
    cams(t,[(0,(0,-5.6,3.6),(0,-5.3,3.5),(0,-.1,.1),33,0),(b,(.2,-5.2,2.2),(.2,-4.8,2.0),(0,0,.35),34,0),(c,(0,-5.8,4.6),(0,-5.4,4.4),(0,-.1,.05),32,0)])
def s_back(t,T):
    u=t/T; day(7.2-2.6*u); tread(t,-.42,.6,(.5,.7)); you.pose(la=(1.2+.25*sin(t*6),.5),ra=(1.2-.25*sin(t*6),.5),wide=1.2,brow=-.2,head=(.05,0,0)); kid(t,wide=1.4,head=(0,0,0)); 
    shk(t,.35+.25*sin(t*2),-2.0-.7*u,pi/2,z=-.50,sp=6,mad=.3); wake(4,t,.35,-2.2-.7*u); camera(mix((.9,-6.6,2.5),(.8,-6.9,2.7),u),(.1,.0,.45),38)
def s_fight(t,T):
    b,c,d=cue('fight',1),cue('fight',2),cue('fight',3); day(9); show(kev.root,0)
    if t<c:
        who((-.75,0,-.55+.04*sin(t*3)),1.25,None); [ripple(t,i,-.75,0) for i in(0,1)]; 
        if t<b: u=smooth(t/b); shk(t,2.6-1.35*u,.1,pi,z=-.55+.62*u,pitch=.25,mouth=1.0,mad=1); you.pose(la=(0,2.4),ra=(0,2.4),wide=1.6,brow=.5); spray(t,1.2,.1,.8)
        else: ph=(t-b)*2*pi*2.6; pu=max(0,sin(ph)); pv=max(0,-sin(ph)); shk(t,1.30+.16*max(pu,pv),.1,pi,z=.07,pitch=.25,mouth=.7,mad=-.7,roll=.12*sin(ph)); you.pose(ra=(1.65*(.6+.4*pu),.1-.35*pu),la=(1.65*(.6+.4*pv),.1-.35*pv),brow=-.5,wide=1.1,lean=.2*max(pu,pv)); spray(t*1.5,.3,0,.7)
        cams(t,[(0,(.15,-5.0,1.4),(.15,-4.6,1.35),(.18,0,.45),40,0),(b,(.15,-4.6,1.35),(.15,-4.1,1.3),(.16,0,.50),40,0)])
    elif t<d:
        show(you.root,0); shk(t,.75,.3,pi,z=.16,pitch=.10,mouth=.3,mad=-.5,sp=3); SR_.location.z=.16; [wake(i,t,.1+.5*i,-.2) for i in(0,1)]; o=arr[0]; show(o); e_=cue('fight',2,.60); p=(-.36,-.42,1.16) if t<e_ else (.32,-.52,.98); o.location=(p[0],p[1],p[2]+.05*sin(t*14)); o.rotation_euler=(pi/2,0,0); k=.55*pop(t-(c if t<e_ else e_),.25); o.scale=(k,k,k)
        cams(t,[(0,(-.1,-4.1,.95),(-.1,-3.7,.92),(-.02,0,.50),42,0)])
    else:
        q=t-d; shk(t,1.0+1.4*q,.4+.6*q,.25,z=-.40,sp=16,mad=-.8,mouth=.2); who((-.6,0,-.55),1.0,None); you.pose(la=(0,2.5),ra=(1.5,-.2),brow=-.4,wide=1.1); [ripple(t,i,-.6,0) for i in(0,1)]; spray(t*1.5,1.6+1.4*q,.5+.6*q,.8)
        for i,o in enumerate(stars): show(o); a=t*6+i*1.256; o.location=(.0+1.4*q+.45*cos(a)+.2,.2+.6*q+.35*sin(a),.55)
        cams(t,[(0,(.3,-5.0,1.8),(.4,-5.0,1.8),(.35,0,.4),40,0)])
def s_press(t,T):
    b=cue('press',1); y=2.2; day(y); u=smooth(t/.7); [show(o,t>.95) for o in(*band,*plus)]; g=y+2.6
    who((-.25,g,.27),.25,(.62,g-.15,.27),-.6); you.pose(sit=1,la=(.35,.0),ra=(1.15+.10*sin(t*7),-1.0),wide=1.1 if t<b else .95,brow=.35 if t<b else 0,head=(.18,0,-.35 if t<b else 0),blink=blink(t),squash=.03*abs(sin(t*7))); pr=.06*sin(t*7); you.arms[0].rotation_euler=(-1.15,0,.35); you.arms[1].rotation_euler=(-1.22,0,-1.0+pr); you.arms[1].scale=(1,1,1.22); kid(t,head=(.1,0,-.5),flap=.7*abs(sin(t*8)),hop=.05*abs(sin(t*8)))
    cams(t,[(0,(.05,g-4.3,1.5),(.05,g-3.9,1.4),(.05,g,.78),42,0),(b,(-.3,g-3.2,1.25),(-.3,g-2.7,1.15),(-.26,g,.80),42,0)])
def s_fact(t,T):
    you.arms[1].scale=(1,1,1)
    b=cue('fact',1); day(9); show(kev.root,0); show(you.root,0); q=t-b
    if t<b: shk(t,.35,0,pi+.5,z=.05,pitch=.25,mouth=.5,mad=-.9,sp=4); [wake(i,t,.2,-.1) for i in(0,1)]
    else: sky((.16,.19,.28),1); shk(t,-.15,0,pi+.55,z=.03-.22*smooth((q-.5)/.3),pitch=.25,mouth=.9 if q>.45 else .2,mad=-1.2,sp=20 if q>.45 else 4); show(cloud); cloud.location=(1.3,1.0,3.2); [show(o,(.45<q<.95 or 1.35<q<1.6) and int(t*12)%2==i) for i,o in enumerate(bl)]; f=max(0,1-abs(q-.5)/.2); lights(330+500*f,130,230); [wake(i+2,t,1.3,1.0) for i in(0,1)]; [wake(i,t,-.2,-.1) for i in(0,1)]
    cams(t,[(0,(0,-4.8,1.5),(0,-4.4,1.45),(.0,0,.60),42,0),(b,(.1,-7.0,1.6),(.1,-6.5,1.6),(.15,0,1.35),38,0)])
def s_end(t,T):
    you.arms[1].scale=(1,1,1)
    b,c,d=cue('end',2),cue('end',3),cue('end',5); y=2.4; day(y); [show(o) for o in(*band,*plus)]; show(kev.root,0); who((-.35,y+1.2,.10),.1,None)
    if t<b: you.pose(la=(0,2.6),ra=(0,2.6),hop=.22*abs(sin(t*9)),wide=1.2)
    elif t<d-.1: e=cue('end',4); you.pose(la=(0,.3) if t<e else (0,2.2),ra=(0,.3) if t<e else (0,2.2),wide=1.3 if t<e else 1.55,brow=.4,head=(0,0,.8*sin((t-b)*4)) if t<e else (-.1,0,.1*sin(t*30)))
    else:
        q=t-d+.1; day(9); [show(o,0) for o in(*band,*plus)]; show(you.root); who((-1.35,8.0,.0),.2); you.pose(la=(0,2.3+.3*sin(t*14)),ra=(0,2.3-.3*sin(t*14)),wide=1.5); 
        P=(T-d+.1)/1.4; v=(q%P)/P; x=2.5-2.6*q/(T-d+.1); j=max(0,sin(pi*min(1,v*1.25))); shk(t,x,.2,pi,z=-.28+1.05*j,pitch=.55*cos(pi*min(1,v*1.25))*(v<.8),mouth=.7,mad=-.9,sp=10); show(kev.root); show(sh.o); a=SR_.rotation_euler.y; who(None,0,(x+.05,.05,SR_.location.z+.42),-pi/2+.75); kev.root.location=(x-.10,.12,SR_.location.z+.44); kev.pose(flap=1.35+.1*sin(t*20),wide=1); kev.root.location.z=SR_.location.z+.44; spray(t*1.3,x+.6,.2,1.2); [wake(i,t,x+.5+.4*i,.2) for i in(0,1,2)]
    cams(t,[(0,(-.3,y-3.4,1.25),(-.3,y-3.1,1.2),(-.33,y+1.2,.85),42,0),(d-.1,(.1,-6.4,1.7),(.1,-5.8,1.6),(.1,0,.85),40,0)])
if __name__=='__main__': run(globals())
