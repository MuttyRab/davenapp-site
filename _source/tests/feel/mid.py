# mid.py film i:ticks... : the picture half way between i and i+1 as the page makes it, beside its two neighbours
import sys;args=sys.argv[1:];sys.argv=['x'];exec(open('/tmp/claude-0/s/286183541315/scratchpad/feel/src.py').read().split('for n in sys.argv')[0])
rows=[]
for a in args:
    n,i=a.split(':');i=int(i);h,P=pics(n);F,s=flow(n);W,H=h['w'],h['h'];gy,gx=np.mgrid[0:H,0:W].astype(np.float32);A0,B0=dec(P[i]),dec(P[i+1]);f=F[i].astype(np.float32);v=cv2.resize(np.dstack([f[0],f[1]]),(W,H)).astype(np.float32)*W
    A=cv2.remap(A0,gx-v[...,0]*.5,gy-v[...,1]*.5,1,borderMode=cv2.BORDER_REPLICATE);C=cv2.remap(B0,gx+v[...,0]*.5,gy+v[...,1]*.5,1,borderMode=cv2.BORDER_REPLICATE);M=(A+C)/2
    rows.append(np.hstack([cv2.resize(x,(800,int(800*H/W))) for x in(A0,M,B0)]))
w=max(r.shape[1] for r in rows);Image.fromarray(np.vstack(rows).clip(0,255).astype(np.uint8)).save('mid.png');print(np.vstack(rows).shape)
