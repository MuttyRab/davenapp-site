# put.py <layers folder> <pictures folder> [desk port] : the layers of passage.py put together in scene-linear light, through the scene's own view transform, then graded as the two films on either side of it are, with the flames and the app's own pages.
# A new screen: change PAGES and run this again; nothing has to be rendered. The light the page throws on the table is in the layers apart, so it follows the page.
import sys,os,json,glob;H=os.path.dirname(os.path.abspath(__file__));A=sys.argv[1:];sys.argv=['cine']
S='/tmp/claude-0/s/286183541315/scratchpad/';sys.path[:0]=[H+'/../gpu-between',S+'tools']
import glass;glass.ZONES=((0,1,0,.4),(0,1,.4,.8),(0,1,.8,1))
import swap;from swap import read,rgb,view;import bpy
import cine as C;from cine import *;ns=C.ns;cv2.setNumThreads(4)
src,out=A[:2];forms=A[2:] or['desk','port'];os.makedirs(out,exist_ok=True);PAGES=('yaa2-page','kedusha-a');P=[ns['screen'](n) for n in PAGES]
bpy.context.scene.view_settings.view_transform='AgX'
lin=lambda p:np.where(p<=.04045,p/12.92,((p+.055)/1.055)**2.4).astype(np.float32)
MEAN=[glass.means(lin(p)) for p in P];CREAM=np.array(lin(np.array([247,241,230],np.float32)/255))    # the lit page of the Kedusha film was one plain colour
soft=lambda q:(lambda q:q*q*(3-2*q))(float(np.clip(q,0,1)))
TURN=(20,31);MID=sum(TURN)/2;DARK=1.5;lit=lambda i:soft((abs(i-MID)-DARK)/(MID-DARK-TURN[0]))                # between these two pictures of the way the page empties to its paper and the next stands on it: never two prayers at once, never a dark glass. The first page has no Name in sight; the head of the second, where the English has one, is never faded (WHOLE). scroll.js lets nobody rest between them (20/48, 31/48)
PAPER=np.linspace(np.float32([250,247,238]),np.float32([244,239,230]),2622)[:,None,:].astype(np.float32)/255;TOP=186;WHOLE=(186,580)              # under the clock, which stays. The first lines of the Kedusha page are there or they are not
def shown(k,v):
    if v>=1:return P[k]
    q=P[k].copy();h=q.shape[0];t=round(WHOLE[k]*h/2622);q[t:]=q[t:]*v+(PAPER if h==2622 else cv2.resize(PAPER,(1,h)).reshape(h,1,3))[t:]*(1-v);return q
def ked(a):                                                                                                 # as roll.py: KG.grade
    a=np.clip(tone(a),0,1);g=cv2.GaussianBlur(np.clip((a[...,0]-a[...,2]-.10)/.18,0,1),(0,0),.6)[...,None];l=a**1.16*np.array([.97,1.,.88],np.float32);y=l.mean(2,keepdims=True);l=y+(l-y)*1.12;return np.clip(a*np.array([1.05,.985,.86],np.float32)*g+(1-g)*l,0,1)
def edge(a,b,q):                                                                                            # as cine.py: dates.edge
    if q<=0:return a
    if q>=1:return b
    X=np.linspace(0,1,a.shape[1],dtype=np.float32)[None,:,None];d=X-(1.12-1.24*q);g=C.ease(d/.05+.5);return np.clip(a*(1-g)+b*g+.42*np.exp(-(d/.045)**2)*np.array([1,.90,.70],np.float32),0,1)
coc=lambda j,d:abs(d-j['focus'])/(d*j['focus']*j['fstop'])                                                         # how far out of focus a thing at depth d is
def START(p):                                                                                              # the first picture of the way, where the flames are as soft as at the end of the film before it
    j=json.load(open(p.rsplit('-',1)[0]+'-000.json'));return j['fl'][4][3],j
def ease_in(a,u):                                                                                          # the upright film of the days shows its table 1.33 % smaller about the middle than its own screens and flames (measured); the way begins as that film ends, and by u .45 everything stands where it truly is
    s=1+.0133*(1-soft(u/.45));h,w=a.shape[:2];return a if s<1.00001 else cv2.warpAffine(a,np.float32([[s,0,(1-s)*(w-1)/2],[0,s,(1-s)*(h-1)/2]]),(w,h),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REFLECT_101)
