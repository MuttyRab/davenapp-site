#!/bin/bash
# Fetches the worker of one pinned commit and starts it. Made from start.in by mkstart.sh; nothing in it is secret.
export COMMIT=f389758e83e7309dff11a84f95267572fd3c9ca1 LIMIT=60
curl -fsSL --retry 9 https://raw.githubusercontent.com/MuttyRab/davenapp-site/$COMMIT/_source/gpu-library/worker.sh -o /root/worker.sh && echo "d8b00eeead95f76452d7e17d872516d5c43f9c499029ce41934ca40922151bdc  /root/worker.sh" | sha256sum -c - && exec bash /root/worker.sh
echo "[daven] THE WORKER DID NOT ARRIVE. Nothing was rendered. Stopping; if the console still shows this instance as running, stop it there"
curl -s -X PUT -H "Authorization: Bearer ${CONTAINER_API_KEY:-}" -H "Content-Type: application/json" -d '{"state":"stopped"}' "https://console.vast.ai/api/v0/instances/${CONTAINER_ID:-0}/"; sleep infinity
