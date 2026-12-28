# the way from the Watch to the siddur, from its pictures (gpu-sink/put.py) to what the page takes. python sink_roll.py <pictures> [desk|port] ; SITE=w35
import os,sys,json,struct;S='/tmp/claude-0/s/286183541315/scratchpad/';D=sys.argv[1];FO=sys.argv[2:] or['desk','port'];SITE=S+os.environ.get('SITE','w35')+'/assets/'
os.makedirs(S+'rollib',exist_ok=True);os.environ['ROLLS']=S+'rollib/';sys.argv=['roll'];sys.path.insert(0,S+'tools')
import glob,roll as T
from roll import *
T.W.update(desk=1600,port=1080,mini=560)
def pic(form,ks,i):return cv2.imread(f'{D}/{form}-{ks[i]:03d}.png')[...,::-1].astype(np.float32)/255
if __name__=='__main__':
    for form in FO:
        cu=dict(desk=['desk'],port=['port','mini'])[form];ks=sorted(int(p[-7:-4]) for p in glob.glob(f'{D}/{form}-???.png'));n=len(ks);T.pack('sink',functools.partial(pic,form,ks),n,cu);J=[json.load(open(f'{D}/{form}-{k:03d}.json')) for k in ks];full=dict(desk=(1600,900),port=(1080,1940))[form]
        for c in cu:
            b=open(S+f'rollib/sink-{c}.roll','rb').read();k=struct.unpack('>I',b[:4])[0];h=json.loads(b[4:4+k]);h.update(base=[round(j['base'][1],2) for j in J],of=full[0],tall=full[1],at=[round(q/ks[-1],6) for q in ks]);half=(n+1)//2;h['half']=half;body=b[4+k:];cut=sum(h['size'][:half]);t=json.dumps(h,separators=(',',':')).encode()
            for ext,x in(('roll',struct.pack('>I',len(t))+t+body[:cut]),('more',body[cut:])):open(SITE+f'roll/sink-{c}.{ext}.new','wb').write(x);os.replace(SITE+f'roll/sink-{c}.{ext}.new',SITE+f'roll/sink-{c}.{ext}')
            print(c,n,len(b)//1024,'KB')
