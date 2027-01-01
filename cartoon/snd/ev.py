import soundfile as sf,numpy as np,glob,os,json,sys
def events(x,sr,gate=.12,hold=.18):
    h=int(.01*sr); e=np.sqrt(np.convolve(x**2,np.ones(h)/h,'same'))[::h]; pk=np.percentile(e,99.5)+1e-9; on=e>gate*pk; L=[];i=0
    while i<len(on):
        if on[i]:
            j=i
            while j+1<len(on) and on[j+1:j+1+int(hold/.01)].any(): j+=1
            L.append((i*.01,(j+1)*.01,float(e[i:j+1].max()))); i=j+1
        else: i+=1
    return L
if __name__=='__main__':
    R={}
    for p in sorted(glob.glob(os.path.dirname(os.path.abspath(__file__))+'/wav/*.wav')):
        n=os.path.basename(p)[:-4]
        if len(sys.argv)>1 and n not in sys.argv[1:]: continue
        x,sr=sf.read(p); E=events(x,sr); X=np.abs(np.fft.rfft(x[:sr*20])); f=np.fft.rfftfreq(min(len(x),sr*20),1/sr); c=(X*f).sum()/X.sum(); print(f'{n:10s} {len(x)/sr:5.1f}s cen{c:5.0f}',' '.join(f'{a:.2f}-{b:.2f}:{m:.2f}' for a,b,m in E[:9]),len(E))
