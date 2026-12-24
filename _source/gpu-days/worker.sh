#!/bin/bash
# Release 18's worker: 394 pictures, Purim, Tisha B'Av and the upright Premium shelf. An unattended render worker for one rented machine. Nothing can log in to it, and it is given no password, key or token.
#   in:   this public repository, over https
#   out:  the pictures, in parts of 5 MB at most, over qurl.sh (a public store that deletes them); see ../gpu-transfer. The log prints INDEX links; the last one lists them all
#   say:  it reads one public file, _source/gpu-days/signal, from the branch. "done <run>" ends it at once; "go <run>" renders although the gate said no
#   gate: four full-quality pictures are compared with the processor's own. Only if every one passes (gate.py) does it go on by itself; otherwise it sends them, waits WAIT minutes for a person, and ends
#   hold: if the store lets nothing through for 10 minutes the machine is stopped, not destroyed: the pictures stay on its disk
#   end:  it destroys its own instance when all is sent, when told, when the gate fails and nobody answers, or at the time limit (then only stopped, if something has not left yet), whichever is first
set -u -o pipefail; LIMIT=${LIMIT:-60}; WAIT=${WAIT:-15}; BRANCH=claude/tender-cannon-8tlfxx; REPO=https://github.com/MuttyRab/davenapp-site.git; STORE=https://qurl.sh; POLL=${POLL:-20}; HOLD=${HOLD:-420}
W=${WORK:-/root/days}; T0=$(date +%s); RUN=${RUN:-$(od -An -N5 -tx1 /dev/urandom | tr -d ' \n')}; mkdir -p "$W/out" "$W/send"; cd "$W"
gone(){ echo $(( ($(date +%s)-T0)/60 )); }
say(){ echo "[daven $(gone)m] $*"; }
end(){ [ -n "${R:-}" ] && kill $R 2>/dev/null; say "ENDING: $1"; [ -n "${TEST:-}" ] && exit 0
  export VAST_API_KEY=${CONTAINER_API_KEY:-}
  for i in 1 2 3 4 5; do for how in destroy stop; do uvx -q vastai $how instance "$CONTAINER_ID" --api-key "$VAST_API_KEY" $([ $how = destroy ] && echo -y) && sleep 60; done
    curl -sS -m 30 -X DELETE -H "Authorization: Bearer $VAST_API_KEY" "https://console.vast.ai/api/v0/instances/$CONTAINER_ID/"; sleep 20; done
  say "COULD NOT END ITSELF: destroy this instance in the Vast console now"; sleep infinity; }
fail(){ for i in $(seq 7); do say "FAILED: $1 (this machine ends itself in $(( HOLD*(8-i)/420 )) min; please copy the log)"; sleep $((HOLD/7)); done; end "$1"; }
hold(){ say "HELD: $1. The pictures are safe on this disk; starting the machine again sends the rest"; [ -n "${TEST:-}" ] && exit 3
  for i in 1 2 3 4 5; do uvx -q vastai stop instance "$CONTAINER_ID" --api-key "${CONTAINER_API_KEY:-}" && sleep 60; done; say "COULD NOT STOP ITSELF: stop (do not destroy) this instance in the Vast console"; sleep infinity; }
