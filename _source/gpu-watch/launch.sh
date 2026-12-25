#!/bin/bash
# The short way in: starts the watch worker of one pinned commit and no other, and stops the machine within 30 minutes whatever happens. It holds no secret and deletes nothing: the disk stays.
export COMMIT=7d258b3063748fe30c0a947d0e31a4d3fe736de5 LIMIT=${LIMIT:-27}
API=${API:-https://console.vast.ai/api/v0} RAW=${RAW:-https://raw.githubusercontent.com/MuttyRab/davenapp-site/$COMMIT/_source/gpu-watch/worker.sh} W=${W:-/root/worker.sh}
off(){ echo "[daven] $1: stopping this machine. Its disk stays"; while :; do curl -s -o /dev/null -w '[daven] stop asked: HTTP %{http_code}\n' -X PUT -H "Authorization: Bearer ${CONTAINER_API_KEY:-}" -H 'Content-Type: application/json' -d '{"state":"stopped"}' "$API/instances/${CONTAINER_ID:-0}/"; sleep ${AGAIN:-20}; done; }
# a clock of its own, apart from the worker's (27 minutes): at 28 minutes it asks for the stop itself, and goes on asking
( sleep ${HARD:-1680}; off "28 minutes are over" ) &
curl -fsSL --retry 9 "$RAW" -o "$W" && echo "f9154e41f4990ecb6b9b17a00b7941e8812ae4b4e3887b88752a06f5c31266ed  $W" | sha256sum -c - && { bash "$W"; off "the worker has ended"; }
off "the worker did not arrive"
