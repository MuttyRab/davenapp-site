# passage_roll.py <pictures folder of put.py> [desk port] : the pictures of the way from the menorah to the gold words, added to the end of the film of the days, whose own pictures stay byte for byte as they are.
# also the room above it (assets/room/days.avif goes on, days-desk.avif is new) and the movement between the pictures, with the glass from its known corners. ROLLS as for roll.py.
import sys,os,json,struct,zlib,glob;A=sys.argv[1:];src=A[0];forms=A[1:] or['desk','port'];sys.argv=['cine'];S='/tmp/claude-0/s/286183541315/scratchpad/';sys.path[:0]=[S+'tools',S+'v/tmp']
import numpy as np,cv2;from PIL import Image
import importlib.util as iu
OLD=S+'w22/assets/roll/';R=os.environ['ROLLS'];Wd=dict(desk=1600,port=880,mini=480);Q=dict(desk=(46,6),port=(44,5),mini=(44,4));N=48
exec(open(S+'tools/roll.py').read().split('def avif')[1].join(['def avif','']).split('def one(')[0].join(['import io\n','']))
def read(n):
    b=open(OLD+n+'.roll','rb').read();l=struct.unpack('>I',b[:4])[0];h=json.loads(b[4:4+l]);b=b[4+l:]+open(OLD+n+'.more','rb').read();o=0;P={}
    for i,z in zip(h['order'],h['size']):P[i]=b[o:o+z];o+=z
    assert o==len(b);return h,P
for f in forms:
    have=sorted(int(os.path.basename(p)[len(f)+1:-4]) for p in glob.glob(f'{src}/{f}-*.png'));J=[json.load(open(f'{src}/{f}-{i:03d}.json')) for i in have]
    pick=lambda i:min(have,key=lambda k:abs(k-i))
    if len(have)<N+1:print('DRAFT',f,len(have))
    im=lambda i:np.asarray(Image.open(f'{src}/{f}-{pick(i):03d}.png').convert('RGB'),np.float32)/255
    c=[[round(v,4) for q in json.load(open(f'{src}/{f}-{pick(i):03d}.json'))['c'] for v in q] for i in range(1,N+1)]
    for z in(('desk',) if f=='desk' else('port','mini')):
        h,P=read('days-'+z);n=h['n'];new={n-1+i:avif(im(i),Q[z][0],Wd[z],Q[z][1])[0] for i in range(1,N+1)};P.update(new);first=[n-1+i for i in range(4,N+1,4)];a,b=h['order'][:h['half']],h['order'][h['half']:]
        o=a+first+b+[i for i in new if i not in first];h.update(n=n+N,main=n,half=len(a)+len(first),order=o,size=[len(P[i]) for i in o],c=h['c']+c,ked=[round(v,5) for v in J[-1]['ked']]);hd=json.dumps(h,separators=(',',':')).encode()
        open(R+f'days-{z}.roll','wb').write(struct.pack('>I',len(hd))+hd+b''.join(P[i] for i in o[:h['half']]));open(R+f'days-{z}.more','wb').write(b''.join(P[i] for i in o[h['half']:]));print(z,h['n'],os.path.getsize(R+f'days-{z}.roll')//1024,os.path.getsize(R+f'days-{z}.more')//1024,'KB',flush=True)
