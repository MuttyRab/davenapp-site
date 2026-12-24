#!/usr/bin/env python3
# gate.py <ref> <bench>: a picture from the card must be the processor's own picture: PSNR 44 dB at least over the whole, no patch of 32x32 lighter or darker by more than 2 of 255, no change of detail beyond 4 per cent
import sys,glob,os,numpy as np
from PIL import Image
L=lambda f:np.asarray(Image.open(f).convert('RGB')).astype(float);bad=0;R=sorted(glob.glob(sys.argv[1]+'/*.png'))
def patch(x):h,w=x.shape[0]//32*32,x.shape[1]//32*32;return x[:h,:w].reshape(h//32,32,w//32,32,3).mean((1,3))
edge=lambda x:np.abs(np.diff(x,axis=0)).mean()+np.abs(np.diff(x,axis=1)).mean()
for f in R:
    g=sys.argv[2]+'/'+os.path.basename(f)
    if not os.path.exists(g):print('missing',g);bad+=1;continue
    a,b=L(f),L(g)
    if a.shape!=b.shape:print(os.path.basename(f),'is another size: NOT THE SAME');bad+=1;continue
    p=10*np.log10(255**2/max(1e-9,((a-b)**2).mean()));m=np.abs(patch(a)-patch(b)).max();e=edge(b)/edge(a);ok=p>=44 and m<=2 and .96<=e<=1.04;bad+=not ok;print(f'{os.path.basename(f)}: PSNR {p:.1f} dB, patch {m:.2f}, detail {e:.3f}',('ok' if ok else 'NOT THE SAME'))
print('GATE FAILED' if bad or len(R)<7 else f'GATE PASSED on {len(R)} pictures');sys.exit(bool(bad) or len(R)<7)
