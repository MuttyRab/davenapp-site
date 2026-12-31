#!/bin/bash
# the processor's own share of the calendar, from the end of the card's list ; whatever the card has already sent, or this machine already has, is left out
cd /tmp/claude-0/s/286183541315/scratchpad; export DAVEN_ROOT=$PWD/dfix OUT=$PWD/dates18/ DAVEN_DEVICE=CPU

while :; do
  L=$(python3 - <<'P'
import os,sys
L=[l.strip() for l in open('/home/user/davenapp-site/_source/gpu-days/frames.txt')]
L=[l.split('/')[1] for l in L if l.startswith('dates') and not os.path.exists('gpu/r18/full/'+l+'.png') and not os.path.exists('dates18/'+l.split('/')[1]+'.png')]
L=([l for l in L if l.startswith('port')] or L)[:2]   # the phone's own film first: it lacks only 35
if L:
    f=L[0].split('-')[0];n=[int(x.split('-')[1]) for x in L if x.startswith(f)];k=n[0]//252;print(f,k,','.join(str(x-252*k) for x in n if x//252==k))
P
); [ -z "$L" ] && break; set -- $L; nice -n 6 bl/bin/python dfix/b3d/dates2.py $1 $2 64 100 3 $3 2>&1 | grep -a "^DATES\|rror:"; done; echo BACKDONE
