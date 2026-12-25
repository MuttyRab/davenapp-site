#!/bin/bash
# Recovery only: takes finished pictures off a copy of a stopped machine's folder. Renders nothing.
#   where: a DOCKER instance (not a VM), Ubuntu 24.04, the cheapest reliable machine there is, 12 GB of disk. No graphics card is used
#   in:    /root/compass/out/png/ of the stopped machine 67813766, copied by its owner in Vast's own copy window to /rescue/png. This script only ever reads it
#   check: 194 originals, each with the SHA-256 the card itself wrote down on 24 December when it made them (ALL.sha256). One other byte anywhere, and nothing is sent
#   out:   the 190 that are not backed up yet, as they are, in parts that are read back and compared, and one FINAL INDEX link (qurl.sh, 72 hours)
#   part:  if pictures are missing or differ, nothing is sent: they are named and the machine stops
#   end:   it only ever STOPS its own machine, 28 minutes after it began at the latest. There is no line here that deletes a machine or a source file
set -u -o pipefail; export PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:$PATH; LIMIT=${LIMIT:-28}; PATIENCE=${PATIENCE:-18}; QUIET=${QUIET:-180}; IN=${IN:-/rescue}; W=${WORK:-/rescue-work}; export STORES=${STORES:-https://qurl.sh} PART=${PART:-16000000} KEEP=72h
BUNDLE=84897207d3ba16a4e705d37540fdfed1fff40113; RAW=${SRC:-https://raw.githubusercontent.com/MuttyRab/davenapp-site/$BUNDLE/_source}
mkdir -p "$IN/png" "$W/out" "$W/state" "$W/src"; cd "$W"; T0=$(date +%s); STARTS=$(( $(cat starts 2>/dev/null || echo 0)+1 )); echo $STARTS > starts   # every start has its own clock, and after six starts it only stops: a container that keeps falling over cannot run for ever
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
say "ready for the copy: source 67813766 /root/compass/out/png/ (with the last /), destination /rescue/png"
fetch(){ mkdir -p "$(dirname "src/$1")"; [ -f "src/$1" ] && echo "$2  src/$1" | sha256sum -c --status && return; curl -fsS --retry 6 --retry-all-errors -m 120 -o "src/$1" "$RAW/$1" && echo "$2  src/$1" | sha256sum -c --status; }
while read -r h f; do [ -z "$h" ] || fetch "$f" "$h" || stopit "a file of the bundle did not arrive as it was pinned: $f"; done <<'L'
eda95408397cf64a905a014ef00f61e8111729828d5079c8fbc834f6ac5bf823 gpu-compass/recover/ALL.sha256
c9528f2071902fb90359e5b5b58b13b616b3f57cdde0466a82304ad10439f774 gpu-compass/recover/SEND.sha256
0a55facc46409c0fe49c7a83fd99b2159518dcdab8c25638715748555949c797 gpu-compass/recover/whole.py
a180f24b8ca00e833f253132cf036db5d6643853bf056147558a7b21a8d5148e gpu-transfer/xfer.py
L
B=$W/src/gpu-compass/recover; P=python3
command -v python3 >/dev/null || { export DEBIAN_FRONTEND=noninteractive; apt-get install -y -qq python3 >/dev/null 2>&1; }; command -v python3 >/dev/null || stopit "Python did not install"
CUT=120 python3 -B src/gpu-transfer/xfer.py probe state 2>&1 | tee -a out/log.txt; [ ${PIPESTATUS[0]} = 0 ] || stopit "the store cannot be reached from this machine"
# waiting: complete as soon as all pairs are there and open; partial when nothing has moved for QUIET seconds, or when PATIENCE minutes are over
shape(){ find "$IN" -type f -printf '%P %s\n' 2>/dev/null | sort | sha256sum; }
ALL=${ALL_FILE:-$B/ALL.sha256}; SEND=${SEND_FILE:-$B/SEND.sha256}; NEED=$(wc -l < "$ALL"); seen=; last=; since=$(date +%s); told=0
while :; do
  n=$(find "$IN" -type f \( -name 'desk-*.png' -o -name 'port-*.png' \) | wc -l); s=$(shape); t=$(date +%s); [ "$s" = "$last" ] || { last=$s; since=$t; }; still=$((t-since))
  [ $((t-told)) -ge 60 ] && { say "$n pictures have arrived"; told=$t; }
  if [ $n -gt 0 ] && [ $still -ge ${SETTLE:-15} ]; then
    [ $n -ge $NEED ] && [ "$s" != "$seen" ] && { seen=$s; "$P" -I -B $B/whole.py "$IN" "$ALL" out > out/whole.txt 2>&1 && break; }
    [ $still -ge $QUIET ] && WHY="the copy stands still"; fi
  [ $(( (t-T0)/60 )) -ge $PATIENCE ] && WHY="waited $PATIENCE minutes"
  [ -n "${WHY:-}" ] && { [ $n -gt 0 ] || stopit "$WHY and nothing was copied to /rescue/png"; "$P" -I -B $B/whole.py "$IN" "$ALL" out | tee -a out/log.txt; stopit "$WHY: the folder is not complete, the pictures that are missing or differ are named above and in $W/out/missing.txt. Nothing was sent"; }
  sleep ${POLL:-5}
done
cat out/whole.txt | tee -a out/log.txt; D=$(cat out/folder.txt); say "GATE PASSED: all $NEED originals have the card's own SHA-256"
say "sending $(wc -l < "$SEND") originals as they are"; sed 's/^[^ ]* *//' "$SEND" | python3 -B src/gpu-transfer/xfer.py send "$D" "$W/state" 2>&1 | tee sent.txt; [ ${PIPESTATUS[1]} = 0 ] || stopit "not everything could be sent. Started again, it sends the rest"
( cd "$D" && sha256sum -c --status "$ALL" ) || stopit "a source file changed while it was read"; say "the source files are untouched, all $NEED of them"
I=$(cat sent.txt state/index.url 2>/dev/null | sed -n 's/^INDEX \(http[^ ]*\).*/\1/p' | tail -1); [ -n "$I" ] || stopit "sent, but without a link to the list"; echo "INDEX $I" > state/index.url
say "FINISHED: every original is sent and read back"; say "FINAL INDEX $I"; stopit "finished"
}
main; exit
