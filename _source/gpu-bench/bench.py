#!/usr/bin/env python3
# ten frames at the site's exact settings, timed one by one, then what the remaining frames would take.
# bench.py --device OPTIX|CUDA|CPU [--out bench-optix] [--keep]
import os,sys,json,time,shutil,argparse,subprocess,platform
from run import go,H
SET=[('shelf',0,[8,24],0),('num',0,[16],1),('sundesk',0,[22],1),('sunport',0,[80],1),('golddesk',0,[0,1],0),('goldport',0,[0],0),('dawn',0,[1],0),('window',0,[18],0)]
p=argparse.ArgumentParser();p.add_argument('--device',default='OPTIX');p.add_argument('--out');p.add_argument('--threads',type=int,default=os.cpu_count());q=p.parse_args()
O=os.path.abspath(q.out or f'{H}/bench-{q.device.lower()}');shutil.rmtree(O,ignore_errors=True);os.makedirs(O);log=O+'/frames.jsonl'
base={**os.environ,'DAVEN_DEVICE':q.device,'DAVEN_THREADS':str(q.threads)}
sh=lambda c:subprocess.run(c,shell=True,capture_output=True,text=True).stdout.strip()
info={'device':q.device,'gpu':sh('nvidia-smi --query-gpu=name,driver_version,memory.total --format=csv,noheader 2>/dev/null'),'cpu':sh("lscpu | sed -n 's/^Model name: *//p'"),'cores':os.cpu_count(),'python':platform.python_version()}
print(json.dumps(info),flush=True)
warm=0
if q.device!='CPU':   # the first use of a card loads and compiles its kernels; counted once, on its own
    t=time.time();go('goldport',O+'/warm',{**base,'DAVEN_OUT':O+'/warm'},q.threads,[63]);go('shelf',O+'/warm',{**base,'DAVEN_OUT':O+'/warm'},q.threads,[0]);warm=time.time()-t;shutil.rmtree(O+'/warm');print(f'warm-up {warm:.1f} s',flush=True)
rows=[]
for scene,part,fr,rails in SET:
    env={**base,'DAVEN_OUT':O,'DAVEN_LOG':log}
    if rails:env['DAVEN_RAILS']='1'
    n0=len(open(log).readlines()) if os.path.exists(log) else 0
    T,_=go(scene,O,env,q.threads,fr,part);F=[json.loads(l) for l in open(log).readlines()[n0:]];rs=[f['s'] for f in F]
    rows.append({'scene':scene,'frames':[f['frame'] for f in F],'frame_s':rs,'process_s':round(T,2),'around_s':round(T-sum(rs),2)});print(f"{scene:9s} {', '.join('%s %.2f s'%(f['frame'],f['s']) for f in F)}   whole process {T:.1f} s",flush=True)
R=json.load(open(H+'/remaining.json'))['frames'];by={r['scene']:r for r in rows};tot=warm;E={}
for s,n in R.items():
    k={'shelfhi':'shelf','hero':'sundesk'}.get(s,s);w={'shelfhi':4.3,'hero':3.4}.get(s,1)   # larger pictures and more samples, by their share of rays
    r=by[k];per=r['frame_s'][-1]*w
    a=r['around_s'];runs={'dawn':2,'window':2,'hero':4}.get(s,1)
    if s in('dawn','window'):t=n*(per+a*.8)+runs*a*.2      # these build their city again for each picture
    else:t=n*per+runs*a
    E[s]=round(t/60,2);tot+=t
out={'info':info,'warm_up_s':round(warm,1),'rows':rows,'remaining_frames':R,'remaining_minutes':E,'total_minutes':round(tot/60,1)};json.dump(out,open(O+'/bench.json','w'),indent=1)
print('\nremaining work on this machine, minutes:',E,'\nTOTAL',out['total_minutes'],'min for',sum(R.values()),'frames')
