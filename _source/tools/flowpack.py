# packs the movement between pictures for the page: flowpack.py [names]; mini takes the port's
import sys,json,zlib,glob,os,numpy as np
S='/tmp/claude-0/s/286183541315/scratchpad/';R=os.environ.get('ROLLS','/home/user/davenapp-site/assets/roll/')
def pack(name,r,unit=.7):
    F=glass(name,thin(name,r));W=1600 if 'desk' in name else 880
    n,gh,gw,_=F.shape;P=F*W;mx=np.abs(P).reshape(n,-1).max(1);sc=np.maximum(unit,mx/127)
    q=np.clip(np.round(P/sc[:,None,None,None]),-127,127).astype(np.int16)
    # each cell as its step from the three before it: a smooth movement packs to almost nothing
    p=np.pad(q,((0,0),(1,0),(1,0),(0,0)));d=(p[:,1:,1:]-p[:,1:,:-1]-p[:,:-1,1:]+p[:,:-1,:-1]);d=(d&255).astype(np.uint8)
    hd=json.dumps({'g':[gw,gh],'n':n,'s':[round(float(s/W)*255,6) for s in sc]},separators=(',',':')).encode()
    z=zlib.compress(len(hd).to_bytes(4,'big')+hd+d.transpose(0,3,1,2).tobytes(),9);return z
sys.path.insert(0,S+'tools')
from flowthin import thin,glass
if __name__=='__main__':
    for f in sys.argv[1:] or sorted(os.path.basename(p)[:-4] for p in glob.glob(S+'flow/*.npy')):
        port=f.endswith('port');z=pack(f,2.0 if port else 1.6);open(R+f+'.flow','wb').write(z);print(f,len(z)//1024,'KB',end=' ')
        if port:z=pack(f,2.5,.9);open(R+f[:-4]+'mini.flow','wb').write(z);print('mini',len(z)//1024,'KB',end=' ')
        print(flush=True)