# the time limit holds whatever the rest is doing: destroyed if everything has left, only stopped (disk kept) if something has not
( sleep $((LIMIT*60)); [ -f "$W/complete" ] && end "time limit of $LIMIT minutes"; hold "time limit of $LIMIT minutes" ) &                              # whatever the rest is doing
send(){ (cd "$W" && STORES="${STORES:-$STORE}" python3 -B src/_source/gpu-transfer/xfer.py send out state); }   # names on stdin
signal(){ git -C src fetch -q --depth 1 origin $BRANCH 2>/dev/null; git -C src show FETCH_HEAD:_source/gpu-days/signal 2>/dev/null | tr -d '\r'; }
say "RUN $RUN"; [ -n "${TEST:-}" ] || { export DEBIAN_FRONTEND=noninteractive; apt-get update -qq; apt-get install -y -qq git curl ca-certificates python3 python3-pip >/dev/null; python3 -m pip install -q --break-system-packages uv || python3 -m pip install -q uv; }
if [ -z "${TEST:-}" ]; then nvidia-smi --query-gpu=name,driver_version,memory.total --format=csv,noheader || fail "no NVIDIA card"; DEVICE=${DEVICE:-$(ldconfig -p | grep -q libnvoptix && echo OPTIX || echo CUDA)}; fi; DEVICE=${DEVICE:-CPU}
[ -d src ] || { git init -q src; git -C src remote add origin "${SRC:-$REPO}"; }
git -C src fetch -q --filter=blob:none --depth 1 origin "${COMMIT:-$BRANCH}" && git -C src sparse-checkout set --no-cone /_source/gpu-days/ /_source/gpu-transfer/ && git -C src checkout -q FETCH_HEAD || fail "the bundle did not arrive"
# the way out first, there and back, with a part of the real size: if it is broken or slow, nothing else is paid for
STORES="$STORE" CUT=120 python3 -B src/_source/gpu-transfer/xfer.py probe state || fail "the store cannot be reached from this machine"
B=$W/src/_source/gpu-days; git -C src rev-parse HEAD > out/commit.txt
if [ -z "${TEST:-}" ]; then say "installing Blender"; bash $B/setup.sh 2>&1 | tee out/setup.txt || fail "set-up"; fi
P=$B/venv/bin/python; [ -n "${TEST:-}" ] && P=python3
say "benchmark on $DEVICE: four full-quality pictures"; $P $B/run.py --device $DEVICE --bench ${TINY:+--test} --out "$W/out/bench" 2>&1 | tee out/bench.txt
[ -s out/bench/bench.json ] || fail "the benchmark did not finish"
$P $B/compare.py $B/ref out/bench --sheet out/bench/sheet.png 2>&1 | tee out/compare.txt
$P $B/gate.py out/bench 4 good.txt 2>&1 | tee out/gate.txt; PASS=${PIPESTATUS[0]}
( cd out && find commit.txt bench* compare.txt gate.txt $(ls setup.txt 2>/dev/null) -type f ) | send || hold "the benchmark could not be sent"
SCENES="${ONLY:-dates track6}"; [ -n "${TINY:-}" ] || SCENES=$(cat good.txt)
if [ -z "$SCENES" ]; then say "WAITING for go $RUN (up to $WAIT minutes)"; T1=$(date +%s); S=
  while [ "$S" != "go $RUN" ]; do [ "$S" = "done $RUN" ] && end "told to"; [ $(( $(date +%s)-T1 )) -gt $((WAIT*60)) ] && end "the gate failed and nobody answered"; sleep $POLL; S=$(signal | head -1); done; fi
[ -n "$SCENES" ] || SCENES="dates track6"; NOT=$($P $B/run.py --list | while read n; do case " $SCENES " in *" ${n%%/*} "*) ;; *) echo -n "$n ";; esac; done)
[ "$PASS" = 0 ] || say "scenes that passed and are rendered: $SCENES. The others are left out: $(echo $NOT | wc -w) pictures"
F=out/full; mkdir -p $F; touch $F/frames.jsonl;  say "rendering $(( 394 - $(echo $NOT ${SKIP:-} | wc -w) )) pictures"
$P $B/run.py --device $DEVICE --out "$W/$F" ${TINY:+--test} --skip "${SKIP:-} $NOT" >> out/full.txt 2>&1 & R=$!; N=0
ready(){ $P - "$F" <<'PY'
import sys,json,os
F=sys.argv[1]
for l in open(F+'/frames.jsonl') if os.path.exists(F+'/frames.jsonl') else []:
    n=json.loads(l)['frame'];print(f"full/{n}\nfull/{n.rsplit('.',1)[0]}.json")
PY
}
# what is finished leaves at once, a few parts at a time, so that a break costs minutes and not the batch
while :; do
  kill -0 $R 2>/dev/null && busy=1 || busy=0; [ "$(signal | head -1)" = "done $RUN" ] && end "told to"
  [ $(gone) -ge $((LIMIT-16)) ] && [ $busy = 1 ] && { say "stopping the render to send what there is"; pkill -P $R; kill $R; pkill -f gpu-days/b3d; sleep 2; busy=0; }
  ready > names; c=$(wc -l < names); [ $busy = 1 ] && [ $((c-N)) -lt ${EACH:-40} ] && { sleep $POLL; continue; }
  [ $c -gt $N ] && { send < names || { [ $busy = 1 ] && wait $R; hold "the pictures could not be sent"; }; N=$c; say "$((c/2)) of 394 pictures sent"; }
  [ $busy = 0 ] && break
done
tail -12 out/full.txt; ( cd out && { [ -f full/frames.jsonl ] && echo full/frames.jsonl; find full -name '*.json' -o -name '*.png' -o -name '*.exr'; } | sort | xargs sha256sum > MANIFEST.sha256; cp $B/frames.txt expected.txt )
echo "MANIFEST $(sha256sum out/MANIFEST.sha256 | cut -d' ' -f1)   $(wc -l < out/MANIFEST.sha256) files"; printf 'MANIFEST.sha256\nexpected.txt\nfull.txt\nfull/frames.jsonl\n' | send || hold "the manifest could not be sent"
touch "$W/complete"; say "FINISHED: $((N/2)) of 394 pictures, all sent and read back. The links last 24 hours; this machine is not needed any more"
sleep ${AFTER:-120}; end "finished"
