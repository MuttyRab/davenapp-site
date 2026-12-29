#!/usr/bin/env python3
# Release 18: Purim and Tisha B'Av on the long table (dates: 1600x1000 and 880x1100, 64 samples) and the odd pictures of the upright Premium shelf (track6: 880x1400, 40 samples), as the processor's own.
# run.py --device OPTIX [--out out] [--skip "track6/001 ..."]    pictures that are finished are skipped, so it can be stopped and started
# run.py --device OPTIX --bench                                  the four reference pictures, timed
# run.py --list                                                  every picture's name
import os,sys,time,json,argparse,subprocess
H=os.path.dirname(os.path.abspath(__file__));p=argparse.ArgumentParser();p.add_argument('--device',default='OPTIX');p.add_argument('--out');p.add_argument('--skip',default='');p.add_argument('--bench',action='store_true');p.add_argument('--list',action='store_true');p.add_argument('--test',action='store_true');q=p.parse_args()
ALL=open(H+'/frames.txt').read().split();REF=['dates/desk-100','dates/port-201','dates/port-360','track6/036']
if q.list:print('\n'.join(ALL));sys.exit()
O=os.path.abspath(q.out or H+('/bench' if q.bench else '/out'));os.makedirs(O,exist_ok=True);log=O+'/frames.jsonl';no=set(q.skip.split());th=os.cpu_count() or 4;t0=time.time()
env={**os.environ,'DAVEN_DEVICE':q.device,'DAVEN_OUT':O,'DAVEN_LOG':log,'DAVEN_THREADS':str(min(th,32))}
done=lambda:{json.loads(l)['frame'][:-4] for l in open(log)} if os.path.exists(log) else set()            # a picture counts once it is written to the end
def job(n):
    a=n.split('/')
    if a[0]=='track6':return ('track6',)
    f,i=a[1].split('-');return ('dates',f,int(i)//252)
want=REF if q.bench else ALL[::33] if q.test else ALL
for go in range(3):
    have=done()|no;todo=[n for n in want if n not in have]
    if not todo:break
    if go:print('once more:',len(todo),flush=True)
    for j in dict.fromkeys(map(job,todo)):
        N=[int(n[-3:]) for n in todo if job(n)==j]
        c=['track6.py','2' if q.test else '40','10' if q.test else '100',str(th),'101',','.join(map(str,N)),'track6'] if j[0]=='track6' else ['dates.py',j[1],str(j[2]),'2' if q.test else '64','10' if q.test else '100',str(th),','.join(str(i-252*j[2]) for i in N)]
        subprocess.run([sys.executable,H+'/b3d/'+c[0],*c[1:]],env=env,stdout=subprocess.DEVNULL)
s=[json.loads(l)['s'] for l in open(log)] if os.path.exists(log) else [];have=done()|no;left=[n for n in want if n not in have]
if q.bench and not left:json.dump(dict(device=q.device,seconds=s),open(O+'/bench.json','w'),indent=1)
print(f'{len(s)} pictures, a picture {sum(s)/max(1,len(s)):.2f} s, whole {(time.time()-t0)/60:.1f} min; missing: {len(left)}',*left[:20]);sys.exit(1 if left else 0)
