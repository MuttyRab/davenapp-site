#!/usr/bin/env python3
# run.py <folder> [threads] [desk|port ...]: every picture of the passage as layers, the widest gaps first, never one twice; killed at any moment it goes on where it was. manifest.jsonl gets a line for each
import sys,os,json,time,hashlib,subprocess
H=os.path.dirname(os.path.abspath(__file__));O=os.path.abspath(sys.argv[1]);th=sys.argv[2] if len(sys.argv)>2 else '4';forms=sys.argv[3:] or['desk','port'];N=49;SPP='40'
os.makedirs(O,exist_ok=True);log=O+'/manifest.jsonl';open(log,'a').close();sha=lambda p:hashlib.sha256(open(p,'rb').read()).hexdigest();order=[];k=48
while k>=1:
    order+=[i for i in range(0,N,k) if i not in order];k//=2 if k%2==0 else k
    if k==0:break
order+=[i for i in range(N) if i not in order]
code={os.path.basename(p):sha(p) for p in(H+'/passage.py',H+'/../gpu-between/layers.py',H+'/../gpu-between/glass.py',H+'/../gpu-days/b3d/dates.py',H+'/../gpu-scroll/b3d/kedcam.py')}
for i in order:
    for f in forms:
        n=f'{f}-{i:03d}';e=f'{O}/passage/{n}.exr'
        if os.path.exists(e) and any(json.loads(l)['file']==n+'.exr' for l in open(log)):continue
        while subprocess.run(['pgrep','-f','tools/[h]and.cjs|ab/[r]oute.cjs'],capture_output=True).stdout:time.sleep(5)
        t=time.time();q=subprocess.run(['nice','-n','19',sys.executable,H+'/passage.py',f,SPP,'100',th,str(i),str(N)],env={**os.environ,'DAVEN_DEVICE':'CPU','DAVEN_OUT':O,'PYTHONDONTWRITEBYTECODE':'1'},capture_output=True,text=True)
        if not os.path.exists(e) or not os.path.exists(e[:-3]+'json'):print(n,'FAILED',q.stderr[-500:],flush=True);continue
        j=json.load(open(e[:-3]+'json'));open(log,'a').write(json.dumps({'file':n+'.exr','sha256':sha(e),'json':sha(e[:-3]+'json'),'bytes':os.path.getsize(e),'seconds':round(time.time()-t),'moment':j['u'],'of':N,'spp':40,'code':code})+'\n');print(n,round(time.time()-t),'s',os.path.getsize(e)//1024,'KB',flush=True)
print('PASSAGE DONE',flush=True)
