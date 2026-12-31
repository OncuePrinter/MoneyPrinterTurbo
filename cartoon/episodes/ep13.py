"""Episode 13: falling through ice."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H,'..','kit')]
from stage import *; from extras import *
rg=random.Random(5)
snowm=mat('snow',(.93,.96,1),.9,bump=.35,scale=5); icem=mat('ice',(.66,.86,.96),.16,bump=.10,scale=2.2); icet=mat('icet',(.45,.76,.92),.12,alpha=.92,bump=.05); wat=mat('wat',(.03,.22,.36),.06,bump=.35,scale=2,alpha=.90)
NH=22; HR=[.92+.10*sin(i*2.3)+.05*sin(i*5.1) for i in range(NH)]; HP=[(HR[i]*cos(2*pi*i/NH),HR[i]*sin(2*pi*i/NH)) for i in range(NH)]
lake=empty(); R=40
def ring(z,m,r2): 
    V=[(x,y,z) for x,y in HP]+[(r2*cos(2*pi*i/NH),r2*sin(2*pi*i/NH),z) for i in range(NH)]; return poly(V,[(i,NH+i,NH+(i+1)%NH,(i+1)%NH) for i in range(NH)],m,lake)
ring(0,icem,R); poly([(x,y,0) for x,y in HP]+[(x,y,-.2) for x,y in HP],[(i,(i+1)%NH,NH+(i+1)%NH,NH+i) for i in range(NH)],icet,lake)
cyl((0,0,-.9),1.3,1.6,wat,lake,bev=0)
plug=empty(); poly([(x*.985,y*.985,-.001) for x,y in HP],[tuple(range(NH))],icem,plug,solid=.12)
shore=empty(); [ball((-24+5*i,17+2*sin(i*1.7),-.5),(4.5,3,1.5+.5*sin(i*2.1)),snowm,shore) for i in range(11)]; [ball((-30+11*i,34,-1),(9,4,6+2*sin(i*2)),mat('mnt',(.70,.80,.92),.9,bump=.5,scale=2),shore) for i in range(7)]
for i in range(22):
    p=pine((-17+1.65*i,17.5+rg.uniform(-1.5,3),.6),rg.uniform(1.1,2.0)); p.parent=shore; cyl((p.location.x,p.location.y,.6+2.35*1),.02,.02,snowm,shore)
cab=empty((-3.4,13.5,.55),shore); box((0,0,.9),(3,2.2,1.8),wood,cab); poly([(-1.8,-1.4,1.7),(1.8,-1.4,1.7),(1.8,1.4,1.7),(-1.8,1.4,1.7),(-1.8,0,2.9),(1.8,0,2.9)],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5)],snowm,cab); box((-.6,-1.12,1.0),(.7,.06,.6),mat('win',(1,.80,.40),.4,emit=4,bump=0),cab); box((.7,-1.12,.65),(.6,.06,1.3),dwood,cab)
sleds=[ball((rg.uniform(-9,9),rg.uniform(1.8,12),0),(rg.uniform(.4,1.3),rg.uniform(.3,.6),.07),snowm,shore) for _ in range(22)]
foot=[ball((-1.35-.42*i,.12*(-1)**i,.004),(.13,.075,.012),mat('ft',(.42,.62,.78),.6,bump=0)) for i in range(12)]
crk=[seg((1.0*cos(a),1.0*sin(a),.006),((1.7+.5*(i%3))*cos(a+.15),(1.7+.5*(i%3))*sin(a+.15),.006),.016,mat('ck',(.95,1,1),.3,emit=.5,bump=0)) for i,a in enumerate(x*.62 for x in range(10))]
chunks=[poly([(.25,0,0),(.05,.22,0),(-.22,.10,0),(-.15,-.2,0)],[(0,1,2,3)],icet,solid=.09) for _ in range(9)]; drops=[ball((0,0,0),.05,mat('dr',(.8,.95,1),.1,emit=.3,bump=0)) for _ in range(26)]; rings=[torus((0,0,0),1,.022,mat('rf',(.9,.98,1),.5,emit=.4,bump=0)) for _ in range(4)]
breath=[ball((0,0,0),.1,mat('puff',(1,1,1),.9,alpha=.5,emit=.35,bump=0)) for _ in range(6)]
flakes=[ball((0,0,0),.022,white) for _ in range(50)]; FP=[(rg.uniform(-3.5,3.5),rg.uniform(-2.5,5),rg.uniform(0,5)) for _ in flakes]
saw=empty(); poly([(0,0,0),(.62,0,.03),(.62,0,.12),(0,0,.20)],[(0,1,2,3)],steel,saw,solid=.02); [poly([(.05+.08*i,0,.01),(.13+.08*i,0,.01),(.09+.08*i,0,-.045)],[(0,1,2)],steel,saw,solid=.02) for i in range(7)]; torus((-.09,0,.10),.085,.032,redm,saw,rot=(pi/2,0,0))
arrw=poly([(-.16,0,-.62),(.16,0,-.62),(.16,0,-.05),(.42,0,-.05),(0,0,.42),(-.42,0,-.05),(-.16,0,-.05)],[(0,1,2,3,4,5,6)],mat('arr',(1,.62,.05),.5,emit=.12,bump=0),solid=.05)
# cabin inside
room=empty(); box((0,1.6,2),(12,.2,4.4),wood,room); [box((0,1.48,.25+.5*i),(12,.05,.04),dwood,room,bev=0) for i in range(8)]; box((0,-1,-.05),(12,6,.1),mat('fl2',(.42,.26,.16),.6,bump=.2),room,bev=0); cyl((-.2,-.2,.012),1.6,.025,redm,room,v=48)
hearth=empty((1.25,1.2,0),room); st_=mat('stone',(.52,.52,.56),.9,bump=.8,scale=6); box((0,.1,1.9),(1.9,.6,4),st_,hearth); box((0,-.23,.52),(1.1,.1,.95),mat('soot',(.03,.02,.02),.9),hearth,bev=0); box((0,-.35,1.12),(1.6,.35,.12),dwood,hearth); [cyl((x,-.38,.12),.07,.8,dwood,hearth,rot=(0,pi/2,r_)) for x,r_ in((-.03,.2),(.05,-.2))]
flm=[ball(((i-2)*.15,-.38,.30),(.10,.07,.26-.05*abs(i-2)),mat('fl%d'%(i%2),((1,.35,.04),(1,.70,.10))[i%2],.5,emit=1.1,bump=0),hearth) for i in range(5)]
blm=mat('blank',(.25,.50,.72),1,bump=.8,scale=22); blanket=empty((0,0,0),you.body); cyl((0,.02,.27),.50,.86,blm,blanket,r2=.30,bev=0); torus((0,.02,.68),.27,.10,blm,blanket); [torus((0,.02,z),r_,.02,trim,blanket) for z,r_ in((.0,.47),(.1,.445))]
kbl=empty((0,0,0),kev.body); cyl((0,.03,.10),.33,.34,redm,kbl,r2=.22,bev=0)
mug=empty(); cyl((0,0,0),.08,.16,trim,mug); torus((.09,0,0),.045,.014,trim,mug,rot=(pi/2,0,0))
line=empty((-1.5,1.2,0),room); wire(cyl((0,0,0),.012,1,trim,line,bev=0,v=6),(-1,0,1.9),(1.2,0,1.9)); box((-.35,0,1.55),(.55,.10,.62),mat('jacket',(0,0,0)),line,bev=.08); [box((-.35+x,0,1.60),(.16,.09,.5),mat('jacket',(0,0,0)),line,rot=(0,s_,0),bev=.05) for x,s_ in((-.36,.35),(.36,-.35))]; [box((.45+x,0,1.55),(.16,.08,.62),mat('pants',(0,0,0)),line,bev=.05) for x in(-.09,.09)]
# cross section
sec=empty(); box((0,4,-.30),(14,9,.60),icet,sec,bev=.02); box((0,4,-2.2),(14,8.98,3.2),mat('deep',(.03,.30,.48),.3,emit=.25,bump=.1),sec,bev=0); box((0,4,.02),(14,9,.05),snowm,sec,bev=.02)
rul=empty((.45,-.62,-.30),sec); box((0,0,0),(.26,.05,.62),mat('rl',(1,.80,.15),.5,emit=.2),rul,bev=.01); [box((-.06 if i%5 else -.03,-.03,-.30+.06*i),(.10 if i%5 else .16,.02,.012),dark,rul,bev=0) for i in range(11)]
bub=[ball((rg.uniform(-2.5,2.5),-.51,rg.uniform(-.5,-.1)),rg.uniform(.015,.04),white,sec) for _ in range(20)]
fish=[]
for i in range(3):
    e=empty(); fm=mat('fsh%d'%i,((1,.5,.15),(.95,.8,.2),(.9,.35,.45))[i],.4,emit=.35); ball((0,0,0),(.22,.07,.13),fm,e); poly([(.18,0,0),(.38,0,.13),(.38,0,-.13)],[(0,1,2)],fm,e,solid=.03); ball((-.12,-.06,.03),.03,dark,e); fish.append(e)
groove=[box((0,0,.004),(.15,.05,.012),mat('gr',(.02,.12,.22),.5,bump=0),bev=0) for _ in range(44)]

ALL+=[lake,plug,shore,*foot,*crk,*chunks,*drops,*rings,*breath,*flakes,saw,arrw,room,blanket,kbl,mug,sec,*fish,*groove]
def day(hole=1): sky((.62,.78,.96),.75); lights(430,170,240,kc=(1,.95,.88)); show(lake); show(shore); show(plug,not hole); plug.location=(0,0,0); plug.rotation_euler=(0,0,0)
def fall_snow(t):
    for i,(o,p) in enumerate(zip(flakes,FP)): show(o); o.location=(p[0]+.2*sin(t+i),p[1],(p[2]-t*.9)%5)
def inw(t,x=-.05,y=0,yaw=0,d=.80): who((x,y,-d+.04*sin(t*3)),yaw); [(show(o),setattr(o,'location',(x,y,-.08)),setattr(o,'scale',((.35+.5*u),)*2+(.5*(1-u)+.05,))) for o,u in((rings[i],(t*.6+i*.5)%1) for i in(0,1))]
def kevice(t,x=.62,y=1.25,yaw=-.35,**k): who(None,0,(x,y,0),yaw); panic(t,**k)
def splash_(q,n=26,x=0,y=0):
    for i,o in enumerate(drops[:n]): a=i*2.4; v=.8+.5*(i%4); z=-.05+3.6*q*(.6+.2*(i%3))-5.5*q*q; show(o,q>0 and z>-.1); o.location=(x+(.3+v*q)*cos(a),y+(.3+v*q)*sin(a),z); o.scale=(.035+.02*(i%3),)*3
    for i,o in enumerate(chunks): a=i*.7; v=.5+.3*(i%3); z=2.6*q*(.6+.25*(i%3))-4.6*q*q; g=z<-.06 and q>0; show(o,q>0); o.location=(x+(.45+min(v*q,.42))*cos(a),y+(.45+min(v*q,.42))*sin(a),-.07 if g else z); o.rotation_euler=(0,0,a) if g else (q*7,q*5,a)
def floaters(t): [(show(o),setattr(o,'location',((.74)*cos(i*.95+.35),.70*sin(i*.95+.35),-.07+.01*sin(t*3+i))),setattr(o,'rotation_euler',(.05*sin(t*2+i),0,i*1.3)),setattr(o,'scale',(.7,)*3)) for i,o in enumerate(chunks[:6])]
def s_fall(t,T):
    b,c=cue('fall',1,.55),cue('fall',1); day(t>=b); fall_snow(t); q=t-b; [show(o,t>.35+.03*i) for i,o in enumerate(crk)]; show(saw); saw.location=(.42,.98,.25); saw.rotation_euler=(0,-1.2,-.2)
    if q<0: who((-.05,0,0),0); you.pose(la=(0,.9+.8*(t>.35)),ra=(0,.9+.8*(t>.35)),head=(.45*(t>.35),0,.2*sin(t*9)),wide=1.2+.5*(t>.35),brow=.5,hop=.0,lean=.05*sin(t*22)); kid(t,wide=1.1)
    else: d=min(.8,4.5*q*q+1.2*q); inw(t,d=d+.25*max(0,sin(min(1,max(0,(q-.35)/.5))*pi))); you.pose(la=(0,2.5+.4*sin(t*22)),ra=(0,2.5-.4*sin(t*22)),wide=1.8,brow=.6,head=(-.2,0,0)); splash_(q); [show(r_,q>.3) for r_ in rings[:2]]
    who(None,0,(.72,1.10,0),-.35); (panic if q>0 else kid)(t)
    cams(t,[(0,(.12,-5.3,2.0),(.12,-4.8,1.9),(.10,0,.70),42,0),(b,(.10,-5.0,2.1),(.10,-4.4,1.9),(.08,0,.45),40,0)])
def puffb(t,x,y,z,r_=1.6):
    for i,o in enumerate(breath): u=(t*r_+i/6)%1; show(o); o.location=(x+.05*sin(i*3),y-.32-.65*u,z+.18*u); o.scale=(.03+.10*u,)*3
def s_breathe(t,T):
    b,c=cue('breathe',1),cue('breathe',2); day(); floaters(t); fall_snow(t); inw(t); s=min(1,max(0,(t-b)/1.2)); k=1-.8*s
    you.pose(la=(.6,1.2+.15*sin(t*4)),ra=(.6,1.2-.15*sin(t*4)),wide=1.7-.6*s,brow=.6*k,head=(-.30-.05*sin(t*3),0,.05*k*sin(t*55)),squash=-.07*k*abs(sin(t*9))-.04*(1-k)*sin(t*3),blink=t>c and (t%1.6)<.6); puffb(t,-.05,0,.12+0*k,3 if t<b else 1.0); kevice(t,hop=.03)
    cams(t,[(0,(.05,-3.3,1.2),(.05,-2.8,1.05),(.0,0,.25),42,0),(b,(.1,-4.3,1.6),(.1,-3.9,1.5),(.06,0,.36),42,0)])
def s_turn(t,T):
    b,c=cue('turn',1),cue('turn',2); day(); floaters(t); fall_snow(t); u=smooth((t-.45)/.6); inw(t,-.15,0,1.2+(-pi/2-1.2+.35)*u); you.pose(la=(1.1*u,.7),ra=(1.1*u,.7),wide=1.3,brow=.3*(1-u)-.1*u); [show(o,t>b-.3+.05*i) for i,o in enumerate(foot)]; kevice(t,hop=.02)
    show(arrw,t>b); arrw.location=(-1.75-.10*sin(t*9),.0,.62); arrw.rotation_euler=(0,-pi/2,0); arrw.scale=(.9*pop(t-b),)*3
    cams(t,[(0,(-.1,-4.2,1.6),(-.1,-3.9,1.5),(-.05,0,.28),42,0),(b,(-.95,-6.6,2.8),(-.95,-6.1,2.7),(-.9,0,.25),40,0)])
def s_kick(t,T):
    b,c=cue('kick',1),cue('kick',2) if len(TM['kick'])>2 else cue('kick',1,.45); day(); floaters(t); fall_snow(t); o=you.root; u=smooth((t-c)/(T-c-.15)) if t>c else 0; v=smooth(t/.5); k=t>b-.05
    who((-.15-.42*v-1.35*u,0,0),0); tilt=.62*(1-v*.65)*(1-min(1,u*2)); o.rotation_euler=(pi/2-tilt,0,-pi/2); o.location.z=-.42+.30*v+.36*min(1,u*1.8)+.03*k*sin(t*20)*(u<.6); you.z0=o.location.z
    you.pose(la=(2.7,.45),ra=(2.7,.45),head=(-.55,0,0),wide=1.25,brow=-.3); you.legs.rotation_euler=(.38*sin(t*22)*k,0,0); 
    if k and u<.75:
        for i,d in enumerate(drops[:20]): w=(t*2.4+i*.37)%1; show(d); d.location=(.50-1.2*u+.5*w*(.4+.3*(i%3)),.30*sin(i*2.4),-.05+1.5*w*(1-w)*(1+.2*(i%3))); d.scale=(.06*(1-w)+.012,)*3
    who(None,0,(-1.3-1.2*u,1.15,0),pi/2-.9); panic(t,hop=.08*abs(sin(t*13)))
    cams(t,[(0,(-1.0,-5.5,2.0),(-1.15,-5.1,1.9),(-1.05,0,.25),42,0),(c,(-1.35-1.1*u,-5.4,2.0),(-1.35-1.1*u,-5.0,1.9),(-1.3-1.1*u,0,.25),42,0)])
def s_roll(t,T):
    b,c=cue('roll',1),cue('roll',2); day(); fall_snow(t); o=you.root; floaters(t)
    if t<b: who((-1.55,0,.30),0); o.rotation_euler=(pi/2,0,-pi/2+.3); you.pose(la=(2.4,.5),ra=(2.4,.5),head=(-.6,0,0),wide=1,blink=(t%.9)<.4)
    elif t<c: u=smooth((t-b)/.6); j=.012*sin(t*60)*u; who((-1.55+j,0,0),.0); you.pose(la=(0,1.4),ra=(0,1.4),head=(.5*u,0,0),wide=1.7,brow=.6,sit=.9-.5*u); [(show(x,t-b>.35+.05*i),setattr(x,'location',Vector(x.location))) for i,x in enumerate(crk)]
    else: u=(t-c)/(T-c); x=-1.7-1.7*u; o.rotation_mode='ZXY'; who((x,.55,.33),0); o.rotation_euler=(pi/2,0,2.3*u/.36); you.pose(la=(0,2.9),ra=(0,2.9),wide=1.1,blink=(t%.5)<.25); you.root.location.y=.55
    for i,x in enumerate(crk): x.location.x=CX0[i]-(1.55 if b<=t<c else 0); show(x,b<=t<c and t-b>.35+.04*i)
    kid(t); who(None,0,(-2.15-(.9*(t-c) if t>c else 0),1.0,0),.3 if t<c else pi/2); 
    cams(t,[(0,(-1.3,-5.2,2.0),(-1.3,-4.8,1.9),(-1.3,0,.35),42,0),(b,(-1.55,-4.2,1.5),(-1.55,-3.7,1.4),(-1.55,0,.7),42,0),(c,(-2.4,-5.0,2.5),(-2.7,-4.6,2.4),(-2.55,.2,.35),40,0)])
CX0=[o.location.x for o in crk]
def s_warm(t,T):
    b,c=cue('warm',0,.62),0; sky((.30,.20,.14),.5); f=1+.15*sin(t*17)+.1*sin(t*29); lights(150,60,60,240*f,(1.2,.5,.6),kc=(1,.80,.55)); show(room); show(lake,0); show(shore,0); show(plug,0)
    [setattr(o,'scale',(o.scale.x,o.scale.y,(.26-.05*abs(i-2))*(1+.3*sin(t*13+i*2)))) for i,o in enumerate(flm)]; show(blanket,t>b); show(kbl,t>b+.25); show(mug,t>b); mug.location=(-.02,-.60,.78)
    who((-.35,-.1,0),.35,(.55,-.35,0),-.1); 
    if t<b: you.pose(la=(.9+.2*sin(t*40),-.6),ra=(.9-.2*sin(t*40),-.6),head=(0,0,.07*sin(t*50)),wide=1.3,brow=.5); 
    else: k=.5+.5*sin(t*4); you.pose(la=(1.0,-.65),ra=(1.0,-.65),head=(.12*k,0,0),wide=1,blink=k>.4,squash=.12*(1-pop(t-b,.3))); mug.location=(-.18,-.62,.74+.03*k)
    kid(t,hop=0,wide=1); show(line,t>cue('warm',0,.30))
    cams(t,[(0,(.1,-4.9,1.6),(.1,-4.4,1.5),(.12,0,.80),42,0)])
def s_check(t,T):
    b,c=cue('check',1),cue('check',2); sky((.62,.78,.96),.75); lights(430,230,240); show(lake,0); show(shore); show(plug,0); show(sec); who((-.35,.35,.05),0,(.62,.9,.05),-.2); you.pose(la=(0,.5),ra=(1.6,.3) if t<b else (0,2.4+.2*sin(t*14)),head=(.3,0,0) if t<b else (0,0,0),wide=1.1,hop=.10*abs(sin(t*9))*(t>b)); kid(t); show(saw); saw.location=(.36,.7,.30); saw.rotation_euler=(0,-1.2,-.2)
    show(rul,t>b-.1); rul.scale=(pop(t-b+.1),)*3
    for i,o in enumerate(fish): show(o); d=-1 if i!=1 else 1; x=((t*(.5+.2*i)+i*2.1)%6-3); o.location=(-d*x*-1 if 0 else (3-(x+3)) if d<0 else x,-.75,-.82-.36*i+.05*sin(t*4+i)); o.rotation_euler=(0,0,(0 if d<0 else pi)+.15*sin(t*14))
    cams(t,[(0,(.1,-5.4,1.1),(.1,-5.0,.95),(.1,0,.25),42,0),(b,(.35,-4.6,.5),(.35,-4.1,.4),(.35,0,.10),42,0)])
def s_end(t,T):
    b,c=cue('end',1),cue('end',3); z=c+.30; q=t-z; day(t>=z+.8 and False); show(lake); show(plug); fall_snow(t); n=len(groove); g=min(1,t/z); a0=-pi/2+.7
    for i,o in enumerate(groove): f=i/n; k=int(f*NH); w=f*NH-k; p=mix(HP[k],HP[(k+1)%NH],w); an=f*2*pi; show(o,((an-a0)%(2*pi))<g*2*pi and q<.05); o.location=(p[0],p[1],.004); o.rotation_euler=(0,0,math.atan2(HP[(k+1)%NH][1]-HP[k][1],HP[(k+1)%NH][0]-HP[k][0]))
    a=a0+g*2*pi; kx,ky=1.30*cos(a),1.30*sin(a); who((-.05,0,0),0,(kx,ky,0),a+pi*.5+pi*.5-.0-pi/2-.0); kev.root.rotation_euler=(0,0,a-pi/2+pi) if 0 else (0,0,a+pi/2+pi/2)
    kev.root.rotation_euler=(0,0,a-pi/2); kev.pose(peck=.25+.25*sin(t*24),flap=.3,wide=1.0)     # faces the middle
    show(saw,q<.6); saw.location=(1.0*cos(a),1.0*sin(a),.46+.14*sin(t*24)); saw.rotation_euler=(0,pi/2-.25,a)
    if q<0: you.pose(la=(0,.3),ra=(0,2.3 if t<b else .3),head=(.1,0,.4*sin(t*3)) if t<b else (.55,0,.5*sin(t*6)),wide=1.0 if t<b else 1.6,brow=.0 if t<b else .4,blink=blink(t))
    else:
        d=min(.86,5*q*q+.3*q); plug.location.z=-d*(1.0 if q<.8 else 1); show(plug,d<.3); show(chunks[0]) if q>.5 else None; inw(t,d=d); you.pose(la=(0,2.2) if q<.55 else (.5,.9),ra=(0,2.2) if q<.55 else (.5,.9),wide=1.8 if q<.55 else 1.1,brow=.5 if q<.55 else -.45,head=(0,0,0) if q<.55 else (.05,0,.55),blink=.9<q<1.02); splash_(q-.12); chunks[0].location=(-.05,-.05,.90-d+.62+.0); chunks[0].rotation_euler=(.1,.12,.3); [show(r_,q>.3) for r_ in rings[:2]]; kid(t,wide=1.5); who(None,0,(1.25*cos(a),1.25*sin(a),0),a-pi/2)
    cams(t,[(0,(.05,-5.0,2.7),(.05,-4.5,2.5),(.05,0,.55),42,0),(b,(.05,-4.5,2.3),(.05,-4.0,2.1),(.05,0,.55),42,0),(z+.55,(.15,-3.9,1.6),(.15,-3.2,1.4),(.15,0,.32),42,0)])
if __name__=='__main__': run(globals())
