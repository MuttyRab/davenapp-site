import numpy as np,lzma,hashlib,json,os
from concurrent.futures import ProcessPoolExecutor
S='/tmp/claude-0/s/286183541315/scratchpad/';B=S+'gpu/r9/skies/'
def one(i):
    a=np.load(S+f'win/sky-{i:02d}.npy');assert a.shape==(2520,5040,3)
    b=a.view(np.uint16).transpose(2,0,1);d=np.diff(b,axis=2,prepend=np.zeros_like(b[:,:,:1])).astype(np.uint16);o=B+f'sky-{i:02d}.xz'
    if not os.path.exists(o):open(o,'wb').write(lzma.compress(np.concatenate([(d>>8).astype(np.uint8).ravel(),(d&255).astype(np.uint8).ravel()]).tobytes(),preset=3))
    return f'{i:02d}',hashlib.sha256(a.tobytes()).hexdigest()
with ProcessPoolExecutor(2) as p:json.dump(dict(p.map(one,range(37))),open(B+'sums.json','w'),indent=0)
print(sum(os.path.getsize(B+f) for f in os.listdir(B))/1e6,'MB')
