import sys;sys.path.insert(0,'/tmp/claude-0/s/286183541315/scratchpad/tools')
from grade import *;import cv2
from PIL import Image
def warp(img,scr,c,b=1.0):
    h,w=img.shape[:2];s=cv2.imread(scr)[:,:,::-1].astype(np.float32)/255*b;sh,sw=s.shape[:2]
    m=np.zeros((sh,sw),np.float32);r=179
    cv2.rectangle(m,(r,0),(sw-r,sh),1,-1);cv2.rectangle(m,(0,r),(sw,sh-r),1,-1)
    for x in(r,sw-r):
        for y in(r,sh-r):cv2.circle(m,(x,y),r,1,-1)
    cv2.rectangle(s,(603-186+54,40),(603+186-54,148),(0,0,0),-1);cv2.circle(s,(471,94),54,(0,0,0),-1);cv2.circle(s,(735,94),54,(0,0,0),-1)
    k=3;H=cv2.getPerspectiveTransform(np.float32([[0,0],[sw,0],[sw,sh],[0,sh]]),np.float32([[x*w*k,y*h*k] for x,y in c]))
    a=cv2.warpPerspective(s*m[...,None],H,(w*k,h*k),flags=cv2.INTER_AREA);mm=cv2.warpPerspective(m,H,(w*k,h*k))
    a=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA);mm=cv2.resize(mm,(w,h),interpolation=cv2.INTER_AREA)[...,None];return img*(1-mm)+a
if __name__=='__main__':
    rows=[]
    for f in('desk','port'):
        J=json.load(open(S+f'exr/{f}.json'));F,C=exr(S+f'exr/{f}-fill.exr'),exr(S+f'exr/{f}-candles.exr');o=[]
        for t,sn,sc in((0,'s0of5','fri-am'),(.42,'s2of5','fri-pm'),(.80,'s4of5','fri-late'),(1,None,'fri-gate')):
            x=compose(F,C,exr(S+f'exr/{f}-{sn}.exr') if sn else None,t);y=film(bloom(x));y=warp(y,S+f'cap3/{sc}.png',J['c']);o.append((np.clip(y,0,1)*255).astype(np.uint8))
        rows.append(np.concatenate(o[:2],1) if f=='desk' else np.concatenate(o,1))
        if f=='desk':rows.append(np.concatenate(o[2:],1))
    w=max(r.shape[1] for r in rows);Image.fromarray(np.concatenate([np.pad(r,((0,6),(0,w-r.shape[1]),(0,0))) for r in rows])).save(S+'look.png')
