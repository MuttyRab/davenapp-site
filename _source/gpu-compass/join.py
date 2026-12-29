#!/usr/bin/env python3
# join.py <processor's full-size png> <what came from the card>: is the place where the card's pictures join the processor's own to be seen?
# 1. every full-size picture both have made must be the same by the gate's own limits, at full size. 2. the step over the join must be like the steps on either side of it
import sys,os,glob,shutil,subprocess,tempfile,numpy as np
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H)
from gate import same,L
a,b=sys.argv[1:3];both=[f for f in sorted(glob.glob(b+'/png/*.png')) if os.path.exists(a+'/'+os.path.basename(f))];bad=0
for f in both:bad+=not same(a+'/'+os.path.basename(f),f)
for k in('desk','port'):
    mine=lambda i:next((x for x in(f'{a}/{k}-{i:03d}.png',) if os.path.exists(x)),None);theirs=sorted(int(f[-8:-5]) for f in glob.glob(f'{b}/full/{k}-*.avif'))
    if not theirs or theirs[0]==0:print(k,'has no join');continue
    s=theirs[0];seq=[mine(s-2),mine(s-1)]+[f'{b}/full/{k}-{i:03d}.avif' for i in(s,s+1,s+2)]
    if None in seq:print(k,'the pictures before the join are not made yet');bad+=1;continue
    # both sides packed the same way, as the site gets them
    t=tempfile.mkdtemp();os.makedirs(t+'/i')
    for x in seq[:2]:shutil.copy(x,t+'/i/')
    subprocess.run([sys.executable,H+'/pack.py',t+'/i',t+'/o'],check=True,stdout=subprocess.DEVNULL);P=[L(t+'/o/'+os.path.basename(x)[:-4]+'.avif') for x in seq[:2]]+[L(x) for x in seq[2:]];shutil.rmtree(t);d=[float(np.abs(P[i+1]-P[i]).mean()) for i in range(4)]
    # the picture on each side of the join against the mean of its neighbours: a jump of light would stand out here
    m=[float(np.abs(P[i]-(P[i-1]+P[i+1])/2).mean()) for i in(1,2,3)];ok=d[1]<=1.15*max(d[0],d[2]) and max(m[0],m[1])<=1.25*max(m[2],.05);bad+=not ok
    print(f'{k}: join before {s:03d}; steps',np.round(d,2).tolist(),'(the second goes over the join); off the line between neighbours',np.round(m,2).tolist(),'ok' if ok else 'TO BE SEEN')
print('JOIN SEAMLESS' if both and not bad else 'JOIN NOT PROVED');sys.exit(not both or bool(bad))
