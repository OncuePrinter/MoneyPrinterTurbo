# cmp.sh N topic : put the finished video together, save it, check sheet + speech
cd ~/work; n=$1; export OUT=$PWD/ep$n/out; unset FD; v/bin/python kit/compose3.py kit/ep${n}_fx4.py $OUT/ep$n.mp4 2>&1 | tail -2; bash deliver.sh $n $2 | grep -v FTPK; v/bin/python asrv.py $n | tail -3; ffmpeg -v error -y -i $OUT/ep$n.mp4 -vf "fps=1,scale=216:-1,tile=8x4" -frames:v 1 /tmp/s$n.png
