#!/bin/bash
# The Prayer Compass: an unattended render worker for one rented machine. Nothing can log in to it, and it is given no password, key or token.
#   in:   this public repository, over https
#   out:  the pictures as near-lossless AVIF masters, in parts of 5 MB at most, over qurl.sh (a public store that deletes them after 24 hours); see ../gpu-transfer. The log prints INDEX links; the last one lists them all
#   say:  it reads one public file, _source/gpu-compass/signal, from the branch. "done <run>" ends it. Nothing in it can overrule the gate
#   gate: ten pictures at full samples and half size, five along each film, must be the processor's own (gate.py). If only the opening is refused, the card makes the stretch that passed, to the end; if more is refused, the pictures are sent and the machine stops at once
#   hold: if the store lets nothing through the machine is stopped, not destroyed, and every picture stays on its disk in /root/compass/out
#   end:  destroyed only when everything has been sent and read back; at the time limit it is destroyed if all is sent, otherwise stopped
set -u -o pipefail; LIMIT=${LIMIT:-60}; BRANCH=claude/tender-cannon-8tlfxx; REPO=https://github.com/MuttyRab/davenapp-site.git; STORE=https://qurl.sh; POLL=${POLL:-15}
W=${WORK:-/root/compass}; T0=$(date +%s); RUN=${RUN:-$(od -An -N5 -tx1 /dev/urandom | tr -d ' \n')}; mkdir -p "$W/out"; cd "$W"
gone(){ echo $(( ($(date +%s)-T0)/60 )); }
say(){ echo "[daven $(gone)m] $*"; }
stopit(){ for i in 1 2 3 4 5; do uvx -q vastai stop instance "$CONTAINER_ID" --api-key "${CONTAINER_API_KEY:-}" && sleep 60; done; say "COULD NOT STOP ITSELF: stop (do not destroy) this instance in the Vast console"; sleep infinity; }
end(){ [ -n "${R:-}" ] && kill $R 2>/dev/null; say "ENDING: $1"; [ -n "${TEST:-}" ] && exit 0
  for i in 1 2 3; do uvx -q vastai destroy instance "$CONTAINER_ID" --api-key "${CONTAINER_API_KEY:-}" -y && sleep 60; done; stopit; }
hold(){ say "HELD: $1. Every picture is safe on this disk; starting the machine again goes on where it was"; [ -n "${TEST:-}" ] && exit 3; sleep ${HOLD:-60}; stopit; }
( sleep $((LIMIT*60)); [ -f "$W/complete" ] && end "time limit of $LIMIT minutes"; hold "time limit of $LIMIT minutes" ) &
send(){ (cd "$W" && STORES="${STORES:-$STORE}" python3 -B src/_source/gpu-transfer/xfer.py send out state); }   # names on stdin
signal(){ git -C src fetch -q --depth 1 origin $BRANCH 2>/dev/null; git -C src show FETCH_HEAD:_source/gpu-compass/signal 2>/dev/null | tr -d '\r'; }
say "RUN $RUN"; [ -n "${TEST:-}" ] || { export DEBIAN_FRONTEND=noninteractive; apt-get update -qq; apt-get install -y -qq git curl ca-certificates python3 python3-pip >/dev/null; python3 -m pip install -q --break-system-packages uv || python3 -m pip install -q uv; }
if [ -z "${TEST:-}" ]; then nvidia-smi --query-gpu=name,driver_version,memory.total --format=csv,noheader || hold "no NVIDIA card"; DEVICE=${DEVICE:-$(ldconfig -p | grep -q libnvoptix && echo OPTIX || echo CUDA)}; fi; DEVICE=${DEVICE:-CPU}
[ -d src ] || { git init -q src; git -C src remote add origin "${SRC:-$REPO}"; }
git -C src fetch -q --filter=blob:none --depth 1 origin "${COMMIT:-$BRANCH}" && git -C src sparse-checkout set --no-cone /_source/gpu-compass/ /_source/gpu-transfer/ && git -C src checkout -q FETCH_HEAD || hold "the bundle did not arrive"
# the way out first, there and back, with a part of the real size: if it is broken or slow, nothing else is paid for
STORES="${STORES:-$STORE}" CUT=120 python3 -B src/_source/gpu-transfer/xfer.py probe state || hold "the store cannot be reached from this machine"
B=$W/src/_source/gpu-compass; git -C src rev-parse HEAD > out/commit.txt
if [ -z "${TEST:-}" ]; then say "installing Blender"; bash $B/setup.sh 2>&1 | tee out/setup.txt || hold "set-up"; fi
P=${PY:-$B/venv/bin/python}
say "ten gate pictures on $DEVICE"; $P -B $B/run.py --device $DEVICE --bench ${TINY:+--test} --out "$W/out/bench" 2>&1 | grep --line-buffered 'PIC\|rror\|missing' | tee out/bench.txt
rm -f out/from.txt; $P $B/gate.py $B/ref out/bench out/from.txt | tee out/gate.txt; PASS=${PIPESTATUS[0]}; ( cd out && ls commit.txt bench.txt gate.txt bench/*.png ) | send || hold "the gate pictures could not be sent"
# a refusal cannot be answered with a yes: the machine stops, and nothing more is paid for
[ "$PASS" != 0 ] && [ -z "${TINY:-}" ] && hold "the gate refused the card"
FROM=desk=0,port=0; ALL=194; [ -f out/from.txt ] && read -r FROM ALL < out/from.txt
JOIN=; for x in ${FROM//,/ }; do JOIN="$JOIN png/${x%=*}-$(printf %03d ${x#*=}).png png/${x%=*}-096.png"; done   # where the card begins and ends: these go out at full size too, for join.py
say "rendering $ALL pictures: $FROM to 096"; $P -B $B/run.py --device $DEVICE ${TINY:+--test} --from "$FROM" --out "$W/out/png" > out/full.txt 2>&1 & R=$!; N=0
while :; do
  kill -0 $R 2>/dev/null && busy=1 || busy=0; [ "$(signal | head -1)" = "done $RUN" ] && end "told to"
  [ $(gone) -ge $((LIMIT-10)) ] && [ $busy = 1 ] && { say "stopping the render to send what there is"; pkill -P $R; kill $R; sleep 2; busy=0; }
  $P $B/pack.py out/png out/full | tail -1; c=$(ls out/full/*.avif 2>/dev/null | wc -l); [ $busy = 1 ] && [ $((c-N)) -lt ${EACH:-60} ] && { sleep $POLL; continue; }
  [ $c -gt $N ] && { ( cd out && ls full/*.avif && { ls $JOIN 2>/dev/null || true; } ) | send || hold "the pictures could not be sent"; N=$c; say "$c of $ALL pictures sent"; }
  [ $busy = 0 ] && break
done
grep PIC out/full.txt | tail -3; ( cd out && sha256sum full/*.avif png/*.png > MANIFEST.sha256 && printf 'MANIFEST.sha256\nfull.txt\n' ) | send || hold "the manifest could not be sent"
[ "$N" -lt "${WANT:-$ALL}" ] && hold "only $N of $ALL pictures"
touch "$W/complete"; say "FINISHED: $N of $ALL pictures, all sent and read back. The links last 24 hours"; sleep ${AFTER:-600}; end "finished"
