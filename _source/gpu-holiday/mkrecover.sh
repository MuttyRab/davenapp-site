#!/bin/bash
# mkrecover.sh <commit that holds the bundle>: writes recover.sh from recover.in with that commit and the SHA-256 of every file it will fetch
cd "$(dirname "$0")/.."; export C=$1 L=$(sha256sum gpu-holiday/{frames.txt,pairs.py,gate.py,pack.py} gpu-holiday/ref4/*.png gpu-days/compare.py gpu-transfer/xfer.py); python3 - <<'P'
import os
s=open('gpu-holiday/recover.in').read();s=s.replace('@BUNDLE@',os.environ['C']).replace('@FILES@',os.environ['L'].replace('  ',' '));assert '@' not in s.split('main(){')[0].split('BUNDLE=')[1][:60];open('gpu-holiday/recover.sh','w').write(s)
P
bash -n gpu-holiday/recover.sh && echo "recover.sh, bundle $1, $(echo "$L" | wc -l) files"
