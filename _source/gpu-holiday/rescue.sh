#!/bin/bash
# rescue.sh <folder with desk-*.png and .json>: for pictures that are finished already, on the disk of the stopped machine 67755009. Run on the owner's own computer; it needs python3 with numpy, pillow and opencv-python-headless.
#   first:  vastai copy 67755009:/root/days/out/full/dates/ ./dates        (the machine stays stopped. DO NOT START IT: its old installer fails the second time, and that worker answers a failure by deleting the machine)
#   then :  bash rescue.sh ./dates                                          compares four pictures with the references, packs the desktop ones without loss, sends them, and prints one FINAL INDEX link
set -e -o pipefail; H=$(cd "$(dirname "$0")" && pwd); F=$(cd "$1" && pwd); W=$PWD/holiday-rescue; mkdir -p $W/out/png; PY=${PY:-python3}
$PY - "$F" "$W/out/png" "$H" <<'P'
import sys,os,shutil
from PIL import Image
f,o,h=sys.argv[1:];n=0;L=open(h+'/frames.txt').read().split()
for x in L:
    try:Image.open(f'{f}/{x}.png').load();assert os.path.exists(f'{f}/{x}.json')
    except Exception:continue
    [shutil.copy(f'{f}/{x}.{k}',o) for k in('png','json')];n+=1
print(f'{n} of {len(L)} desktop pictures are whole');sys.exit(not n)
P
mkdir -p $W/ref; for r in $H/ref/*.png; do [ -f $W/out/png/$(basename $r) ] && cp $r $W/ref/; done; $PY -B $H/gate.py $W/ref $W/out/png $(ls $W/ref | wc -l) | tee $W/out/gate.txt
$PY -B $H/pack.py $W/out/png $W/out/full; export STORES=${STORES:-https://qurl.sh} PART=${PART:-8000000} KEEP=72h
( cd $W/out; echo gate.txt; ls full/desk-* ) | python3 -B $H/../gpu-transfer/xfer.py send $W/out $W/state | tee $W/log.txt; echo "FINAL $(grep '^INDEX http' $W/log.txt | tail -1 | cut -d' ' -f1,2)"
