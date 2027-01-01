"""Episode 34: carbon monoxide."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H,'..','kit')]
from home import *
cams=framed(.12)
R_=room((.72,.62,.84),(.60,.42,.30),seed=34); wi=window(night=1); pc=picture(); sf=sofa((.90,.62,.25)); lp=lamp(); bd=bed((.30,.55,.62)); pl=pillow(); F_=field(seed=34); hs,hd=house((.80,.88,.95),(.35,.40,.60)); ph=phone()
htr=empty(); hm=mat('htr',(.92,.92,.90),.4); box((0,0,.55),(.72,.42,1.0),hm,htr,bev=.05); box((0,-.20,.42),(.50,.05,.48),dark,htr,bev=.03); [cyl((0,-.235,.28+.12*i),.022,.44,mat('hbar',(1,.35,.08),.5,emit=2.5,bump=0),htr,rot=(0,pi/2,0)) for i in range(4)]; cyl((.18,.05,1.6),.07,1.2,steel,htr)
cm=mat('mc',(.45,.46,.54),.35,bump=0); om=mat('mo',(.62,.18,.85),.3,emit=.35,bump=0); MO=[]
for i in range(13):
    e=empty(); ball((-.085,0,0),(.095,)*3,cm,e); ball((.085,0,0),(.115,)*3,om,e); [(ball((x,-.10,.03),(.030,.02,.038),white,e),ball((x-.004,-.118,.025),(.014,.01,.02),dark,e)) for x in(.045,.125)]; seg((.045,-.108,-.035),(.125,-.108,-.03),.010,dark,e); MO.append(e)
def co(t,p,r,n=13,k=1,sp=.5,z=.55):
    for i in range(n): a=i*2.4+t*sp*(1 if i%2 else -1); q=((i*.618)%1)**.5; put3(MO[i],(p[0]+r*q*cos(a),p[1]+.5*r*q*sin(a),p[2]+z*((i*.37)%1*2-1)+.06*sin(t*2+i)),(0,.3*sin(t*2+i*2),.2*sin(t+i)),k*(.85+.3*((i*.71)%1)))
hat=empty((0,0,.13),kev.head); ym=mat('mhat',(1,.72,.05),.3,bump=0); ball((0,0,.02),(.185,.195,.135),ym,hat); cyl((0,-.03,0),.225,.025,ym,hat); cyl((0,-.19,.06),.05,.06,steel,hat,rot=(pi/2,0,0)); ball((0,-.225,.06),(.042,.02,.042),mat('hl',(1,.95,.7),.3,emit=5,bump=0),hat)
NV=backdrop((.26,.20,.50),34); guy=Pal((.85,.40,.45),(.20,.12,.08),(.62,.42,.30)); DZ=starz(6); DZ2=starz(5)
gen=empty(); rm_=mat('grd',(.88,.20,.14),.4,bump=0); [cyl((x,y,.42),.03,.84,dark,gen) for x in(-.5,.5) for y in(-.3,.3)]; [seg((-.5,y,z),(.5,y,z),.03,dark,gen) for y in(-.3,.3) for z in(.06,.84)]; box((0,0,.62),(.86,.5,.26),rm_,gen,bev=.06); box((-.12,0,.32),(.50,.42,.36),dark,gen,bev=.04); cyl((.28,0,.30),.17,.36,steel,gen,rot=(0,pi/2,0)); cyl((.58,0,.34),.035,.24,steel,gen,rot=(0,pi/2,0)); cyl((0,0,.77),.06,.05,dark,gen)
gr=empty(); ball((0,0,.72),(.40,.40,.26),dark,gr); cyl((0,0,.76),.41,.03,steel,gr); [seg((.22*cos(a),.22*sin(a),.6),(.36*cos(a),.36*sin(a),0),.025,steel,gr) for a in(.5,2.6,4.7)]; [ball((x,y,.80),(.09,.07,.035),mat('pat',(.38,.18,.10),.8,bump=.6),gr) for x,y in((-.15,-.05),(.12,.08),(.08,-.17))]
car=empty(); cmm=mat('tcar',(.20,.60,.75),.3,bump=0); box((0,0,.36),(1.5,.72,.34),cmm,car,bev=.12); box((-.08,0,.66),(.82,.64,.36),cmm,car,bev=.13); box((-.08,-.325,.67),(.62,.03,.22),mat('cgl',(.10,.14,.2),.1,bump=0),car,bev=.02); [cyl((x,y,.19),.19,.14,dark,car,rot=(pi/2,0,0)) for x in(-.46,.46) for y in(-.32,.32)]; cyl((.78,-.15,.22),.04,.14,steel,car,rot=(0,pi/2,0))
al=empty(); cyl((0,0,0),.34,.12,white,al,rot=(pi/2,0,0)); torus((0,-.06,0),.24,.018,mat('agr',(.72,.74,.78),.5),al,rot=(pi/2,0,0)); [box((x,-.065,.08),(.025,.02,.14),mat('agr',(0,0,0)),al,bev=0) for x in(-.09,-.045,0,.045,.09)]; led=ball((0,-.07,-.12),(.055,.03,.055),mat('led',(1,.06,.04),.3,emit=7,bump=0),al); glo=ball((0,-.10,-.12),(.16,.02,.16),mat('ledg',(1,.15,.1),.5,emit=3,alpha=.3,bump=0),al); WV=[torus((0,0,0),1,.03,mat('awv',(1,.30,.15),.4,emit=2.5,bump=0),rot=(pi/2,0,0)) for _ in range(3)]
cg=empty(); gm=mat('cgm',(.95,.75,.25),.25,metal=.6,bump=0); cyl((0,0,.03),.46,.06,gm,cg); [cyl((.44*cos(a),.44*sin(a),.56),.014,1.0,gm,cg,bev=0) for a in [i*pi/8+.2 for i in range(16)]]; torus((0,0,1.06),.44,.022,gm,cg); torus((0,0,.56),.44,.014,gm,cg); [seg((.44*cos(a),.44*sin(a),1.06),(0,0,1.36),.014,gm,cg) for a in [i*pi/4+.2 for i in range(8)]]; torus((0,0,1.44),.08,.018,gm,cg,rot=(pi/2,0,0))
stl=empty(); cyl((0,0,.16),.44,.32,dwood,stl); torus((0,0,.27),.44,.03,wood,stl)
ALL+=[htr,*MO,hat,guy.root,gen,gr,car,al,*WV,cg,stl]
def living(t): sky((.40,.38,.62),.34); lights(470,150,220,kc=(1,.84,.62)); show(R_); put3(wi,(.25,2.18,1.95)); put3(pc,(1.45,2.17,2.15))
def s_air(t,T):
    living(t); show(hat); put3(htr,(-1.15,1.6,0)); put3(sf,(.25,1.35,0)); co(t,(0,.6,1.75),1.15,13,1.15,.7,.40); who((-.40,-.45,0),.12); you.pose(la=(0,1.6+.3*sin(t*15)),ra=(0,1.6-.3*sin(t*15)),wide=1.6,brow=.5,head=(0,0,.6*sin(t*6))); who(None,0,(.58,-.75,0),-.15); kid(t,wide=1.1,head=(-.1,0,.4*sin(t*4)),hop=.04*abs(sin(t*7)))
    cams(t,[(0,(.05,-5.3,1.55),(.05,-4.7,1.5),(.03,0,1.22),38,0)],.012*sin(t*2))
def s_head(t,T):
    b,c=cue('head',1),cue('head',2); living(t); show(hat); put3(sf,(0,1.25,0),(0,0,0),1.1); co(t,(0,1.0,2.15),1.25,13,.9,.5,.35)
    w=.10*sin(t*3); who((-.38,-.15,0),.08); you.root.rotation_euler.y=w if t>b else 0; you.pose(la=(2.45,-.45),ra=(2.45,-.45) if t<c else (1.2,.6),wide=.75,brow=.55,head=(.12*sin(t*2.5),.18*sin(t*2),.1),lean=.06); dizzy(DZ,t,(-.38,-.15,2.10),.40,.085) if t>b else None
    k=smooth((t-c)/.3); guy.at(1.75-1.25*k,.40,0,-.15,1.12); guy.pose(la=1.4,ra=1.5,head=(.25,.12*sin(t*3),0),mouth=1.3,hop=.0); dizzy(DZ2,t+1,(1.75-1.25*k,.40,2.02),.34,.07) if k>.9 else None
    who(None,0,(.45,-.95,0),-.15); kev.root.rotation_euler.y=.22*sin(t*3.2)*(t>b); kid(t,wide=.7,head=(.1,.3*sin(t*3),0))
    cams(t,[(0,(.05,-5.2,1.5),(.03,-4.8,1.5),(.03,0,1.20),38,0)],.03*sin(t*1.7))
def s_co(t,T):
    b,c=cue('co',1),cue('co',2)
    if t<c: studio((.17,.13,.30)); show(NV); show(you.root,0); show(hat); k=pop(t-.05); big=MO[0]; put3(big,(-.10,0,1.42+.04*sin(t*3)),(0,.10*sin(t*4),.25*sin(t*1.5)),(3.0 if t<b else 3.5)*k+.01); [put3(MO[i],(-.10+1.0*cos(i*.9+t*.8),.5,1.42+.72*sin(i*.9+t*.8)),(0,0,0),.75) for i in range(1,8) if t>b]; who(None,0,(.66,-.75,0),.5); kid(t,wide=1.5,head=(-.3,0,.2*sin(t*9)),hop=.05*abs(sin(t*8))); cams(t,[(0,(.05,-5.2,1.5),(.03,-4.7,1.5),(.03,0,1.24),38,0)],0)
    else:
        q=t-c; living(t); put3(bd,(.05,.45,0),(0,0,0),1.05); lie(t,(.62,.35,.72)); you.root.location=(-.72,.35,.74); you.root.rotation_euler=(-pi/2,0,pi/2); lie(t,(.62,.35,.74)); you.pose(la=(0,.25),ra=(0,.25),wide=.12,brow=-.2,head=(.02*sin(t*3),0,-.55)); co(t,(0,.5,1.75),1.15,13,1.1,.6,.35); show(hat); who(None,0,(.70,-.60,0),.15); kid(t,wide=.15,head=(.25+.08*sin(t*2.5),.1,0)); cams(q,[(0,(.05,-4.9,1.9),(.03,-4.5,1.8),(.03,0,1.12),38,0)],.02*sin(t*1.5))
def s_out(t,T):
    b,c=cue('out',1),cue('out',2); day(); show(F_); show(hat); put3(hs,(-.35,1.3,0),(0,0,.12),1.25); hd.rotation_euler.z=-1.75*smooth((t-b+.1)/.15); u=smooth((t-b)/.75); show(you.root,t>b-.05); [put3(MO[i],(-.9+.25*sin(i*2+t*2)+.1*i,.15-.05*i,.5+((i*.37+t*.45)%1)*1.7),(0,.3*sin(t*3+i),0),.8*(1-.8*((i*.37+t*.45)%1))) for i in range(8) if t>b]
    rn=u<.99; who((-.98+.72*u,.05-.95*u,0),.5 if rn else .1); show(you.root,t>b-.05); 
    if rn: you.pose(la=(1.1*sin(t*19),.3),ra=(-1.1*sin(t*19),.3),wide=1.6,brow=.4,hop=.06*abs(sin(t*19)),lean=.16); you.legs.rotation_euler=(.85*sin(t*19),0,0)
    elif t<c: you.pose(la=(.2,1.0+.2*sin(t*7)),ra=(.2,1.0-.2*sin(t*7)),wide=1.0,brow=.1,head=(-.25+.1*sin(t*7),0,0),hop=.02*abs(sin(t*7)))
    else: show(ph); ph.location=(you.root.location.x+.31,you.root.location.y-.25,1.15); ph.rotation_euler=(.1,.2,.5); you.pose(la=(.3,.6),ra=(2.35,-.35),wide=1.2,brow=.2,head=(0,-.12,.1*sin(t*9)))
    u2=smooth((t-b-.25)/.8); who(None,0,(-.98+1.55*u2,-.05-1.05*u2,0),.7 if u2<1 else -.1); show(kev.root,t>b+.15); kid(t,run=t*22 if u2<1 else None,wide=1.4,flap=.7*abs(sin(t*18))*(u2<1))
    cams(t,[(0,(.05,-6.2,1.5),(.05,-5.6,1.5),(-.02,0,1.15),38,0)],.01)
def s_gen(t,T):
    b=cue('gen',1); studio((.17,.13,.30)); show(NV); show(you.root,0); show(hat); L=[(gen,0,1.05),(gr,cue('gen',1,.52),1.15),(car,cue('gen',1,.74),1.05)]; A=[max(0,b*.25),L[1][1],L[2][1]]; i=sum(t>=a for a in A[1:]); o,a,s=L[i][0],A[i],L[i][2]; q=t-a; sh=.015*sin(t*60)*(i!=1); put3(o,(-.22+sh,0,.55),(0,0,.25 if i!=1 else 0),s*1.12*max(.02,pop(q))); src=[(.55,-.1,.95),(-.2,0,1.5),(.72,-.35,.82)][i]; d=[(.5,-.1,.9),(.1,0,1),(.45,-.1,.9)][i]
    stream(SM,t,src,d,.8,.10,1.6,.15,q>.1,12); [put3(MO[j],(src[0]+d[0]*((j*.27+t*.6)%1)*1.0+.25*sin(j*2),-.3,src[2]+((j*.27+t*.6)%1)*.95),(0,.3*sin(t*3+j),0),.85*min(1,3*((j*.27+t*.6)%1))) for j in range(7) if q>.15]; flames(t,(-.22,0,1.50),.28,.35,.10,.2,0,10) if i==1 else None
    who(None,0,(.68,-.80,0),.2); kid(t,wide=1.3,head=(-.1,0,.4+.2*sin(t*8)),hop=.03*abs(sin(t*9))); cams(t,[(0,(.05,-5.2,1.5),(.03,-4.8,1.5),(.03,0,1.20),38,0)],0)
def s_alarm(t,T):
    b=cue('alarm',1); sky((.40,.38,.62),.34); lights(470,150,220,kc=(1,.84,.62)); show(R_); wi.location.z=-9; k=pop(t-.1); on=t>b and sin((t-b)*22)>-.2; put3(al,(.42,1.6,1.98),(0,.06*sin(t*50)*(t>b),0),1.25*k+.01); show(led,on); show(glo,on); [put3(o,(.42,1.50,1.83),(pi/2,0,0),.25+1.0*(((t-b)*1.1+i/3)%1)) for i,o in enumerate(WV) if t>b]
    who((-.50,-.10,0),-.35 if t<b else -.25); you.root.rotation_euler.z=.35; you.pose(la=(.1,.5),ra=(1.2,1.5),wide=1.1 if t<b else 1.5,brow=.05,head=(-.2,0,.3),hop=.06*abs(sin(t*8))*(t>b)); co(t,(1.05,.8,1.15),.35,4,.9,.9,.35); show(hat); who(None,0,(.45,-.75,0),0); kid(t,wide=1.0 if t<b else 1.7,head=(-.35,0,0),flap=.8*abs(sin(t*18))*(b<t<b+.6),hop=.08*abs(sin(t*9))*(b<t<b+.6))
    cams(t,[(0,(.05,-5.2,1.5),(.05,-4.8,1.5),(.0,0,1.22),38,0)],.008*sin(t*45)*(t>b))
def s_end(t,T):
    b,c,d=[cue('end',i) for i in(1,2,3)]; Z=d+1.35; q=t-Z; day(); show(F_); put3(hs,(-.9,7.5,0),(0,0,.1),1.2); m=t>=b-.05; show(hat); put3(stl,(.56,-.50,0)); put3(cg,(.56,-.50,.32)); who((-.52,-.50,0),.1 if t<b else .75); 
    you.pose(**(dict(la=(.2,.5),ra=(.9,.9+.15*sin(t*8))) if t<b else dict(la=(0,.7),ra=(1.3,.5)) if q<.35 else dict(la=(0,2.4),ra=(0,2.4))),wide=1.0 if t<b else 1.5 if t<c else 1.7 if q<.35 else 1.9,brow=-.05 if t<b else .4,head=(.1*m,0,.2*m+.12*sin(t*14)*(t>c)),hop=.12*abs(sin(t*14))*(q>.35))
    who(None,0,(.56,-.50,.38),-.25); f=smooth(q/.22) if q<1.15 else 1-smooth((q-1.15)/.15)
    if q>0: kev.pose(head=(0,0,.2),wide=.2 if q<1.15 else 1.9,flap=0 if q<1.15 else .6,hop=.0); flo(kev,(.56,-.50,.38+.36-.12*f),(0,-1.35*f,-.25)); dizzy(DZ,t,(.56,-.50,1.15),.25,.06) if .25<q<1.15 else None
    else: kid(t,wide=1.0,head=(0,0,.25*sin(t*3)),hop=.03*abs(sin(t*6)))
    cams(t,[(0,(.05,-5.5,1.5),(.05,-5.1,1.5),(.0,0,1.15),38,0),(b-.05,(.12,-4.9,1.4),(.1,-4.5,1.4),(.05,0,1.10),38,0)],.01)
_r=stage.reset
def reset2(): _r(); you.root.rotation_euler=(0,0,0); kev.root.rotation_euler=(0,0,0); hd.rotation_euler=(0,0,0); show(led,0); show(glo,0)
stage.reset=reset2
if __name__=='__main__': run(globals())
