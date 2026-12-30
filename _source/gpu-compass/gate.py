#!/usr/bin/env python3
# gate.py <ref> <bench> [<from file>]: a picture from the card must be the processor's own picture: PSNR 44 dB at least over the whole, no patch of 32x32 lighter or darker by more than 2 of 255, no change of detail beyond 4 per cent
# The limits are never moved. Where only the opening is refused, the card may make the rest: it begins at the first reference from which every later one passes, the last picture's and at least three in all.
# Everything before that stays the processor's work. The from file says where the card may begin, such as desk=0,port=12, and how many pictures that is
import sys,glob,os,numpy as np
from PIL import Image
N=97;WANT={'desk':5,'port':5};NEED=3
L=lambda f:np.asarray(Image.open(f).convert('RGB')).astype(float)
def patch(x):h,w=x.shape[0]//32*32,x.shape[1]//32*32;return x[:h,:w].reshape(h//32,32,w//32,32,3).mean((1,3))
edge=lambda x:np.abs(np.diff(x,axis=0)).mean()+np.abs(np.diff(x,axis=1)).mean()
def same(f,g):
    n=os.path.basename(f)
    if not os.path.exists(g):print('missing',g);return False
    a,b=L(f),L(g)
    if a.shape!=b.shape:print(n,'is another size: NOT THE SAME');return False
    p=10*np.log10(255**2/max(1e-9,((a-b)**2).mean()));m=np.abs(patch(a)-patch(b)).max();e=edge(b)/edge(a);ok=bool(p>=44 and m<=2 and .96<=e<=1.04);print(f'{n}: PSNR {p:.1f} dB, patch {m:.2f}, detail {e:.3f}',('ok' if ok else 'NOT THE SAME'));return ok
def begin(rows):
    # rows: (picture, passed), in order. The first picture from which all pass to the very end, or None
    good=[]
    for i,ok in reversed(rows):
        if not ok:break
        good.append(i)
    return good[-1] if len(good)>=NEED and good[0]==N-1 else None
if __name__=='__main__':
    B={};short=False
    for k in('desk','port'):
        R=sorted(glob.glob(sys.argv[1]+f'/{k}-*.png'));short|=len(R)<WANT[k];B[k]=begin([(int(f[-7:-4]),same(f,sys.argv[2]+'/'+os.path.basename(f))) for f in R])
    if short:B={}
    ok={k:v for k,v in B.items() if v is not None};n=sum(N-v for v in ok.values())
    if len(sys.argv)>3 and ok:open(sys.argv[3],'w').write(','.join(f'{k}={v}' for k,v in ok.items())+f' {n}\n')
    print(('GATE PASSED on all references' if n==2*N else 'GATE PASSED IN PART: the card makes only '+' and '.join(f'{k} {v:03d}-{N-1:03d}' for k,v in ok.items())+f', {n} pictures; the rest is refused') if ok else 'GATE FAILED');sys.exit(not ok)
