# still_extra.py: the pictures that only the still page shows (Shabbos, Tisha B'Av, Rosh Chodesh Chanukah, the Watch counting down), made from the films' own last pictures at each place, with the app's own page laid sharp on the glass by its four corners. Nothing is rendered again.
import json,io,sys
import numpy as np,cv2
from PIL import Image
R='/tmp/claude-0/s/286183541315/scratchpad/';A=R+'w53/assets/'
def film(n,i):
    a=open(A+'roll/%s.roll'%n,'rb').read();L=int.from_bytes(a[:4],'big');h=json.loads(a[4:4+L]);b=a[4+L:]+open(A+'roll/%s.more'%n,'rb').read();o=0
    for k,s in zip(h['order'],h['size']):
        if k==i:return b[o:o+s],h['c'][i]
        o+=s
def make(name,n,i,art,W,r,tint):
    raw,c=film(n,i);open(R+'new53/'+name+'.raw.avif','wb').write(raw)
    im=Image.open(R+'new53/'+name+'.raw.png').convert('RGB');k=2;H=round(W*im.height/im.width)
    base=np.asarray(im.resize((W*k,H*k),Image.LANCZOS)).astype(np.float32)/255
    g=Image.open(R+'new53/'+art+'.png').convert('RGB');gw,gh=g.size;ga=np.asarray(g).astype(np.float32)/255
    q=np.float32(c).reshape(4,2)*[W*k,H*k];M=cv2.getPerspectiveTransform(np.float32([[0,0],[gw,0],[gw,gh],[0,gh]]),np.float32(q))
    warp=cv2.warpPerspective(ga,M,(W*k,H*k),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
    m=np.zeros((gh,gw),np.uint8);rr=int(gw*r);cv2.rectangle(m,(rr,0),(gw-rr,gh),255,-1);cv2.rectangle(m,(0,rr),(gw,gh-rr),255,-1);[cv2.circle(m,(x,y),rr,255,-1) for x in(rr,gw-rr) for y in(rr,gh-rr)]
    e=int(gw*0.006);m[:e]=0;m[-e:]=0;m[:,:e]=0;m[:,-e:]=0
    a=cv2.warpPerspective(m,M,(W*k,H*k),flags=cv2.INTER_LINEAR).astype(np.float32)[...,None]/255
    if tint:
        s=a[...,0]>0.99;l=lambda x:x**2.2;f=np.percentile(l(base[s]),85,axis=0)/np.percentile(l(warp[s]),85,axis=0);print(name,'light on the glass',f.round(3));warp=(l(warp)*np.clip(f,0.5,1.05))**(1/2.2)
    else: warp=warp*0.94
    out=base*(1-a)+warp*a;out=cv2.resize(out,(W,H),interpolation=cv2.INTER_AREA);Image.fromarray((np.clip(out,0,1)*255+.5).astype(np.uint8)).save(R+'new53/'+name+'.png')
J=[('st-shabbos-port','friday-port',120,'fri-gate',1080,.145,0),('st-av-port','days-port',122,'add-kin',1080,.145,1),('st-chan-port','days-port',209,'add-yaa',1080,.145,1),('st-watch-port','watch-port',60,'watch-now',1080,.2,0)]
if sys.argv[1]=='raw':
    for j in J:raw,c=film(j[1],j[2]);open(R+'new53/'+j[0]+'.raw.avif','wb').write(raw)
else:
    for j in J:make(*j)
