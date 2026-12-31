cd ~/work
for e in 13 14 15 16 17 18 19 20 21 22; do
  while [ ! -f ep$(printf %02d $e)/go ]; do sleep 3; done
  export OUT=$PWD/ep$(printf %02d $e)/out
  SHARD=0/2 v/bin/python ep$(printf %02d $e)/ep$e.py render > ep$(printf %02d $e)/r1.log 2>&1 & SHARD=1/2 v/bin/python ep$(printf %02d $e)/ep$e.py render > ep$(printf %02d $e)/r2.log 2>&1 &
  wait; touch ep$(printf %02d $e)/rendered
done
