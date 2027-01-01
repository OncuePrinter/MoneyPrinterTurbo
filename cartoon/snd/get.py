import sys,os,io,subprocess,pandas as pd,pyarrow.parquet as pq
sys.argv0=sys.argv; from concurrent.futures import ThreadPoolExecutor
src=open('meta.py').read().split('def one')[0].split('with ThreadPool')[0]
exec(src,globals()) if 'class H' in src else None
d=pd.read_parquet('meta.pq'); d=d[~d.freesound_id.duplicated()].set_index('freesound_id'); d.index=d.index.astype(str)
os.makedirs('raw',exist_ok=True); os.makedirs('wav',exist_ok=True)
L=dict(x.split(':') for x in open('want.txt').read().split())
def g(kv):
    n,i=kv
    if os.path.exists(f'wav/{n}.wav'): return
    try:
        m=d.loc[i]; p=pq.ParquetFile(H(U%int(m.f)),pre_buffer=False)
        t=p.read_row_group(int(m.r)//100,columns=['audio']); b=t['audio'][int(m.r)%100].as_py()['bytes']
        open(f'raw/{n}','wb').write(b)
        r=subprocess.run(['ffmpeg','-v','error','-y','-i',f'raw/{n}','-ac','1','-ar','44100','-t','40',f'wav/{n}.wav'],capture_output=True,text=True)
        print('ok',n,m.title,len(b)//1000,'kB',r.stderr[:80],flush=True)
    except Exception as e: print('ERR',n,repr(e)[:150],flush=True)
with ThreadPoolExecutor(4) as ex: list(ex.map(g,L.items()))
print('DONE')
