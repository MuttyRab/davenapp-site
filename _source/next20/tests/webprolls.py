# a test copy of the site whose films are WebP, for a WebKit without AVIF. Never shipped.
import struct,json,io,glob,os,sys,shutil
from PIL import Image
S='/tmp/claude-0/s/286183541315/scratchpad/';o=S+'wkt/'
if not os.path.exists(o):shutil.copytree(S+'w21',o,ignore=shutil.ignore_patterns('*.mp4'))
for cut in sys.argv[1:]:
    for f in sorted(glob.glob(S+f'w21/assets/roll/*-{cut}.roll')):
        t=o+'assets/roll/'+os.path.basename(f)
        if os.path.exists(t) and os.path.getmtime(t)>os.path.getmtime(f)+1:continue
        a=open(f,'rb').read();b=open(f[:-4]+'more','rb').read();n,=struct.unpack('>I',a[:4]);h=json.loads(a[4:4+n]);d=a[4+n:]+b;at=0;P=[]
        for z in h['size']:
            q=io.BytesIO();Image.open(io.BytesIO(d[at:at+z])).convert('RGB').save(q,'WEBP',quality=72,method=0);P.append(q.getvalue());at+=z
        assert at==len(d),(f,at,len(d));h['size']=[len(p) for p in P];j=json.dumps(h).encode()
        open(t[:-4]+'more','wb').write(b''.join(P[h['half']:]));open(t+'.p','wb').write(struct.pack('>I',len(j))+j+b''.join(P[:h['half']]));os.replace(t+'.p',t);print(os.path.basename(f),h['n'],flush=True)
print('ROLLS')
