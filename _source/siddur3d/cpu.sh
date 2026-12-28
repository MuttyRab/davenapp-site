#!/bin/bash
# cpu.sh <folder> [threads] [samples]: all the pictures the open siddur needs, the telling ones first, so that a coarse film exists early. Makes only what is missing; goes on after any stop; one at a time (lock).
H=$(cd "$(dirname "$0")" && pwd);O=$1;T=${2:-4};Q=${3:-40};P=${PY:-python3};mkdir -p $O;exec 9>"$O/lock";flock -n 9||{ echo "another worker has the lock";exit 1; }
A="o31,t6,o20,o10,c9,t3,t9";B="$(seq -s, -f o%g 2 2 30),$(seq -s, -f t%g 1 2 11),$(seq -s, -f c%g 1 2 17)";C="$(seq -s, -f o%g 1 2 29),$(seq -s, -f t%g 2 2 10),$(seq -s, -f c%g 2 2 18)"
for again in 1 2;do for L in $A $B $C;do for F in desk port;do echo "$(date -u +%FT%TZ) $F $again";PYTHONDONTWRITEBYTECODE=1 nice -n 19 $P $H/open.py $Q 100 $T $F $O $L 2>&1|grep --line-buffered "^SID\|Error";done;done;done;echo "$(date -u +%FT%TZ) SIDDUR DONE"
