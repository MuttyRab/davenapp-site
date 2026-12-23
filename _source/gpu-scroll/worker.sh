#!/bin/bash
# Release 9's worker: the camera moves that follow the reader's scrolling. An unattended render worker for one rented machine. Nothing can log in to it, and it is given no password, key or token.
#   in:   this public repository, over https
#   out:  archives of the pictures, sent with curl to qurl.sh (a public store that deletes them), each with its SHA-256. The log prints one INDEX link that lists them all
#   say:  it reads one public file, _source/gpu-scroll/signal, from the branch. "done <run>" ends it at once; "go <run>" renders although the gate said no
#   gate: seven full-quality pictures are compared with the processor's own. Only if every one passes (gate.py) does it go on by itself; otherwise it sends them, waits WAIT minutes for a person, and ends
#   end:  it destroys its own instance when all is sent, when told, when the gate fails and nobody answers, or at the time limit, whichever is first
set -u -o pipefail; LIMIT=${LIMIT:-90}; WAIT=${WAIT:-15}; BRANCH=claude/tender-cannon-8tlfxx; REPO=https://github.com/MuttyRab/davenapp-site.git; STORE=https://qurl.sh; CAP=${CAP:-72000000}; FROM=${FROM:-64000000}; POLL=${POLL:-20}; HOLD=${HOLD:-420}
W=${WORK:-/root/scroll}; T0=$(date +%s); RUN=${RUN:-$(od -An -N5 -tx1 /dev/urandom | tr -d ' \n')}; mkdir -p "$W/out" "$W/send"; cd "$W"; : > INDEX
gone(){ echo $(( ($(date +%s)-T0)/60 )); }
say(){ echo "[daven $(gone)m] $*"; }
end(){ [ -n "${R:-}" ] && kill $R 2>/dev/null; say "ENDING: $1"; [ -n "${TEST:-}" ] && exit 0
  export VAST_API_KEY=${CONTAINER_API_KEY:-}
  for i in 1 2 3 4 5; do for how in destroy stop; do uvx -q vastai $how instance "$CONTAINER_ID" --api-key "$VAST_API_KEY" $([ $how = destroy ] && echo -y) && sleep 60; done
    curl -sS -m 30 -X DELETE -H "Authorization: Bearer $VAST_API_KEY" "https://console.vast.ai/api/v0/instances/$CONTAINER_ID/"; sleep 20; done
  say "COULD NOT END ITSELF: destroy this instance in the Vast console now"; sleep infinity; }
fail(){ for i in $(seq 7); do say "FAILED: $1 (this machine ends itself in $(( HOLD*(8-i)/420 )) min; please copy the log)"; sleep $((HOLD/7)); done; end "$1"; }
late(){ [ $(gone) -ge $LIMIT ] && end "time limit of $LIMIT minutes"; }
( sleep $((LIMIT*60)); end "time limit of $LIMIT minutes" ) &                              # whatever the rest is doing
put(){ local u i; for i in 1 2 3 4 5 6; do u=$(curl -fsS --connect-timeout 20 -m 900 -T "$1" -H "X-TTL: ${2:-24h}" -H "X-Downloads: ${3:-6}" -H "X-Format: url" $STORE | tr -d '\r\n '); case "$u" in https://qurl.sh/*) echo "$u"; return 0;; esac; sleep $((i*20)); done; return 1; }
send(){ # name, files from the list on stdin: one archive under 80 MB, its sum, its link, read back and compared, a line in the index, and a new index
  local n=$1 a="$W/send/$1.tar" u s z; tar -C out -cf "$a" -T - || return 1; s=$(sha256sum "$a" | cut -d' ' -f1); z=$(stat -c %s "$a"); [ $z -lt 80000000 ] || { say "$n is $z bytes, too large"; return 1; }
  u=$(put "$a") || { say "could not send $n"; return 1; }; [ "$(curl -fsS -m 600 "$u" | sha256sum | cut -d' ' -f1)" = "$s" ] || { say "$n did not come back the same"; return 1; }
  echo "$s $z $n $u" >> INDEX; rm -f "$a"; say "sent $n, $z bytes, read back and the same: $s $z $n $u"
  # the store takes 50 requests an hour from one address: a new index for the first archives, for every second one, and for the last
  case "$(wc -l < INDEX)" in 1|2|*[02468]) ;; *) [ $n = manifest ] || return 0;; esac; u=$(put INDEX) || return 0; echo "INDEX $u   RUN $RUN   $(wc -l < INDEX) archives"; }
