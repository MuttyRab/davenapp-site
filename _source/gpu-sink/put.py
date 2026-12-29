# put.py <layers folder> <pictures folder> [desk port] : the layers of sink.py put together in scene-linear light, through the scene's own view transform, graded as the films of the Watch and of the shelf are.
# The page on the Watch: PAGE. Another one: change it and run this again; nothing has to be rendered (../RENDERING.md). The first picture ends on the Watch film's last, the last on the shelf film's picture 10 (ends/): what little light differs there is taken over softly.
import sys,os,json,glob;H=os.path.dirname(os.path.abspath(__file__));A=sys.argv[1:];sys.argv=['cine']
S='/tmp/claude-0/s/286183541315/scratchpad/';sys.path[:0]=[H+'/../gpu-between',S+'tools']
import glass;glass.ZONES=((0,1,0,1),)
import swap;from swap import read,rgb,view;import bpy
import cine as C;from cine import *;ns=C.ns;cv2.setNumThreads(4)
src,out=A[:2];forms=A[2:] or['desk','port'];os.makedirs(out,exist_ok=True);PAGE=os.environ.get('PAGE',H+'/../../assets/app/watch-now.webp')
bpy.context.scene.view_settings.view_transform='AgX'
P=np.asarray(Image.open(PAGE).convert('RGB'),np.float32)/255;lin=lambda p:np.where(p<=.04045,p/12.92,((p+.055)/1.055)**2.4).astype(np.float32);MEAN=lin(P).mean((0,1))
soft=lambda q:(lambda q:q*q*(3-2*q))(float(np.clip(q,0,1)))
def face(c,w,h,k=3):                                                                       # the page on the corners of the glass, with its round corners, as the page of the site lays it there
    ph,pw=P.shape[:2];r=92;Y,X=np.mgrid[0:ph,0:pw].astype(np.float32)+.5;d=np.hypot(np.maximum(np.abs(X-pw/2)-pw/2+r,0),np.maximum(np.abs(Y-ph/2)-ph/2+r,0));m=np.clip(r-d+.5,0,1);T=np.dstack([P*m[...,None],m]);q=np.float32([[x*w*k,y*h*k] for x,y in c])
    f=max(1,pw/(np.hypot(*(q[1]-q[0]))+1e-6));T=cv2.GaussianBlur(T,(0,0),f*.42) if f>1 else T;return cv2.resize(cv2.warpPerspective(T,cv2.getPerspectiveTransform(np.float32([[0,0],[pw,0],[pw,ph],[0,ph]]),q),(w*k,h*k),flags=cv2.INTER_LINEAR),(w,h),interpolation=cv2.INTER_AREA)
def end(k,f):return np.asarray(Image.open(f'{H}/ends/{k}-{f}.png').convert('RGB'),np.float32)/255
LAND={}
def land(img,k,f,j,q):                                                                     # the difference of light at an end, wide and soft; at the very end the neighbour's own picture where the two agree
    n=f'{out}/{f}-{k}.npy';h,w=img.shape[:2];x,y,ww,hh=j['base'];sc=w/ww;y0=int(round(y*sc));e=end(k,f);e=cv2.resize(e,(w,int(round(hh*sc))),interpolation=cv2.INTER_AREA if e.shape[1]>w else cv2.INTER_CUBIC)
    if (k,f) not in LAND:
        if q<1:LAND[k,f]=np.load(n).astype(np.float32)
        else:
            part=img[y0:y0+e.shape[0]];r=np.concatenate([np.repeat(part[:1]*0,0,0),e[:part.shape[0]]]);d=r-part;ok=(np.abs(d).max(2)<.16).astype(np.float32);sg=w*.03;g=lambda z:cv2.GaussianBlur(z,(0,0),sg,borderType=cv2.BORDER_REPLICATE);nn=g(ok)
            L=np.dstack([g(d[...,i]*ok)/(nn+.02) for i in range(3)]);print(k,f,'mean difference',np.abs(d).mean().round(4),'share alike',ok.mean().round(3),flush=True);T=cv2.copyMakeBorder(L,y0,h-y0-part.shape[0],0,0,cv2.BORDER_REPLICATE);LAND[k,f]=T;np.save(n,T.astype(np.float16))
    return img+LAND[k,f]*q
def one(p):
    j=json.load(open(p[:-3]+'json'));D=read(p);a=rgb(D,'base')+rgb(D,'spill0')*MEAN;h,w=a.shape[:2];f,no=os.path.basename(p)[:4],int(os.path.basename(p)[5:8]);q=out+'/'+os.path.basename(p)[:-4]
    view(np.maximum(a,0),j,q+'.raw.png');a=np.clip(tone(rd(q+'.raw.png')),0,1);os.remove(q+'.raw.png');u=j['u'];c=j['c'];u0,u1=1-soft(u/.3),soft((u-.7)/.3)
    if u0>0:a=land(a,'watch',f,j,u0)
    if u1>0:a=land(a,'shelf',f,j,u1)
    if max(y for _,y in c)>-.02:t=face(c,w,h);a=a*(1-t[...,3:]*.97)+t[...,:3]
    Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)).save(q+'.png');json.dump(dict(c=c,u=u,base=j['base'],size=[w,h]),open(q+'.json','w'))
if __name__=='__main__':
    for f in forms:
        L=sorted(glob.glob(src+f'/sink/{f}-*.exr'));L=[L[-1]]+L[:-1]                        # both ends first: the others need what they find
        for p in L:
            q=out+'/'+os.path.basename(p)[:-4]
            if not os.path.exists(q+'.json') or os.path.getmtime(q+'.json')<os.path.getmtime(p) or os.environ.get('AGAIN'):one(p);print(os.path.basename(q),flush=True)
