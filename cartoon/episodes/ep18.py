"""Episode 18: crocodile. River in front (-Y), bank behind."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H,'..','kit')]
from stage import *; from extras import *
rg=random.Random(12); C1,C2,C3=Croc(),Croc(),Croc(); G=empty()
river=water('riv',(.16,.42,.36),-40,40,-30,1.2,alpha=.90); mud=mat('mud',(.56,.42,.28),.8,bump=.6,scale=6); gr=mat('gr18',(.42,.62,.26),.95,bump=.6,scale=6)
poly([(-60,-2.0,-1.0),(60,-2.0,-1.0),(60,.35,.04),(-60,.35,.04),(60,1.6,.12),(-60,1.6,.12)],[(0,1,2,3),(3,2,4,5)],mud,G); poly([(-60,1.4,.13),(60,1.4,.13),(60,60,.3),(-60,60,.3)],[(0,1,2,3)],gr,G)
[ball((-9+.62*i,1.45+.12*sin(i*2),.08),(.45,.22,.10),gr,G) for i in range(30)]
for i in range(60):
    x=rg.uniform(-9,9); y=rg.choice((rg.uniform(.9,1.3),rg.uniform(3,7))); 
    if abs(x)<1.6 and y<2: continue
    h=rg.uniform(.5,1.2); cyl((x,y,.1+h/2),.022,h,mat('reed',(.35,.55,.22),.8),G,rot=(rg.uniform(-.1,.1),rg.uniform(-.15,.15),0),bev=0,v=6); i%3 or cyl((x,y,.1+h),.05,.22,dwood,G,v=8)
def jtree(x,y,k):
    e=empty((x,y,.1),G); cyl((0,0,1.5*k),.22*k,3*k,dwood,e,r2=.15*k); [ball((a*k,b*k,c*k),(1.1*k,.9*k,.55*k),mat('jl',(.16,.44,.24),.9,bump=.7,scale=6),e) for a,b,c in((0,0,3.4),(-.9,.1,2.9),(.95,.1,3.0),(.2,-.3,3.9))]; [cyl((d*k,-.5*k,2.3*k),.02,1.2*k,mat('reed',(0,0,0)),e,bev=0,v=5) for d in(-.8,.5,1.1)]
[jtree(*q) for q in((-4.2,7,1.0),(3.6,8,1.15),(-1.2,11,1.3),(8,10,1.2),(-9,10,1.2),(1.6,14,1.4))]; [ball((-18+5*i,24,0),(4,2,3+1.2*sin(i*2)),mat('jl',(0,0,0)),G) for i in range(9)]
lil=[]
for x,y in((-1.5,-.8),(1.35,-1.6),(-.9,-2.4),(2.1,-.5)): e=empty((x,y,.02)); cyl((0,0,0),.26,.025,mat('lily',(.30,.62,.28),.6),e); ball((.08,0,.07),(.08,.08,.06),mat('lf',(1,.55,.70),.6),e); lil.append(e)
bucket=empty(); bk=mat('bkt',(.30,.55,.85),.35,bump=0); cyl((0,0,.13),.12,.26,bk,bucket,r2=.17); torus((0,0,.26),.17,.018,white,bucket); fm=mat('fsh',(.75,.80,.88),.3,metal=.3,bump=0)
def fish(p=None):
    e=empty((0,0,0),p); ball((0,0,0),(.17,.05,.085),fm,e); poly([(.14,0,0),(.28,0,.09),(.28,0,-.09)],[(0,1,2)],fm,e,solid=.02); ball((-.10,-.045,.02),.018,dark,e); return e
for a,b in((.0,.5),(1.9,.4),(4.0,.45)): f=fish(bucket); f.location=(.06*cos(a),.06*sin(a),.30); f.rotation_euler=(0,1.2+.2*sin(a),a)
ff=[fish() for _ in range(3)]
rings=[torus((0,0,0),1,.03,mat('rf',(.85,.97,.92),.5,emit=.3,bump=0)) for _ in range(6)]; drops=[ball((0,0,0),.05,mat('dr',(.80,.97,.92),.1,emit=.25,bump=0)) for _ in range(40)]; foam=[ball((0,0,0),.1,mat('fo',(.92,.99,.96),.7,emit=.2,bump=.4)) for _ in range(20)]
stars=[]
for i in range(5): e=empty(); poly([(.14*(1 if j%2==0 else .45)*sin(j*pi/5),0,.14*(1 if j%2==0 else .45)*cos(j*pi/5)) for j in range(10)],[tuple(range(10))],mat('stz',(1,.85,.15),.4,emit=.8,bump=0),e,solid=.04); stars.append(e)
gl=empty(); ball((0,0,0),(.13,.13,.12),mat('scarf',(0,0,0)),gl); cyl((.12,0,.0),.045,.18,mat('scarf',(0,0,0)),gl,rot=(0,pi/2,0)); [ball((-.16-.16*i,0,-.0),(.11,.15,.15),mat('jacket',(0,0,0)),gl) for i in range(5)]
arrw=poly([(-.16,0,-.62),(.16,0,-.62),(.16,0,-.05),(.42,0,-.05),(0,0,.42),(-.42,0,-.05),(-.16,0,-.05)],[(0,1,2,3,4,5,6)],mat('arr',(1,.62,.05),.5,emit=.15,bump=0),solid=.05); dbl=empty(); box((0,0,0),(.12,.95,.02),mat('arr',(0,0,0)),dbl,bev=0); [poly([(-.20,s*.45,0),(.20,s*.45,0),(0,s*.78,0)],[(0,1,2)],mat('arr',(0,0,0)),dbl,solid=.03) for s in(-1,1)]
zz=[ball((0,0,0),.045,mat('arr2',(.95,.2,.15),.5,emit=.3,bump=0)) for _ in range(26)]
naps=[]
for c in(C1,C2,C3): e=empty((-.62,0,-.02),c.body); box((-.02,0,-.12),(.06,.44,.34),white,e,rot=(0,.5,0),bev=.02); [box((-.055,y,-.13),(.05,.06,.30),redm,e,rot=(0,.5,0),bev=0) for y in(-.13,.0,.13)]; naps.append(e)
swe=[torus((0,-.045,0),r_,.010,white,e) for e in you.eyes for r_ in(.018,.036)]; [setattr(o,'rotation_euler',(pi/2,0,0)) for o in swe]
ALL+=[C1.root,C2.root,C3.root,G,river,*lil,bucket,*ff,*rings,*drops,*foam,*stars,gl,arrw,dbl,*zz,*naps,*swe]
def day(w=1): sky((.46,.70,.95),.55); lights(740,170,300,kc=(1,.90,.66)); show(G); show(river,w); river.location.z=-1.0; [(show(l,w),setattr(l.location,'z',.02+.01*sin(l.location.x*3))) for l in lil]
def rip(t,i,x,y,s=.8,z=.02): u=(t*.7+i*.5)%1; o=rings[i]; show(o); o.location=(x,y,z); o.scale=(s*(.5+u),s*(.5+u),.6*(1-u)+.05)
def spl(t,x,y,s=1,z=0,n=40):
    for i,o in enumerate(drops[:n]): v=(t*2+i*.37)%1; a=i*2.4; show(o); o.location=(x+.7*s*cos(a)*(.4+v),y+.5*s*sin(a)*(.4+v),z+(1.9*v-2.0*v*v)*s*(.7+.3*(i%3))); o.scale=(.075*(1-v)+.012,)*3
    for i,o in enumerate(foam): a=i*.95; show(o); o.location=(x+.75*s*cos(a)+.05*sin(t*9+i),y+.45*s*sin(a),z+.02); o.scale=((.13+.07*sin(t*11+i*2))*s,)*3
def kbk(x,y,z=0): show(bucket); bucket.location=(x,y,z)
def s_log(t,T):
    b=cue('log',1); c=cue('log',1,.42); day(); q=t-c; cx=.66-.34*min(t,c)
    if t<c:      # Kevin rides the "log" with his bucket of fish
        C1.at(cx,-1.25,-.40+.02*sin(t*4),-.10); C1.pose(t,0,sway=.12,lid=1 if t<c-.25 else 0); [rip(t,i,cx-.3,-1.25,1.1) for i in(0,1)]; who((-.42,.62,.06),.45,(cx-.02,-1.27,.29+.02*sin(t*4)),-.15); kbk(cx+.34,-1.27,.27+.02*sin(t*4)); kid(t,flap=.9*abs(sin(t*9)),wide=1,hop=.05*abs(sin(t*9)))
        you.pose(wide=1.05 if t<b else 1.5,la=(.2,.4),ra=(1.4,.3),head=(.15,0,0),blink=False,brow=.2)
    else:
        k=smooth(q/.38); C1.at(cx+.50*k,-1.15,-.40+.42*smooth(q/.25)+.02*sin(t*3),-.10+.35*k); C1.pose(t,pop(q,.25)*.95,sway=.3); spl(t,.35,-1.25,.9,n=24)
        who((-.42,.62,.06),.15,(cx-.02+(.60-cx)*k,-1.27+2.0*k,.29-.22*k+.85*sin(pi*k)),-.15); kbk(cx+.34+(.95-cx-.34)*k,-1.27+1.85*k,.27-.2*k+1.0*sin(pi*k)); bucket.rotation_euler=(0,2*pi*k,0)
        you.pose(la=(0,2.3+.3*sin(t*17)),ra=(0,2.3-.3*sin(t*17)),wide=1.8,brow=.6,hop=.10*abs(sin(t*14)),lean=-.12); panic(t,hop=.10*abs(sin(t*18)))
    cams(t,[(0,(-.55,-5.2,1.15),(-.40,-4.8,1.1),(.05,-.2,.72),38,0),(c,(-.75,-5.0,.85),(-.65,-4.6,.8),(.05,-.3,.78),36,0)],.02)
def runp(t,sp=20): you.pose(la=(1.4*sin(t*sp),.1),ra=(-1.4*sin(t*sp),.1),lean=.28,hop=.13*abs(sin(t*sp)),wide=1.6,brow=.55); you.legs.rotation_euler=(.65*sin(t*sp),0,0)
def s_run(t,T):
    b,c,d=cue('run',1),cue('run',2),cue('run',3); day(0); G.location=((t*2.6)%4.0-2,-3.2,-.14)
    if t<d: C1.at(1.75-.20*sin(t*3),-.5,0,0,.82); C1.pose(t,.35+.35*abs(sin(t*9)),walk=t*17+.01,sway=.35,sp=12,hop=.05*abs(sin(t*17))); who((-.42-.06*t,-.55,0),-pi/2+.3,(-.80-.06*t,-.05,0),-pi/2+.3); runp(t); panic(t,hop=.12*abs(sin(t*18))); show(arrw,t>c); arrw.location=(-.55-.1*sin(t*10),-.6,2.15); arrw.rotation_euler=(0,-pi/2,0); arrw.scale=(.95*pop(t-c),)*3; L=[(0,(-1.3,-6.2,.95),(-1.0,-5.9,.95),(.10,0,.98),40,0)]
    else:
        q=t-d; G.location=(0,-3.2,-.14); w=(q*1.15)%1 if 0 else q/(T-d); X=.55-1.15*w; y=-.5+.65*(2*abs(2*((w*2.2)%1)-1)-1); dirn=1 if ((w*2.2)%1)<.5 else -1; who((X,y-.1,0),-pi/2-dirn*-.7,None); runp(t); show(kev.root,0); C1.at(X+1.95-.40*smooth(w),-.6,0,0,.80); C1.pose(t,.3+.7*abs(sin(t*8)),walk=t*17,sway=.3,sp=12)
        for i,o in enumerate(zz): u=i/25; show(o,u<w); o.location=(.55-1.15*u,-.6+.65*(2*abs(2*((u*2.2)%1)-1)-1),.05)
        L=[(0,(.35,-5.2,5.0),(.35,-4.9,4.9),(.35,-.55,.25),40,0)]
    cams(t if t<d else t-d,L)
def grab(t,sh=1,op=.42): 
    C1.at(1.12+.05*sin(t*19)*sh,-.75,-.38,.10,1.05); C1.pose(t,op,sway=.4,sp=11,head=(.10*sin(t*15)*sh,0,.12*sin(t*19)*sh)); who((-.38+.05*sin(t*19)*sh,-.72,-.42),1.0); [rip(t,i,-.38,-.75,.8) for i in(0,1)]
def s_bite(t,T):
    b,c=cue('bite',1),cue('bite',2); day(); spl(t,.0,-.75,.9,n=30); 
    grab(t); k=sin(t*15)
    if t<b: you.pose(la=(0,2.2+.3*k),ra=(0,2.2-.3*k),wide=1.8,brow=.6)
    elif t<c: you.pose(la=(0,1.9),ra=(0,1.9),lean=-.35-.1*k,wide=1.4,brow=.4,head=(-.2,0,0),blink=True)
    else: p=max(0,sin((t-c)*20)); r_=max(0,-sin((t-c)*20)); you.pose(la=(.9+.9*p,-.2),ra=(.9+.9*r_,-.2),lean=.15,wide=1.2,brow=-.55); [(show(s_),setattr(s_,'location',(.12+.35*((t*2+i/5)%1)*cos(i*1.3),-1.1,.72+.5*((t*2+i/5)%1)*abs(sin(i*2+1)))),setattr(s_,'scale',(.9*(1-((t*2+i/5)%1))+.01,)*3)) for i,s_ in enumerate(stars)]
    who(None,0,(-.95,.75,.07),.6); panic(t); kbk(-1.15,.95,.08)
    cams(t,[(0,(.05,-5.5,1.6),(.05,-5.0,1.5),(.08,-.3,.55),40,0),(c,(.05,-4.8,1.4),(.05,-4.3,1.3),(.08,-.3,.55),40,0)])
def s_eyes(t,T):
    b,c=cue('eyes',1),cue('eyes',2); day(); show(you.root,0); show(kev.root,0); C1.at(1.35 if t<c else 1.75,-.9,-.32,.62,1.35 if t<c else 1.2); show(gl)
    if t<c: p=max(0,sin(t*13-1))**.5; C1.pose(t,.35,sway=.3,lid=1 if p>.6 else 0,head=(.10*p,.05*p,0)); eye=C1.root.matrix_basis@Vector((-.72-.10-.12,-.27,.36+.06+.27)); gl.location=eye+Vector((-.42+.26*p,-.16,.06)); gl.rotation_euler=(0,.15,.25); s0=eye
    else: q=t-c-.55; p=smooth(min(1,max(0,(q+.12)/.12))) ; C1.pose(t,.30 if q<0 else .7,sway=.4,sp=12,head=(0,-.35*(q>0)*max(0,1-q),0)); nose=C1.root.matrix_basis@Vector((-.72-.18-1.0,0,.36+.06+.12)); gl.location=nose+Vector((-.62+.45*p-.2*max(0,min(1,q)),-.05,.55-.40*p)); gl.rotation_euler=(0,.7-.4*p,.2); s0=nose
    for i,s_ in enumerate(stars): u=((t*2 if t<c else max(0,t-c-.55)*1.6)+i/5)%1; show(s_,(t<c and p>.3) or (t>=c and q>0)); s_.location=s0+Vector((.6*u*cos(i*1.26),-.25,.15+.6*u*sin(i*1.26))); s_.scale=(1.3*(1-u)+.01,)*3
    cams(t,[(0,(.25,-4.6,1.9),(.2,-4.0,1.7),(.18,-.9,.62),42,0),(c,(.15,-5.3,1.7),(.15,-4.8,1.6),(.15,-1.0,.55),42,0)])
def s_spin(t,T):
    b=cue('spin',1); day(); a=t*(8.5 if t<b+9 else 0); z=.10; [show(o) for o in swe]
    C1.at(1.10,-.7,0,0,.95); C1.root.rotation_mode='XYZ'; C1.root.rotation_euler=(a,0,0); C1.root.location=(1.45,-.7+.34*sin(a),z-.34*cos(a)+.0); C1.pose(t,.30,sway=.2,sp=9)
    o=you.root; o.rotation_mode='YXZ' if 0 else 'XYZ'; o.rotation_euler=(a+pi/2,0,-pi/2) if 0 else (0,0,0); from mathutils import Matrix
    R=Matrix.Rotation(a,4,'X')@Matrix.Rotation(-pi/2,4,'Y'); o.rotation_mode='QUATERNION'; o.rotation_quaternion=R.to_quaternion(); L_=.55; o.location=Vector((-.22,-.7,z))+R.to_3x3()@Vector((0,0,-.30)); you.z0=o.location.z; you.pose(la=(0,2.7),ra=(0,2.7),wide=1.7,brow=.4); o.location=Vector((.38,-.7,z)); 
    for i in range(6): rip(t*2,i,-1+.4*i,-.7,.5+.1*i)
    for i,d in enumerate(drops): v=(t*2.4+i*.37)%1; an=a+i*1.9; show(d); d.location=(-1.3+.07*i,-.7+(.5+.7*v)*cos(an),max(-.05,.1+(.5+.7*v)*sin(an))); d.scale=(.07*(1-v)+.015,)*3
    for i,f in enumerate(foam): show(f); f.location=(-1.4+.15*i,-.72+.35*(-1)**i+.05*sin(t*9+i),.02); f.scale=(.14+.06*sin(t*12+i*2),)*3
    who(None,0,(-.55,.75,.07),.3); kev.pose(head=(0,1.2*sin(t*8.5)*.5,0),wide=1.7,flap=.8*abs(sin(t*20))); kbk(-.90,.90,.08)
    cams(t,[(0,(.05,-6.2,1.8),(.05,-5.6,1.65),(.05,-.5,.42),40,0)])
def s_go(t,T):
    b,c=cue('go',0,.45),cue('go',1); day(); u=smooth((t-.35)/(b)) ; 
    C1.at(1.15+.35*u,-.85,-.36,.1+.35*u,1.0); C1.pose(t,.95*pop(t-.1)*(1-.55*smooth((t-c)/.5)),sway=.3,sp=8,head=(0,0,0))
    if t<c: X=-.35-.1*u; Y=-.75+2.0*smooth((t-.45)/(c-.45)); z=-.42+.52*smooth((Y+.75)/1.3); who((X,Y,z),pi-.35); you.pose(la=(1.8+.8*sin(t*16),.1),ra=(1.8-.8*sin(t*16),.1),lean=.30,hop=.10*abs(sin(t*16)),wide=1.4); you.legs.rotation_euler=(.55*sin(t*16),0,0)
    else: who((-.50,1.55,.12),.35); you.pose(la=(.5,.5),ra=(.5,.5),lean=.22+.06*sin(t*9),wide=1.3,brow=.3,head=(-.1,0,0),blink=(t%.8)<.3)
    spl(t,-.2,-.75,.8,n=26) if t<c-.4 else None; who(None,0,(-1.0,1.35,.12),.5); panic(t); kbk(-1.2,1.55,.12)
    cams(t,[(0,(.05,-6.0,2.1),(.05,-5.6,2.0),(.05,0,.62),40,0)])
def s_safe(t,T):
    b=cue('safe',1); day(); 
    if t<b: q=pop(t-.35,.35); show(dbl); dbl.location=(.45,1.15,.17); dbl.scale=(1.2,1.25*q+.01,1); who((-.25,2.35,.16),0,(.55,2.5,.16),-.1); you.pose(la=(0,.4),ra=(0,2.3+.15*sin(t*10)),wide=1.0,blink=blink(t)); kid(t); kbk(.95,2.3,.16); L=[(0,(.10,-4.6,3.4),(.10,-4.3,3.3),(.10,1.0,.55),40,0)]
    else: q=t-b; C1.at(1.15,-.30,-.70+.26*smooth(q/.5),.08); C1.pose(t,0,sway=.03,lid=1 if q<.55 or 1.2<q<1.3 else 0); who((-.25,2.35,.16),0,(.55,2.5,.16),-.1); you.pose(la=(0,1.2),ra=(0,1.2),wide=1.6,brow=.5,hop=.05*abs(sin(t*12))); panic(t); kbk(.95,2.3,.16); [rip(t,i,.2,-.3,.9) for i in(0,1,2)]; L=[(0,(.15,-4.3,1.6),(.15,-3.7,1.3),(.15,.2,.45),40,0)]
    cams(t if t<b else t-b,L)
def s_end(t,T):
    b,c=cue('end',1),cue('end',2); day()
    if t<b: q=0; who((-.45,.85,.09),.1,(.42,.75,.08),-.2); you.pose(ra=(0,1.3+.25*sin(t*14)),la=(0,.4),wide=1.1,brow=-.3,head=(0,.12*sin(t*7),0)); kbk(.80,.55,.06); kid(t); C1.at(.5,-1.5,-.62,0); C1.pose(t,0,lid=1,sway=.02); L=[(0,(.05,-5.6,1.8),(.05,-5.2,1.7),(.02,0,.80),40,0)]
    else:
        q=t-b; w=c-b; kbk(.30,.42,.05); who((-1.05,1.05,.10),.9,(.02,.55,.05),0); look=t>c
        for i,(c_,x,r) in enumerate(((C1,-.80,pi/2*-1+.55),(C2,.05,-pi/2),(C3,.92,-pi/2-.55))): sh=sin(t*9+i*2); c_.at(x+.15*(i-1),-1.55-.12*(i!=1),-.30+.02*sin(t*3+i),r,.72); c_.pose(t+i,(.75+.25*sh if not look else .12+.10*abs(sin(t*20+i))),sway=.2,head=(0,0,0)); show(naps[i])
        if not look:
            kev.pose(flap=.9*abs(sin(t*9)),hop=.08*abs(sin(t*9)),head=(-.2,0,.6*sin(t*4.5)),wide=1.0)
            for i,f in enumerate(ff): u=(q*1.3+i/3)%1; show(f); xx=(-.85,.05,.95)[i]; f.location=(.02+(xx-.02)*u,.35-1.35*u,.65+1.5*u-1.9*u*u); f.rotation_euler=(0,u*9,i)
            you.pose(wide=1.5,brow=.4,la=(0,.9),ra=(0,.9),head=(0,0,.2))
        else: kk=t-c-.25; show(bucket); bucket.rotation_euler=(1.45*smooth(kk/.3),0,0); [show(x,0) for x in bucket.children[2:] for x in [x,*x.children]]; kev.pose(wide=1.0 if kk<.4 else 1.8,head=(.25 if kk<.4 else 0,0,.5*sin(t*6) if kk>.5 else 0),flap=0,hop=0); kev.root.location.y=.55+.22*max(0,kk-.5); you.pose(wide=1.5,brow=-.2,la=(0,.4),ra=(2.2,.0),head=(.2,0,0),blink=False)
        L=[(0,(.05,-5.9,3.0),(.05,-5.5,2.9),(.03,-.35,.42),40,0)] if not look else [(0,(.05,-5.4,2.6),(.05,-4.8,2.3),(.02,-.25,.48),40,0)]
    if t<c: bucket.rotation_euler=(0,0,0)
    cams(t if t<b else t-b if t<c else t-c,L)
import stage; _r=stage.reset
def reset2(): _r(); G.location=(0,0,0); bucket.rotation_euler=(0,0,0)
stage.reset=reset2
if __name__=='__main__': run(globals())
