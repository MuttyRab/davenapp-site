#!/bin/bash
# nearrun.sh: when the sink's pictures are done, the way to the page of the Shema and back (siddur3d/open.py n1..n12, r1..r11), then the older shelf layers again. Goes on where it was.
S=/tmp/claude-0/s/286183541315/scratchpad; cd $S; R=/home/user/davenapp-site/_source/siddur3d
while pgrep -f "gpu-sink/run.py" > /dev/null; do sleep 20; done
N=n12,n6,n3,n9,n1,n2,n4,n5,n7,n8,n10,n11; Q=r6,r3,r9,r1,r2,r4,r5,r7,r8,r10,r11,r2.5,r3.33,r3.67,r4.33,r4.67,r5.33,r5.67,r6.33,r6.67,r7.33,r7.67,r8.5,r9.5
for again in 1 2; do for W in $N $Q; do for F in desk port; do
  while pgrep -f "tools/hand.cjs|ab/route.cjs" > /dev/null; do sleep 5; done
  pkill -STOP -f "between.py 64 100"; echo "$(date -u +%T) $F ${W:0:14} $again"; PYTHONDONTWRITEBYTECODE=1 nice -n 19 bl/bin/python $R/open.py 40 100 4 $F sid3/near $W 2>&1 | grep --line-buffered "^SID\|Error"; done; done; done
echo "$(date -u +%T) NEAR DONE"; pkill -CONT -f "between.py 64 100"
