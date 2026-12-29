# Views in between, from real renders: every pixel of the wanted view is traced to the true surface (leather with its cut letters, or the phone),
# and that point is looked up in the renders on either side of it in time. The camera, the relief and the phone are the scene's own numbers.
import sys,os,json
import cv2,numpy as np
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
class Scene:
    def __init__(s,fmt,w,h):
        z=np.load(S+f'v/tmp/kcam-{fmt}.npz');s.cam=z['cam'].astype(np.float64);s.M=float(z['M']);s.lens=float(z['lens']);s.W,s.H=float(z['W']),float(z['H']);s.P=z['phone'];s.Pi=np.linalg.inv(s.P)
        s.w,s.h=w,h;s.f=w*s.lens/36
        im=cv2.imread(S+f'stone/kedusha-{fmt}.png',cv2.IMREAD_UNCHANGED);im=(im if im.ndim==2 else im[...,0]).astype(np.float32);im/=65535 if im.max()>255 else 255
        s.rel=cv2.GaussianBlur(cv2.resize(im,(int(s.W*6),int(s.H*6)),interpolation=cv2.INTER_AREA),(0,0),1.2)
        u,v=np.meshgrid(np.arange(w)+.5,np.arange(h)+.5);s.ray=np.stack([(u-w/2)/s.f,-(v-h/2)/s.f,-np.ones_like(u)],-1)
    def at(s,t):                                            # camera at any moment of the loop
        k=(t%360)*6;i=int(k);a=k-i;A=s.cam[i%2160]*(1-a)+s.cam[(i+1)%2160]*a;U,_,V=np.linalg.svd(A[:3,:3]);A=A.copy();A[:3,:3]=U@V;return A
    def depthmap(s,x,y):
        return cv2.remap(s.rel,((x/s.M/s.W+.5)*s.rel.shape[1]-.5).astype(np.float32),((.5-y/s.M/s.H)*s.rel.shape[0]-.5).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0)
    def trace(s,C):                                         # -> where each ray lands, and whether that is the phone
        o=C[:3,3];d=s.ray@C[:3,:3].T;z=np.zeros(d.shape[:2])
        for _ in range(4):t=(z-o[2])/d[...,2];z=-1.5*s.M*s.depthmap(o[0]+t*d[...,0],o[1]+t*d[...,1])
        t=(z-o[2])/d[...,2]
        ol=(s.Pi[:3,:3]@o+s.Pi[:3,3])/s.M;dl=d@s.Pi[:3,:3].T/s.M;hit=np.zeros(t.shape,bool);tp=np.full(t.shape,np.inf)
        def ins(x,y):
            qx,qy=np.abs(x)-(35.75-12.4),np.abs(y)-(74.8-12.4);return np.hypot(np.maximum(qx,0),np.maximum(qy,0))+np.minimum(np.maximum(qx,qy),0)<12.4
        for zl in np.linspace(4.13,-3.8,34):
            k=(zl-ol[2])/dl[...,2];n=ins(ol[0]+k*dl[...,0],ol[1]+k*dl[...,1])&~hit;tp[n]=k[n];hit|=n
        t=np.where(hit,np.minimum(tp,t),t);return o+t[...,None]*d,hit,t
    def to(s,C,X):
        q=(X-C[:3,3])@C[:3,:3];return s.w/2+s.f*q[...,0]/-q[...,2]-.5,s.h/2-s.f*q[...,1]/-q[...,2]-.5,-q[...,2]
    def look(s,t,k,img,cache={}):                           # what render k shows of the view at t, and how far to trust it
        X,hit,_=s.trace(s.at(t)) if ('t',t) not in cache else cache[('t',t)]
        if ('t',t) not in cache:
            for q in[q for q in cache if q[0]=='t']:del cache[q]
            cache[('t',t)]=(X,hit,_)
        if ('k',k,s.w,s.f) not in cache:cache[('k',k,s.w,s.f)]=s.trace(s.at(k))[2].astype(np.float32)
        u,v,z=s.to(s.at(k),X);u,v=u.astype(np.float32),v.astype(np.float32)
        a=cv2.remap(img,u,v,cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE);d=cv2.remap(cache[('k',k,s.w,s.f)],u,v,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0)
        g=np.exp(-((np.abs(d-z)/s.M)/1.2)**2);ed=np.clip(np.minimum(np.minimum(u,s.w-1-u),np.minimum(v,s.h-1-v))/(s.w*.004)+1,0,1)
        return a,np.maximum((g*ed).astype(np.float32),1e-4)
def between(s,t,keys,get):
    n=len(keys);j=max([i for i,k in enumerate(keys) if k<=t%360] or [n-1]);a,b=keys[j],keys[(j+1)%n];t0=t%360;span=(b-a)%360 or 360;f=((t0-a)%360)/span
    if f==0:return get(a)
    A,wa=s.look(t0,a,get(a));B,wb=s.look(t0,b,get(b));wa,wb=wa*(1-f),wb*f;m=wa+wb;q=cv2.GaussianBlur(wb/m,(0,0),max(.6,s.w/1600));return A*(1-q)[...,None]+B*q[...,None]
if __name__=='__main__':
    fmt,step=sys.argv[1],int(sys.argv[2]);sys.path.insert(0,'/home/user/davenapp-site/_source/gpu-kedusha');from compare import cmp
    L=lambda i:cv2.imread(S+f'kfull/preview/{fmt}-{i:03d}.png')[...,:3].astype(np.float32);h,w=L(0).shape[:2];s=Scene(fmt,w,h);keys=list(range(0,360,step));rows=[]
    for t in range(9,360,9):
        if t in keys:continue
        r=between(s,t,keys,L);A=L(t);a,b=[k for k in keys if k<t][-1],([k for k in keys if k>t]+[0])[0];x=cv2.addWeighted(L(a),.5,L(b),.5,0);c=cmp(A,r);rows.append((t,c['ssim'],c['psnr'],c['texture'],c['fault_999'],cmp(A,x)['ssim']))
        if t in(27,45,63,135,297):cv2.imwrite(S+f'v/tmp/ibr-{fmt}-{t:03d}.png',np.vstack([A,r,np.clip(128+3*(r-A),0,255)]))
    for r in rows:print(*r)
