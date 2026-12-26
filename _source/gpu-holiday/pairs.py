#!/usr/bin/env python3
# pairs.py <copied folder> <out>: every wide picture of frames.txt with its .json, each opened to its last line. Reads only. Writes to <out>: folder.txt (where they are), SOURCE.sha256 (every source file as it is), missing.txt
import sys,os,json,hashlib,collections,numpy as np
from concurrent.futures import ThreadPoolExecutor as T
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__));root,out=sys.argv[1:3];NF=os.environ.get('NAMES_FILE') or H+'/frames.txt';ALL=open(NF).read().split();SIZE=tuple(map(int,os.environ.get('SIZE','1600x1000').split('x')))
c=collections.Counter(d for d,_,fs in os.walk(root) for f in fs if f.startswith('desk-') and f.endswith('.png'));D=max(c,key=c.get) if c else root       # also right when the folder was copied into itself (dates/dates)
def one(n):
    p=f'{D}/{n}'
    for e in('.png','.json'):
        if not os.path.exists(p+e):return n,'no '+e,[]
    try:
        with Image.open(p+'.png') as i:i.load();a=np.asarray(i.convert('RGB'));assert i.size==SIZE,f'size {i.size}'
        assert a.std()>3,'an empty picture'
    except Exception as e:return n,f'the picture is not whole: {e}'[:120],[]
    try:assert {'c','fl','v','e','z'}<=set(json.load(open(p+'.json')))
    except Exception as e:return n,'its .json is not whole',[]
    return n,'',[f'{hashlib.sha256(open(p+e,"rb").read()).hexdigest()}  {n}{e}' for e in('.png','.json')]
r=list(T(min(8,os.cpu_count() or 2)).map(one,ALL));bad=[(n,w) for n,w,_ in r if w]
open(out+'/folder.txt','w').write(os.path.abspath(D));open(out+'/SOURCE.sha256','w').write(''.join(l+'\n' for _,_,x in r for l in x));open(out+'/missing.txt','w').write(''.join(n+'\n' for n,_ in bad))
print(f'{len(ALL)-len(bad)} of {len(ALL)} pairs are complete')
if bad:print('MISSING',len(bad),*(n for n,_ in bad));k=collections.Counter(w.split(':')[0] for _,w in bad);print('why:',dict(k))
sys.exit(bool(bad))
