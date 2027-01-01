"""Tiny toy-world kit: materials, props and characters for Blender (bpy)."""
import bpy, math, random
from mathutils import Vector
D=bpy.data; C=bpy.context
MATS={}
def mat(name,col,rough=.6,emit=0,bump=.15,trans=0,alpha=1,scale=9,sss=0,metal=0):
    if name in MATS: return MATS[name]
    m=D.materials.new(name); m.use_nodes=True; n=m.node_tree; b=n.nodes['Principled BSDF']
    c=(*[((x/12.92) if x<=.04045 else ((x+.055)/1.055)**2.4) for x in col],1)
    b.inputs['Base Color'].default_value=c; b.inputs['Roughness'].default_value=rough
    b.inputs['Metallic'].default_value=metal
    b.inputs['Transmission Weight'].default_value=trans; b.inputs['Alpha'].default_value=alpha
    if sss: b.inputs['Subsurface Weight'].default_value=sss; b.inputs['Subsurface Scale'].default_value=.1
    if emit: b.inputs['Emission Color'].default_value=c; b.inputs['Emission Strength'].default_value=emit
    if bump:
        t=n.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=scale; t.inputs['Detail'].default_value=3
        p=n.nodes.new('ShaderNodeBump'); p.inputs['Strength'].default_value=bump; p.inputs['Distance'].default_value=.05
        n.links.new(t.outputs['Fac'],p.inputs['Height']); n.links.new(p.outputs['Normal'],b.inputs['Normal'])
    MATS[name]=m; return m
def _fin(o,m,parent,smooth=True):
    if m: o.data.materials.append(m)
    if smooth:
        for p in o.data.polygons: p.use_smooth=True
    if parent: o.parent=parent
    return o
def empty(loc=(0,0,0),parent=None,name='e'):
    o=D.objects.new(name,None); C.scene.collection.objects.link(o); o.location=loc; o.parent=parent; return o
def ball(loc,s,m,parent=None,rot=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=28,ring_count=16,location=loc,rotation=rot)
    o=C.object; o.scale=s if hasattr(s,'__len__') else (s,)*3; return _fin(o,m,parent)
def box(loc,size,m,parent=None,rot=(0,0,0),bev=.04):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=rot); o=C.object; o.scale=size
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if bev:
        b=o.modifiers.new('b','BEVEL'); b.width=min(bev,min(size)*.45); b.segments=3
    return _fin(o,m,parent,smooth=False)
def cyl(loc,r,h,m,parent=None,rot=(0,0,0),r2=None,bev=.03,v=28):
    if r2 is None: bpy.ops.mesh.primitive_cylinder_add(vertices=v,radius=r,depth=h,location=loc,rotation=rot)
    else: bpy.ops.mesh.primitive_cone_add(vertices=v,radius1=r,radius2=r2,depth=h,location=loc,rotation=rot)
    o=C.object
    if bev:
        b=o.modifiers.new('b','BEVEL'); b.width=min(bev,h*.4); b.segments=2; b.limit_method='ANGLE'
    _fin(o,m,parent,smooth=True)
    return o
