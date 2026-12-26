# the opening still with the app's first page on its glass, so that a slow line shows a siddur app from the very first picture. The live page's own screen comes to lie exactly over it
import sys;S='/tmp/claude-0/s/286183541315/scratchpad/';sys.argv=['roll.py'];sys.path.insert(0,S+'tools');exec(open(S+'tools/roll.py').read().split("\nfor n in('friday'")[0],globals())
import json
O=S+'w21/assets/film/'
def pack(name,f,n,cuts,**m):
    form=cuts[0];a=np.clip(f(0),0,1).astype(np.float32);h,w=a.shape[:2];c=np.float32(m['c'][0]).reshape(4,2)*[w,h]
    im=Image.open(S+'w21/assets/screens/fri-am.avif').convert('RGBA');p=np.asarray(im,np.float32)/255;H=cv2.getPerspectiveTransform(np.float32([[0,0],[402,0],[402,874],[0,874]]),c.astype(np.float32));k=2
    L=np.float32([[408/p.shape[1],0,-3],[0,880/p.shape[0],-3],[0,0,1]]);M=np.float32([[k,0,0],[0,k,0],[0,0,1]])@H@L
    q=np.dstack([p[...,:3]*p[...,3:],p[...,3]]);f_=max(1,p.shape[1]/((c[1][0]-c[0][0])*k));q=cv2.GaussianBlur(q,(0,0),f_*.4) if f_>1 else q
    W=cv2.resize(cv2.warpPerspective(q,M,(w*k,h*k)),(w,h),interpolation=cv2.INTER_AREA);a=a*(1-W[...,3:])+W[...,:3]
    b=avif(a,62,w,4)[0];open(O+f'friday-{form}.avif','wb').write(b);print(form,w,h,len(b)//1024,'KB',p.shape)
    if form=='desk':Image.fromarray((a*255+.5).astype(np.uint8)).save(O+'friday-desk.jpg',quality=84,optimize=True,progressive=True)
    Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).save(S+f'out22/hs-{form}.png')
friday()
