# fin.sh N : wait up to 9 min for render, then compose and make the check sheet
cd ~/work; E=$(printf %02d $1); export E; timeout ${2:-400} bash -c "while [ ! -f ep$E/rendered ]; do sleep 3; done" || { ls ep$E/out/f/*/ | grep -c png; exit; }
export OUT=$PWD/ep$E/out; v/bin/python kit/compose2.py kit/ep$1_fx.py $OUT/ep$1.mp4 2>&1 | tail -2; bash sheetv.sh ep$1.mp4; echo COMPOSED
