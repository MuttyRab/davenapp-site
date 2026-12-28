#!/bin/bash
# Fetches the worker of one pinned commit and starts it. Made from start.in by mkstart.sh; nothing in it is secret.
export COMMIT=e3420aadbd255961a1d5eaf60d3a3938c8047c03 LIMIT=40
curl -fsSL --retry 9 https://raw.githubusercontent.com/MuttyRab/davenapp-site/$COMMIT/_source/gpu-watch/worker.sh -o /root/worker.sh && echo "f9154e41f4990ecb6b9b17a00b7941e8812ae4b4e3887b88752a06f5c31266ed  /root/worker.sh" | sha256sum -c - && exec bash /root/worker.sh
echo "[daven] THE WORKER DID NOT ARRIVE. Nothing was rendered. Stopping; if the console still shows this instance as running, stop it there"
curl -s -X PUT -H "Authorization: Bearer ${CONTAINER_API_KEY:-}" -H "Content-Type: application/json" -d '{"state":"stopped"}' "https://console.vast.ai/api/v0/instances/${CONTAINER_ID:-0}/"; sleep infinity