def there(f,j,w,h):                                                                                        # the first picture of the film that follows, laid where it stands in the pictures of the way, and how far it reaches (soft at its rim)
    r=rd(f'{H}/ends/kedusha-{f}.png')[...,:3];x,y,ww,hh=j['ked'];M=np.float32([[ww*w/r.shape[1],0,x*w],[0,hh*h/r.shape[0],y*h]]);im=cv2.warpAffine(r,M,(w,h),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
    m=np.zeros((h,w),np.float32);b=int(w*.012);m[max(0,int(y*h)+b if y>.001 else 0):int((y+hh)*h)-(b if y+hh<.999 else 0),max(0,int(x*w)+b if x>.001 else 0):int((x+ww)*w)-(b if x+ww<.999 else 0)]=1;return im,cv2.GaussianBlur(m,(0,0),b*.45)[...,None]
LAND={}
def land(img,f,j):                                                                                         # over the last fifth of the way the light becomes that of the film that follows, and the last picture is that film's first: no change of light where one film hands over to the other
    h,w=img.shape[:2]
    if j['u']>=1:
        r,m=there(f,j,w,h);d=r-img;ok=(m[...,0]>.99)&(np.abs(d).max(2)<.10);k=ok.astype(np.float32);sg=w*.022;g=lambda q:cv2.GaussianBlur(q,(0,0),sg);n=g(k);LAND[f]=np.dstack([g(d[...,i]*k)/(n+.02) for i in range(3)]);np.save(f'{out}/{f}-land.npy',LAND[f].astype(np.float16));return img+LAND[f]*(1-m)+d*m
    v=soft((j['u']-.8)/.2)
    if v<=0:return img
    if f not in LAND:LAND[f]=np.load(f'{out}/{f}-land.npy').astype(np.float32)
    return img+LAND[f]*v
def one(p):
    j=json.load(open(p[:-3]+'json'));D=read(p);a=rgb(D,'base');h,w=a.shape[:2];no=int(os.path.basename(p)[5:8]);v=lit(no);t=j['strength']
    for i in range(3):a=a+rgb(D,f'spill{i}')*CREAM*t/j['full']
    q=out+'/'+os.path.basename(p)[:-4];view(np.maximum(a,0),j,q+'.raw.png');a=rd(q+'.raw.png');os.remove(q+'.raw.png');a=ease_in(a,j['u']) if 'port-' in os.path.basename(p) else a;n=float(j['u']);k=soft((j['come']-.25)/.7)
    a=np.clip(tone(a),0,1)*(1-k)+ked(a)*k;c=[tuple(v) for v in j['c']];mk=cv2.warpPerspective(ns['rmask'](1311,603,90),cv2.getPerspectiveTransform(np.float32([[0,0],[603,0],[603,1311],[0,1311]]),np.float32([[X*w,Y*h] for X,Y in c])),(w,h),flags=cv2.INTER_AREA)[...,None]
    dark=a*(1-mk*(.9-.05*k));img=ns['onto'](dark,shown(int(no>MID),v)*(1-.06*k),c)
    for i,(X,Y,hh,far) in enumerate(j['fl']):
        if far<=0 or not -.1<X<1.1 or not -.2<Y<1.3:continue
        fh=max(8,int(round(hh/.70*h)));fw=max(4,int(round(fh*.4)));u=flame((660+n*30)/756,fw,fh,i);far0,j0=START(p);sft=w*.00143*min(1.6,coc(j,far)/coc(j0,far0));u=cv2.GaussianBlur(cv2.copyMakeBorder(u,8,8,8,8,cv2.BORDER_CONSTANT),(0,0),sft) if sft>.6 else u;halo(img,X*w,Y*h-fh*.36,fh*1.5,.17)
        x0,y0=int(round(X*w-u.shape[1]/2)),int(round(Y*h-.88*fh-(u.shape[0]-fh)/2));X0,Y0=max(0,x0),max(0,y0);X1,Y1=min(w,x0+u.shape[1]),min(h,y0+u.shape[0])
        if X1>X0 and Y1>Y0:img[Y0:Y1,X0:X1]=1-(1-img[Y0:Y1,X0:X1])*(1-np.clip(u[Y0-y0:Y1-y0,X0-x0:X1-x0],0,1)*(1-mk[Y0:Y1,X0:X1]))
    img=land(img,os.path.basename(p)[:4],j)
    Image.fromarray((np.clip(img,0,1)*255+.5).astype(np.uint8)).save(q+'.png');json.dump(dict(c=j['c'],u=j['u'],ked=j['ked']),open(q+'.json','w'))
for f in forms:
    for p in sorted(glob.glob(src+f'/passage/{f}-*.exr'),reverse=True):   # the last one first: the others need what it finds
        if os.environ.get('ONLY') and not eval(os.environ['ONLY'])[0]<=int(os.path.basename(p)[5:8])<=eval(os.environ['ONLY'])[1]:continue
        q=out+'/'+os.path.basename(p)[:-4]
        if not os.path.exists(q+'.json') or os.path.getmtime(q+'.json')<os.path.getmtime(p):one(p);print(os.path.basename(q),flush=True)
