#!/usr/bin/env python3
# cpu.py <folder> <pic|layers> [threads]: the processor's own way through frames.txt, frame by frame, never one twice. Killed at any moment it goes on where it was. manifest.jsonl gets a line for every finished file
import sys,os,json,time,hashlib,subprocess
H=os.path.dirname(os.path.abspath(__file__));O=os.path.abspath(sys.argv[1]);pic=sys.argv[2]=='pic';th=sys.argv[3] if len(sys.argv)>3 else '4';os.makedirs(O+'/lib',exist_ok=True);sha=lambda p:hashlib.sha256(open(p,'rb').read()).hexdigest()
code={f:sha(f'{H}/{f}') for f in('between.py','layers.py','glass.py')};art=sha(H+'/../gpu-days/screens/shalom.png');env={**os.environ,'DAVEN_DEVICE':'CPU','DAVEN_OUT':O};env.pop('PIC',0);pic and env.update(PIC='1')
for n in open(H+'/frames.txt').read().split():
    k='png' if pic else 'exr';f=f'{O}/lib/{n}.{k}'
    if os.path.exists(f) and os.path.exists(f'{O}/lib/{n}.json') and any(json.loads(l)['file']==f'{n}.{k}' for l in open(O+'/manifest.jsonl')):continue
    t=time.time();q=subprocess.run([sys.executable,H+'/between.py','64','100',th,'221',str(int(n[-3:])),'lib',n[:4]],env=env,capture_output=True,text=True)
    if not os.path.exists(f):print(n,'FAILED',q.stderr[-600:],flush=True);continue
    j=json.load(open(f'{O}/lib/{n}.json'));open(O+'/manifest.jsonl','a').write(json.dumps({'file':f'{n}.{k}','sha256':sha(f),'json':sha(f'{O}/lib/{n}.json'),'bytes':os.path.getsize(f),'seconds':round(time.time()-t),'moment':j['u'],'of':j['of'],'size':j['size'],'spp':j['spp'],'seed':j['seed'],'blender':j['blender'],'art':art,'code':code,'device':'CPU'})+'\n');print(n,k,round(time.time()-t),'s',os.path.getsize(f)>>10,'KB',flush=True)
print('ROUND DONE',sys.argv[2],flush=True)
