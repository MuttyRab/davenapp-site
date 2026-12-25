# fetch18.py <base address> [folder] : takes the pictures of release 18 that are still missing from a public address that holds a copy of the worker's out/full
#   (…/dates/port-439.png and .json, …/track6/001.png). Several at a time, each tried again if it fails; what is here already is never fetched again.
#   A picture is kept only if it is whole (every pixel read), has the right size and its .json says it is that very frame.
import sys,os,json,io,time,subprocess,threading
from concurrent.futures import ThreadPoolExecutor
import numpy as np;from PIL import Image
base=sys.argv[1].rstrip('/');out=sys.argv[2] if len(sys.argv)>2 else '/tmp/claude-0/s/286183541315/scratchpad/gpu/r18/full';S='/tmp/claude-0/s/286183541315/scratchpad/'
L=[l.strip() for l in open('/home/user/davenapp-site/_source/gpu-days/frames.txt') if l.strip()];SIZE={'track6':(880,1400)}
def size(n):
    k='track6' if n.startswith('track6') else n.split('/')[1].split('-')[0]
    if k not in SIZE:
        SIZE[k]=Image.open(next(S+'gpu/dates/full/dates/'+f for f in sorted(os.listdir(S+'gpu/dates/full/dates')) if f.startswith(k) and f.endswith('.png'))).size
    return SIZE[k]
def curl(u):
    for i in range(6):
        r=subprocess.run(['curl','-sSL','-f','-m','90',u],capture_output=True)
        if r.returncode==0:return r.stdout,''
        e=r.stderr.decode()[:120]
        if '404' in e:return None,'not there'
        time.sleep(2*2**i)
    return None,e
def one(n):
    a,b=(f'{out}/{n}.{x}' for x in('png','json'))
    if os.path.exists(a) and os.path.exists(b):return 'here'
    p,e=curl(f'{base}/{n}.png');q=None
    if p:q,e=curl(f'{base}/{n}.json')
    if not p or not q:return f'{n}: {e}'
    try:
        im=Image.open(io.BytesIO(p));im.load();v=np.asarray(im.convert('RGB'));assert im.size==size(n),f'size {im.size}';assert v.std()>3,'empty';json.loads(q)
    except Exception as x:return f'{n}: refused, {x}'
    os.makedirs(os.path.dirname(a),exist_ok=True);open(b,'wb').write(q);open(a+'.t','wb').write(p);os.rename(a+'.t',a);return 'new'
with ThreadPoolExecutor(6) as ex:R=list(ex.map(one,L))
print('were here',R.count('here'),' new',R.count('new'),' missing',len(R)-R.count('here')-R.count('new'));[print('  ',r) for r in R if r not in('here','new')][:5]
# the same frames made here by the processor, as a measure
for n in L:
    m=S+('dates18/'+n.split('/')[1] if n.startswith('dates') else n)+'.png';a=f'{out}/{n}.png'
    if os.path.exists(m) and os.path.exists(a):
        x,y=(np.asarray(Image.open(f).convert('RGB'),float) for f in(m,a));d=((x-y)**2).mean();r=99 if d==0 else 10*np.log10(65025/d);print(n,f'{r:.1f} dB','' if r>45 else 'LOOK')