def torus(loc,R,r,m,parent=None,rot=(0,0,0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,location=loc,rotation=rot,major_segments=32,minor_segments=12)
    return _fin(C.object,m,parent)
def poly(verts,faces,m,parent=None,solid=0):
    me=D.meshes.new('p'); me.from_pydata(verts,[],faces); o=D.objects.new('p',me); C.scene.collection.objects.link(o)
    if solid: s=o.modifiers.new('s','SOLIDIFY'); s.thickness=solid
    return _fin(o,m,parent,smooth=False)

class Hero:
    """'You': puffer jacket, bobble hat, scarf over the mouth so no lip-sync is needed. Faces -Y."""
    def __init__(s,loc,rz=0,size=1):
        jac=mat('jacket',(.98,.70,.13),.45); hat=mat('hat',(.08,.50,.52),.9,bump=.5,scale=30)
        sc=mat('scarf',(.88,.20,.17),.9,bump=.5,scale=30); skin=mat('skin',(.85,.60,.44),.5,bump=.05,sss=.15)
        pant=mat('pants',(.20,.25,.42),.8); boot=mat('boot',(.30,.18,.12),.5); blk=mat('eye',(.03,.03,.04),.08,bump=0)
        wht=mat('glint',(1,1,1),.2,emit=1.5,bump=0); brow=mat('brow',(.20,.11,.07),.8)
        s.root=empty(loc); s.root.rotation_euler.z=rz; s.root.scale=(size,)*3
        s.body=empty((0,0,.32),s.root)
        s.legs=empty((0,0,0),s.root)
        for x in(-.14,.14):
            cyl((x,0,.22),.11,.3,pant,s.legs); ball((x,-.05,.08),(.14,.19,.10),boot,s.legs)
        for i,(z,r) in enumerate([(.10,.30),(.26,.33),(.42,.31),(.56,.25)]): ball((0,0,z),(r,r*.86,.13),jac,s.body)
        s.head=empty((0,0,.70),s.body)
        ball((0,0,.22),(.33,.31,.31),skin,s.head)
        torus((0,0,.0),.21,.10,sc,s.head); box((.17,-.24,-.16),(.15,.07,.32),sc,s.head,rot=(.12,0,.2))
        ball((0,-.05,.06),(.285,.27,.12),sc,s.head)
        h=ball((0,.02,.33),(.355,.335,.27),hat,s.head); torus((0,.01,.33),.30,.075,hat,s.head,rot=(-.12,0,0))
        ball((0,.03,.66),.115,mat('pom',(.96,.93,.86),1,bump=.8,scale=25),s.head)
        ball((0,-.325,.19),(.05,.05,.042),skin,s.head)
        s.eyes=[];s.brows=[]
        for x in(-.125,.125):
            e=empty((x,-.285,.225),s.head); ball((0,0,0),(.05,.035,.068),blk,e); ball((-.015,-.032,.025),.015,wht,e); s.eyes.append(e)
            s.brows.append(box((x,-.325,.325),(.12,.035,.028),brow,s.head,bev=.012))
        s.arms=[]
        for sx in(-1,1):
            a=empty((sx*.27,0,.52),s.body)
            for i in range(3): ball((0,0,-.05-.12*i),(.12,.12,.09),jac,a)
            ball((0,0,-.42),(.10,.10,.11),sc,a); s.arms.append(a)
        s.pose()
    def pose(s,la=(0,0),ra=(0,0),head=(0,0,0),brow=0,blink=0,hop=0,lean=0,wide=1,squash=0,sit=0):
        """la/ra = (raise forward, raise sideways) in radians; brow >0 worried, <0 cross."""
        s.arms[0].rotation_euler=(-la[0],.25+la[1],0); s.arms[1].rotation_euler=(-ra[0],-.25-ra[1],0)
        s.head.rotation_euler=head; s.body.rotation_euler=(lean,0,0); s.body.location.z=.32-.2*sit; s.legs.scale=(1,1+.6*sit,1-.6*sit)
        s.root.location.z=getattr(s,'z0',s.root.location.z); s.z0=s.root.location.z; s.root.location.z=s.z0+hop
        s.body.scale=(1+squash*.5,1+squash*.5,1-squash)
        for e in s.eyes: e.scale=(wide,1,(.1 if blink else wide))
        for b,k in zip(s.brows,(-1,1)): b.rotation_euler.y=k*brow; b.location.z=.325+abs(brow)*.05+(wide-1)*.12

class Hen:
    def __init__(s,loc,rz=0,size=1):
        w=mat('hen',(.96,.92,.84),.9,bump=.6,scale=16); red=mat('comb',(.86,.12,.12),.5); org=mat('beak',(.98,.58,.10),.4); blk=mat('eye',(0,0,0))
        s.root=empty(loc); s.root.rotation_euler.z=rz; s.root.scale=(size,)*3; s.z0=loc[2]
        s.legs=[]
        for x in(-.08,.08):
            e=empty((x,0,.20),s.root); cyl((0,0,-.11),.018,.19,org,e,bev=0); ball((0,-.04,-.185),(.05,.08,.018),org,e); s.legs.append(e)
        s.body=empty((0,0,.18),s.root)
        ball((0,.02,.17),(.23,.28,.21),w,s.body); 
        for i,x in enumerate((-.06,0,.06)): ball((x,.27,.30),(.05,.09,.15),w,s.body,rot=(-.5,x*3,0))
        s.head=empty((0,-.14,.30),s.body); ball((0,0,.12),(.135,.13,.17),w,s.head)
        cyl((0,-.16,.12),.05,.12,org,s.head,rot=(math.pi/2,0,0),r2=.004,bev=0); ball((0,-.13,.035),(.03,.03,.055),red,s.head)
        for y,z,r in((-.06,.29,.042),(.0,.315,.052),(.065,.29,.042)): ball((0,y,z),(.03,r,r*1.25),red,s.head)
        s.eyes=[ball((x,-.085,.165),(.025,.022,.032),blk,s.head) for x in(-.085,.085)]
        s.wings=[]
        for sx in(-1,1):
            e=empty((sx*.2,-.02,.26),s.body); ball((sx*.02,.06,-.10),(.05,.17,.13),w,e); s.wings.append(e)
    def pose(s,head=(0,0,0),flap=0,hop=0,peck=0,wide=1,run=None,step=.8):
        for l,k in zip(s.legs,(1,-1)): l.rotation_euler.x=0 if run is None else step*math.sin(run)*k
        s.root.location.z=s.z0+hop; s.head.rotation_euler=(head[0]+peck,head[1],head[2]); s.body.rotation_euler.x=peck*.35
        s.wings[0].rotation_euler.y=flap; s.wings[1].rotation_euler.y=-flap
        for e in s.eyes: e.scale=(.025*wide,.022,.032*wide)
