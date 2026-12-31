#!/bin/bash
# Recovery only: takes finished pictures off a copy of a stopped machine's folder. Renders nothing.
#   where: a DOCKER instance (not a VM: Vast copies into a running container, but not into a running VM), Ubuntu 24.04, any cheap machine, 25 GB of disk
#   in:    /root/days/out/full/dates/ of the stopped machine, copied by its owner in Vast's own copy window to /rescue/dates. This script only ever reads it
#   check: 172 pairs of picture and .json, every picture opened to its last line; four of them against the processor's own (gate.py, limits unchanged, nothing overrules it)
#   out:   lossless masters proved pixel by pixel, the SHA-256 of every source file, and one FINAL INDEX link (qurl.sh, 72 hours)
#   part:  if pictures are missing or the gate refuses, nothing is sent: the missing ones are named and the machine stops
#   end:   it only ever STOPS its own machine, 28 minutes after it began at the latest. There is no line here that deletes a machine or a source file
set -u -o pipefail; export PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:$PATH; LIMIT=${LIMIT:-28}; PATIENCE=${PATIENCE:-18}; QUIET=${QUIET:-180}; IN=${IN:-/rescue}; W=${WORK:-/rescue-work}; export STORES=${STORES:-https://qurl.sh} PART=${PART:-8000000} KEEP=72h
BUNDLE=02b8d62cbdc710e1b48bbe9c423b66ab51c613b8; RAW=${SRC:-https://raw.githubusercontent.com/MuttyRab/davenapp-site/$BUNDLE/_source}
mkdir -p "$IN/dates" "$W/out" "$W/state" "$W/src"; cd "$W"; T0=$(date +%s); STARTS=$(( $(cat starts 2>/dev/null || echo 0)+1 )); echo $STARTS > starts   # every start has its own clock, and after six starts it only stops: a container that keeps falling over cannot run for ever
gone(){ echo $(( ($(date +%s)-T0)/60 )); }
say(){ echo "[rescue $(gone)m] $*" | tee -a out/log.txt; }
own(){ local v="${!1:-}"; [ -n "$v" ] || v=$( (tr '\0' '\n' < /proc/1/environ; cat /etc/environment) 2>/dev/null | sed -n "s/^$1=//p" | head -1 | tr -d '"'); echo "$v"; }
stopit(){ trap - EXIT; say "STOPPING: $1. Both disks stay as they are: delete neither before get.sh has said THE DISK IS NOT NEEDED ANY MORE"; [ -n "${TEST:-}" ] && { kill ${CLOCK:-} 2>/dev/null; kill -9 $$; }
  local id key; id=$(own CONTAINER_ID); key=$(own CONTAINER_API_KEY); [ -n "$id" ] || id=$(own VAST_CONTAINERLABEL | tr -dc 0-9); sleep 10
  for i in 1 2 3 4 5 6; do curl -sS -o /dev/null -w 'stop: HTTP %{http_code}\n' -m 30 -X PUT -H "Authorization: Bearer $key" -H 'Content-Type: application/json' -d '{"state":"stopped"}' "https://console.vast.ai/api/v0/instances/$id/"; sleep 40; command -v uvx >/dev/null && uvx -q vastai stop instance "$id" --api-key "$key" >/dev/null 2>&1; sleep 20; done
  say "COULD NOT STOP ITSELF: stop (do not delete) this instance in the Vast console"; sleep infinity; }
main(){
[ $STARTS -le 6 ] || stopit "started $STARTS times"
( while [ $(( $(date +%s)-T0 )) -lt $((LIMIT*60)) ]; do sleep 5; done; stopit "time limit of $LIMIT minutes. Started again, it goes on where it was" ) & CLOCK=$!; trap 'stopit "something went wrong, see above"' EXIT
say "ready for the copy: source /root/days/out/full/dates/ (with the last /), destination /rescue/dates"
fetch(){ mkdir -p "$(dirname "src/$1")"; [ -f "src/$1" ] && echo "$2  src/$1" | sha256sum -c --status && return; curl -fsS --retry 6 --retry-all-errors -m 120 -o "src/$1" "$RAW/$1" && echo "$2  src/$1" | sha256sum -c --status; }
while read -r h f; do [ -z "$h" ] || fetch "$f" "$h" || stopit "a file of the bundle did not arrive as it was pinned: $f"; done <<'L'
4369df14ca50bf0ff37ecebec82c4413aa7554e099797d89c1da15776f6ee4b2 gpu-holiday/frames.txt
13c2add0058e1731b2f36e628660b1a2924140194eb6dac8f94a32b3b46d164d gpu-holiday/pairs.py
931137cc2f5f98845d6f612a3b03f7a8120c76926bb0a4a7ee1dbe67db58348e gpu-holiday/gate.py
155f60f225ad1a016d52c0229077ef5ed2ae6d954873b744f9109502f630b0fc gpu-holiday/pack.py
3cf13f55cb4061a09a38f72a4e3c4fdd3f5ae90ae10ec376f9203132981f87d3 gpu-holiday/ref4/desk-102.png
3a34abfa39008148beb35f326fc9278f80d572eff0e51a620e90be65318950d8 gpu-holiday/ref4/desk-225.png
80e874b0d0f92981cc0e201d65bd20f0cf8a30d5d84d4e27d99b24185a089da4 gpu-holiday/ref4/desk-354.png
2a12da8785def47b89faab08c0d4dbb6542408ce877002be4f58164bdc26a17d gpu-holiday/ref4/desk-503.png
d53907fd894523983a62d30d452f30fcf7c7164ebe76d51f019d50c8c8b678ec gpu-days/compare.py
2d9cc1be2b8108e2d96f5a681bd5d9e365b01a0de9b57bded75ec34f891a1fa2 gpu-transfer/xfer.py
L
B=$W/src/gpu-holiday
if [ -n "${PY:-}" ]; then P=$PY; else P=$W/venv/bin/python; "$P" -c 'import cv2,PIL,numpy' 2>/dev/null || { export DEBIAN_FRONTEND=noninteractive; command -v pip3 >/dev/null || apt-get install -y -qq python3 python3-pip >/dev/null; python3 -m pip install -q --break-system-packages uv 2>&1 | tail -3
  uv venv -q --clear --python 3.13 venv && uv pip install -q --python "$P" numpy==2.5.3 opencv-python-headless==5.1.0.95 pillow==13.0.0; } || stopit "Python's picture tools did not install"; fi
CUT=120 python3 -B src/gpu-transfer/xfer.py probe state 2>&1 | tee -a out/log.txt; [ ${PIPESTATUS[0]} = 0 ] || stopit "the store cannot be reached from this machine"
# waiting: complete as soon as all pairs are there and open; partial when nothing has moved for QUIET seconds, or when PATIENCE minutes are over
shape(){ find "$IN" -type f -printf '%P %s\n' 2>/dev/null | sort | sha256sum; }
NEED=$(wc -w < ${NAMES_FILE:-$B/frames.txt}); seen=; last=; since=$(date +%s); told=0
while :; do
  n=$(find "$IN" -type f -name 'desk-*.png' | wc -l); s=$(shape); t=$(date +%s); [ "$s" = "$last" ] || { last=$s; since=$t; }; still=$((t-since))
  [ $((t-told)) -ge 60 ] && { say "$n wide pictures have arrived"; told=$t; }
  if [ $n -gt 0 ] && [ $still -ge ${SETTLE:-15} ]; then
    [ $n -ge $NEED ] && [ $(find "$IN" -type f -name 'desk-*.json' | wc -l) -ge $NEED ] && [ "$s" != "$seen" ] && { seen=$s; "$P" -B $B/pairs.py "$IN" out > out/pairs.txt 2>&1 && break; }
    [ $still -ge $QUIET ] && WHY="the copy stands still"; fi
  [ $(( (t-T0)/60 )) -ge $PATIENCE ] && WHY="waited $PATIENCE minutes"
  [ -n "${WHY:-}" ] && { [ $n -gt 0 ] || stopit "$WHY and nothing was copied to /rescue/dates"; "$P" -B $B/pairs.py "$IN" out | tee -a out/log.txt; stopit "$WHY: the folder is not complete, the missing pictures are named above and in $W/out/missing.txt. Nothing was sent"; }
  sleep ${POLL:-5}
done
cat out/pairs.txt | tee -a out/log.txt; D=$(cat out/folder.txt)
"$P" -B $B/gate.py $B/ref4 "$D" 4 2>&1 | tee out/gate.txt | tee -a out/log.txt; [ ${PIPESTATUS[0]} = 0 ] || stopit "the gate refused these pictures. Nothing was sent"
say "packing $NEED lossless masters"; "$P" -B $B/pack.py "$D" out/full 2>&1 | tee -a out/log.txt; [ ${PIPESTATUS[0]} = 0 ] || stopit "packing"
[ "$(ls out/full/*.sum | wc -l)" = $NEED ] || stopit "a master is missing"
( cd "$D" && sha256sum -c --status "$W/out/SOURCE.sha256" ) || stopit "a source file changed while it was read"; say "the source files are untouched, all $(wc -l < out/SOURCE.sha256) of them"
( cd out; printf 'SOURCE.sha256\ngate.txt\npairs.txt\n'; ls full/desk-*.sum | while read f; do echo "${f%.sum}.webp ${f%.sum}.json $f"; done ) > names; python3 -B src/gpu-transfer/xfer.py send out state < names 2>&1 | tee sent.txt; [ ${PIPESTATUS[0]} = 0 ] || stopit "not everything could be sent. Started again, it sends the rest"
I=$(cat sent.txt state/index.url 2>/dev/null | sed -n 's/^INDEX \(http[^ ]*\).*/\1/p' | tail -1); [ -n "$I" ] || stopit "sent, but without a link to the list"; echo "INDEX $I" > state/index.url
say "FINISHED: all pairs are lossless, sent, and read back"; say "FINAL INDEX $I"; stopit "finished"
}
main; exit
