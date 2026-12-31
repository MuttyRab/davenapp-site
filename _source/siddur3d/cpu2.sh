#!/bin/bash
# cpu2.sh <folder> [threads] [samples]: the moments between (frames.py), and o1 to o10 again with the calmer cover. Makes only what is missing; one at a time (lock).
H=$(cd "$(dirname "$0")" && pwd);O=$1;T=${2:-4};Q=${3:-40};P=${PY:-python3};exec 9>"$O/lock";flock -n 9||{ echo "another worker has the lock";exit 1; }
for again in 1 2;do for K in o t c;do L=$(python3 $H/frames.py $K | tr -d "[]' ");for F in desk port;do echo "$(date -u +%FT%TZ) $K $F $again";PYTHONDONTWRITEBYTECODE=1 nice -n 19 $P $H/open.py $Q 100 $T $F $O $L 2>&1|grep --line-buffered "^SID\|Error";done;done;done;echo "$(date -u +%FT%TZ) BETWEEN DONE"
