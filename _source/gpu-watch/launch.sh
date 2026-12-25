#!/bin/bash
# The short way in: starts the watch worker of one pinned commit and no other, and stops the machine within 30 minutes whatever happens. It holds no secret and deletes nothing: the disk stays.
export COMMIT=22f72b413913c29778f35d01bcc076d12e000e03 LIMIT=${LIMIT:-27}
API=${API:-https://console.vast.ai/api/v0} RAW=${RAW:-https://raw.githubusercontent.com/MuttyRab/davenapp-site/$COMMIT/_source/gpu-watch/worker.sh} W=${W:-/root/worker.sh}
off(){ echo "[daven] $1: stopping this machine. Its disk stays"; while :; do curl -s -o /dev/null -w '[daven] stop asked: HTTP %{http_code}\n' -X PUT -H "Authorization: Bearer ${CONTAINER_API_KEY:-}" -H 'Content-Type: application/json' -d '{"state":"stopped"}' "$API/instances/${CONTAINER_ID:-0}/"; sleep ${AGAIN:-20}; done; }
# a clock of its own, apart from the worker's (27 minutes): at 28 minutes it asks for the stop itself, and goes on asking
( sleep ${HARD:-1680}; off "28 minutes are over" ) &
curl -fsSL --retry 9 "$RAW" -o "$W" && echo "10accd6bc30042a5d7bb9d6f11f4eca42dbdc9d5013315ef5330f78455cfda83  $W" | sha256sum -c - && { bash "$W"; off "the worker has ended"; }
off "the worker did not arrive"
