#!/bin/bash
# night2.sh <shelf folder> <passage folder> [threads]: the shelf's pictures, then the passage from the menorah to the gold words (../gpu-passage), then the shelf's layers. One at a time (lock); makes only what is missing; goes on after any stop.
H=$(cd "$(dirname "$0")" && pwd);O=$1;Q=$2;T=${3:-4};P=${PY:-python3};exec 9>"$O/night.lock";flock -n 9||{ echo "another worker has the lock";exit 1; }
for again in 1 2;do echo "$(date -u +%FT%TZ) pic $again";nice -n 19 $P $H/cpu.py $O pic $T;done
for again in 1 2;do echo "$(date -u +%FT%TZ) passage $again";nice -n 19 $P $H/../gpu-passage/run.py $Q $T;done
for again in 1 2 3;do echo "$(date -u +%FT%TZ) layers $again";nice -n 19 $P $H/cpu.py $O layers $T;done;echo "$(date -u +%FT%TZ) NIGHT DONE"
