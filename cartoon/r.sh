# r.sh N.. : full render one after another (two processes each), resumes
cd ~/work; unset FD OUT SPP RW; export TAILF=1
for n in $*; do rm -f ep$n/rendered_hq; for k in 0 1; do HQ=1 FPS=24 RW=810 SPP=6 SHARD=$k/2 OUT=$PWD/ep$n/out v/bin/python ep$n/ep$n.py render > ep$n/out/log/h$k 2>&1 & done; wait; touch ep$n/rendered_hq; done
