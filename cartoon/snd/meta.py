import io,requests,pyarrow.parquet as pq,pandas as pd,concurrent.futures as cf,sys
U="https://huggingface.co/datasets/benjamin-paine/freesound-laion-640k/resolve/main/data/test-%05d-of-00123.parquet"
class H(io.RawIOBase):
    """seekable http file"""
    def __init__(s,u): s.S=requests.Session(); r=s.S.get(u,headers={'Range':'bytes=0-0'},timeout=60); s.u=r.url; s.n=int(r.headers['Content-Range'].split('/')[1]); s.p=0
    def seekable(s): return True
    def readable(s): return True
    def tell(s): return s.p
    def seek(s,o,w=0): s.p=o if w==0 else s.p+o if w==1 else s.n+o; return s.p
    def read(s,k=-1):
        if k<0: k=s.n-s.p
        if k==0: return b''
        r=s.S.get(s.u,headers={'Range':f'bytes={s.p}-{min(s.n,s.p+k)-1}'},timeout=120); s.p+=len(r.content); return r.content
    def readinto(s,b): d=s.read(len(b)); b[:len(d)]=d; return len(d)
def one(i):
    for k in range(3):
        try:
            f=pq.ParquetFile(H(U%i),pre_buffer=False); d=f.read(columns=['title','tags','freesound_id','license','username']).to_pandas(); d['f']=i; d['r']=range(len(d)); rg=[f.metadata.row_group(g).num_rows for g in range(f.num_row_groups)]; d['rg']=rg[0]; return d[d.license==0]
        except Exception as e: err=e
    print(i,repr(err)[:150]); return None
if __name__=='__main__':
    print(one(0).iloc[:3]); 
    with cf.ThreadPoolExecutor(12) as P: L=[x for x in P.map(one,range(123)) if x is not None]
    d=pd.concat(L); d.to_parquet('meta.pq'); print(len(d))
