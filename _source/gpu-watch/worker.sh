#!/bin/bash
# The watch by daylight (the wide pictures the processor has not made): an unattended render worker for one rented machine. Nothing can log in to it, and it is given no password, key or token.
#   in:    this public repository at one pinned commit, over https
#   out:   every picture as a LOSSLESS master, proved pixel by pixel, in parts of 8 MB at most over qurl.sh (a public store; links live 72 hours), under the store's own limits; see ../gpu-transfer. The FINAL INDEX link in the log lists everything
#   gate:  four full-quality pictures must be the processor's own (gate.py). If one is not, they are sent and the machine stops; nothing can overrule it
#   disk:  THIS SCRIPT NEVER DELETES THE MACHINE. Finished, refused, broken or out of time, it only stops it, and /root/watch/out stays. The owner deletes it after check.py has said THE DISK IS NOT NEEDED ANY MORE
#   again: starting the machine again goes on where it was: installed, rendered and sent things are kept
set -u -o pipefail; LIMIT=${LIMIT:-40}; REPO=https://github.com/MuttyRab/davenapp-site.git; export STORES=${STORES:-https://qurl.sh} PART=${PART:-8000000} KEEP=72h
W=${WORK:-/root/watch}; T0=$(date +%s); mkdir -p "$W/out"; cd "$W"; RUN=$(cat run 2>/dev/null || od -An -N5 -tx1 /dev/urandom | tr -d ' \n' | tee run)
gone(){ echo $(( ($(date +%s)-T0)/60 )); }
say(){ echo "[daven $(gone)m] $*"; }
stopit(){ [ -n "${R:-}" ] && { kill $R; pkill -f gpu-watch/film.py; } 2>/dev/null; say "STOPPING: $1. The disk stays: do not delete this machine before check.py has said so"; [ -n "${TEST:-}" ] && exit ${2:-3}; sleep ${LINGER:-60}
  for i in 1 2 3 4 5; do uvx -q vastai stop instance "$CONTAINER_ID" --api-key "${CONTAINER_API_KEY:-}" && sleep 60; done; say "COULD NOT STOP ITSELF: stop (do not delete) this instance in the Vast console"; sleep infinity; }
( sleep $((LIMIT*60)); stopit "time limit of $LIMIT minutes" ) & CLOCK=$!; [ -n "${TEST:-}" ] && trap 'kill $CLOCK 2>/dev/null' EXIT
send(){ (cd "$W" && python3 -B src/_source/gpu-transfer/xfer.py send out state | tee >(grep '^INDEX http' | cut -d' ' -f1,2 | tail -1 > state/index.new) && sleep 1 && { [ ! -s state/index.new ] || mv state/index.new state/index.url; }); }   # names on stdin
say "RUN $RUN"; [ -n "${TEST:-}" ] || { export DEBIAN_FRONTEND=noninteractive; apt-get update -qq; apt-get install -y -qq git curl ca-certificates python3 python3-pip >/dev/null; python3 -m pip install -q --break-system-packages uv || python3 -m pip install -q uv; }
if [ -z "${TEST:-}" ]; then nvidia-smi --query-gpu=name,driver_version,memory.total --format=csv,noheader || stopit "no NVIDIA card"; fi; DEVICE=${DEVICE:-CUDA}
[ -d src ] || { git init -q src; git -C src remote add origin "${SRC:-$REPO}"; }
[ -n "${COMMIT:-}" ] || stopit "COMMIT is not set"
git -C src fetch -q --filter=blob:none --depth 1 origin "$COMMIT" && git -C src sparse-checkout set --no-cone /_source/gpu-watch/ /_source/gpu-days/ /_source/gpu-transfer/ && git -C src checkout -q FETCH_HEAD || stopit "the bundle did not arrive"
[ "$(git -C src rev-parse HEAD)" = "$COMMIT" ] || stopit "this is not the pinned commit"; echo "$COMMIT" > out/commit.txt
# the way out first, there and back, with a part of the real size: if it is broken or slow, nothing else is paid for
CUT=120 python3 -B src/_source/gpu-transfer/xfer.py probe state || stopit "the store cannot be reached from this machine"
B=$W/src/_source/gpu-watch; P=${PY:-$B/venv/bin/python}
if [ -z "${TEST:-}" ]; then say "installing Blender"; bash $B/setup.sh 2>&1 | tee out/setup.txt || stopit "set-up"; fi
say "the scene, number by number, against the processor's"; for f in desk port; do DAVEN_SCENE=$W/scene-$f.json DAVEN_DEVICE=CPU DAVEN_OUT=$W/none $P -B $B/film.py 32 100 4 61 0,24,48,60 film $f >/dev/null && $P -B $B/scene.py $B/ref/scene-$f.json $W/scene-$f.json | tee -a out/scene.txt; [ ${PIPESTATUS[0]} = 0 ] || stopit "the scene is not the processor's"; done
say "four gate pictures on $DEVICE"; $P -B $B/run.py --device $DEVICE --bench ${TINY:+--test} --out out/png 2>&1 | tee out/bench.txt
$P -B $B/gate.py ${REFS:-$B/ref} out/png | tee out/gate.txt; PASS=${PIPESTATUS[0]}; $P -B $B/pack.py out/png out/full || stopit "packing"
( cd out && ls commit.txt scene.txt bench.txt gate.txt full/*-* ) | send || stopit "the gate pictures could not be sent"
[ "$PASS" = 0 ] || stopit "the gate refused the card"
ALL=$( [ -n "${TINY:-}" ] && echo ${WANT:-9} || { cat $B/frames.txt; ls $B/ref | sed -n 's/\.png$//p'; } | sort -u | wc -l ); say "rendering the rest of $ALL pictures"; $P -B $B/run.py --device $DEVICE ${TINY:+--test} --out out/png > out/full.txt 2>&1 & R=$!; N=4
while :; do
  kill -0 $R 2>/dev/null && busy=1 || busy=0
  [ $(gone) -ge $((LIMIT-8)) ] && [ $busy = 1 ] && { say "stopping the render to send what there is"; kill $R; pkill -f gpu-watch/film.py; sleep 2; busy=0; }
  $P -B $B/pack.py out/png out/full | tail -1; [ ${PIPESTATUS[0]} = 0 ] || stopit "packing"; c=$(ls out/full/*.sum | wc -l); [ $busy = 1 ] && [ $((c-N)) -lt ${EACH:-60} ] && { sleep ${POLL:-15}; continue; }
  [ $c -gt $N ] && { ( cd out && ls full/*-*.sum | while read f; do echo "${f%.sum}.webp ${f%.sum}.json $f"; done ) | send || stopit "the pictures could not be sent"; N=$c; say "$c of $ALL pictures sent"; }
  [ $busy = 0 ] && break
done
R=; tail -1 out/full.txt; ( cd out && sha256sum full/*-*.{webp,json,sum} > MANIFEST.sha256 && printf 'MANIFEST.sha256\nfull.txt\npng/times.jsonl\n' ) | send || stopit "the manifest could not be sent"
[ "$N" = "$ALL" ] || stopit "only $N of $ALL pictures"
say "FINISHED: all $N pictures sent and read back, lossless"; echo "FINAL $(cat state/index.url)"; stopit "finished" 0
