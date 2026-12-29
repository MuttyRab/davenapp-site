import json,hashlib,os,sys
O='/tmp/claude-0/s/286183541315/scratchpad/bw/';sha=lambda p:hashlib.sha256(open(p,'rb').read()).hexdigest()
F=open(O+'../between/frames.txt').read().split();M={}
for l in open(O+'manifest.jsonl'):
    j=json.loads(l);M[j['file']]=j
from PIL import Image
for k in('png','exr'):
    ok=[];bad=[];miss=[]
    for n in F:
        f=f'{O}lib/{n}.{k}';m=M.get(f'{n}.{k}')
        if not os.path.exists(f) or not m:miss.append(n);continue
        g=sha(f)==m['sha256'] and os.path.getsize(f)==m['bytes'] and (k=='exr' or sha(f'{O}lib/{n}.json')==m['json'])
        if g and k=='png':
            im=Image.open(f);im.load();s=im.size
        (ok if g else bad).append(n)
    print(k,'of',len(F),'verified',len(ok),'bad',bad,'missing',len(miss),miss[:30])
x=[f for f in os.listdir(O+'lib') if f.rsplit('.',1)[0] not in F or f not in M and f.endswith(('png','exr'))];print('files without a line:',x)
