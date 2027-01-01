"""Bare stage for any location: sky, lights, camera, water, rain, shared props, cue helpers, renderer (still/render, SHARD=i/n)."""
import sys,os,json,math,random
import bpy; bpy.ops.wm.read_factory_settings(use_empty=True)
from kit import *
random.seed(4); S=C.scene; pi=math.pi; sin=math.sin; cos=math.cos; FPS=int(os.environ.get('FPS','12')); HQ=os.environ.get('HQ')=='1'; SEG=None
def smooth(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def ramp(t,a,b): return smooth((t-a)/(b-a))
def pop(t,d=.35):
    if t<=0: return .001
    if t>=d: return 1
    x=t/d; return 1+2.2*(x-1)**3+1.2*(x-1)**2
def mix(a,b,x): return tuple(p+(q-p)*x for p,q in zip(a,b))
def show(o,v=1):
    for x in [o,*o.children_recursive]: x.hide_render=not v
w=D.worlds.new('w'); S.world=w; w.use_nodes=True; bg=w.node_tree.nodes['Background']
def sky(c,s=1): bg.inputs[0].default_value=(*c,1); bg.inputs[1].default_value=s
def light(kind,loc,e,col,size=.3,look=None):
    l=D.lights.new('l',kind); l.energy=e; l.color=col
    if kind=='AREA': l.size=size
    else: l.shadow_soft_size=size
    o=D.objects.new('l',l); S.collection.objects.link(o); o.location=loc
    if look: o.rotation_euler=(Vector(look)-o.location).to_track_quat('-Z','Y').to_euler()
    return o
key=light('AREA',(-4,-6,8),300,(1,.95,.85),5,(0,0,1)); fill=light('AREA',(3,-7,3.5),120,(.8,.87,1),4,(0,0,1)); rim=light('AREA',(2,6,6),200,(.7,.85,1),3,(0,0,1)); glow=light('POINT',(0,0,1),0,(1,.6,.25),.2)
for o_ in(key,fill,rim): o_.visible_glossy=False
def lights(k=300,f=120,r=200,g=0,gl=(0,0,1),kc=(1,.95,.85)):
    if HQ: k*=1.08; f*=.62; r*=1.7
    key.data.energy=k; fill.data.energy=f; rim.data.energy=r; glow.data.energy=g; glow.location=gl; key.data.color=kc
cam=D.objects.new('cam',D.cameras.new('cam')); S.collection.objects.link(cam); S.camera=cam; cam.data.sensor_fit='VERTICAL'; cam.data.sensor_height=36
def camera(pos,look,lens=42,f=0,roll=0):
    p=Vector(pos); cam.location=p; q=(Vector(look)-p).to_track_quat('-Z','Y'); cam.rotation_euler=q.to_euler(); cam.rotation_euler.rotate_axis('Z',roll); cam.data.lens=lens
    cam.data.dof.use_dof=f>0; cam.data.dof.aperture_fstop=f or 8; cam.data.dof.focus_distance=(Vector(look)-p).length
def cams(t,L,roll=0):
    global SEG
    k=max(i for i,x in enumerate(L) if t>=x[0]-1e-6); x=L[k]; SEG=(k,len(L),x[1]); u=min(1,(t-x[0])/2.5); p=x[1:3]
    if HQ: u=1-(1-u)**1.6; sw=(.012*sin(1.7*t+k),0,.010*sin(2.3*t+k)); p=[tuple(a+b for a,b in zip(q,sw)) for q in p]
    camera(mix(p[0],p[1],u),x[3],x[4] if len(x)>4 else 42,x[5] if len(x)>5 else (1.0 if HQ else 0),roll)
you=Hero((0,0,0)); kev=Hen((.8,0,0)); 
def who(h=None,hr=0,k=None,kr=0):
    if h: you.root.location=h; you.z0=h[2]; you.root.rotation_euler=(0,0,hr)
    if k: kev.root.location=k; kev.z0=k[2]; kev.root.rotation_euler=(0,0,kr)
blink=lambda t:(t%2.6)<.09
def kid(t,**k):
    if k.get('hop') and 'run' not in k: k.update(run=t*15,step=k.get('step',.6))
    kev.pose(**{**dict(head=(0,0,.35*(1 if int(t*1.7)%2 else -1)),flap=0),**k})
def panic(t,**k):
    if 'run' not in k: k.update(run=t*21,step=.35 if 'hop' in k else .95)
    kid(t,**{**dict(flap=1.3*abs(sin(t*26)),hop=.14*abs(sin(t*13)),wide=1.75,head=(0,0,.25*sin(t*17))),**k})
# ---- shared looks and props
wood=mat('wood',(.50,.31,.18),.6,bump=.3); dwood=mat('dwood',(.32,.19,.12),.6); trim=mat('trim',(.96,.93,.86),.6); steel=mat('steel',(.75,.78,.8),.25,metal=.7,bump=0); dark=mat('eye',(0,0,0)); brass=mat('brass',(.85,.65,.25),.3,metal=.8); white=mat('white',(.97,.97,.98),.4); redm=mat('red',(.88,.14,.12),.4)
def water(name,col,x0=-14,x1=14,y0=-14,y1=16,alpha=.9): return box(((x0+x1)/2,(y0+y1)/2,-1),(x1-x0,y1-y0,2),mat(name,col,.08,bump=.45,scale=1.6,alpha=alpha),bev=0)     # top at z=0 when location.z=-1
def level(o,z,t=0): o.location.z=z-1+.015*sin(t*3)
def pine(loc,k=1,m=None):
    e=empty(loc); g=m or mat('tree',(.12,.36,.27),.9,bump=.6,scale=12); cyl((0,0,.3*k),.12*k,.7*k,dwood,e)
    for z,r in((.85,.8),(1.45,.62),(2.0,.42)): cyl((0,0,z*k),r*k,.85*k,g,e,r2=.03*k,bev=0)
    return e
def make_car():
    c=empty(); m=mat('carm',(.95,.72,.12),.3); g=mat('glass',(.25,.42,.55),.05,alpha=.45,bump=0); box((0,0,.42),(2.6,1.2,.5),m,c,bev=.16); roof=box((-.1,0,1.22),(1.35,1.08,.09),m,c,bev=.04)
    for x,y in((-.75,-.5),(.55,-.5),(-.75,.5),(.55,.5)): cyl((x,y,.93),.045,.56,m,c,bev=0)
    for x in(-.8,.8):
        for y in(-.58,.58): cyl((x,y,.2),.26,.2,dark,c,rot=(pi/2,0,0)); cyl((x,y*1.17,.2),.12,.05,trim,c,rot=(pi/2,0,0))
    for y in(-.4,.4): ball((-1.31,y,.5),(.05,.13,.11),mat('lamp',(1,.95,.7),.3,emit=4,bump=0),c); ball((1.31,y,.5),(.04,.12,.09),mat('tail',(.9,.1,.08),.3,emit=1.5,bump=0),c)
    box((-1.36,0,.28),(.08,1.1,.12),steel,c); return c
def pose_flat(o,z,yaw=0): o.location.z=z; o.rotation_euler=(-pi/2,0,yaw)       # on the back, face up
TM={}
def cue(n,i,f=0): q=TM[n][i]; return q[1]+f*(q[2]-q[1])
r=S.render; r.engine='CYCLES'; cy=S.cycles; cy.device='CPU'; cy.use_denoising=True; cy.denoising_quality='FAST'; cy.denoising_prefilter='FAST'
cy.use_light_tree=False; cy.max_bounces=4; cy.diffuse_bounces=2; cy.glossy_bounces=1; cy.transmission_bounces=2; cy.transparent_max_bounces=6; cy.caustics_reflective=False; cy.caustics_refractive=False; cy.sample_clamp_indirect=3
r.use_persistent_data=True; r.resolution_x=540; r.resolution_y=960; r.image_settings.file_format='PNG'; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=.35
ALL=[]
def reset():
    """hide every prop registered in ALL, put characters back to neutral"""
    show(you.root,1); show(kev.root,1)
    for o in ALL: show(o,0)
    you.root.scale=kev.root.scale=(1,1,1); you.legs.rotation_euler=(0,0,0); you.root.rotation_mode='XYZ'
def run(g):
    OUT=os.environ['OUT']; tim=[(n,d) for n,d,_ in json.load(open(OUT+'/timing.json'))]; shots={k[2:]:v for k,v in g.items() if k.startswith('s_')}; mode=sys.argv[1]; names=sys.argv[2:]
    if HQ:
        from polish import Polish
        me=sys.modules[__name__]; P=Polish({**g,'you':you,'kev':kev},FPS,me); W_=int(os.environ.get('RW','810')); r.resolution_x=W_; r.resolution_y=W_*16//9; cy.samples=int(os.environ.get('SPP','6')); a,b=map(int,os.environ.get('SHARD','0/1').split('/')); D_=os.environ.get('FD','h')
        for n,d in tim:
            N0=round(d*FPS)+1; N=N0+(round(1.3*FPS)+1 if n==tim[-1][0] and os.environ.get('TAILF','1')=='1' else 0); os.makedirs(f'{OUT}/{D_}/{n}',exist_ok=True); todo=[f for f in range(N) if (f//6)%b==a and not os.path.exists(f'{OUT}/{D_}/{n}/{f:04d}.png')]
            if names and n not in names: continue
            if mode=='hqstill': todo=[int(float(x)*(N-1)) for x in os.environ['FR'].split(',')]
            if not todo: continue
            P.prep(lambda t,T,_s=shots[n],_T=N0/FPS:_s(t,_T),N,reset)
            for f in todo: reset(); shots[n](f/FPS,N0/FPS); P.apply(f); r.filepath=f'{OUT}/{D_}/{n}/{f:04d}.png'; bpy.ops.render.render(write_still=True)
            print('SHOT',n,flush=True)
        return
    if mode=='still':
        cy.samples=8; r.resolution_percentage=int(os.environ.get('PCT','40'))
        for spec in names:
            n,_,fr=spec.partition(':'); T=dict(tim)[n]+.12
            for q in (fr or '.5').split(','): reset(); shots[n](float(q)*T,T); r.filepath=f'{OUT}/st_{[x[0] for x in tim].index(n):02d}_{n}_{q}.png'; bpy.ops.render.render(write_still=True)
        return
    cy.samples=int(os.environ.get('SPP','6')); a,b=map(int,os.environ.get('SHARD','0/1').split('/'))
    for n,d in tim:
        N=round((d+.12)*FPS); os.makedirs(f'{OUT}/f/{n}',exist_ok=True)
        for f in range(N):
            p=f'{OUT}/f/{n}/{f:04d}.png'
            if (f//4)%b!=a or os.path.exists(p) or (names and n not in names): continue
            reset(); shots[n](f/FPS,N/FPS); r.filepath=p; bpy.ops.render.render(write_still=True)
        print('SHOT',n,flush=True)
def load():
    for n,_,q in json.load(open(os.environ['OUT']+'/timing.json')): TM[n]=q
load()
