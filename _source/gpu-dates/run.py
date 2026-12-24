#!/usr/bin/env python3
# The dates film: 756 pictures for wide screens (1600x1000) and 756 for tall ones (880x1100), 64 samples, 30 a second, one loop of three days.
# run.py --device OPTIX [--out out] [--only desk|port] [--frames 0,110,362]    frames that exist are skipped, so it can be stopped and started
# run.py --device OPTIX --bench                                                the five reference frames, timed, and what all 1512 would take
# Every second picture is made first, all the way round, and then the ones between: a run cut short is still even.
import os,sys,time,json,argparse,subprocess
H=os.path.dirname(os.path.abspath(__file__));p=argparse.ArgumentParser();p.add_argument('--device',default='OPTIX');p.add_argument('--out');p.add_argument('--only');p.add_argument('--frames');p.add_argument('--skip',default='');p.add_argument('--bench',action='store_true');q=p.parse_args()
O=os.path.abspath(q.out or H+('/bench' if q.bench else '/out'));os.makedirs(O+'/dates',exist_ok=True);th=os.cpu_count() or 4;log=O+'/frames.jsonl';DAY=252;no=set(q.skip.split())
env={**os.environ,'DAVEN_DEVICE':q.device,'DAVEN_OUT':O,'DAVEN_LOG':log,'DAVEN_THREADS':str(th)};REF={'desk':[0,362,614],'port':[110,362]};t0=time.time();rows=[]
have=lambda f,i:all(os.path.exists(f'{O}/dates/{f}-{i:03d}.{e}') for e in('png','json')) or f'dates/{f}-{i:03d}' in no
for turn in(range(1) if q.bench or q.frames else range(2)):
    for f in('desk','port'):
        if q.only and f!=q.only:continue
        fr=REF[f] if q.bench else [int(x) for x in q.frames.split(',')] if q.frames else range(turn,3*DAY,2)
        for leg in range(3):
            todo=[i for i in fr if i//DAY==leg and not have(f,i)]
            if not todo:continue
            if q.bench:todo=todo[:1]+todo                                       # done twice: once to load the card's kernels
            n0=sum(1 for _ in open(log)) if os.path.exists(log) else 0;t=time.time()
            subprocess.run([sys.executable,f'{H}/b3d/dates.py',f,str(leg),'64','100',str(th),','.join(str(i%DAY) for i in todo)],check=True,env=env,stdout=subprocess.DEVNULL)
            s=[json.loads(l)['s'] for l in open(log).readlines()[n0:]];w=time.time()-t;rows.append(dict(f=f,leg=leg,frames=todo,seconds=s,whole=round(w,1)));print(f,'day',leg,todo if len(todo)<9 else f'{len(todo)} frames','seconds',s if len(s)<9 else f'mean {sum(s)/len(s):.2f}','whole process %.1f'%w,flush=True)
# after that, the low part of the Kedusha film once more, from a little farther back: a letter touched the edge there
if not q.bench and not q.frames:
    os.makedirs(O+'/kedusha',exist_ok=True)
    for f in('desk','port'):
        todo=[i for i in [*range(0,122),*range(253,360)] if (not q.only or f==q.only) and f'kedusha/{f}-{i:03d}' not in no and not os.path.exists(f'{O}/kedusha/{f}-{i:03d}.png')]
        if todo:t=time.time();subprocess.run([sys.executable,f'{H}/b3d/kedusha.py',f,'64','100',str(th),','.join(map(str,todo))],check=True,env=env,stdout=subprocess.DEVNULL);print('kedusha',f,len(todo),'frames %.1f s'%(time.time()-t),flush=True)
if q.bench and rows:
    m=0
    for f in('desk','port'):
        r=[x for x in rows if x['f']==f]
        if r:m+=3*DAY*sum(x['seconds'][-1] for x in r)/len(r)*1.05+6*max(x['whole']-sum(x['seconds']) for x in r)
    print(f'all 1512 frames on this machine: about {m/60:.0f} minutes');json.dump(dict(device=q.device,rows=rows,minutes=round(m/60,1)),open(O+'/bench.json','w'),indent=1)
print(f'{(time.time()-t0)/60:.1f} min')
