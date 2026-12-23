#!/bin/bash
# get.sh <ADDRESS> <bench|full> <folder>: fetch a worker's pictures over https, check every one against its SHA-256, and fetch again what differs
set -eu; A=${1%/}; K=$2; O=$3; mkdir -p "$O"; cd "$O"; curl -fsS --retry 5 "$A/SHA256-$K" -o SHA256-$K; for f in commit.txt state.txt $K.txt; do curl -fsS --retry 3 "$A/$f" -o $f || true; done
for try in 1 2 3; do awk '{print $2}' SHA256-$K | while read f; do echo "$(sha256sum "$f" 2>/dev/null | cut -d' ' -f1)  $f"; done | grep -vxFf SHA256-$K | sed 's/^ *[0-9a-f]* *//' > missing || true; [ -s missing ] || break
  xargs -a missing -P 6 -I{} curl -fsS --retry 5 --create-dirs "$A/{}" -o "{}" || true; done
sha256sum -c --quiet SHA256-$K && echo "all $(wc -l < SHA256-$K) files are here and match"
