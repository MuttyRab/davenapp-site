# the Premium shelf from its pictures to what the page takes. python library.py <folder desk> <folder port> [step] [draft]
# rolls to rollib/ (whole), then .roll/.more in w21/assets/roll, then flow. The app's own pages lie under the glass: which one, and how far it has come up, is the same sum as in film.js leaves()
import os,sys,json,struct;S='/tmp/claude-0/s/286183541315/scratchpad/';A=sys.argv[1:];DD,DP=A[:2];STEP=int(A[2]) if len(A)>2 else 1;DR=A[3:]
os.makedirs(S+'rollib',exist_ok=True);os.environ['ROLLS']=S+'rollib/';sys.argv=['roll']+DR;sys.path.insert(0,S+'tools')
import roll as T
from roll import *
from PIL import Image as I
T.W.update(desk=1600,port=1080,mini=560);NAMES=['kol','selichos','kinnos','daf','shalom'];TURNS=[(.4125,.4725),(.55,.61),(.6875,.7475),(.85,.93)];M=111
def ease(v):v=min(1,max(0,v));return v*v*(3-2*v)
def leaf():
    P=[np.asarray(I.open(S+('cap3/shalom.png' if n=='shalom' else f'cap3/leaf-{n}.png')).convert('RGB'))[:,:,:3] for n in NAMES];return np.concatenate(P)
STRIP=None
def under(a,j,u):
    """the page under the glass, sharp where the lens is"""
    global STRIP
    if STRIP is None:STRIP=leaf()
    h,w=a.shape[:2];c=j['c']
    if max(x for x,_ in c)<0 or min(x for x,_ in c)>1:return a
    go=sum(ease((u-p)/(q-p)) for p,q in TURNS);sw,sh=1206,2622;y=int(round(go*sh));s=STRIP[y:y+sh].copy();s=cv2.copyMakeBorder(s,0,sh-len(s),0,0,cv2.BORDER_REPLICATE)
    cv2.rectangle(s,(603-186+54,40),(603+186-54,148),(0,0,0),-1)
    for x in(471,735):cv2.circle(s,(x,94),54,(0,0,0),-1,cv2.LINE_AA)
    s=s.astype(np.float32)/255;r=179;k=2;m=np.zeros((sh,sw),np.uint8);cv2.rectangle(m,(r,0),(sw-r,sh),255,-1);cv2.rectangle(m,(0,r),(sw,sh-r),255,-1)
    for x in(r,sw-r-1):
        for yy in(r,sh-r-1):cv2.circle(m,(x,yy),r,255,-1)
    m=m.astype(np.float32)/255;H=cv2.getPerspectiveTransform(np.float32([[0,0],[sw,0],[sw,sh],[0,sh]]),np.float32([[x*w*k,y_*h*k] for x,y_ in c]))
    f=max(1,sw/((c[1][0]-c[0][0])*w*k));L=cv2.GaussianBlur(s**2.2,(0,0),f*.42)*m[...,None] if f>1 else s**2.2*m[...,None]
    L=cv2.resize(cv2.warpPerspective(L,H,(w*k,h*k)),(w,h),interpolation=cv2.INTER_AREA);Q=cv2.resize(cv2.warpPerspective(m,H,(w*k,h*k)),(w,h),interpolation=cv2.INTER_AREA);b=(1-j['f'])*3.2*w/1200
    if b>.25:L=cv2.GaussianBlur(L,(0,0),b);Q=cv2.GaussianBlur(Q,(0,0),b)
    return a*(1-Q[...,None])+np.clip(L,0,1)**(1/2.2)*.93*np.array([1,.975,.93],np.float32)          # the light of the room on the glass, as in films.py; leaves.py gives the page's own pictures the same
# the film's own 111 moments stand on the even places of 221; between them, where the pages slide over the glass, stand those of gpu-between (56, December 2026) on odd ones
# from picture 10 to picture 40 stand the moments of the siddur that opens on the table and of the machzor (siddur3d/film.py): SID=<folder>, each at its own place in that stretch
NEW=os.environ['NEW'];SID=os.environ['SID'];U=220;sys.path.insert(0,'/home/user/davenapp-site/_source/siddur3d')
import film as SF
AT=[(2*i/U,2*i) for i in range(11)]+[((10+30*at/SF.TOTAL)/110,name) for at,_,_,name in SF.moments()]+sorted([(2*i/U,2*i) for i in range(40,M)]+[(int(n[-3:])/U,int(n[-3:])) for n in open(S+'between/frames.txt').read().split() if n[:4]=='desk' and int(n[-3:])>80])
def where(folder,i):
    k=AT[i][1]
    if isinstance(k,str):return f'{SID}/{"port" if folder==DP else "desk"}-{k}'
    return S+f'{folder}/{k//2:03d}' if k%2==0 else f'{NEW}/{"port" if folder==DP else "desk"}-{k:03d}'
def pic(folder,i):
    f=where(folder,i);a=tone(rd(f+'.png'));a=a.astype(np.float32);return under(a,json.load(open(f+'.json')),AT[i][0])
if os.environ.get('SOME'):AT=[a for a in AT if not isinstance(a[1],str) or all(os.path.exists(f'{SID}/{q}-{a[1]}.json') for q in('desk','port'))] # a trial with the moments there are
def flat(c):return [round(float(v),4) for q in c for v in q]
if __name__=='__main__':
    assert STEP==1;n=len(AT)
    for form,fo,cu in(('desk',DD,['desk']),('port',DP,['port','mini'])):
        T.pack('shelf',functools.partial(pic,fo),n,cu);C=[flat(json.load(open(where(fo,i)+'.json'))['c']) for i in range(n)]
        json.dump(C,open(S+f'rollib/corners-{form}.json','w'));K=[json.load(open(where(fo,i)+'.json')).get('k') for i in range(n)];on=[i for i in range(n) if K[i]];K=[on[0],[flat(K[i]) for i in on]] if on else None;assert not on or on==list(range(on[0],on[-1]+1))
        for c in cu:
            b=open(S+f'rollib/shelf-{c}.roll','rb').read();k=struct.unpack('>I',b[:4])[0];h=json.loads(b[4:4+k]);h['c']=C;h.update({'k':K} if K else {});half=(n+1)//2;h['half']=half;h.update(at=[round(u,6) for u,_ in AT]);body=b[4+k:];cut=sum(h['size'][:half]);t=json.dumps(h,separators=(',',':')).encode()
            open(S+os.environ.get('SITE','w21')+f'/assets/roll/shelf-{c}.roll','wb').write(struct.pack('>I',len(t))+t+body[:cut]);open(S+os.environ.get('SITE','w21')+f'/assets/roll/shelf-{c}.more','wb').write(body[cut:]);print(c,len(body)//1024,'KB')
        for w,i in(('first',0),('last',n-1)):
            o=(np.clip(pic(fo,i),0,1)*255+.5).astype(np.uint8);im=I.fromarray(o);z=dict(desk=(2000,1125),port=(1080,1000))[form];im.resize(z,I.LANCZOS).save(S+os.environ.get('SITE','w21')+f'/assets/film/shelf-{w}{"" if form=="desk" else "-port"}.avif',quality=60,speed=4)
