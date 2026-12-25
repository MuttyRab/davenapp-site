#!/usr/bin/env python3
"""coverage.py <unpacked folder> [<where good frames go>]: which of the 1970 frames of run 6c3921d121 are really here and whole."""
import sys,os,json,glob,collections
from concurrent.futures import ThreadPoolExecutor
import cv2,numpy as np
src=sys.argv[1];to=sys.argv[2] if len(sys.argv)>2 else None
want={f'dates/{f}-{n:03d}':s for f,s in(('desk',(1600,1000)),('port',(880,1100))) for n in range(756)}
want|={f'kedusha/{f}-{n:03d}':s for f,s in(('desk',(1600,900)),('port',(880,1320))) for n in [*range(122),*range(253,360)]}
at=collections.defaultdict(list)
for p in glob.glob(src+'/**/*.png',recursive=True):
    k='/'.join(p[:-4].split('/')[-2:]);at[k].append(p) if k in want else None
def look(k):
    c=at.get(k)
    if not c:return k,'missing',None
    p=max(c,key=lambda q:('/full/' in q,os.path.getsize(q)));a=cv2.imread(p)
    if a is None:return k,'unreadable',None
    if a.shape[1::-1]!=want[k]:return k,f'size {a.shape[1::-1]}',None
    raw=open(p,'rb').read()
    if raw[-8:]!=b'IEND\xaeB`\x82':return k,'cut short',None
    try:json.load(open(p[:-4]+'.json'))
    except Exception:return k,'no geometry',None
    s=cv2.resize(a,(80,50),interpolation=cv2.INTER_AREA).astype(float)
    if s.max()<12:return k,'black',None
    return k,'ok',(p,s)
with ThreadPoolExecutor(4) as e:R={k:(s,x) for k,s,x in e.map(look,want)}
n=collections.Counter(s for s,_ in R.values());print(len(want),'wanted:',dict(n))
for g in('dates/desk','dates/port','kedusha/desk','kedusha/port'):print(' ',g,sum(R[k][0]=='ok' for k in want if k.startswith(g)),'of',sum(k.startswith(g) for k in want))
no=[k for k in want if R[k][0]!='ok'];print('NOT HERE:',' '.join(no[:60]),'...' if len(no)>60 else '')
# a frame that stands out from both neighbours is a fault in the picture itself
odd=[]
for g in('dates/desk','dates/port','kedusha/desk','kedusha/port'):
    q=[k for k in want if k.startswith(g) and R[k][0]=='ok'];d=lambda a,b:np.abs(R[a][1][1]-R[b][1][1]).mean()
    for a,b,c in zip(q,q[1:],q[2:]):
        if min(d(a,b),d(b,c))>2.2*d(a,c)+1.2:odd.append(b)
print('stand out from their neighbours:',odd)
if to:
    for k in want:
        if R[k][0]=='ok':
            for x in('.png','.json'):
                q=f'{to}/{k}{x}';os.makedirs(os.path.dirname(q),exist_ok=True)
                if not os.path.exists(q):os.link(R[k][1][0][:-4]+x,q)
    print('linked into',to)
sys.exit(bool(no or odd))
