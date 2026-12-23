#!/usr/bin/env python3
# the quality gate: gate.py <folder with compare.json> <how many pictures are expected>. A picture from the card must be the processor's picture, far closer than two seeds on one processor are.
import json,sys
c=json.load(open(sys.argv[1]+'/compare.json'));bad=[] if len(c)>=int(sys.argv[2]) else [f'only {len(c)} pictures compared']
for n,v in c.items():
    m=v['new'];ok=m['psnr']>=46 and m['ssim']>=.997 and abs(m['light'])<=.25 and m['light_patch']<=1 and .97<=m['texture']<=1.03 and m['fault_max']<=12
    if 'floor' in v:ok=ok and m['psnr']>v['floor']['psnr'] and m['ssim']>v['floor']['ssim']
    if not ok:bad.append(n+' '+json.dumps(m))
S=('fri','ked2','sill','shelf');no={b.split('/')[0] for b in bad};good=[s for s in S if s not in no and any(n.startswith(s+'/') for n in c)] if len(c)>=int(sys.argv[2]) else []
if len(sys.argv)>3:open(sys.argv[3],'w').write(' '.join(good))                # each scene stands or falls by its own pictures
print('GATE FAILED\n'+'\n'.join(bad) if bad else f'GATE PASSED on {len(c)} pictures');sys.exit(bool(bad))
