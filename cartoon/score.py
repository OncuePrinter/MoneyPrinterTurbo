"""Played cartoon score (FluidR3 soundfont). make(path,total,happy,drops,seed,end) -> wav. A = sneaky chase in minor, B = bright major."""
import pretty_midi as pm,subprocess,random,os
SF='/usr/share/sounds/sf2/FluidR3_GM.sf2'
MINOR=[[(0,9),(.75,12),(1,16),(1.5,15),(2,16),(3,12)],[(0,9),(.5,11),(1,12),(1.5,9),(2,8),(2.5,11),(3,4)],[(0,14),(.75,12),(1,11),(1.5,12),(2,14),(3,17)],[(0,16),(.5,15),(1,16),(1.5,12),(2,9),(3,9)],[(0,4),(.5,8),(1,11),(1.5,14),(2,12),(2.5,11),(3,9)],[(0,21),(.5,19),(1,17),(1.5,16),(2,14),(2.5,12),(3,11)]]
MAJOR=[[(0,7),(.5,7),(1,9),(1.5,7),(2,12),(3,11)],[(0,12),(.5,14),(1,16),(2,12),(3,7)],[(0,16),(.5,14),(1,12),(1.5,14),(2,16),(2.5,19),(3,16)],[(0,17),(.5,16),(1,14),(1.5,12),(2,11),(3,12)]]
CHm=[(9,0),(9,0),(2,0),(4,1),(9,0),(5,1),(2,0),(4,1)]; CHM=[(0,1),(9,0),(5,1),(7,1)]
def make(path,total,happy,drops=(),seed=1,end=None):
    R=random.Random(seed); end=end or total-1.3; bars=max(1,round(happy/(240/126))); bar=happy/bars; b=bar/4; key=48+R.choice((-2,0,1,3)); M=pm.PrettyMIDI(initial_tempo=240/bar)
    I={n:pm.Instrument(p) for n,p in dict(pizz=45,bass=32,bsn=70,cl=71,trem=44,glock=9,uke=24,marim=12,brass=61,tuba=58,flute=73).items()}; D=pm.Instrument(0,is_drum=True)
    off=lambda t:any(a-.02<=t<z-.02 for a,z in drops)
    def N(i,t,p,d,v):
        if t<total and not off(t): (D if i=='d' else I[i]).notes.append(pm.Note(int(max(1,min(127,v+R.randint(-6,6)))),int(p),max(0,t+R.uniform(-.006,.006)),t+d))
    nb=int(total/bar)+1; pm_=R.sample(MINOR,4); pM=R.sample(MAJOR,4)
    for k in range(nb):
        T=k*bar
        if T>=end-.05: break
        if T<happy-.05:
            r,mj=CHm[k%8]; up=1 if k>=bars*.6 and bars>6 else 0; K=key+up; ch=[r,r+(4 if mj else 3),r+7]; heat=min(1,.45+.6*k/max(1,bars))
            for j,o in enumerate((0,7,0,7)): N('bass',T+j*b,K-12+(r+o if r+o<16 else r+o-12),b*.5,92); N('pizz',T+j*b,K+(r+o)%12,b*.4,82)
            for j in range(4): [N('pizz',T+(j+.5)*b,K+12+c%12,b*.3,62+18*heat) for c in ch]
            [N('trem',T,K+c%12+12,bar*.97,34+26*heat) for c in ch]; ins='bsn' if k%4<2 else 'cl'
            for o,p in pm_[k%4]: 
                if T+o*b<happy-.05: N(ins,T+o*b,K+p+(0 if ins=='bsn' else 12),b*.34,90); N('marim',T+o*b,K+p+12,b*.3,58)
            for j in range(4):
                N('d',T+j*b,42,.1,40); N('d',T+(j+.5)*b,70,.1,52)
                if j%2==0: N('d',T+j*b,36,.2,88*heat+12); N('d',T+j*b,41,.2,70*heat)
                else: N('d',T+j*b,37,.1,66)
            if k%4==3: [N('d',T+(3+j/4)*b,(50,48,47,43)[j],.1,70+8*j) for j in range(4)]
        else:
            q=k-bars; r,mj=CHM[q%4]; ch=[r,r+(4 if mj else 3),r+7]; K=key+3
            for j,o in enumerate((0,7,0,7)): N('bass',T+j*b,K-12+r+(o if r<8 else o-12),b*.55,96)
            for j in range(8): [N('uke',T+(j+.06*i)*b/2,K+12+c%12,b*.35,64+(18 if j%2 else 0)) for i,c in enumerate(ch)]
            for o,p in pM[q%4]: N('glock',T+o*b,K+12+p,b*.6,74); N('flute',T+o*b,K+12+p,b*.42,70); N('pizz',T+o*b,K+p,b*.4,70)
            for j in range(4): N('d',T+j*b,36 if j%2==0 else 39,.2,84); N('d',T+(j+.5)*b,70,.1,56); N('d',T+j*b,42,.1,44)
    K=key+3 if end>=happy else key
    for i,(o,p) in enumerate(((0,7),(.14,7),(.28,7),(.46,12))): 
        for c in((0,4,7) if i==3 else (0,-5,4)): N('brass',end+o,K+12+c+(0 if i<3 else 0),.13 if i<3 else .6,96); 
        N('tuba',end+o,K-12+(7-12 if i<3 else 0)+(0),.13 if i<3 else .5,98); N('d',end+o,38 if i<3 else 49,.2,74 if i<3 else 92)
    N('glock',end+.46,K+36,.8,80); M.instruments+=[*I.values(),D]; m=path+'.mid'; M.write(m)
    subprocess.run(['fluidsynth','-ni','-q','-g','.5','-r','48000','-R','1','-C','0','-o','synth.reverb.level=.35','-F',path,SF,m],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); return path
if __name__=='__main__': import sys; make(sys.argv[1],22,16,[(9,10)],1,20.7)
