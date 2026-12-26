#!/usr/bin/env python3
# merge.py <fetched folder/png> <folder of the processor's pictures>: puts in only what the processor has not made. Where both have made a picture, the processor's stays, and the card's must pass the gate against it.
import sys,os,glob,shutil;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H+'/../gpu-days');sys.dont_write_bytecode=True
from compare import load,cmp
a,b=sys.argv[1:3];new=both=bad=0
for f in sorted(glob.glob(a+'/*-*.png')):
    n=os.path.basename(f)[:-4];o=f'{b}/{n}.png'
    if os.path.exists(o):
        m=cmp(load(o),load(f));ok=m['psnr']>=46 and m['ssim']>=.997 and abs(m['light'])<=.25 and m['light_patch']<=1 and .97<=m['texture']<=1.03 and m['fault_max']<=12;both+=1;bad+=not ok;print(n,'both',m,'ok' if ok else 'NOT THE SAME')
    else:shutil.copy(f[:-4]+'.json',f'{b}/{n}.json');shutil.copy(f,o+'.new');os.replace(o+'.new',o);new+=1
have=[os.path.basename(f)[:-4] for f in glob.glob(b+'/*-*.png') if 'part' not in f];miss=[f'{k}-{i:03d}' for k in('port','desk') for i in range(61) if f'{k}-{i:03d}' not in have]
print(f'{new} put in, {both} made by both, {bad} of those differ; {len(have)} of 122 are here'+(', missing: '+' '.join(miss) if miss else ''));sys.exit(bool(bad))
