# auto.sh : compose each episode as soon as its frames are drawn
cd ~/work
for n in 14 15 16 17 18 19 20 21 22; do
  until [ -e ep$n/rendered ]; do sleep 5; done
  bash fin2.sh $n 60 > ep$n/fin.log 2>&1; touch ep$n/composed
done
