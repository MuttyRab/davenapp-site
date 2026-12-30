#!/bin/bash
# night.sh <folder> [threads] : the processor's worker for a long night. One at a time (lock); waits while a screen recording runs; makes only what is missing (cpu.py: every file with its hash in manifest.jsonl); goes on after any stop.
H=$(cd "$(dirname "$0")" && pwd);O=$1;P=${PY:-python3};exec 9>"$O/night.lock";flock -n 9||{ echo "another worker has the lock";exit 1; }
quiet(){ while pgrep -f "tools/[h]and.cjs|ab/[r]oute.cjs|node [r]oute.cjs" >/dev/null;do sleep 5;done; }
quiet;for part in pic layers;do for again in 1 2 3;do echo "$(date -u +%FT%TZ) $part, round $again";nice -n 19 $P $H/cpu.py $O $part ${2:-4};done;done
echo "$(date -u +%FT%TZ) NIGHT DONE"
