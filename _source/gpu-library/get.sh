#!/bin/bash
# get.sh <INDEX link> <folder>: fetches what has been sent so far, each file checked, and unpacks the masters into <folder>/png (needs numpy and pillow: PY=<python>)
D=$(cd "$(dirname "$0")" && pwd); python3 -I -B "$D/../gpu-transfer/xfer.py" get "$1" "$2" || exit $?; ${PY:-python3} -I -B "$D/check.py" "$2" "$2/png"
