"""Desert set, cactus and the toy car with two side windows."""
from home import *
DS=empty(); sa=mat('dsrt',(.88,.58,.34),.95,bump=.5,scale=8); box((0,15,-.1),(90,60,.2),sa,DS,bev=0); rd=mat('road',(.20,.20,.23),.8,bump=.2); box((0,.1,.005),(90,2.5,.02),rd,DS,bev=0); ME=mat('mesa',(.80,.40,.24),.95,bump=.4)
for x,y,w,h in((-7,24,3.2,3.4),(8,27,4.0,2.6),(-15,30,5,4.5),(17,31,5,4.0)): box((x,y,h/2),(w*2,3,h),ME,DS,bev=.5)
cac=mat('cac',(.22,.52,.28),.7,bump=.5); DASH=[box((i*1.6,.1,.02),(.75,.09,.012),mat('dsh',(1,.85,.30),.6),bev=0) for i in range(-5,6)]
def cactus(k=1): e=empty(); seg((0,0,0),(0,0,1.3*k),.17*k,cac,e); seg((0,0,.55*k),(.42*k,0,.60*k),.10*k,cac,e); seg((.42*k,0,.60*k),(.42*k,0,1.0*k),.10*k,cac,e); seg((0,0,.75*k),(-.38*k,0,.78*k),.10*k,cac,e); seg((-.38*k,0,.78*k),(-.38*k,0,1.1*k),.10*k,cac,e); ball((0,0,1.47*k),.08*k,mat('cfl',(.95,.35,.60),.6),e); return reg(e)
def autom(c,n):
    """toy car facing -X, two side windows: front for you, back for Kevin"""
    e=empty(); m=mat('au%d'%n,c,.28,bump=0); box((0,0,.55),(3.0,1.35,.52),m,e,bev=.17); box((-1.13,0,.585),(.75,1.25,.42),m,e,bev=.16); r=box((.18,0,1.80),(1.75,1.20,.10),m,e,bev=.05)
    for x in(-.66,.24,1.02):
        for y in(-.56,.56): seg((x-(.18 if x<-.5 else 0),y,.78),(x,y,1.78),.05,m,e)
    [(cyl((x,y,.28),.30,.20,dark,e,rot=(pi/2,0,0)),cyl((x,y*1.16,.28),.14,.06,steel,e,rot=(pi/2,0,0))) for x in(-.92,.92) for y in(-.62,.62)]; L=empty((0,0,0),e); [ball((-1.52,y,.62),(.07,.15,.13),mat('hlt',(1,.95,.7),.3,emit=6,bump=0),L) for y in(-.42,.42)]; [ball((1.50,y,.66),(.06,.16,.11),mat('tlt',(1,.05,.03),.3,emit=5,bump=0),L) for y in(-.42,.42)]; O=empty((0,0,0),e); [ball((-1.51,y,.62),(.065,.145,.125),white,O) for y in(-.42,.42)]; [ball((1.49,y,.66),(.055,.155,.105),mat('tof',(.35,.04,.04),.4),O) for y in(-.42,.42)]
    box((-1.53,0,.36),(.08,1.25,.12),steel,e,bev=.03); box((1.53,0,.36),(.08,1.25,.12),steel,e,bev=.03); return reg(e),L,O
ALL+=[DS,*DASH]
def desert(t,dusk=0,v=0): sky(mix((.50,.70,.92),(.66,.44,.26),dusk),.60-.12*dusk); lights(530-180*dusk,180,230,kc=(1,.90,.76)); show(DS); [(show(o),setattr(o,'location',((i*1.6+8+v*t)%17.6-8.8,.1,.02))) for i,o in enumerate(DASH)]
AGL=mat('awin',(.70,.88,.98),.04,alpha=.07,bump=0)
def panes(c): return [box((-.24,-.60,1.28),(.86,.02,.94),AGL,c,bev=0),box((.63,-.60,1.28),(.74,.02,.94),AGL,c,bev=0)]
def wheel_(c): w=empty((-.62,-.25,1.02),c); torus((0,0,0),.19,.03,dark,w,rot=(0,1.2,0)); return w
def inx(p,rz,x,y): c,s=cos(rz),sin(rz); return p[0]+c*x-s*y,p[1]+s*x+c*y
def shades(par,loc=(0,-.155,.085),k=1):
    e=empty(loc,par); m=mat('shds',(.02,.02,.03),.06,bump=0); [box((x*k,0,0),(.125*k,.03,.085*k),m,e,bev=.02) for x in(-.075,.075)]; box((0,.0,.02*k),(.06*k,.02,.018*k),m,e,bev=0); return e
SUNB=empty(); ball((0,0,0),(.75,.3,.75),mat('sunb',(1,.78,.12),.5,emit=3,bump=0),SUNB); SUR=[cone((.92*cos(a),0,.92*sin(a)),(1.30*cos(a),0,1.30*sin(a)),.13,.01,mat('sunb',(0,0,0)),SUNB) for a in [i*pi/6 for i in range(12)]]; ALL.append(SUNB)
def sunny(t,p=(1.9,9,6.4),k=1): put3(SUNB,p,(0,t*.5,0),k*(1+.03*sin(t*4)))
SWT=pool(16,mat('swt',(.55,.82,1),.05,emit=.3,alpha=.8,bump=0))
def sweat(t,p,r=.34,n=8,s=.030):
    for i,o in enumerate(SWT[:n]): u=(t*.9+i*.37)%1; a=i*2.4; show(o); o.location=(p[0]+r*cos(a)*(1+.5*u),p[1]-.15-.1*abs(sin(a)),p[2]+.22-.55*u*u); o.scale=(s*(1-.5*u),s*(1-.5*u),s*1.6*(1-.5*u))
