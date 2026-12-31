#!/bin/bash
# The short way in: starts the worker for the shelf moments of one pinned commit and no other, and stops the machine within 30 minutes whatever happens. It holds no secret and deletes nothing: the disk stays.
export COMMIT=24c23f20f528b95eabe90fa7e132889d4160111c LIMIT=${LIMIT:-27}
API=${API:-https://console.vast.ai/api/v0} RAW=${RAW:-https://raw.githubusercontent.com/MuttyRab/davenapp-site/$COMMIT/_source/gpu-between/worker.sh} W=${W:-/root/worker.sh}
off(){ echo "[daven] $1: stopping this machine. Its disk stays"; while :; do curl -s -o /dev/null -w '[daven] stop asked: HTTP %{http_code}\n' -X PUT -H "Authorization: Bearer ${CONTAINER_API_KEY:-}" -H 'Content-Type: application/json' -d '{"state":"stopped"}' "$API/instances/${CONTAINER_ID:-0}/"; sleep ${AGAIN:-20}; done; }
# a clock of its own, apart from the worker's (27 minutes): at 28 minutes it asks for the stop itself, and goes on asking
( sleep ${HARD:-1680}; off "28 minutes are over" ) &
curl -fsSL --retry 9 "$RAW" -o "$W" && echo "a2f4801f57c7a97d1a2779b5085c95bcd2fb0ca9b31ed479783a979dea01c499  $W" | sha256sum -c - && { bash "$W"; off "the worker has ended"; }
off "the worker did not arrive"
