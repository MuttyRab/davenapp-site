#!/bin/bash
# Rebuild the working folder from this checkpoint: restore.sh <empty working folder>
# Paths inside the scripts are rewritten to the new folder and to this checkout.
set -e
W=$(mkdir -p "$1" && cd "$1" && pwd); D=$(cd "$(dirname "$0")" && pwd); R=$(dirname "$D")
mkdir -p $W/{exr,look,stone,cap3,state,docs,v,keep,rt,print,num2,num3,badge,track3,turn3,gold,turn4,track4,days5,gold5,dawn,sun}
cp -r $D/{build,b3d,tools} $W/; cp $D/{render.py,snapshot.sh,restore.sh,frank500.ttf} $W/; cp $D/corners/*.json $W/exr/; cp $D/stone-masks/* $W/stone/
cp $D/state/*.done $W/state/ 2>/dev/null || true; cp $D/{REVIEW-LOG,SCREENSHOTS,RESUME}.md $W/docs/
cp -r $D/badge/. $W/badge/ 2>/dev/null || true
python3 -m venv $W/bl; $W/bl/bin/pip install -q bpy==5.3.1 numpy opencv-python-headless pillow
$W/bl/bin/python - $W $D <<'P'
import sys,glob,os
from PIL import Image
W,D=sys.argv[1]+'/',sys.argv[2]+'/'
for p in glob.glob(D+'masters/*.webp'):
    n=os.path.basename(p)[:-5];Image.open(p).save(W+('stone/d-'+n[6:] if n.startswith('slate') else n.replace('-','/',1) if n.startswith(('num2-','num3-')) else n.replace('-','/',1) if n.startswith(('track3-','turn3-','gold-','turn4-','track4-','days5-','gold5-','dawn-')) else 'look/'+n)+'.png')
for k in('track3','track4','days5','dawn'):
    for p in glob.glob(D+f'corners/{k}-*.json'):open(W+k+'/'+os.path.basename(p)[len(k)+1:],'w').write(open(p).read())
for p in glob.glob(D+'screens/*.webp'):Image.open(p).save(W+'cap3/'+os.path.basename(p)[:-5]+'.png')
P
grep -rlE "/tmp/claude-0/s/286183541315/scratchpad|/home/user/davenapp-site" $W --include=*.py --include=*.cjs --include=*.sh | grep -v "^$W/bl/" | xargs sed -i "s#/tmp/claude-0/s/286183541315/scratchpad#$W#g; s#/home/user/davenapp-site#$R#g"
# the page builder carries unchanged legal text and metadata over from the live site
git -C $R worktree add --detach $W/orig 8c3cb7249af45e9ae87c2313658d5625583e8e5f 2>/dev/null || true
echo "Ready in $W. Next: cd $W && python3 render.py status"
