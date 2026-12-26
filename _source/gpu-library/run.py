#!/usr/bin/env python3
# The Premium shelf: 111 wide pictures (1600x900) and 111 for phones (1080x1000), 64 samples, denoised, from library.py.
# run.py --device CUDA --out out/png [--bench]     --bench makes the four reference pictures. A picture that is finished is never made again.
import os,sys,time,json,argparse,subprocess
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__));p=argparse.ArgumentParser();p.add_argument('--device',default='CUDA');p.add_argument('--out',required=True);p.add_argument('--bench',action='store_true');p.add_argument('--test',action='store_true');q=p.parse_args()
REF=[f[:-4] for f in sorted(os.listdir(H+'/ref')) if f.endswith('.png')];ALL=open(H+'/frames.txt').read().split();ALL+=[n for n in REF if n not in ALL];O=os.path.abspath(q.out);T=O+'/.work';os.makedirs(T+'/lib',exist_ok=True)
want=REF if q.bench else REF+[n for n in ALL if n not in REF][::45] if q.test else ALL;th=str(min(os.cpu_count() or 4,32));t0=time.time()
def whole(f):
    try:Image.open(f).load();return True
    except Exception:return False
def keep():                                                                                  # out of the work folder only when the picture can be read to its end, and its .json with it
    for n in ALL:
        a=f'{T}/lib/{n}'
        if os.path.exists(a+'.json') and whole(a+'.png'):os.replace(a+'.json',f'{O}/{n}.json');os.replace(a+'.png',f'{O}/{n}.png')
left=lambda:[n for n in want if not os.path.exists(f'{O}/{n}.png')]
env={**os.environ,'DAVEN_DEVICE':q.device,'DAVEN_OUT':T,'DAVEN_LOG':O+'/times.jsonl','DAVEN_THREADS':th}
keep()
for go in range(3):
    if not left():break
    if go:print('once more:',len(left()),flush=True)
    for form in('desk','port'):
        N=[int(n[-3:]) for n in left() if n[:4]==form]
        if not N:continue
        j=subprocess.Popen([sys.executable,H+'/library.py','2' if q.test else '64','10' if q.test else '100',th,'111',','.join(map(str,N)),'lib',form],env=env,stdout=subprocess.DEVNULL)
        while j.poll() is None:time.sleep(2);keep()
        keep()
s=[json.loads(l)['s'] for l in open(O+'/times.jsonl')] if os.path.exists(O+'/times.jsonl') else [];print(f'{len(want)-len(left())} of {len(want)} pictures, {sum(s)/max(1,len(s)):.2f} s a picture, {(time.time()-t0)/60:.1f} min; missing: {len(left())}',flush=True);sys.exit(bool(left()))
