# the evening from its pictures (evening3d/put.py) to what the page takes. python evening_roll.py <pictures> ; SITE=w30
import os,sys,json,struct;S='/tmp/claude-0/s/286183541315/scratchpad/';D=sys.argv[1];DR=sys.argv[2:];SITE=S+os.environ.get('SITE','w30')+'/assets/'
os.makedirs(S+'rollib',exist_ok=True);os.environ['ROLLS']=S+'rollib/';sys.argv=['roll']+DR;sys.path.insert(0,S+'tools')
import glob,roll as T
from roll import *
T.W.update(desk=1600,port=1080,mini=560)
def pic(form,ks,i):return cv2.imread(f'{D}/{form}-{ks[i]:02d}.png')[...,::-1].astype(np.float32)/255
if __name__=='__main__':
    for form,cu in(('desk',['desk']),('port',['port','mini'])):
        ks=sorted(int(p[-6:-4]) for p in glob.glob(f'{D}/{form}-??.png'));n=len(ks);T.pack('evening',functools.partial(pic,form,ks),n,cu);C=[[round(float(v),4) for q in json.load(open(f'{D}/{form}-{k:02d}.json'))['c'] for v in q] for k in ks]
        for c in cu:
            b=open(S+f'rollib/evening-{c}.roll','rb').read();k=struct.unpack('>I',b[:4])[0];h=json.loads(b[4:4+k]);h.update(c=C,at=[round(.6*q/15,6) for q in ks]);half=(n+1)//2;h['half']=half;body=b[4+k:];cut=sum(h['size'][:half]);t=json.dumps(h,separators=(',',':')).encode();open(SITE+f'roll/evening-{c}.roll','wb').write(struct.pack('>I',len(t))+t+body[:cut]);open(SITE+f'roll/evening-{c}.more','wb').write(body[cut:]);print(c,len(b)//1024,'KB')
        Image.open(f'{D}/{form}-{ks[-1]:02d}.png').convert('RGB').save(SITE+f'film/evening-{form}.avif',quality=60,speed=4)
