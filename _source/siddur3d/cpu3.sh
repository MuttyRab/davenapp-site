#!/bin/bash
# cpu3.sh <folder> [threads] [samples]: the pictures of the machzor (mach.py). Waits until the siddur's worker has done, makes only what is missing.
H=$(cd "$(dirname "$0")" && pwd);O=$1;T=${2:-4};Q=${3:-40};P=${PY:-python3};exec 9>"$O/lock";flock 9
L=$(python3 $H/frames.py m);for again in 1 2;do for i in 0 1 2 3;do for F in desk port;do W=$(echo $L|tr ',' '\n'|awk -v i=$i 'int((NR-1)/19)==i'|paste -sd,);[ -n "$W" ]||continue;echo "$(date -u +%FT%TZ) mach $i $F $again";PYTHONDONTWRITEBYTECODE=1 nice -n 19 $P $H/mach.py $Q 100 $T $F $O $W 2>&1|grep --line-buffered "^SID\|Error";done;done;done;echo "$(date -u +%FT%TZ) MACHZOR DONE"
