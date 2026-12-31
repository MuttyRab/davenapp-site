#!/bin/bash
# get.sh <INDEX link> <folder>: everything the worker has sent so far, each file checked; when the manifest is here, every expected name too
D=$(cd "$(dirname "$0")" && pwd); python3 -I -B "$D/../gpu-transfer/xfer.py" get "$1" "$2" || exit $?; cd "$2"
[ -f MANIFEST.sha256 ] && { sha256sum -c --quiet MANIFEST.sha256 && echo "all $(wc -l < MANIFEST.sha256) files are as they left the machine"; while read -r f; do [ -f "full/$f.json" ] && [ -f "full/$f.png" ] || echo "missing $f"; done < expected.txt; } || true
