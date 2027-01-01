# qq.sh : draws every episode number listed in q.txt, in order, for ever
cd ~/work; while [ ! -f ep27/rendered_hq ]; do sleep 5; done; i=1
while true; do n=$(sed -n ${i}p q.txt); [ -z "$n" ] && { sleep 5; continue; }; [ "$n" = STOP ] && exit; bash r.sh $n; i=$((i+1)); done
