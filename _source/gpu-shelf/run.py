#!/usr/bin/env python3
# The Premium shelf for wide screens: the 99 pictures of 133 that the processor is not making (every one whose number is not a multiple of four). 1200x675, 40 samples, as the processor's own.
# run.py --device OPTIX [--out out] [--skip "track5/001 ..."]    pictures that exist are skipped, so it can be stopped and started
# run.py --device OPTIX --bench                                  the reference pictures, timed
# run.py --list                                                  every picture's name
import os,sys,time,json,argparse,subprocess
H=os.path.dirname(os.path.abspath(__file__));p=argparse.ArgumentParser();p.add_argument('--device',default='OPTIX');p.add_argument('--out');p.add_argument('--skip',default='');p.add_argument('--bench',action='store_true');p.add_argument('--list',action='store_true');p.add_argument('--test',action='store_true');q=p.parse_args()
ALL=open(H+'/frames.txt').read().split();REF=['track5/040','track5/060','track5/104','track5/128']
if q.list:print('\n'.join(ALL));sys.exit()
O=os.path.abspath(q.out or H+('/bench' if q.bench else '/out'));os.makedirs(O,exist_ok=True);log=O+'/frames.jsonl';no=set(q.skip.split());th=os.cpu_count() or 4;t0=time.time()
env={**os.environ,'DAVEN_DEVICE':q.device,'DAVEN_OUT':O,'DAVEN_LOG':log,'DAVEN_THREADS':str(min(th,32))}
have=lambda n:n in no or os.path.exists(f'{O}/{n}.json') and os.path.exists(f'{O}/{n}.png') and os.path.getsize(f'{O}/{n}.png')>5000
want=REF if q.bench else ALL[::12] if q.test else sorted(ALL,key=lambda n:(int(n[-3:])%2,int(n[-3:])))       # the even ones first: a run cut short is still even
for go in range(3):
    todo=[n for n in want if not have(n)]
    if not todo:break
    if go:print('once more:',len(todo),flush=True)
    subprocess.run([sys.executable,H+'/b3d/track5.py','2' if q.test else '40','10' if q.test else '75',str(th),'133',','.join(str(int(n[-3:])) for n in todo),'track5'],env=env,stdout=subprocess.DEVNULL)
s=[json.loads(l)['s'] for l in open(log)] if os.path.exists(log) else [];left=[n for n in want if not have(n)]
if q.bench and not left:json.dump(dict(device=q.device,seconds=s),open(O+'/bench.json','w'),indent=1)
print(f'{len(s)} pictures, a picture {sum(s)/max(1,len(s)):.2f} s, whole {(time.time()-t0)/60:.1f} min; missing: {len(left)}',*left[:20]);sys.exit(1 if left else 0)
