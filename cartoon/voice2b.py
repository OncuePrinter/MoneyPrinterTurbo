"""Step 2 (main venv): pick the best take by speech recognition, find sentence starts, trim pauses, write voice.json."""
import os,re,json,glob,difflib,numpy as np,soundfile as sf,sherpa_onnx
from scipy.signal import resample_poly
O=os.environ['OUT']+'/'; d=glob.glob(os.path.expanduser('~/work/wh/*/'))[0]; g=lambda p:glob.glob(d+p)[0]
r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=g('*encoder.int8.onnx'),decoder=g('*decoder.int8.onnx'),tokens=g('*tokens.txt'),num_threads=4)
NUM={'20':'twenty','100':'a hundred dollars','40':'forty','12':'twelve','25':'twenty five','23':'twenty three','6':'six'}
def norm(t): 
    t=re.sub(r'\$(\d+)',lambda m:{'100':'a hundred dollars','23':'twenty three dollars'}.get(m[1],m[1]),t.lower()); return re.sub(r'[^a-z ]','',re.sub(r'\d+',lambda m:NUM.get(m[0],m[0]),t).replace('-',' ')).split()
def lively(x,sr):
    y=resample_poly(x,12000,sr); F=[]
    for i in range(0,len(y)-600,180):
        w=y[i:i+600]*np.hanning(600)
        if np.sqrt((w**2).mean())<.015: continue
        a=np.correlate(w,w,'full')[599:]; lo,hi=30,150; j=lo+a[lo:hi].argmax()
        if a[j]>.55*a[0]: F.append(12*np.log2(12000/j/100))
    return float(np.percentile(F,92)-np.percentile(F,8)) if len(F)>8 else 0
info=[];tot=0
for name,line in json.load(open(os.environ['SCRIPT'])):
    best=None
    for f in sorted(glob.glob(O+f'take_{name}_*.wav')):
        x,sr=sf.read(f); st=r.create_stream(); st.accept_waveform(16000,np.pad(resample_poly(x,16000,sr),(8000,8000)).astype('float32')); r.decode_stream(st)
        sc=difflib.SequenceMatcher(None,norm(line),norm(st.result.text)).ratio()
        lv=lively(x,sr); key=(min(sc,.96),lv)                             # clear words first, then the most expressive take
        if best is None or key>best[4]: best=(sc,x,sr,st.result.text,key)
    sc,x,sr,txt,key=best; h=sr//100; e=np.sqrt(np.array([(x[i:i+h]**2).mean() for i in range(0,len(x)-h,h)])); q=e<max(e.max()*.035,.004)
    on=np.where(~q)[0]; x=x[on[0]*h:(on[-1]+4)*h]; q=q[on[0]:on[-1]+1]
    sents=re.split(r'(?<=[.!?])\s+',line); runs=[];i=0
    while i<len(q):
        if q[i]:
            j=i
            while j<len(q) and q[j]: j+=1
            if j-i>=3: runs.append((i,j))
            i=j
        else: i+=1
    cm=np.cumsum([len(z)+3 for z in sents]); es=np.convolve(e[on[0]:on[-1]+1],np.ones(3)/3,'same')
    for c_ in cm[:-1]/cm[-1]*len(q):                                  # no real pause near where a sentence should end: use the quietest spot there
        W=max(12,.13*len(q))
        if not any(abs((a+b)/2-c_)<W for a,b in runs): lo,hi=int(max(2,c_-W)),int(min(len(q)-3,c_+W)); j=lo+int(es[lo:hi].argmin()); runs.append((j-1,j+2))
    runs.sort()
    # match sentence ends to pauses, using expected position and pause length
    cum=np.cumsum([len(s)+3 for s in sents]); exp=[c/cum[-1]*len(q) for c in cum[:-1]]; INF=1e9; n=len(exp); m=len(runs); assert m>=n,(name,m,n)
    C=np.full((n+1,m+1),INF); C[0]=0; B={}
    for a in range(1,n+1):
        for b in range(1,m+1):
            mid=sum(runs[b-1])/2; c=C[a-1][b-1]+abs(mid-exp[a-1])/7-min(runs[b-1][1]-runs[b-1][0],24)/4
            C[a][b]=min(C[a][b-1],c); B[a,b]=c<=C[a][b-1]
    cut=[];a,b=n,m
    while a: 
        if B[a,b]: cut.append(runs[b-1]); a-=1
        b-=1
    cut=cut[::-1]; keep=[];pos=0;last=0;segs=[];st0=0
    for i,(u0,u1) in enumerate(runs+[(len(q)+3,len(q)+3)]):
        end=min(u0*h+int(.06*sr),len(x)) ; seg=x[last:end].copy(); z=min(int(.004*sr),len(seg)//2); seg[:z]*=np.linspace(0,1,z); seg[len(seg)-z:]*=np.linspace(1,0,z); keep.append(seg); pos+=end-last
        if u0>len(q): segs.append([sents[len(segs)],st0/sr,pos/sr]); break
        P=int(sr*(.11 if (u0,u1) in cut else .10)); P=min(P,(u1-u0)*h)
        if (u0,u1) in cut: segs.append([sents[len(segs)],st0/sr,pos/sr])
        last=max(end,u1*h-int(.04*sr)); keep.append(np.zeros(max(0,P-int(.10*sr)))); pos+=len(keep[-1])
        if (u0,u1) in cut: st0=pos
    y=np.concatenate(keep); y=y/np.sqrt((y**2).mean())*.1; sf.write(O+f'v2_{name}.wav',y,sr); info.append([name,len(y)/sr,segs]); tot+=len(y)/sr
    print(name,round(key[1],1),round(sc,2),round(len(y)/sr,2),[(z[0][:12],round(z[1],2)) for z in segs],'' if sc>.95 else txt)
json.dump(info,open(O+'voice.json','w'),indent=1); print(round(tot,1))
