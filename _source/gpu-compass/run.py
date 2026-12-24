#!/usr/bin/env python3
# The Prayer Compass: 194 pictures, desk-000..096 (1920x1080) and port-000..096 (1080x1620), 160 samples, denoised.
# run.py --device OPTIX --bench --out out/bench     the ten gate pictures, at half size and full samples, as in ref/
# run.py --device OPTIX --out out/full --from desk=0,port=12   what the gate allows (without --from, everything); what is finished is skipped, so it can be stopped and started
import os,sys,time,json,argparse,subprocess
H=os.path.dirname(os.path.abspath(__file__));p=argparse.ArgumentParser();p.add_argument('--device',default='OPTIX');p.add_argument('--out',required=True);p.add_argument('--bench',action='store_true');p.add_argument('--test',action='store_true');p.add_argument('--from',dest='start',default='desk=0,port=0');q=p.parse_args()
O=os.path.abspath(q.out);os.makedirs(O,exist_ok=True);N=97;t0=time.time();th=str(min(os.cpu_count() or 4,32))
BENCH={'desk':[0,8,20,60,96],'port':[0,12,28,56,96]};START={k:int(v) for k,v in(x.split('=') for x in q.start.split(','))}
# every fourth picture first, then the rest: a run that is cut short is still a whole film, only coarser
order=[i for k in(0,2,1,3) for i in range(k,N,4)]
if not os.path.exists(H+'/wall-c.png'):subprocess.run([sys.executable,H+'/tex.py'],check=True)
for go in range(3):
    left=[(f,i) for f in('desk','port') for i in (BENCH[f] if q.bench else order[::16] if q.test else order) if (q.bench or i>=START.get(f,N)) and not os.path.exists(f'{O}/{f}-{i:03d}.png')]
    if not left:break
    for f in('desk','port'):
        n=[str(i) for g,i in left if g==f]
        if n:subprocess.run([sys.executable,H+'/scene.py',f,'4' if q.test else '160','10' if q.test else '50' if q.bench else '100',th,O,','.join(n)],env={**os.environ,'DAVEN_DEVICE':q.device})
s=time.time()-t0;print(f'{len(os.listdir(O))} files, {s/60:.1f} min; missing: {len(left)}',flush=True);sys.exit(1 if left else 0)
