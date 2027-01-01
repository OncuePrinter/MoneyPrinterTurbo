# qhq.sh : works through hq.txt (one epNN:file.py per line), two processes each, resumes
cd ~/work; unset FD; export TAILF=1
i=1; while true; do L=$(sed -n ${i}p hq.txt); [ -z "$L" ] && { sleep 5; continue; }; [ "$L" = STOP ] && exit; E=${L%%:*}; F=${L##*:}
 for k in 0 1; do HQ=1 FPS=24 RW=810 SPP=6 SHARD=$k/2 OUT=$PWD/$E/out v/bin/python $E/$F render > $E/out/log/h$k 2>&1 & done; wait; touch $E/rendered_hq; i=$((i+1)); done
