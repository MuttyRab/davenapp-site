#!/bin/bash
# cpu.sh <folder> [samples]: the held phone for every moment that has it, both forms side by side with two threads each, the telling ones first. Makes only what is missing; goes on after any stop.
H=$(cd "$(dirname "$0")" && pwd);O=$1;Q=${2:-40};P=${PY:-python3};mkdir -p $O;exec 9>"$O/lock";flock -n 9||{ echo "another worker has the lock";exit 1; }
L="h1,h2,t6,r8,a22.22,r5,t4,t8,r6.67,a33.33,a11.11,r10,a44.44,r4,t3,t9,t5,t7,r11,r9,r7,r6,r5.67,r5.33,r4.67,r4.33,r3.67,r3.33,r6.33,r7.33,r7.67,r8.5,r9.5,t2,t2.5,t3.33,t3.67,t4.33,t4.67,t5.33,t5.67,t6.33,t6.67,t7.33,t7.67,t8.5,t9.5,t10,a3.7,a7.41,a14.81,a18.52,a25.93,a29.63,a37.04,a40.74,a48.15"
lane(){ for again in 1 2;do for K in '^[^a]' '^a';do M=$(echo $L|tr , '\n'|grep "$K"|paste -sd,);PYTHONDONTWRITEBYTECODE=1 nice -n 10 $P $H/handphone.py $Q 100 2 $1 $O $M 2>&1|grep --line-buffered "^HAND\|Error";done;done; }
lane desk & lane port & wait;echo "$(date -u +%FT%TZ) HAND DONE"
