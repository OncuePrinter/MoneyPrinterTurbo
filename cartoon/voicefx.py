"""Clean voice chain and mastering. No saturation anywhere on the voice."""
import numpy as np,subprocess,re
from scipy.signal import butter,sosfilt,sosfiltfilt,lfilter
def peq(x,sr,f,g,q=.8,kind='peak'):
    A=10**(g/40); w=2*np.pi*f/sr; c,s=np.cos(w),np.sin(w); al=s/(2*q)
    if kind=='peak': b=[1+al*A,-2*c,1-al*A]; a=[1+al/A,-2*c,1-al/A]
    else: k=2*np.sqrt(A)*al; b=[A*((A+1)+(A-1)*c+k),-2*A*((A-1)+(A+1)*c),A*((A+1)+(A-1)*c-k)]; a=[(A+1)-(A-1)*c+k,2*((A-1)-(A+1)*c),(A+1)-(A-1)*c-k]
    return lfilter(np.array(b)/a[0],np.array(a)/a[0],x)
def env(x,sr,w=.03): return np.sqrt(np.maximum(sosfiltfilt(butter(1,1/w/2,fs=sr,output='sos'),x**2),1e-12))
def voice(x,sr):
    x=sosfilt(butter(2,85,'high',fs=sr,output='sos'),x); x=peq(x,sr,300,-3,.9); x=peq(x,sr,3200,4,.7); x=peq(x,sr,7000,5,.7,'shelf')
    r=np.sqrt((x[abs(x)>.01]**2).mean()); x=x*.12/r; e=20*np.log10(env(x,sr)); g=-np.maximum(0,e+17)*.5; return x*10**(g/20)          # gentle 2:1
def limit(x,sr,c=.84):
    from scipy.ndimage import minimum_filter1d,uniform_filter1d
    w=int(.006*sr); g=np.minimum(1,c/np.maximum(abs(x),1e-9)); return x*uniform_filter1d(minimum_filter1d(g,2*w+1),w)
def lufs(p): return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run(['ffmpeg','-hide_banner','-i',p,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1])
