# the watch by daylight, from its pictures (dayw/) to what the page takes. python dayfilm.py [draft]: a picture that is not there yet is lent by its neighbour, only with "draft"
import os,sys,json,struct,glob;S='/tmp/claude-0/s/286183541315/scratchpad/';A=sys.argv[1:];os.makedirs(S+'rollday',exist_ok=True);os.environ['ROLLS']=S+'rollday/';sys.argv=['roll']+A;sys.path.insert(0,S+'tools')
import roll as T
from roll import *
from PIL import Image as I
T.W.update(desk=1600,port=1080,mini=560);N=61;REST=40;OUT=S+'w21/assets/'
def there(f,i):
    have=sorted(int(p[-7:-4]) for p in glob.glob(S+f'dayw/{f}-???.png'));k=min(have,key=lambda z:abs(z-i))
    if k!=i and 'draft' not in A:raise SystemExit(f'missing {f} {i}')
    return k
def pic(f,i):return np.asarray(I.open(S+f'dayw/{f}-{there(f,i):03d}.png').convert('RGB')).astype(np.float32)/255
if __name__=='__main__':
    for f,cu in [z for z in(('desk',['desk']),('port',['port','mini'])) if os.environ.get('ONLY',z[0])==z[0]]:
        if not glob.glob(S+f'dayw/{f}-*.png'):continue
        C=[[round(float(v),4) for q in json.load(open(S+f'dayw/{f}-{there(f,i):03d}.json'))['c'] for v in q] for i in range(N)];T.pack('watch',functools.partial(pic,f),N,cu)
        for c in cu:
            b=open(S+f'rollday/watch-{c}.roll','rb').read();k=struct.unpack('>I',b[:4])[0];h=json.loads(b[4:4+k]);h['c']=C;half=(N+1)//2;h['half']=half;body=b[4+k:];cut=sum(h['size'][:half]);t=json.dumps(h,separators=(',',':')).encode()
            open(OUT+f'roll/watch-{c}.roll','wb').write(struct.pack('>I',len(t))+t+body[:cut]);open(OUT+f'roll/watch-{c}.more','wb').write(body[cut:]);print(c,len(body)//1024,'KB')
        I.fromarray((pic(f,REST)*255+.5).astype(np.uint8)).save(OUT+f'film/watch-rest{"" if f=="desk" else "-port"}.avif',quality=62,speed=4)
