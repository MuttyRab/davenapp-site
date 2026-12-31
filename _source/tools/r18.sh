#!/bin/bash
# r18.sh <INDEX link>: fetch the card's pictures, check them, put them beside the old ones, pack the calendar film
cd /tmp/claude-0/s/286183541315/scratchpad; set -e; D=/home/user/davenapp-site/_source/gpu-days; G=$PWD/gpu/r18; mkdir -p $G dm track6gpu
[ "$1" = none ] || bash $D/get.sh "$1" $G || echo "not everything is here yet"
python3 - <<'P'
# what the card did not send comes from this machine's own frames; with one picture missing nothing is built
import os,sys,shutil
G='gpu/r18/full/';L=[l.strip() for l in open('/home/user/davenapp-site/_source/gpu-days/frames.txt')];card=[l for l in L if os.path.exists(G+l+'.png') and os.path.exists(G+l+'.json')];print('from the card',len(card),'of',len(L));gone=[]
for l in L:
    own=('dates18/' if l.startswith('dates') else 'track6/')+l.split('/')[1]
    if l in card:continue
    if os.path.exists(own+'.png') and os.path.exists(own+'.json'):
        if l.startswith('dates'):os.makedirs('own18',exist_ok=True);[shutil.copy(own+e,'own18/') for e in('.png','.json')]
    else:gone.append(l)
print('missing',len(gone),*gone[:12]);sys.exit(any(l.startswith('dates') for l in gone))
P
bl/bin/python - <<'P'
# every picture opens, has its size and is not empty
import cv2,glob,sys
bad=0
for p in glob.glob('gpu/r18/full/*/*.png')+glob.glob('own18/*.png'):
    a=cv2.imread(p,-1);w={'desk':(1000,1600),'port':(1100,880)}.get(p.split('/')[-1][:4],(1400,880))
    if a is None or a.shape[:2]!=w or a.std()<1:bad+=1;print('BAD',p,None if a is None else a.shape)
print('pictures with faults',bad);sys.exit(bad>0)
P
for f in gpu/dates/full/dates/*;do ln -sf $PWD/$f dm/;done; for f in $G/full/dates/* $PWD/own18/*;do [ -e $f ] && ln -sf $f dm/;done; cp -n $G/full/track6/* track6/ || true
for f in $(grep ^dates /home/user/davenapp-site/_source/gpu-days/frames.txt | cut -d/ -f2);do readlink dm/$f.png | grep -q "gpu/dates/" && { echo "old picture $f"; exit 1; };done; export DATES=$PWD/dm/; bl/bin/python tools/roll.py days desk; bl/bin/python tools/roll.py days port mini; echo ROLLED $(date +%T)
bl/bin/python tools/stills18.py; bl/bin/python tools/flow.py days-desk days-port; bl/bin/python tools/flowpack.py days-desk days-port; echo R18DONE $(date +%T)
