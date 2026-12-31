"""Episode 17: avalanche. Slope rises away from the camera (+Y)."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H,'..','kit')]
from stage import *; from extras import *
rg=random.Random(9); TH=.40; cT,sT=cos(TH),sin(TH)
def pt(x,y,h=0): return (x,y*cT,y*sT+h)
snow=mat('snow',(.90,.94,1),.9,bump=.35,scale=4); snb=mat('snb',(.80,.87,.98),.95,emit=0,bump=.9,scale=5); snd=mat('snd',(.66,.76,.90),.9,bump=.6,scale=6)
M=empty(); M.rotation_euler=(TH,0,0); box((0,14,-.5),(80,60,1),snow,M,bev=0); flat=box((0,-9,-.5),(80,19,1),snow,None,bev=0)
for i in range(26):
    x=(-1)**i*(3.2+rg.random()*9); y=rg.uniform(2,24); e=pine(pt(x,y),rg.uniform(.9,1.6)); [ball((0,0,z*1.0),(r_,r_,.10),snow,e) for z,r_ in((1.28,.42),(1.85,.30),(2.40,.16))]
peaks=empty(); [poly([(-7,0,0),(7,0,0),(0,3,0),(rg.uniform(-1,1),1.2,9+2*sin(i*2))],[(0,1,3),(1,2,3),(2,0,3)],mat('rock',(.50,.58,.72),.9,bump=.6,scale=1.5),peaks) for i in range(0)]
for i,(x,h_) in enumerate(((-13,17),(-3,21),(8,18),(18,15))): c=cyl((x,40,10+h_/2-4),9,h_,mat('rock',(.50,.58,.72),.9,bump=.6,scale=1.5),peaks,r2=.2,bev=0,v=7); cyl((x,40,10+h_-4-h_*.17),3.2,h_*.36,snow,peaks,r2=.22,bev=0,v=7)
av=[ball((0,0,0),1,snb) for _ in range(70)]; AP=[(rg.uniform(-6,6),rg.uniform(0,5.5),rg.random(),rg.uniform(.45,1.0)) for _ in av]
CY=[]; puff=[ball((0,0,0),1,mat('pf',(1,1,1),1,alpha=.35,emit=.05,bump=0)) for _ in range(16)]
crk=[]; P0=[(-4.6+.62*i,.35*sin(i*2.1)) for i in range(16)]
for a,b in zip(P0,P0[1:]): CY.append((a[1]+b[1])/2); crk.append(seg((*a,.0),(*b,.0),.045,mat('ck',(.22,.34,.52),.9,bump=0),M))
rcar=empty(); rm=mat('rcr',(.92,.16,.14),.25,bump=0); box((0,0,.26),(2.0,.62,.24),rm,rcar,bev=.08); box((-.85,0,.18),(.55,1.0,.07),rm,rcar); box((.95,0,.62),(.22,.95,.06),rm,rcar); [box((.95,y,.45),(.18,.05,.35),dark,rcar) for y in(-.42,.42)]; ball((.1,0,.46),(.30,.20,.17),dark,rcar); ball((-.02,0,.60),(.15,.15,.15),white,rcar); [cyl((x,y,.20),.24,.22,dark,rcar,rot=(pi/2,0,0)) for x in(-.62,.66) for y in(-.48,.48)]; [cyl((x,y,.20),.10,.24,mat('yl',(1,.8,.15),.4),rcar,rot=(pi/2,0,0)) for x in(-.62,.66) for y in(-.48,.48)]; cyl((-.35,0,.385),.14,.02,white,rcar)
arrw=poly([(-.16,0,-.62),(.16,0,-.62),(.16,0,-.05),(.42,0,-.05),(0,0,.42),(-.42,0,-.05),(-.16,0,-.05)],[(0,1,2,3,4,5,6)],mat('arr',(1,.62,.05),.5,emit=.12,bump=0),solid=.05)
bits=[ball((0,0,0),.05,snb) for _ in range(40)]
# flowing snow (swim and pocket)
fl=empty(); FB=[ball((rg.uniform(-3.2,3.2),0,0),1,snb,fl) for _ in range(60)]; FP=[(rg.uniform(-3.4,3.4),rg.uniform(0,9),rg.uniform(.22,.5),rg.random()) for _ in FB]
base=box((0,24,-.35),(90,66,.6),snow,None,bev=0)
# cut section
sec=empty(); box((0,1.0,-.6),(9,1.2,4.8),snd,sec,bev=0); box((0,1.0,1.86),(9,1.3,.16),snb,sec,bev=.06); SB=[]
for i in range(52):
    a=i*2.4; r_=.62+.17*(i%5); x,z=r_*cos(a)*1.05,.80+r_*sin(a)*1.25
    if z<1.72: SB.append(ball((x,.12+.10*(i%2),z),rg.uniform(.20,.34),mat('snd2',(.78,.86,.97),.9,bump=.7,scale=7),sec))
box((0,.30,-1.25),(9,.5,2.6),snd,sec,bev=0); cks=[seg((.6*cos(a),-.22,.85+.7*sin(a)),(1.05*cos(a+.2),-.22,.85+1.15*sin(a+.2)),.014,mat('ck2',(.30,.40,.55),.9,bump=0),sec) for a in(.2,1.0,2.2,3.0,3.8,4.6,5.5)]
pals=crowd(3); shov=[]
for p in pals: e=empty((0,-.30,-.30),p.a[1]); cyl((0,0,.10),.022,.95,wood,e); box((0,0,-.45),(.20,.04,.28),redm,e,bev=.02); shov.append(e)
glove=empty(); ball((0,0,.0),.12,mat('scarf',(0,0,0)),glove); cyl((0,0,-.36),.125,.66,mat('jacket',(0,0,0)),glove); hole=[ball((.55*cos(a),.40*sin(a),.02),rg.uniform(.16,.28),snb) for a in(x*.7 for x in range(9))]
horn=empty((.0,-.42,.12),you.head); cyl((0,-.22,0),.07,.44,redm,horn,rot=(pi/2,0,0),r2=.24,bev=0); cyl((0,-.44,0),.25,.05,white,horn,rot=(pi/2,0,0)); rng=[torus((0,0,0),1,.03,mat('rg',(1,.80,.15),.4,emit=.5,bump=0)) for _ in range(5)]
beac=empty((0,-.33,.40),you.body); box((0,0,0),(.17,.07,.22),mat('bcn',(1,.45,.08),.4),beac,bev=.03); led=ball((0,-.05,.04),.035,mat('led',(1,.15,.1),.3,emit=8,bump=0),beac)
ALL+=[M,flat,peaks,*av,*puff,*crk,rcar,arrw,*bits,fl,base,sec,*cks,*[p.root for p in pals],glove,*hole,horn,*rng,beac]
def day(): sky((.42,.64,.98),.85); lights(500,190,260,kc=(1,.95,.86)); show(M); show(flat); show(peaks); [show(c,0) for c in crk]; show(beac)
def trees(v): pass
def front(t,y,sp=5,k=1,x0=0,wide=1):
    """avalanche front at slope distance y, rolling toward the camera"""
    for i,(o,p) in enumerate(zip(av,AP)): show(o); d=p[1]; b=.5+.5*sin(t*sp*1.3+p[2]*9); s=p[3]*k*(1+.15*sin(t*9+i)); o.location=pt(x0+p[0]*wide,y+d+.4*b,.25*s+(.55+.35*d)*b*k*(1 if d>.8 else .6)); o.scale=(s,s*.9,s*.85); o.rotation_euler=(-t*sp+p[2]*6,p[2]*5,0)
    for i,o in enumerate(puff): u=(t*.9+i/16)%1; show(o); o.location=pt(x0+(-5+.68*i)*wide,y+1.5+2*sin(i*2),1.2*k+2.2*u*k); o.scale=((.5+1.0*u)*k,)*3
def flyb(t,x,y,z,s=1,n=40):
    for i,o in enumerate(bits[:n]): u=(t*1.8+i/n*3)%1; a=i*2.4; show(o); o.location=(x+(.3+1.1*u)*cos(a)*s,y+(.3+.8*u)*sin(a)*s,z+1.4*u*s-1.5*u*u*s); o.scale=(.03+.05*(1-u)*(1+i%2),)*3
def s_snow(t,T):
    b=cue('snow',1); day(); q=t-b
    hop_=.42*abs(sin(t*8.5)); ky=5.4 if q<0 else max(-.2,5.4-9.5*q); who((-.34,-.8,0),0,pt(.80 if q>0 else .45,ky) if ky>0 else (.72,ky-.5,0),0)
    if q<0: kev.pose(hop=hop_,flap=1.2*hop_*2,wide=1.1); you.pose(wide=1.05,la=(0,.3),ra=(0,.3),head=(0,0,.12*sin(t*4)),blink=blink(t))
    else: panic(t,hop=.10*abs(sin(t*18))); you.pose(la=(0,2.3+.3*sin(t*22)),ra=(0,2.3-.3*sin(t*22)),wide=1.75,brow=.6,head=(0,0,.35*sin(t*14)),hop=.04*abs(sin(t*20)))
    for i,c in enumerate(crk): show(c,q>-.22+.02*i and q<.3); c.location.y=6.6+CY[i]
    if q>-.02: front(t,8.6-4.6*max(0,q),6,1.15)
    cams(t,[(0,(.05,-6.3,1.45),(.05,-6.0,1.5),(.05,0,1.55),40,0),(b,(.05,-5.9,1.2),(.05,-5.2,1.0),(.05,0,1.60),38,0)])
def s_side(t,T):
    b,c=cue('side',1),cue('side',2); day()
    if t<b: front(t,2.6-1.2*t,6,1.0); who((-.30,-1.0,0),0,(.62,-1.2,0),0); you.pose(la=(1.4*sin(t*20),.1),ra=(-1.4*sin(t*20),.1),lean=.25,hop=.12*abs(sin(t*20)),wide=1.7,brow=.6); you.legs.rotation_euler=(.6*sin(t*20),0,0); panic(t); L=[(0,(.1,-5.8,1.3),(.1,-5.5,1.25),(.1,0,1.25),40,0)]
    elif t<c: front(t,2.2,6,1.0); show(you.root,0); show(kev.root,0); show(rcar); u=(t-b)/(c-b); rcar.location=(1.9-3.6*u,-1.2,.75+.12*sin(t*15)); rcar.location=(.08+.12*sin(t*3),-.8,.10+.10*abs(sin(t*13))); rcar.rotation_euler=(.06*sin(t*9),.08*sin(t*13),.95); rcar.scale=(.88,)*3; flyb(t,.45,-.3,.15,1.1); L=[(0,(.1,-5.9,1.6),(.1,-5.4,1.5),(.1,0,1.15),40,0)]
    else: q=t-c; front(t,3.2-1.1*q,6,1.0,-2.0); X=-.9+1.5*q; who((X,-.8,0),pi/2-.35,(X-.72,-1.15,0),pi/2-.3); you.pose(la=(1.4*sin(t*20),.1),ra=(-1.4*sin(t*20),.1),lean=.28,hop=.12*abs(sin(t*20)),wide=1.45,brow=.4); you.legs.rotation_euler=(.6*sin(t*20),0,0); panic(t); show(arrw); arrw.location=(X+.55+.1*sin(t*10),-.9,1.95); arrw.rotation_euler=(0,pi/2,0); arrw.scale=(.95*pop(q),)*3; L=[(0,(X*.8+.1,-6.0,1.5),(X*.8+.1,-5.8,1.45),(X*.8+.1,0,1.2),40,0)]
    cams(t-(0 if t<b else b if t<c else c),L)
def flow(t,sp,z=0,jump=1):
    show(fl); show(base); show(M,0); show(flat,0); show(peaks); peaks.location.z=-7
    for i,(o,p) in enumerate(zip(FB,FP)): y=5.5-((p[1]+t*sp)%9); b=abs(sin(t*sp*1.1+p[3]*7))*jump; o.location=(p[0],y,z+.05+.28*b*p[2]*2); o.scale=(p[2],p[2]*.9,p[2]*.75); o.rotation_euler=(-t*sp*1.5+p[3]*5,p[3]*4,0); show(o,y>-1.6)
def s_swim(t,T):
    b,c=cue('swim',1),cue('swim',2); day(); flow(t,4.2); 
    if t<b: who((-.2+.1*sin(t*9),-.2,-.35),.4*sin(t*12)); you.root.rotation_euler=(.4*sin(t*11),.5*sin(t*13),t*3); you.pose(la=(0,2.4),ra=(0,2.4),wide=1.8,brow=.6)
    else: o=you.root; who((0,.25,.15+.10*sin(t*8)),0); o.rotation_euler=(pi/2-.42,.10*sin(t*8),.08*sin(t*5)); you.pose(la=(t*11,.05),ra=(t*11+pi,.05),head=(-.75,.18*sin(t*11),0),wide=1.35,brow=-.35); you.legs.rotation_euler=(.3*sin(t*20),0,0); you.root.location.z=.20+.10*sin(t*8)
    who(None,0,(.72,.35,.10+.10*sin(t*7+1)),-.2); panic(t,hop=.08*abs(sin(t*14))); flyb(t,.0,-.3,.2,.9)
    cams(t,[(0,(.1,-4.9,1.9),(.1,-4.5,1.8),(.08,0,.55),40,0)])
def buried(t,z,sp,jump): flow(t,sp,0,jump); who((-.08,.0,z),.0)
def s_pocket(t,T):
    b,c=cue('pocket',1),cue('pocket',2); day(); k=max(.15,1-t/2.2); flow(t if 0 else 2.2*(1-(1-min(1,t/2.6))**2),2.6,0,.6*k+.1); u=smooth((t-b)/.4); v=smooth((t-c)/.35); z=-.52-.14*smooth(t/T); who((-.08,.0,z),0); [setattr(a.location,'z',.52) for a in you.arms]
    you.pose(la=(2.05*u+.3*(1-u),-.55*u+.9*(1-u)),ra=(.4*(1-v),.9+1.75*v),wide=1.35,brow=.35,head=(.05*u,0,.05*sin(t*6))); you.arms[1].scale=(1,1,1+.45*v); show(kev.root,0)
    if v>0 : show(arrw,v>.6); arrw.location=(.98,-.1,1.35+.08*sin(t*10)); arrw.rotation_euler=(0,0,0); arrw.scale=(.75,)*3
    flyb(t,-.05,-.2,.10,.8*k+.2,20)
    cams(t,[(0,(.05,-4.5,1.5),(.05,-4.1,1.4),(.05,0,.72),42,0),(b,(.05,-3.8,1.25),(.05,-3.4,1.2),(.05,0,.72),42,0),(c,(.10,-4.4,1.3),(.10,-4.0,1.25),(.12,0,.92),42,0)])
def undr(): sky((.42,.64,.98),.85); lights(420,230,200,kc=(1,.95,.88)); show(sec); show(M,0); show(flat,0); show(peaks); show(kev.root,0); you.arms[1].scale=(1,1,1.9); show(glove); glove.location=(.34,.0,2.02); glove.rotation_euler=(0,.1,0); you.root.location=(-.10,-.02,-.05); you.z0=-.05; you.root.rotation_euler=(0,0,0)
def s_stuck(t,T):
    b,c=cue('stuck',1),cue('stuck',2); undr(); show(beac); glove.rotation_euler.y=.08+.10*sin(t*3); [show(x,0) for x in cks]
    if t<b: you.pose(la=(2.0,-.55),ra=(0,2.72),wide=1.5,brow=.45,head=(0,0,.05*sin(t*40)*(t>.3)),squash=.05*(t>.45))
    elif t<c: k=sin(t*40); you.pose(la=(2.0+.05*k,-.55),ra=(0,2.72+.03*k),wide=1.2,brow=-.5,head=(.05*k,.03*k,.04*k),blink=(t%.5)<.3,squash=.03*k)
    else: k=sin((t-c)*2.6); you.pose(la=(2.0,-.55),ra=(0,2.72),wide=1,blink=(t-c)%1.6>.5,brow=.1,squash=-.03*k,head=(-.05,0,0)); [(show(o),setattr(o,'location',(-.22+.05*i,-.45-.25*((t*.6+i/3)%1),.98+.10*((t*.6+i/3)%1))),setattr(o,'scale',(.03+.07*((t*.6+i/3)%1),)*3)) for i,o in enumerate(puff[:3])]
    cams(t,[(0,(.05,-5.2,1.35),(.05,-4.7,1.25),(.03,0,1.05),42,0),(b,(.0,-3.9,1.1),(.0,-3.5,1.05),(-.02,0,.98),42,0),(c,(.05,-4.2,1.2),(.05,-4.7,1.3),(.03,0,1.10),42,0)])
def s_time(t,T):
    b=cue('time',1); day(); 
    [show(h) for h in hole]; [setattr(h,'location',(.62*cos(i*.7),-.7+.42*sin(i*.7),.03)) for i,h in enumerate(hole)]
    if t<b:
        show(you.root,0); show(glove); glove.location=(0,-.7,.40+.05*sin(t*5)); glove.rotation_euler=(0,.35*sin(t*11),0)
        for i,(p,(x,y,r)) in enumerate(zip(pals,((-.85,-.55,1.25),(.88,-.45,-1.25),(.05,.45,0)))): k=sin(t*13+i*1.7); p.at(x,y,0,r); p.pose(f=.75+.45*k,lean=.30+.18*k,mouth=1.4); show(shov[i])
        who(None,0,(.42,-1.35,0),pi*.8); kev.pose(peck=.7*abs(sin(t*15)),flap=.7*abs(sin(t*20)),wide=1.5); flyb(t,0,-.7,.15,.9)
        L=[(0,(.05,-5.8,1.9),(.05,-5.3,1.8),(.02,0,.72),42,0)]
    else:
        q=t-b; u=pop(q,.4); who((0,-.7,-1.1+.75*u),0); you.pose(la=(0,2.5),ra=(0,2.5),wide=1.15,blink=(t%.7)<.35,hop=.06*abs(sin(t*9)))
        for i,(p,(x,y,r)) in enumerate(zip(pals,((-.95,-.5,.8),(.95,-.4,-.8),(.35,.45,0)))): p.at(x,y,0,r); p.pose(la=2.2,ra=2.2,mouth=2.2,hop=.12*abs(sin(t*11+i))); show(shov[i],0)
        who(None,0,(.60,-1.35,0),-.3); kev.pose(flap=1.2*abs(sin(t*18)),hop=.15*abs(sin(t*10)),wide=1.2)
        if q<.8: flyb(q*.55,0,-.7,.15,1.3)
        L=[(0,(.05,-5.8,1.8),(.05,-5.4,1.7),(.02,0,.85),42,0)]
    cams(t if t<b else t-b,L)
def s_yell(t,T):
    b=cue('yell',1); day(); who((-.28,-.8,0),2.35-.0,(.62,-1.0,0),-.35); show(horn,t<b+.1); show(beac,0)
    if t<b: k=abs(sin(t*9)); you.root.rotation_euler=(0,0,2.5); you.pose(la=(1.9,-.45),ra=(1.9,-.45),lean=-.12*k,squash=-.05*k,wide=1.1,head=(-.25,0,0)); kev.pose(flap=1.9,wide=1.6,head=(.2*k,0,.1*sin(t*40)))
    else: u=smooth((t-b)/.3); you.root.rotation_euler=(0,0,2.5*(1-u)+.1*u); you.pose(la=(.3,1.15),ra=(.3,1.15),wide=1.1,brow=.1,head=(0,.14,0)); kev.pose(wide=1.1,head=(0,.3*sin(t*5),0))
    if t<b:
        for i,o in enumerate(rng): u=(t*1.1+i/5)%1; show(o); o.location=(-.05+.75*u*1.2,-.45+2.6*u,1.45+1.3*u); o.rotation_euler=(pi/2-.45,0,-.55); o.scale=(.15+.75*u,.15+.75*u,1)
    cams(t,[(0,(.1,-6.1,1.5),(.1,-5.7,1.5),(.08,0,1.40),40,0)])
def s_end(t,T):
    b,c=cue('end',1),cue('end',2); day(); show(beac,0); z=c+.32; q=t-z
    if q<0:
        h=abs(sin(t*6.8)); ky=2.6; who((-.45,-.8,0),0,pt(.42,ky),0); kev.pose(hop=.62*h if t>b-.1 else 0,flap=1.5*h if t>b-.1 else 0,wide=1.0,head=(0,0,0)); 
        if t<b: you.pose(ra=(.6,1.2),la=(0,.4),wide=1.05,head=(0,.1,.1))
        else: u=smooth((t-b)/.3); you.pose(la=(0,.4+1.2*(t>c)),ra=(0,.4+1.2*(t>c)),wide=1.2+.5*(t>c),brow=.5*(t>c),head=(-.1,0,2.4*u*(t<c)))
        for i,x in enumerate(crk): show(x,t>b+.45+.045*i); x.location.y=3.6+CY[i]
        if t>c+.1: front(t,7.5-9*(t-c-.1),6,1.0)
        L=[(0,(.05,-6.0,1.5),(.05,-5.6,1.5),(.02,0,1.45),40,0)]
    else:
        flow(0,0,0,.25); [show(o,o.location.y>.15) for o in FB]; show(M); show(flat,0); show(base); k=smooth((q-.25)/.3); show(you.root); who((-.30,-.3,-1.02+.10*pop(q-.45,.3)),0); you.pose(wide=1.0,brow=-.45,blink=.95<q<1.06,head=(0,0,.45*smooth((q-.6)/.25))); who(None,0,(.45,-.35,.62-.02),0); kev.root.rotation_euler=(pi,0,.3); kev.pose(wide=1); kev.legs=None; kev.root.location.z=.33+.02*sin(t*20); L=[(0,(.05,-4.3,1.3),(.05,-3.8,1.15),(.05,0,.38),42,0)]
        for i,o in enumerate(puff[:10]): u=q*.8+.1*i*.3; show(o,q<.7); o.location=(-1.2+.27*i,-.5,.3+1.1*u); o.scale=(.45*(1-u)+.02,)*3
        flyb(q,0,-.4,.3,1.0,30) if q<.5 else None
    cams(t if q<0 else q,L)
import stage; _r=stage.reset
def reset2(): _r(); peaks.location.z=0; [setattr(a,'scale',(1,1,1)) for a in you.arms]
stage.reset=reset2
if __name__=='__main__': run(globals())
