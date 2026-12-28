#!/usr/bin/env python3
# gate.py <ref> <bench>: every picture from the card must be the processor's own. The limits are those of ../gpu-days/gate.py, which an RTX 3090 passed on the books, the table and the phone (../gpu-days, track6); they are never moved, and nothing can overrule them.
import sys,os,glob;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../gpu-days');sys.dont_write_bytecode=True
from compare import load,cmp
R=sorted(glob.glob(sys.argv[1]+'/*.png'));bad=0
for f in R:
    n=os.path.basename(f);g=sys.argv[2]+'/'+n
    if not os.path.exists(g):print(n,'MISSING');bad+=1;continue
    a,b=load(f),load(g)
    if a.shape!=b.shape:print(n,'ANOTHER SIZE');bad+=1;continue
    m=cmp(a,b);ok=m['psnr']>=46 and m['ssim']>=.997 and abs(m['light'])<=.25 and m['light_patch']<=1 and .97<=m['texture']<=1.03 and m['fault_max']<=12;bad+=not ok;print(n,m,'ok' if ok else 'NOT THE SAME',flush=True)
bad+=len(R)<(int(sys.argv[3]) if len(sys.argv)>3 else 4) or not R;print('GATE FAILED' if bad else f'GATE PASSED on all {len(R)} pictures');sys.exit(bool(bad))
