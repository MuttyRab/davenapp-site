# The part with the phone laid into the finished bare picture, then every page: the book's on their paper, the app's on the screen, all in linear light.
#   python handlay.py <bare folder(s, with :)> <part folder> <out> <desk|port> <name=left,right,front,back,screen> ...
import sys,os,json
sys.path.insert(0,os.environ.get('SID','/home/user/davenapp-site/_source/siddur3d'))
from page import *
SIDE={4:1,5:1,8:2,9:2,12:4,13:3,20:5,21:5,24:6,25:6}
def cover(z,pages):                                                                          # how much light every point of paper takes away; and what the screen shows
    ID,U,V=z['id'],z['u']/65535,1-z['v']/65535;K=np.ones(ID.shape+(3,),np.float32);D=np.zeros_like(K)
    for code,k in {**SIDE,28:7}.items():
        t=pages.get(k);m=ID==code
        if t is None or not m.any():continue
        ys,xs=np.where(m);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;u=U[y0:y1,x0:x1];v=V[y0:y1,x0:x1];q=m[y0:y1,x0:x1]
        if code==12:u=1-u
        d=np.abs(np.diff(v,axis=0))[q[1:]&q[:-1]];st=max(1.,float(np.median(d))*t.shape[0]) if d.size else 1.;tt=cv2.resize(t,None,fx=1/st,fy=1/st,interpolation=cv2.INTER_AREA) if st>1 else t
        r=cv2.remap(tt,(u*tt.shape[1]-.5).astype(np.float32),(v*tt.shape[0]-.5).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);(D if k==7 else K)[y0:y1,x0:x1][q]=r[q]
    return K,D
GAIN=np.float32([2.69,2.305,1.388])                                                         # the light of the screen: through this scene's own view it comes out as the page of every other phone on the site (v/tmp/agx.py)
def small(a,h,w):return cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA)
def whole(bare,part,pages):
    a=read(bare+'.exr');h,w=a.shape[:2];K,_=cover(np.load(bare+'-uv.npz'),pages);x=a*small(K,h,w)
    if part and os.path.exists(part+'.json'):
        j=json.load(open(part+'.json'));f=w/(1600 if w/h>1.3 else 1080);x0,y0,x1,y1=[int(round(v*f)) for v in j['box']];b=read(part+'.exr');hh,ww=b.shape[:2];lit=read(part+'-lit.exr');K,D=cover(np.load(part+'-uv.npz'),pages)
        s=pages[7];mean=s.reshape(-1,3).mean(0);K=small(K,hh,ww);D=small(D,hh,ww);y=(b+lit*mean*GAIN/j['strength'])*K+D*GAIN
        n=int(24*f);m=np.ones((hh,ww),np.float32);e=np.linspace(0,1,n+2)[1:-1]
        if x0>0:m[:,:n]*=e
        if x1<w:m[:,-n:]*=e[::-1]
        if y0>0:m[:n]*=e[:,None]
        if y1<h:m[-n:]*=e[::-1,None]
        x[y0:y0+hh,x0:x0+ww]=x[y0:y0+hh,x0:x0+ww]*(1-m[...,None])+y*m[...,None]
    return x
