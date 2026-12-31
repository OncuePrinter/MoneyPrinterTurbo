"""Channel picture and banner. usage: art.py avatar|banner [scale%]"""
import sys,os,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy; bpy.ops.wm.read_factory_settings(use_empty=True)
from kit import *
S=C.scene; mode=sys.argv[1]; pi=math.pi
w=D.worlds.new('w'); S.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=(1,.93,.85,1); b.inputs[1].default_value=.45
def area(loc,e,size,col,look):
    l=D.lights.new('l','AREA'); l.energy=e; l.size=size; l.color=col; o=D.objects.new('l',l); S.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
def cam(p,look,lens):
    c=D.objects.new('c',D.cameras.new('c')); S.collection.objects.link(c); S.camera=c; c.location=p; c.data.lens=lens; c.rotation_euler=(Vector(look)-Vector(p)).to_track_quat('-Z','Y').to_euler()
red=mat('scarf',(.88,.20,.17),.9,bump=.5,scale=30)
def kevin(loc,rz,size,panic=1):
    k=Hen(loc,rz,size); k.pose(wide=1.75 if panic else 1.2,flap=1.25 if panic else 0,head=(-.1,0,0))
    torus((0,0,-.0),.115,.045,red,k.head); box((.09,-.13,-.09),(.06,.035,.15),red,k.head,rot=(.1,0,.15),bev=.012)
    for x in(-.085,.085): ball((x-.012,-.128,.185),.011,mat('glint',(1,1,1),.2,emit=1.5,bump=0),k.head)
    return k
r=S.render
if mode=='avatar':
    bg=mat('bgo',(.98,.62,.14),.9,bump=0); box((0,3,0),(20,.1,20),bg,bev=0)
    kevin((0,0,0),.18,1); area((-3,-4,4),260,3,(1,.95,.88),(0,0,.4)); area((3,-3,1.5),70,2,(.7,.85,1),(0,0,.4)); cam((0,-3.6,.66),(0,0,.475),150)
    r.resolution_x=r.resolution_y=800
else:
    gd=mat('gd',(.10,.46,.50),.9,bump=.05); box((0,0,-.05),(40,30,.1),gd,bev=0); box((0,7,5),(40,.1,20),mat('sky',(.09,.40,.46),.9,bump=0),bev=0)
    grn=mat('tree',(.12,.36,.27),.9,bump=.6,scale=12); snow=mat('snow',(.93,.95,1),.7,bump=.5,scale=3); dw=mat('dw',(.32,.19,.12),.6)
    for x,y,k in((-5.6,2.2,1.5),(-4.6,3.4,1.9),(-6.9,3.2,2.0)):
        cyl((x,y,.2*k),.12*k,.5*k,dw)
        for z,q in((.75,.75),(1.3,.6),(1.8,.42)): cyl((x,y,z*k),q*k,.8*k,grn,r2=.04*k,bev=0); cyl((x,y,(z+.17)*k),q*.62*k,.42*k,snow,r2=.03*k,bev=0)
    cg=mat('cactus',(.25,.58,.30),.7,bump=.4,scale=20)
    for x,y,k in((5.3,2.0,1.3),(6.8,3.2,1.8)):
        for (dx,z0,z1,q) in((0,0,1.6,.22),(-.5,.7,1.25,.14),(.5,.5,1.1,.14)):
            cyl((x+dx*k,y,(z0+z1)/2*k),q*k,(z1-z0)*k,cg); ball((x+dx*k,y,z1*k),q*k,cg)
        for dx,z in((-.28,.7),(.28,.5)): cyl((x+dx*k,y,z*k),.12*k,.5*k,cg,rot=(0,pi/2,0))
    for i,(dx,q,c) in enumerate(((0,.34,(1,.35,.08)),(.03,.22,(1,.75,.2)))): ball((3.3+dx,-.35-i*.18,.42-i*.1),(q,.2,q*1.6),mat(f'fire{i}',c,.6,emit=3,bump=0))
    for a in(.5,-.5): cyl((3.3,-.3,.09),.08,.95,dw,rot=(0,pi/2,a))
    h=Hero((.75,.4,0),.25,.93); h.pose(ra=(0,.1),la=(0,2.1),head=(0,.05,.2))
    kevin((1.95,-.3,0),-.1,1.6); area((-5,-7,8),1500,6,(1,.94,.86),(0,0,.6)); area((7,-5,4),350,4,(.75,.88,1),(1,0,.6)); cam((0,-13,2.1),(0,0,.95),50)
    r.resolution_x=2048; r.resolution_y=1152
r.resolution_percentage=int(sys.argv[2]) if len(sys.argv)>2 else 100
r.engine='CYCLES'; S.cycles.samples=16 if r.resolution_percentage<100 else 40; S.cycles.use_denoising=True; S.cycles.max_bounces=5
S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=.35
r.filepath=os.path.expanduser(f'~/work/out/art_{mode}.png'); bpy.ops.render.render(write_still=True)
