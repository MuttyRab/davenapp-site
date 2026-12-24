#!/bin/bash
# get.sh <INDEX link> <folder>: everything the worker has sent so far, each file checked
D=$(cd "$(dirname "$0")" && pwd); python3 -I -B "$D/../gpu-transfer/xfer.py" get "$1" "$2"; c=$?; for f in desk port; do for i in $(seq -f %03g 0 144); do [ -f "$2/full/$f-$i.avif" ] || echo -n "$f-$i "; done; done | head -c 600; echo; exit $c
