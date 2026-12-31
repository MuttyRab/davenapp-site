# does moving the pool of light with the lamp, instead of fading between two pools, allow fewer key views?
import sys;sys.path[:0]=['tools','/home/user/davenapp-site/_source/gpu-kedusha']
import cv2,numpy as np,ibr
from compare import cmp
fmt,step=sys.argv[1],int(sys.argv[2]);L=lambda i:cv2.imread(f'kfull/preview/{fmt}-{i:03d}.png')[...,:3].astype(np.float32);h,w=L(0).shape[:2];s=ibr.Scene(fmt,w,h);R=2.;gw,gh=int(s.W/R),int(s.H/R)
z=np.load(f'v/tmp/kcam-{fmt}.npz');Lt=lambda t:z['light'][int(t*6)%2160][:2]
gx,gy=np.meshgrid((np.arange(gw)+.5)*R-s.W/2,s.H/2-(np.arange(gh)+.5)*R);P=np.stack([gx,gy,0*gx],-1)*s.M
def pool(k):                                              # brightness on the leather seen from above, smooth, with where it is known
    u,v,d=s.to(s.at(k),P);t=s.trace(s.at(k));g=cv2.remap(cv2.cvtColor(L(k),cv2.COLOR_BGR2GRAY),u.astype(np.float32),v.astype(np.float32),cv2.INTER_LINEAR,borderValue=0)
    hit=cv2.remap(t[1].astype(np.float32),u.astype(np.float32),v.astype(np.float32),cv2.INTER_LINEAR,borderValue=1);rel=s.depthmap(P[...,0],P[...,1]);m=((hit<.01)&(rel<.05)&(u>1)&(v>1)&(u<w-2)&(v<h-2)).astype(np.float32)
    b=lambda x:cv2.GaussianBlur(x,(0,0),3.);return b(g*m),b(m)
C={}
def relit(t,k):
    if k not in C:C[k]=pool(k)
    n,m=C[k];d=Lt(t)-Lt(k);A=np.float32([[1,0,d[0]/R],[0,1,-d[1]/R]]);wa=lambda x:cv2.warpAffine(x,A,(gw,gh));n2,m2=wa(n),wa(m);e=6.
    r=np.where((m>.05)&(m2>.05),(n2/np.maximum(m2,.05)+e)/(n/np.maximum(m,.05)+e),1.);r=cv2.GaussianBlur(np.clip(r,.4,2.5).astype(np.float32),(0,0),2.)
    X,hit,_=s.trace(s.at(t));q=cv2.remap(r,((X[...,0]/s.M+s.W/2)/R-.5).astype(np.float32),((s.H/2-X[...,1]/s.M)/R-.5).astype(np.float32),cv2.INTER_LINEAR,borderValue=1);return np.where(hit,1,q)[...,None]
def mk(t,keys,rel):
    a=[k for k in keys if k<t][-1];b=([k for k in keys if k>t]+[0])[0];f=(t-a)/((b-a)%360)
    A,wa=s.look(t,a,L(a));B,wb=s.look(t,b,L(b))
    if rel:A=A*relit(t,a);B=B*relit(t,b)
    wa,wb=wa*(1-f),wb*f;q=cv2.GaussianBlur(wb/(wa+wb),(0,0),.6)[...,None];return np.clip(A*(1-q)+B*q,0,255)
keys=list(range(0,360,step));o=[]
for t in range(9,360,9):
    if t in keys:continue
    A=L(t);x,y=mk(t,keys,0),mk(t,keys,1);c,d=cmp(A,x),cmp(A,y);print(t,c['ssim'],d['ssim'],'|',c['fault_999'],d['fault_999'],'|',c['light_patch'],d['light_patch'])
    if t in(171,315):o.append(np.vstack([A,x,y]))
cv2.imwrite(f'v/tmp/relit-{fmt}.png',np.hstack(o))
