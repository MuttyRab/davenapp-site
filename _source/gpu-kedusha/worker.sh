#!/bin/bash
# An unattended render worker for one rented machine. It holds no password, key or token of anybody's and nothing can log in to it.
#   in:   this public repository, over HTTPS
#   out:  a read-only web address (Cloudflare quick tunnel, https, port 443) that this script opens and prints as "ADDRESS"
#   say:  it reads one public line, _source/gpu-kedusha/signal, from the branch: "go <run>" to render all 720, "done <run>" to end
#   end:  it destroys its own instance when told, when nobody answers, or at the time limit, whichever is first
set -u; LIMIT=${LIMIT:-150}; WAIT=${WAIT:-40}; DEVICE=${DEVICE:-OPTIX}; BRANCH=claude/tender-cannon-8tlfxx; REPO=https://github.com/MuttyRab/davenapp-site.git
W=${WORK:-/root/kedusha}; T0=$(date +%s); RUN=${RUN:-$(od -An -N5 -tx1 /dev/urandom | tr -d ' \n')}; mkdir -p "$W/out"; cd "$W"
say(){ echo "[daven $(( ($(date +%s)-T0)/60 ))m] $*"; echo "$*" > out/state.txt; }
end(){ say "ENDING: $1"; [ -n "${TEST:-}" ] && exit 0
  export VAST_API_KEY=${CONTAINER_API_KEY:-}
  for i in 1 2 3 4 5; do for how in destroy stop; do uvx -q vastai $how instance "$CONTAINER_ID" --api-key "$VAST_API_KEY" $([ $how = destroy ] && echo -y) && sleep 60; done; sleep 20; done
  say "COULD NOT END ITSELF: destroy this instance in the Vast console now"; sleep infinity; }
( sleep $((LIMIT*60)); touch "$W/late" ) &
late(){ [ -e "$W/late" ] && end "time limit of $LIMIT minutes"; }
signal(){ git -C src fetch -q --depth 1 origin $BRANCH 2>/dev/null; git -C src show FETCH_HEAD:_source/gpu-kedusha/signal 2>/dev/null | tr -d '\r\n'; }
say "RUN $RUN"
[ -n "${TEST:-}" ] || { export DEBIAN_FRONTEND=noninteractive; apt-get update -qq; apt-get install -y -qq git curl ca-certificates python3 python3-pip >/dev/null; python3 -m pip install -q --break-system-packages uv || python3 -m pip install -q uv; }
# the way out first: if it does not open, nothing else is paid for
( cd out && exec python3 -m http.server 8901 --bind 127.0.0.1 >/dev/null 2>&1 ) &
if [ -z "${TEST:-}" ]; then
  # Cloudflare's own package, checked by its signature
  curl -fsSL https://pkg.cloudflare.com/cloudflare-main.gpg -o /usr/share/keyrings/cloudflare-main.gpg
  echo "deb [signed-by=/usr/share/keyrings/cloudflare-main.gpg] https://pkg.cloudflare.com/cloudflared any main" > /etc/apt/sources.list.d/cloudflared.list
  apt-get update -qq; apt-get install -y -qq cloudflared >/dev/null; command -v cloudflared >/dev/null || end "cloudflared did not install"
  for p in http2 quic http2; do
    cloudflared tunnel --no-autoupdate --protocol $p --url http://127.0.0.1:8901 > tunnel.log 2>&1 & C=$!
    for i in $(seq 40); do sleep 2; A=$(grep -om1 'https://[a-z0-9-]*\.trycloudflare\.com' tunnel.log); [ -n "$A" ] && curl -fsS -m 8 "$A/state.txt" >/dev/null 2>&1 && break 2; A=; done; kill $C 2>/dev/null
  done
  [ -n "${A:-}" ] || { tail -5 tunnel.log; end "no way out of this machine"; }
  for i in 1 2 3; do echo; echo "ADDRESS $A   RUN $RUN"; done; echo
fi
[ -d src ] || { git init -q src; git -C src remote add origin "${SRC:-$REPO}"; }
git -C src fetch -q --filter=blob:none --depth 1 origin "${COMMIT:-$BRANCH}" && git -C src sparse-checkout set --no-cone /_source/gpu-kedusha/ && git -C src checkout -q FETCH_HEAD || end "the bundle did not arrive"
B=$W/src/_source/gpu-kedusha
git -C src rev-parse HEAD > out/commit.txt
say "installing Blender"; [ -n "${TEST:-}" ] || bash $B/setup.sh 2>&1 | tee out/setup.txt || end "set-up failed"
P=$B/venv/bin/python; [ -n "${TEST:-}" ] && P=python3
say "benchmark: five frames"; $P $B/run.py --device $DEVICE --bench --out "$W/out/bench" 2>&1 | tee out/bench.txt
[ -s out/bench/bench.json ] || end "the benchmark did not finish"
( cd out && find bench -name '*.png' -o -name '*.json' | sort | xargs sha256sum > SHA256-bench )
say "WAITING for go $RUN (up to $WAIT minutes)"
for i in $(seq $((WAIT*3))); do late; S=$(signal); [ "$S" = "go $RUN" ] && break; [ "$S" = "done $RUN" ] && end "told to"; sleep 20; done
[ "$(signal)" = "go $RUN" ] || end "nobody answered"
say "rendering all 720"; $P $B/run.py --device $DEVICE --out "$W/out/full" > out/full.txt 2>&1 & R=$!
while kill -0 $R 2>/dev/null; do late; echo "$(ls out/full/kedusha/*.png 2>/dev/null | wc -l) of 720" > out/count.txt; sleep 20; done
( cd out && find full -name '*.png' -o -name '*.json' | sort | xargs sha256sum > SHA256-full.part && mv SHA256-full.part SHA256-full )
echo "$(ls out/full/kedusha/*.png 2>/dev/null | wc -l) of 720" > out/count.txt; say "FINISHED, waiting for the pictures to be fetched"
while :; do late; [ "$(signal)" = "done $RUN" ] && end "all fetched"; sleep 20; done
