# st.sh N frac,frac.. scene.. : quick stills (two processes), sheet in /tmp/q.png
cd ~/work; N=$1; FR=$2; shift 2; rm -rf ep$N/out/tst; unset FD OUT SPP RW; L=($*); h=$(( (${#L[@]}+1)/2 ))
go(){ HQ=1 FPS=24 RW=270 SPP=3 FD=tst FR=$FR TAILF=1 OUT=$PWD/ep$N/out v/bin/python ep$N/ep$N.py hqstill $* > /tmp/st_$1.log 2>&1 || tail -4 /tmp/st_$1.log; }
go ${L[@]:0:$h} & [ ${#L[@]} -gt 1 ] && go ${L[@]:$h} & wait
v/bin/python - $N $* <<'P'
from PIL import Image
import glob,sys
n,N=sys.argv[1],sys.argv[2:]; c=max(len(glob.glob(f'/root/work/ep{n}/out/tst/{s}/*.png')) for s in N); k=max(1,8//c); R=-(-len(N)//k); W=Image.new('RGB',(224*c*k,394*R),'white')
for j,s in enumerate(N):
    for i,p in enumerate(sorted(glob.glob(f'/root/work/ep{n}/out/tst/{s}/*.png'))): W.paste(Image.open(p).convert('RGB').resize((220,390)),(224*(i+c*(j%k)),394*(j//k)))
W.save('/tmp/q.png')
P