signal(){ git -C src fetch -q --depth 1 origin $BRANCH 2>/dev/null; git -C src show FETCH_HEAD:_source/gpu-scroll/signal 2>/dev/null | tr -d '\r'; }
say "RUN $RUN"; [ -n "${TEST:-}" ] || { export DEBIAN_FRONTEND=noninteractive; apt-get update -qq; apt-get install -y -qq git curl ca-certificates python3 python3-pip >/dev/null; python3 -m pip install -q --break-system-packages uv || python3 -m pip install -q uv; }
# the way out first, there and back: if it does not open, nothing else is paid for
echo "Daven synthetic transfer test $RUN" > test.txt; U=$(put test.txt 1h) && curl -fsS -m 30 "$U" | cmp -s - test.txt || fail "the store cannot be reached from this machine"
say "transfer works: $U"
if [ -z "${TEST:-}" ]; then nvidia-smi --query-gpu=name,driver_version,memory.total --format=csv,noheader || fail "no NVIDIA card"; DEVICE=${DEVICE:-$(ldconfig -p | grep -q libnvoptix && echo OPTIX || echo CUDA)}; fi; DEVICE=${DEVICE:-CPU}
[ -d src ] || { git init -q src; git -C src remote add origin "${SRC:-$REPO}"; }
git -C src fetch -q --filter=blob:none --depth 1 origin "${COMMIT:-$BRANCH}" && git -C src sparse-checkout set --no-cone /_source/gpu-scroll/ && git -C src checkout -q FETCH_HEAD || fail "the bundle did not arrive"
B=$W/src/_source/gpu-scroll; git -C src rev-parse HEAD > out/commit.txt
if [ -z "${TEST:-}" ]; then say "installing Blender"; bash $B/setup.sh 2>&1 | tee out/setup.txt || fail "set-up"; fi
P=$B/venv/bin/python; [ -n "${TEST:-}" ] && P=python3
say "benchmark on $DEVICE: seven full-quality pictures"; $P $B/run.py --device $DEVICE --bench ${TINY:+--test} --out "$W/out/bench" 2>&1 | tee out/bench.txt
[ -s out/bench/bench.json ] || fail "the benchmark did not finish"
$P $B/compare.py $B/ref out/bench --floor $B/floor --sheet out/bench/sheet.png 2>&1 | tee out/compare.txt
$P $B/gate.py out/bench 7 good.txt 2>&1 | tee out/gate.txt; PASS=${PIPESTATUS[0]}
( cd out && find commit.txt bench* compare.txt gate.txt $(ls setup.txt 2>/dev/null) -type f ) | send bench || fail "the benchmark could not be sent"
SCENES="${ONLY:-fri ked2 sill shelf}"; [ -n "${TINY:-}" ] || SCENES=$(cat good.txt)
if [ -z "$SCENES" ]; then say "WAITING for go $RUN (up to $WAIT minutes)"; T1=$(date +%s); S=
  while [ "$S" != "go $RUN" ]; do [ "$S" = "done $RUN" ] && end "told to"; [ $(( $(date +%s)-T1 )) -gt $((WAIT*60)) ] && end "the gate failed and nobody answered"; sleep $POLL; S=$(signal | head -1); done; fi
[ -n "$SCENES" ] || SCENES="fri ked2 sill shelf"; NOT=$($P $B/run.py --list | while read n; do case " $SCENES " in *" ${n%%/*} "*) ;; *) echo -n "$n ";; esac; done)
[ "$PASS" = 0 ] || say "scenes that passed and are rendered: $SCENES. The others are left out: $(echo $NOT | wc -w) pictures"
F=out/full; mkdir -p $F; [ -s good.txt ] && for d in $(cat good.txt); do mkdir -p $F/$d; cp out/bench/$d/* $F/$d/; done; [ -s good.txt ] && cp out/bench/frames.jsonl $F/; : > sent; say "rendering $(( 823 - $(echo $NOT $(cat $B/skip.txt) | wc -w) )) pictures"
$P $B/run.py --device $DEVICE --out "$W/$F" ${TINY:+--test} --skip "$(cat $B/skip.txt) $NOT" >> out/full.txt 2>&1 & R=$!; N=0
# files that are finished and not sent, as many as fit under CAP bytes; the first word of the answer is their size
pick(){ local PYTHONPATH=; $P - "$F" sent $CAP <<'PY'
import sys,json,os
F,sent,cap=sys.argv[1],set(open(sys.argv[2]).read().split()),int(sys.argv[3]);z=0;o=[]
for l in open(F+'/frames.jsonl') if os.path.exists(F+'/frames.jsonl') else []:
    n=json.loads(l)['frame'];k=n.rsplit('.',1)[0]
    if k in sent or k in(x[0] for x in o):continue
    b=os.path.getsize(f'{F}/{n}')+os.path.getsize(f'{F}/{k}.json')+3072
    if z+b>cap:break
    z+=b;o.append((k,n))
print(z);print('\n'.join(f'{k} {n}' for k,n in o))
PY
}
while :; do
  kill -0 $R 2>/dev/null && busy=1 || busy=0; [ "$(signal | head -1)" = "done $RUN" ] && end "told to"
  [ $(gone) -ge $((LIMIT-16)) ] && [ $busy = 1 ] && { say "stopping the render to send what there is"; pkill -P $R; kill $R; pkill -f gpu-scroll/b3d; sleep 2; busy=0; }
  pick > ready 2>/dev/null; z=$(head -1 ready); z=${z:-0}; sed -i 1d ready; sed -i '/^$/d' ready
  [ $busy = 1 ] && [ $z -lt $FROM ] && { sleep $POLL; continue; }; [ $z = 0 ] && break
  N=$((N+1)); awk '{print "full/"$2"\nfull/"$1".json"}' ready | send "$(printf 'full-%02d' $N)" && cut -d' ' -f1 ready >> sent || { T=$((${T:-0}+1)); [ $T -gt 4 ] && fail "pictures could not be sent"; sleep 60; }
  say "$(wc -l < sent) of 823 pictures sent"
done
tail -12 out/full.txt; ( cd out && { [ -f full/frames.jsonl ] && echo full/frames.jsonl; find full -name '*.json' -o -name '*.png' -o -name '*.exr'; } | sort | xargs sha256sum > MANIFEST.sha256; cp $B/frames.txt expected.txt )
echo "MANIFEST $(sha256sum out/MANIFEST.sha256 | cut -d' ' -f1)   $(wc -l < out/MANIFEST.sha256) files"; printf 'MANIFEST.sha256\nexpected.txt\nfull.txt\nfull/frames.jsonl\n' | send manifest || fail "the manifest could not be sent"
say "FINISHED: $(wc -l < sent) of 823 pictures, all sent and read back. The links last 24 hours; this machine is not needed any more"
sleep ${AFTER:-120}; end "finished"
