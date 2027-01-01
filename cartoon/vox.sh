# vox.sh N.. : channel voice for these episodes (speed 1.18, 4 takes), timing ready for drawing
cd ~/work; unset FD
for n in $*; do export OUT=$PWD/ep$n/out SCRIPT=$PWD/ep$n/script.json SPEED=1.18 TAKES=4; mkdir -p $OUT/log; rm -f $OUT/take_*; vs/bin/python voice3.py >/dev/null 2>&1; v/bin/python voice2b.py > ep$n/voice.log 2>&1; cp $OUT/voice.json $OUT/timing.json; echo == $n; cut -c1-230 ep$n/voice.log; done
