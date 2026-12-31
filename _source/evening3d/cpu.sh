#!/bin/bash
# cpu.sh <folder> [threads] [samples]: the evening's pictures, every other one first; only what is missing; one at a time (lock)
H=$(cd "$(dirname "$0")" && pwd);O=$1;T=${2:-4};Q=${3:-48};P=${PY:-python3};mkdir -p $O;exec 9>"$O/lock";flock -n 9||{ echo "another worker has the lock";exit 1; }
for again in 1 2;do for L in 0,15,8,4,12 2,6,10,14 1,3,5,7,9,11,13;do for F in desk port;do PYTHONDONTWRITEBYTECODE=1 nice -n 19 $P $H/evening.py $Q 100 $T $F $O $L 2>&1|grep --line-buffered "^EVE\|Error";done;done;done;echo "$(date -u +%FT%TZ) EVENING DONE"
