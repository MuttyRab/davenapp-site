#!/bin/bash
# mkrecover.sh <commit that holds the bundle>: writes recover.sh from recover.in with that commit and the SHA-256 of every file it will fetch
cd "$(dirname "$0")/../.."; export C=$1 L=$(sha256sum gpu-compass/recover/{ALL.sha256,SEND.sha256,whole.py} gpu-transfer/xfer.py); python3 - <<'Q'
import os
s=open('gpu-compass/recover/recover.in').read();assert s.count('@BUNDLE@')==1 and s.count('@FILES@')==1;open('gpu-compass/recover/recover.sh','w').write(s.replace('@BUNDLE@',os.environ['C']).replace('@FILES@',os.environ['L'].replace('  ',' ')))
Q
bash -n gpu-compass/recover/recover.sh && echo "recover.sh, bundle $1, $(echo "$L" | wc -l) files"
