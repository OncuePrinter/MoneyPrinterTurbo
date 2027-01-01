"""Motion polish: runs a whole shot first, then gives every character weight (springs, anticipation, breathing, soft parts that follow)."""
import numpy as np, math
from mathutils import Vector
def rigs(g):
    """every character found in the episode: objects with .root, or lists of them"""
    L=[]
    for v in list(g.values()):
        for x in (v if isinstance(v,(list,tuple)) else [v]):
            if hasattr(x,'root') and hasattr(x,'pose') and x not in L: L.append(x)
    return L
def parts(c):
    d=set()
    for v in vars(c).values():
        for o in (v if isinstance(v,(list,tuple)) else [v]):
            if hasattr(o,'rotation_euler'): d.add(o)
    d.discard(c.root); return [c.root]+sorted(d,key=lambda o:o.name)
def spring(X,cut,fps,f,z,ant=0,sub=8):
    """X frames x dims. 2nd-order follow with a little overshoot; ant = pull back slightly before a big move"""
    n=len(X); Y=X.copy(); a=0
    w=2*math.pi*f; h=1/fps/sub
    for a,b in cut:
        x=X[a:b].copy(); m=len(x)
        if m<3: continue
        if ant:
            k=max(1,round(.10*fps)); fut=x[np.minimum(np.arange(m)+k,m-1)]; d=fut-x; x=x-ant*np.where(abs(d)>.25,d,0)
        p=x[0].copy(); v=np.zeros_like(p); out=[p.copy()]
        for i in range(1,m):
            for s in range(sub):
                u=x[i-1]+(x[i]-x[i-1])*(s+1)/sub; v+=h*(w*w*(u-p)-2*z*w*v); p=p+h*v
            out.append(p.copy())
        Y[a:b]=np.array(out)
    return Y
class Polish:
    def __init__(s,g,fps,stage):
        s.fps=fps; s.st=stage; s.R=[(c,parts(c)) for c in rigs(g)]; s.you=stage.you; s.kev=stage.kev
        hd=s.you.head; s.soft=[]
        for o in hd.children:
            if o.type=='MESH' and o.data.materials and o.data.materials[0]:
                n=o.data.materials[0].name
                if n=='pom': s.soft.append((o,Vector(o.location),None,.055,4.2,.28))
                if n=='scarf' and abs(o.location.z+.16)<.02: s.soft.append((o,Vector(o.location),tuple(o.rotation_euler),.10,3.2,.30))
    def prep(s,shot,N,reset):
        st=s.st; T=N/s.fps; rec=[]; cutk=[]
        for f in range(N):
            reset(); st.SEG=None; shot(f/s.fps,T); row=[]
            for c,P in s.R:
                row.append([(tuple(o.location),tuple(o.rotation_euler),tuple(o.scale),o.rotation_mode,o.hide_render) for o in P])
            rec.append(row); cutk.append(st.SEG)
        s.N=N; s.out={}; cams=[0]+[i for i in range(1,N) if cutk[i]!=cutk[i-1]]
        for ci,(c,P) in enumerate(s.R):
            root=np.array([r[ci][0][0] for r in rec]); rr=np.array([r[ci][0][1] for r in rec]); hid=[r[ci][0][4] for r in rec]; md=[r[ci][0][3] for r in rec]
            cs=set(cams)
            for i in range(1,N):
                if hid[i]!=hid[i-1] or md[i]!=md[i-1] or np.abs(root[i]-root[i-1]).max()>.45 or np.abs(rr[i]-rr[i-1]).max()>1.2: cs.add(i)
            cs=sorted(cs)+[N]; cut=list(zip(cs[:-1],cs[1:]))
            for k,o in enumerate(P):
                L,Rt,Sc=(np.array([r[ci][k][j] for r in rec],float) for j in(0,1,2))
                nm=(o is c.root,o is getattr(c,'head',None),o in (getattr(c,'eyes',None) or []),o in (getattr(c,'arms',None) or []) or o in (getattr(c,'wings',None) or []))
                if nm[0]: L=spring(L,cut,s.fps,9,.8); Rt=spring(Rt,cut,s.fps,6,.75) if 'QUATERNION' not in md else Rt
                elif nm[2]: Sc=spring(Sc,cut,s.fps,11,.75); L=spring(L,cut,s.fps,9,.8)
                elif nm[1]: Rt=spring(Rt,cut,s.fps,4.2,.55,.10); L=spring(L,cut,s.fps,8,.7)
                elif nm[3]: Rt=spring(Rt,cut,s.fps,5.0,.50,.14)
                else: Rt=spring(Rt,cut,s.fps,6,.6,.08); L=spring(L,cut,s.fps,7,.65); Sc=spring(Sc,cut,s.fps,6,.5)
                s.out[o]=(L,Rt,Sc)
        # soft parts hang behind the head
        H=s.you.head; W=[]
        for f in range(N): s._set(f,rec); st.C.view_layer.update(); W.append((H.matrix_world.copy(),s.you.root.hide_render))
        s.sf={}
        for o,l0,r0,lim,fr,z in s.soft:
            rest=np.array([m@l0 for m,_ in W]); y=rest.copy(); v=np.zeros(3); p=rest[0].copy(); w=2*math.pi*fr; sub=6; h=1/s.fps/sub
            for f in range(1,N):
                if cutk[f]!=cutk[f-1] or np.abs(rest[f]-rest[f-1]).max()>.35: p=rest[f].copy(); v[:]=0
                else:
                    for q in range(sub): u=rest[f-1]+(rest[f]-rest[f-1])*(q+1)/sub; v+=h*(w*w*(u-p)-2*z*w*v); p=p+h*v
                d=p-rest[f]; n=np.linalg.norm(d); d=d*(lim/n) if n>lim else d; y[f]=d
            y[0]=0; s.sf[o]=[W[f][0].to_3x3().inverted()@Vector(y[f]) for f in range(N)]
    def _set(s,f,rec=None):
        for o,(L,Rt,Sc) in s.out.items():
            o.location=L[f]; o.scale=Sc[f]
            if o.rotation_mode!='QUATERNION': o.rotation_euler=Rt[f]
    def apply(s,f):
        s._set(f); t=f/s.fps
        for c,ph in((s.you,0),(s.kev,1.7)):          # alive even when standing still
            b=math.sin(2*math.pi*.42*t+ph); c.body.scale=(c.body.scale[0]*(1-.006*b),c.body.scale[1]*(1-.006*b),c.body.scale[2]*(1+.014*b))
            h=c.head.rotation_euler; c.head.rotation_euler=(h[0]+.018*math.sin(1.9*t+ph),h[1]+.022*math.sin(1.3*t+2*ph),h[2]+.02*math.sin(1.1*t+ph))
        for o,l0,r0,lim,fr,z in s.soft:
            d=s.sf[o][f]; o.location=l0+d
            if r0: o.rotation_euler=(r0[0]-d.y*2.5,r0[1]+d.x*2.5,r0[2]); o.location=l0+d*.35
