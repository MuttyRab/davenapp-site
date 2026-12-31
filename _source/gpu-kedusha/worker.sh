#!/bin/bash
# An unattended render worker for one rented machine. Nothing can log in to it, and it is given no password, key or token.
#   in:   this public repository, over https
#   out:  archives of the pictures, sent with curl to qurl.sh (a public store that deletes them), each with its SHA-256. The log prints one INDEX link that lists them all
#   say:  it reads one public file, _source/gpu-kedusha/signal, from the branch. Line 1: "go <run>" to render, "done <run>" to end. Line 2, if any: frames not to render
#   end:  it destroys its own instance when told, when nobody answers, or at the time limit, whichever is first
set -u -o pipefail; LIMIT=${LIMIT:-150}; WAIT=${WAIT:-40}; BRANCH=claude/tender-cannon-8tlfxx; REPO=https://github.com/MuttyRab/davenapp-site.git; STORE=https://qurl.sh; EACH=${EACH:-42}; POLL=${POLL:-20}; HOLD=${HOLD:-420}
W=${WORK:-/root/kedusha}; T0=$(date +%s); RUN=${RUN:-$(od -An -N5 -tx1 /dev/urandom | tr -d ' \n')}; mkdir -p "$W/out" "$W/send"; cd "$W"; : > INDEX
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
put(){ local u i; for i in 1 2 3 4 5; do u=$(curl -fsS --connect-timeout 20 -m 900 -T "$1" -H "X-TTL: ${2:-24h}" -H "X-Downloads: ${3:-4}" -H "X-Format: url" $STORE | tr -d '\r\n '); case "$u" in https://qurl.sh/*) echo "$u"; return 0;; esac; sleep $((i*20)); done; return 1; }
send(){ # name, files from the list on stdin: one archive, its sum, its link, a line in the index, and a new index
  local n=$1 a="$W/send/$1.tar" u s; tar -C out -cf "$a" -T - || return 1; s=$(sha256sum "$a" | cut -d' ' -f1); u=$(put "$a") || { say "could not send $n"; return 1; }
  echo "$s $(stat -c %s "$a") $n $u" >> INDEX; rm -f "$a"; u=$(put INDEX) || return 1; say "sent $n"; echo "INDEX $u   RUN $RUN   $(wc -l < INDEX) archives"; }
signal(){ git -C src fetch -q --depth 1 origin $BRANCH 2>/dev/null; git -C src show FETCH_HEAD:_source/gpu-kedusha/signal 2>/dev/null | tr -d '\r'; }
say "RUN $RUN"; [ -n "${TEST:-}" ] || { export DEBIAN_FRONTEND=noninteractive; apt-get update -qq; apt-get install -y -qq git curl ca-certificates python3 python3-pip >/dev/null; python3 -m pip install -q --break-system-packages uv || python3 -m pip install -q uv; }
# the way out first, there and back: if it does not open, nothing else is paid for
echo "Daven synthetic transfer test $RUN" > test.txt; U=$(put test.txt 1h) && curl -fsS -m 30 "$U" | cmp -s - test.txt || fail "the store cannot be reached from this machine"
say "transfer works: $U"
if [ -z "${TEST:-}" ]; then nvidia-smi --query-gpu=name,driver_version,memory.total --format=csv,noheader || fail "no NVIDIA card"; DEVICE=${DEVICE:-$(ldconfig -p | grep -q libnvoptix && echo OPTIX || echo CUDA)}; fi; DEVICE=${DEVICE:-CPU}
[ -d src ] || { git init -q src; git -C src remote add origin "${SRC:-$REPO}"; }
git -C src fetch -q --filter=blob:none --depth 1 origin "${COMMIT:-$BRANCH}" && git -C src sparse-checkout set --no-cone /_source/gpu-kedusha/ && git -C src checkout -q FETCH_HEAD || fail "the bundle did not arrive"
B=$W/src/_source/gpu-kedusha; git -C src rev-parse HEAD > out/commit.txt
if [ -z "${TEST:-}" ]; then say "installing Blender"; bash $B/setup.sh 2>&1 | tee out/setup.txt || fail "set-up"; fi
P=$B/venv/bin/python; [ -n "${TEST:-}" ] && P=python3
say "benchmark on $DEVICE: five frames"; $P $B/run.py --device $DEVICE --bench --out "$W/out/bench" 2>&1 | tee out/bench.txt
[ -s out/bench/bench.json ] || fail "the benchmark did not finish"
$P $B/compare.py $B/ref out/bench --floor $B/floor --sheet out/bench/sheet.png 2>&1 | tee out/compare.txt
( cd out && find commit.txt bench* compare.txt $(ls setup.txt 2>/dev/null) -type f ) | send bench || fail "the benchmark could not be sent"
say "WAITING for go $RUN (up to $WAIT minutes)"; T1=$(date +%s); S=
while [ "$S" != "go $RUN" ]; do [ "$S" = "done $RUN" ] && end "told to"; [ $(( $(date +%s)-T1 )) -gt $((WAIT*60)) ] && end "nobody answered"; sleep $POLL; A=$(signal); S=$(head -1 <<< "$A"); done
NO=$(sed -n 2p <<< "$A"); F=out/full; mkdir -p $F/kedusha; cp out/bench/kedusha/* $F/kedusha/; ls $F/kedusha/*.png | xargs -n1 basename | sed 's/.png//' > sent; say "rendering"
( for w in keys rest; do for f in desk port; do l=$($P $B/order.py $f $w $F $NO); [ -n "$l" ] && { $P $B/run.py --device $DEVICE --out "$W/$F" --only $f --frames "$l" >> out/full.txt 2>&1 || echo "run $f $w stopped" >> out/full.txt; }; done; done ) & R=$!; N=0
while :; do
  kill -0 $R 2>/dev/null && busy=1 || busy=0; [ $(gone) -ge $((LIMIT-14)) ] && [ $busy = 1 ] && { say "stopping the render to send what there is"; pkill -P $R; kill $R; pkill -f b3d/kedusha.py; sleep 2; busy=0; }
  $P - "$F/frames.jsonl" sent > ready 2>/dev/null <<< "import sys,json,os;d=set(open(sys.argv[2]).read().split());print('\n'.join(dict.fromkeys(x for x in(json.loads(l)['frame'].split('/')[-1].replace('.png','') for l in open(sys.argv[1])) if x not in d)))"; sed -i '/^$/d' ready
  c=$(wc -l < ready); [ $busy = 1 ] && [ $c -lt $EACH ] && { sleep $POLL; continue; }; [ $c = 0 ] && break
  head -$EACH ready > now; N=$((N+1)); sed 's#.*#full/kedusha/&.png\nfull/kedusha/&.json#' now | send "$(printf 'full-%02d' $N)" && cat now >> sent || { [ $busy = 0 ] && T=$((${T:-0}+1)) && [ $T -gt 3 ] && fail "frames could not be sent"; }
  say "$(wc -l < sent) of 720 frames sent"
done
tail -4 out/full.txt; say "FINISHED: $(wc -l < sent) frames, all sent. The links last 24 hours"
T2=$(date +%s); while [ $(( $(date +%s)-T2 )) -lt 1200 ]; do late; [ "$(signal | head -1)" = "done $RUN" ] && end "all fetched"; sleep $POLL; done; end "finished"
