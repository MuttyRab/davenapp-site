#!/usr/bin/env python3
# Four camera moves for a page that follows the reader's scrolling: 823 pictures.
#   fri   one Friday, the candlesticks and the phone     121 at 1600x900, 121 at 900x1350, 64 samples, OpenEXR
#   ked2  Kedusha in gold: cover a 0-66, cover s 36-95   127 at 1600x720, 127 at 880x1100, 40 samples
#   sill  a winter day on the window sill                109 at 1600x900, 109 at 880x1100, 48 samples
#   shelf along the seforim, for a phone held upright       109 at 880x1400, 48 samples
# run.py --device OPTIX [--out out] [--skip "sill/desk-049 ..."]     pictures that exist are skipped, so it can be stopped and started
# run.py --device OPTIX --bench                                     the seven reference pictures, timed
# run.py --list                                                     every picture's name
# Every third picture is made first, in every scene, and then the ones between: a run cut short is still even.
import os,sys,time,json,argparse,subprocess
H=os.path.dirname(os.path.abspath(__file__));p=argparse.ArgumentParser();p.add_argument('--device',default='OPTIX');p.add_argument('--out');p.add_argument('--skip',default='');p.add_argument('--bench',action='store_true');p.add_argument('--list',action='store_true');p.add_argument('--test',action='store_true');q=p.parse_args()
JOBS=[('fri',f,None,'fricam.py',[f],64,range(121)) for f in('desk','port')]+[('ked2',f,c,'kedcam.py',[f,c],40,r) for f in('desk','port') for c,r in(('a',range(67)),('s',range(36,96)))]+[('sill',f,None,'sillcam.py',[f],48,range(109)) for f in('desk','port')]+[('shelf','port',None,'shelfcam.py',['port'],48,range(109))]
if q.test and not q.bench:JOBS=[(*j[:6],list(j[6])[::25]) for j in JOBS]      # a rehearsal with tiny pictures
REF={('shelf','port',None):[96],('ked2','desk','s'):[57],('ked2','port','a'):[30],('sill','desk',None):[49],('sill','port',None):[91],('fri','desk',None):[113],('fri','port',None):[30]}
name=lambda d,f,c,i:f"{d}/{f}{'-'+c if c else ''}-{i:03d}"
if q.list:print('\n'.join(name(d,f,c,i) for d,f,c,_,_,_,r in JOBS for i in r));sys.exit()
O=os.path.abspath(q.out or H+('/bench' if q.bench else '/out'));os.makedirs(O,exist_ok=True);log=O+'/frames.jsonl';no=set(q.skip.split());th=os.cpu_count() or 4;t0=time.time();rows=[]
env={**os.environ,'DAVEN_DEVICE':q.device,'DAVEN_OUT':O,'DAVEN_LOG':log,'DAVEN_THREADS':str(min(th,32))}
have=lambda n:n in no or os.path.exists(O+'/'+n+'.json') and any(os.path.exists(O+'/'+n+e) and os.path.getsize(O+'/'+n+e)>5000 for e in('.png','.exr'))
for turn in((0,) if q.bench else (0,1)):
    for d,f,c,script,args,spp,r in JOBS:
        todo=[i for i in(REF.get((d,f,c),[]) if q.bench else [i for i in r if (i%3==0)==(turn==0)]) if not have(name(d,f,c,i))]
        if not todo:continue
        n0=sum(1 for _ in open(log)) if os.path.exists(log) else 0;t=time.time()
        if q.test:spp=2
        for go in range(2):
            a=subprocess.run([sys.executable,f'{H}/b3d/{script}',*args,str(spp),'100' if not q.test else '10',str(th),','.join(map(str,[i for i in todo if not have(name(d,f,c,i))]))],env=env,stdout=subprocess.DEVNULL).returncode
            if a==0:break
            print(d,f,c or '','stopped with',a,'- once more',flush=True)
        s=[json.loads(l)['s'] for l in open(log).readlines()[n0:]] if os.path.exists(log) else [];w=time.time()-t;rows.append(dict(scene=d,cut=f,cover=c,frames=len(todo),seconds=[round(x,2) for x in s],whole=round(w,1)));print(d,f,c or '',f'{len(todo)} pictures, a picture {sum(s)/max(1,len(s)):.2f} s, whole {w:.1f} s',flush=True)
left=[] if q.bench else [name(d,f,c,i) for d,f,c,_,_,_,r in JOBS for i in r if not have(name(d,f,c,i))]
if q.bench:json.dump(dict(device=q.device,rows=rows),open(O+'/bench.json','w'),indent=1)
print(f'{(time.time()-t0)/60:.1f} min; missing: {len(left)}',*left[:20]);sys.exit(1 if left else 0)
