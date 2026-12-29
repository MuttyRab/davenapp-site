# How everything in a film moves from each picture to the next, on a coarse grid, so the page can draw the true in-between instead of two pictures laid over each other.
# flow.py <scene-size> [...]   writes assets/roll/<name>.flow (deflate). Prints how well the drawn in-between matches a real picture that was held back.
import os,sys,json,zlib,numpy as np,cv2
sys.path.insert(0,'/tmp/claude-0/s/286183541315/scratchpad/v/tmp')
from disp import load,R
cv2.setNumThreads(2)
def field(a,b,gw,gh):
    """U(x): the movement a->b of whatever is at x half way between."""
    H,W=a.shape[:2];s=min(1,900/W);A=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);B=cv2.resize(b,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
    ga,gb=cv2.cvtColor(A,cv2.COLOR_RGB2GRAY),cv2.cvtColor(B,cv2.COLOR_RGB2GRAY)
    D=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);D.setFinestScale(0);D.setPatchSize(12);D.setPatchStride(4);D.setVariationalRefinementIterations(8)
    f=D.calc(ga,gb,None);g=D.calc(gb,ga,None)
    h,w=ga.shape;yy,xx=np.mgrid[0:h,0:w].astype(np.float32);R_=lambda q,x,y:cv2.remap(q,x,y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    # two guesses for the half-way field, from each side; keep the one whose two pictures agree
    best=None;be=None
    fa,fb=A.astype(np.float32),B.astype(np.float32)
    def err(u):
        e=np.abs(R_(fa,xx-u[...,0]/2,yy-u[...,1]/2)-R_(fb,xx+u[...,0]/2,yy+u[...,1]/2)).mean(2);return cv2.GaussianBlur(e,(0,0),4)
    U=[]
    for q,sg in((f,1),(g,-1)):
        u=q*sg
        for _ in range(5):u=sg*R_(q,xx-sg*u[...,0]/2,yy-sg*u[...,1]/2)
        U.append(u)
    U.append((U[0]+U[1])/2);U.append(np.zeros_like(f))
    E=np.stack([err(u) for u in U]);E[3]=E[3]*.8+.15       # no movement wins unless movement clearly explains the picture better
    k=E.argmin(0);u=np.take_along_axis(np.stack(U),k[None,...,None],0)[0]
    # to the grid: weight by texture, so the lettering and edges decide, not the plain wall
    tex=cv2.GaussianBlur(np.abs(cv2.Laplacian(ga,cv2.CV_32F))+np.abs(cv2.Laplacian(gb,cv2.CV_32F)),(0,0),2)+.3;tex/=(1+E.min(0))
    ar=lambda q:cv2.resize(q,(gw,gh),interpolation=cv2.INTER_AREA)
    c=ar(tex);v=np.dstack([ar(u[...,0]*tex)/c,ar(u[...,1]*tex)/c])/s
    n=cv2.GaussianBlur(c,(0,0),1.2);sm=np.dstack([cv2.GaussianBlur(v[...,i]*c,(0,0),1.2)/n for i in(0,1)]);m=np.clip(c/np.median(c)/1.5,0,1)[...,None]
    return v*m+sm*(1-m)
def draw(a,b,v,t):
    H,W=a.shape[:2];yy,xx=np.mgrid[0:H,0:W].astype(np.float32);gh,gw=v.shape[:2]
    gx=(xx+.5)*gw/W-.5;gy=(yy+.5)*gh/H-.5;u=cv2.remap(v.astype(np.float32),gx,gy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    q=lambda p,k:cv2.remap(p.astype(np.float32),xx+k*u[...,0],yy+k*u[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    return q(a,-t)*(1-t)+q(b,1-t)*t
def grid(w,h):
    gw=min(96,w//10)//4*4;return gw,round(gw*h/w)
if __name__=='__main__':
    for name in sys.argv[1:]:
        h,g=load(name);n,W,H=h['n'],h['w'],h['h'];gw,gh=grid(W,H);P=[];F=[];chk=[]
        P=[g(i) for i in range(n)]
        for i in range(n-1):F.append(field(P[i],P[i+1],gw,gh))
        for i in range(2,n-1,max(1,n//12)):
            v=field(P[i-1],P[i+1],gw,gh);r=P[i].astype(np.float32);chk.append((i,np.abs(draw(P[i-1],P[i+1],v,.5)-r).mean(),np.abs(P[i-1]*.5+P[i+1]*.5-r).mean()))
        F=np.stack(F);os.makedirs('/tmp/claude-0/s/286183541315/scratchpad/flow',exist_ok=True);np.save('/tmp/claude-0/s/286183541315/scratchpad/flow/'+name+'.npy',F.astype(np.float32)/W);z=b''
        a=np.array(chk);print(name,(gw,gh),len(z)//1024,'KB  held-back picture: drawn %.2f, laid over %.2f'%(a[:,1].mean(),a[:,2].mean()),flush=True)
