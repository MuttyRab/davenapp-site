#!/usr/bin/env python3
# The Kedusha film: 360 pictures for wide screens (1600x900) and 360 for tall ones (880x1320), 64 samples, 30 a second, one loop.
# run.py --device OPTIX [--out out] [--only desk|port] [--frames 0,150,250]    frames that exist are skipped, so it can be stopped and started
# run.py --device OPTIX --bench                                                the five reference frames, timed, and what all 720 would take
import os,sys,time,json,argparse,subprocess
H=os.path.dirname(os.path.abspath(__file__));p=argparse.ArgumentParser();p.add_argument('--device',default='OPTIX');p.add_argument('--out');p.add_argument('--only');p.add_argument('--frames');p.add_argument('--bench',action='store_true');q=p.parse_args()
O=os.path.abspath(q.out or H+('/bench' if q.bench else '/out'));os.makedirs(O+'/kedusha',exist_ok=True);th=os.cpu_count() or 4;log=O+'/frames.jsonl'
env={**os.environ,'DAVEN_DEVICE':q.device,'DAVEN_OUT':O,'DAVEN_LOG':log,'DAVEN_THREADS':str(th)};REF={'desk':[0,150,250],'port':[0,250]};t0=time.time();rows={}
for f in('desk','port'):
    if q.only and f!=q.only:continue
    fr=REF[f] if q.bench else [int(x) for x in q.frames.split(',')] if q.frames else list(range(360))
    todo=[i for i in fr if not(os.path.exists(f'{O}/kedusha/{f}-{i:03d}.png') and os.path.exists(f'{O}/kedusha/{f}-{i:03d}.json'))]
    if q.bench:todo=fr[:1]+fr                                              # the first is done twice: once to load the card's kernels
    if not todo:continue
    n0=sum(1 for _ in open(log)) if os.path.exists(log) else 0;t=time.time()
    subprocess.run([sys.executable,f'{H}/b3d/kedusha.py',f,'64','100',str(th),','.join(map(str,todo))],check=True,env=env,stdout=subprocess.DEVNULL)
    s=[json.loads(l)['s'] for l in open(log).readlines()[n0:]];rows[f]=dict(frames=todo,seconds=s,whole=round(time.time()-t,1));print(f,'frames',todo if len(todo)<9 else len(todo),'seconds',s if len(s)<9 else f'mean {sum(s)/len(s):.2f}','whole process %.1f'%rows[f]['whole'],flush=True)
if q.bench and rows:
    m=sum(360*sum(r['seconds'][1:])/len(r['seconds'][1:])+r['whole']-sum(r['seconds'][1:]) for r in rows.values())/60;print(f'all 720 frames on this machine: about {m:.0f} minutes');json.dump(dict(device=q.device,rows=rows,minutes=round(m,1)),open(O+'/bench.json','w'),indent=1)
print(f'{(time.time()-t0)/60:.1f} min')
