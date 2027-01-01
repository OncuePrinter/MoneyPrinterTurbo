"""Real recorded sounds (CC0). smp(name,i,d,rate): slice number i of a recording, peak 1, short fades, at 48 kHz. loop(name,d,start)"""
import soundfile as sf,numpy as np,os,sys; from scipy.signal import resample_poly,butter,sosfilt; from functools import lru_cache
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','snd'); sys.path.insert(0,D); from ev import events
@lru_cache(None)
def _l(n): x,r=sf.read(f'{D}/wav/{n}.wav'); return x,r,events(x,r)
def _rs(x,r,rate): u=int(round(48000/rate/100)); v=int(round(r/100)); return resample_poly(x,u,v)
def fade(x,a=.004,b=.05): a,b=int(a*48000),int(min(b*48000,len(x)//2)); x=x.copy(); x[:a]*=np.linspace(0,1,a); x[-b:]*=np.linspace(1,0,b); return x
def smp(n,i=0,d=None,rate=1,pre=.015,tail=.12):
    x,r,E=_l(n); big=[e for e in E if e[2]>.35*max(q[2] for q in E)] or E; a,b,_=big[i%len(big)]; x=x[max(0,int((a-pre)*r)):int((b+tail if d is None else a+d*rate)*r)]; y=_rs(x,r,rate); return fade(y/(abs(y).max()+1e-9))
def loop(n,d,start=0,rate=1,lo=None,hi=None):
    x,r,_=_l(n); x=x[int(start*r):]; y=_rs(x[:int((d*rate+1)*r)],r,rate)
    while len(y)<d*48000: y=np.concatenate([y,y])
    y=y[:int(d*48000)]
    if lo or hi: y=sosfilt(butter(2,[lo or 30,hi or 16000],'band',fs=48000,output='sos'),y)
    return fade(y/(np.sqrt((y**2).mean())*4+1e-9),.1,.2)
