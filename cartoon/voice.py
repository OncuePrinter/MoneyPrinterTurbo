import os,sherpa_onnx,json,sys,numpy as np,soundfile as sf,glob
k=glob.glob('kok/*/')[0]; sid=int(sys.argv[1]) if len(sys.argv)>1 else 6
c=sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(kokoro=sherpa_onnx.OfflineTtsKokoroModelConfig(model=k+'model.onnx',voices=k+'voices.bin',tokens=k+'tokens.txt',data_dir=k+'espeak-ng-data'),num_threads=4))
t=sherpa_onnx.OfflineTts(c); tot=0; info=[]
import re
for name,line in json.load(open(os.environ.get('SCRIPT','script.json'))):
    parts=[p for p in re.split(r'(?<=[.!?])\s+',line)]; segs=[]; buf=[];pos=0
    for p in parts:
        a=t.generate(p,sid=sid,speed=1.12); x=np.array(a.samples); sr=a.sample_rate
        nz=np.where(abs(x)>0.01)[0]; x=x[max(0,nz[0]-400):nz[-1]+1200]
        segs.append([p,pos/sr,(pos+len(x))/sr]); gap=np.zeros(int(sr*0.13)); buf+=[x,gap]; pos+=len(x)+len(gap)
    x=np.concatenate(buf); sf.write(f'out/v_{name}.wav',x,sr); info.append([name,len(x)/sr,segs]); tot+=len(x)/sr
json.dump(info,open('out/timing.json','w'),indent=1)
for n,d,s in info: print(n,round(d,2),[(q[0][:18],round(q[1],2)) for q in s])
print(tot)
