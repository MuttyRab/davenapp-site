# the eight nights as one film: a candle comes down into its cup, takes light, and the room is that much brighter
import sys;S='/tmp/claude-0/s/286183541315/scratchpad/';sys.path.insert(0,S+'tools')
import numpy as np,cv2,json,functools
from grade import *
RM=np.array([.30,.20,.155],np.float32);CD=np.array([1.62,.84,.34],np.float32);EXP=[0,3.1,2.75,2.5,2.3,2.15,2.02,1.92,1.84]
ez=lambda v:(lambda t:t*t*(3-2*t))(min(1,max(0,v)))
ORDER=[8,7,6,5,3,2,1,0];FL=np.load(S+'flame.npy')
PER=16;SKIP=9;N=8*PER-SKIP                                  # the first night begins with its candle already standing
def when(i):j=i+SKIP;return j//PER+1,(j%PER)/PER
@functools.lru_cache(3)
def night(f,n):r=lambda k:exr(S+f'nights/{f}-{n}-{k}.exr');return r('fill')*RM+r('old')*CD,r('new')*CD
@functools.lru_cache(2)
def spec(f):return json.load(open(S+f'nights/{f}.json'))['f']
def frame(f,i):
    n,v=when(i);a,b=night(f,n);H,W=a.shape[:2];F=spec(f);c=ORDER[n-1];lit=ez((v-.56)/.30)
    down=ez(v/.50) if n>1 else 1
    if down<1:
        p,q=night(f,n-1);p=p+q;x,y,k=F[c];U=k*H/21;cx,cy=x*W,y*H;rim=cy+33.2*U
        X,Y=np.meshgrid(np.arange(W,dtype=np.float32)+.5,np.arange(H,dtype=np.float32)+.5)
        edge=lambda d:np.clip(d+.5,0,1)
        body=edge(5.1*U-np.abs(X-cx))*edge(Y-(cy-1.2*U))*edge(rim+1.5*U-Y);wick=edge(1.2*U-np.abs(X-cx))*edge(Y-(cy-5*U))*edge(cy-Y);m=np.maximum(body,wick)
        near=np.clip((9*U-np.abs(X-cx))/(3*U),0,1)*np.clip((Y-(cy-9*U))/(3*U),0,1)*np.clip((rim+5*U-Y)/(3*U),0,1)     # round the candle's own place the room is as it was, until the candle is down
        k_=ez((down-.35)/.65);g=p*(1-k_)+a*k_;g=g*(1-near[...,None])+p*near[...,None] if down<.999 else a
        up=(1-down)*30*U;M=np.float32([[1,0,0],[0,1,-up]]);o=cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);mm=cv2.warpAffine(m,M,(W,H),flags=cv2.INTER_LINEAR)
        lip=rim+1.6*U*np.sqrt(np.clip(1-((X-cx)/(8.8*U))**2,0,1));mm=mm*edge(lip-Y)*ez(v/.14);g=g*(1-mm[...,None])+o*mm[...,None]
    else:g=a+b*lit
    e=EXP[n-1]*(1-lit)+EXP[n]*lit if n>1 else EXP[1]
    z=np.clip(film(bloom(g*e)),0,1)
    def fl(j,s):
        x,y,k=F[j];fh=k/.70*H*s;q=cv2.resize(FL,(max(2,round(fh*.4)),max(2,round(fh))),interpolation=cv2.INTER_AREA);h,w=q.shape[:2]
        big=cv2.warpAffine(q,np.float32([[1,0,x*W-w/2],[0,1,y*H-.88*h]]),(W,H),flags=cv2.INTER_LINEAR);return big
    on=[(4,1.0)]+[(ORDER[r],1.0) for r in range(n-1)]+([(c,lit)] if lit>.03 else [])
    for j,s in on:z=1-(1-z)*(1-fl(j,s)*min(1,s*2.5))
    # the camera begins close, by the first light, and draws back as the row fills
    u=i/(N-1);t=u*u*(3-2*u)*.6+u*.4;zz=(1.10 if f=='desk' else 1.36)*(1-t)+t;w,h=W/zz,H/zz;x0=(W-w)*(1 if f=='desk' else .93);y0=(H-h)*(.56 if f=='desk' else .62)
    return np.clip(cv2.warpAffine(z.astype(np.float32),np.float32([[1/zz,0,x0+.5/zz-.5],[0,1/zz,y0+.5/zz-.5]]),(W,H),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE),0,1)
