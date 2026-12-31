# src.py : how far things move from one picture of a film to the next (from the .flow that the page itself uses), and how well the picture between two real ones can be made from them: every
# second picture is left out and made from its neighbours exactly as the page's shader does it, then held against the real one. Only that says where a film is too sparse.
import sys,os,json,zlib,struct,io,glob
import numpy as np,cv2
from PIL import Image
R='/tmp/claude-0/s/286183541315/scratchpad/w21/assets/roll/'
def flow(n):
    a=zlib.decompress(open(R+n+'.flow','rb').read());l=struct.unpack('>I',a[:4])[0];h=json.loads(a[4:4+l]);w,hh=h['g'];d=np.frombuffer(a[4+l:],np.uint8).reshape(-1,2,hh,w)
    x=np.cumsum(d,axis=3,dtype=np.uint8);x=x.copy();x[:,:,0,:]+=128;x=np.cumsum(x,axis=2,dtype=np.uint8);s=np.array(h['s']);return (x.astype(np.float32)-128)/255*s[:,None,None,None],s
def pics(n):
    out={}
    b=open(R+n+'.roll','rb').read();l=struct.unpack('>I',b[:4])[0];h=json.loads(b[4:4+l]);at=4+l;m=open(R+n+'.more','rb').read();k=0
    for i,(o,z) in enumerate(zip(h['order'],h['size'])):
        if i<h['half']:out[o]=b[at:at+z];at+=z
        else:out[o]=m[k:k+z];k+=z
    return h,out
dec=lambda x:np.asarray(Image.open(io.BytesIO(x)).convert('RGB')).astype(np.float32)
for n in sys.argv[1:]:
    h,P=pics(n);F,s=flow(n);N=h['n'];W,H=h['w'],h['h'];mag=np.hypot(F[:,0],F[:,1])*1440 # in pixels of a 1440 wide picture (both parts are in widths)
    p99=np.percentile(mag.reshape(len(mag),-1),99,axis=1);order=np.argsort(-p99)[:4]
    gy,gx=np.mgrid[0:H,0:W].astype(np.float32);bad=[]
    step=max(1,N//14)
    for i in range(1,N-1,step):
        a,c,b=dec(P[i-1]),dec(P[i]),dec(P[i+1]);f=(F[i-1]+F[i]).astype(np.float32);v=cv2.resize(np.dstack([f[0],f[1]]),(W,H),interpolation=cv2.INTER_LINEAR).astype(np.float32)*W
        A=cv2.remap(a,gx-v[...,0]*.5,gy-v[...,1]*.5,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);C=cv2.remap(b,gx+v[...,0]*.5,gy+v[...,1]*.5,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        e=np.abs((A+C)/2-c).mean(2);e=cv2.blur(e,(9,9));bad.append((float(np.percentile(e,99)),i))
    bad.sort(reverse=True);print(f"{n:14s} n={N:3d} move/picture px@1440: median {np.median(p99):5.1f} p90 {np.percentile(p99,90):5.1f} worst {p99.max():5.1f} at {order.tolist()} | made-between error p99 (0-255) median {np.median([b[0] for b in bad]):5.1f} worst {[(round(b[0],1),b[1]) for b in bad[:4]]}",flush=True)
