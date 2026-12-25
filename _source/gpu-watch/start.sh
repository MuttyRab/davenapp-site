#!/bin/bash
# Fetches the worker of one pinned commit and starts it. Made from start.in by mkstart.sh; nothing in it is secret.
export COMMIT=22f72b413913c29778f35d01bcc076d12e000e03 LIMIT=40
curl -fsSL --retry 9 https://raw.githubusercontent.com/MuttyRab/davenapp-site/$COMMIT/_source/gpu-watch/worker.sh -o /root/worker.sh && echo "10accd6bc30042a5d7bb9d6f11f4eca42dbdc9d5013315ef5330f78455cfda83  /root/worker.sh" | sha256sum -c - && exec bash /root/worker.sh
echo "[daven] THE WORKER DID NOT ARRIVE. Nothing was rendered. Stopping; if the console still shows this instance as running, stop it there"
curl -s -X PUT -H "Authorization: Bearer ${CONTAINER_API_KEY:-}" -H "Content-Type: application/json" -d '{"state":"stopped"}' "https://console.vast.ai/api/v0/instances/${CONTAINER_ID:-0}/"; sleep infinity
