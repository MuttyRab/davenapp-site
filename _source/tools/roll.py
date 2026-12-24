# the pictures behind the scroll: one file a scene and size. python roll.py <friday|days|kedusha|window|watch|shelf|dawn> [desk port mini] [draft] [n=<every nth>]
# file: 4 bytes heading length, heading (JSON), then the pictures as AVIF, a few first and then the ones between (see scroll.js)
import sys,os,json,struct,io,functools,time;A=sys.argv[1:];sys.argv=['cine']+(['draft'] if 'draft' in A else [])
S='/tmp/claude-0/s/286183541315/scratchpad/';sys.path.insert(0,S+'tools')
import cine as C;from cine import *;from noon import noon;ns=C.ns
from concurrent.futures import ProcessPoolExecutor
import multiprocessing as mp
R=os.environ.get('ROLLS','/home/user/davenapp-site/assets/roll/');os.makedirs(R,exist_ok=True);G9=os.environ.get('R9',S+'gpu/r9/got/full/');DR='draft' in A
W=dict(desk=1600,port=880,mini=480);Q=dict(desk=(46,6),port=(44,5),mini=(44,4))
if 'QQ' in os.environ:Q={k:(int(os.environ['QQ']),v[1]) for k,v in Q.items()}
def order(n):
    o=[];s=1
    while s*2<n:s*=2
    seen=set()
    while s:
        for i in list(range(0,n,s))+[n-1]:
            if i not in seen:seen.add(i);o.append(i)
        s//=2
    return o
def avif(a,q,w,sp):
    if a.shape[1]>w:a=cv2.resize(a,(w,round(a.shape[0]*w/a.shape[1]/2)*2),interpolation=cv2.INTER_AREA)
    g=np.random.default_rng(5);d=(g.random((*a.shape[:2],1),np.float32)+g.random((*a.shape[:2],1),np.float32)-1)*.7      # the same fine dither in every picture, so it stands still
    b=io.BytesIO();Image.fromarray(np.clip(a*255+d+.5,0,255).astype(np.uint8)).save(b,'AVIF',quality=q,speed=sp,subsampling='4:2:0');return b.getvalue(),a.shape[1],a.shape[0]
def one(i):
    cv2.setNumThreads(1);a=F(i);return {c:avif(a,Q[c][0],W[c],8 if DR else Q[c][1]) for c in CUTS}
def pack(name,f,n,cuts,**meta):
    global F,CUTS;F=f;CUTS=cuts;t=time.time()
    with mp.get_context('fork').Pool(int(os.environ.get('J','3'))) as p:g=p.map(one,range(n),2)
    for c in cuts:
        o=order(n);b=[g[i][c][0] for i in o];h=json.dumps(dict(n=n,w=g[0][c][1],h=g[0][c][2],order=o,size=[len(x) for x in b],**meta),separators=(',',':')).encode()
        open(R+f'{name}-{c}.roll','wb').write(struct.pack('>I',len(h))+h+b''.join(b));print(name,c,n,'pictures',g[0][c][1:],os.path.getsize(R+f'{name}-{c}.roll')//1024,'KB',round(time.time()-t),'s',flush=True)
def cuts(f):return [c for c in(('desk',) if f=='desk' else ('port','mini')) if not any(k in A for k in W) or c in A]
both=lambda:[f for f in('desk','port') if cuts(f)]
def catch(run,*argv):
    # the scenes that cine.py already makes as a function of the moment: taken as they are, before they are made into a film
    got=[];C.spread=lambda f,n:(f,n);C.encode=lambda name,w,h,fr,*x,**k:got.append((name,fr));C.still=lambda *a,**k:None;sys.argv=['cine',*argv];run();return dict(got)
def even_by(w,n):
    # n places along a way whose steps weigh w
    c=np.concatenate([[0],np.cumsum(w)]);return [int(round(v)) for v in np.interp(np.linspace(0,c[-1],n),c,np.arange(len(c)))]
def days():
    got=catch(C.dates);a,b=19,2*DAY+156;path=pch([0,20,56,80,158,184,200,251],[0,7,33,41,50,69,83,132]);pos=np.array([path(m%DAY)+132*(m//DAY) for m in range(a,b+1)]);w=np.diff(pos)/(pos[-1]-pos[0])*.62+.38/(b-a);N=210;at=[a+i for i in even_by(w,N)]
    u=lambda m:round(float(np.interp(m,at,np.linspace(0,1,N))),4)
    for f in both():pack('days',lambda i:got['days-'+f][0](at[i]),N,cuts(f),cues=[[0,u(183)],[u(228),u(DAY+183)],[u(DAY+228),1]])
def watch():
    G=functools.lru_cache(4)(lambda i:C.sheen(tone(any3('turn4',i,1200)),i))
    for f in both():pack('watch',lambda i:crop(G(i),0 if f=='desk' else round(.82*526),0,1200 if f=='desk' else 674,674),82,cuts(f))
def shelf():
    if cuts('desk'):
        n=lambda i:json.load(open(S+f'track5/{i:03d}.json'));ns['TRACK4']=True
        pack('shelf',lambda i:ns['glass'](tone(rd(S+f'track5/{i:03d}.png')),0,n(i))[:674],133,['desk'])
    if cuts('port'):
        n=lambda i:json.load(open(S+f'track6/{i:03d}.json'))                                # held upright: one volume at a time, and the phone last
        pack('shelf',lambda i:ns['glass'](tone(rd(S+f'track6/{i:03d}.png')),0,n(i)),101,cuts('port'))
def shelf8():
    N=118;ns['TRACK4']=True;G=lambda i:ns['glass'](tone(any3('track4',i,1200)),i)[:674]
    def g(f,i):u=i/(N-1);x=round((.52+.40*(u*u*(3-2*u)))*(1200-540));return G(i) if f=='desk' else G(i)[:,x:x+540]
    if cuts('desk'):pack('shelf',functools.partial(g,'desk'),N,cuts('desk'))
    if cuts('port'):
        M=109;n=DRAWN('shelf/port',M)                                                      # the phone's own camera move, tall
        def t(i):j=n(i);u=j/(M-1);return ns['glass'](tone(rd(G9+f'shelf/port-{j:03d}.png')),0,dict(c=json.load(open(G9+f'shelf/port-{j:03d}.json'))['c'],f=min(1,max(0,(u-.60)/.30))**1.4))
        pack('shelf',t,M,cuts('port'))
def dawn():
    N=70
    for f in both():
        os.environ['FORM']=f;g,n=catch(C.dawn)['dawn-'+f]                      # one form at a time: the function that is caught reads the loop's own size
        pack('dawn',lambda i:g(round(i*(n-1)/(N-1))),N,cuts(f))
SCREENS=None
def window():
    SC=C.sillscreens();N=109;TURN=[(0,'a'),(8,'c'),(28,'e'),(48,'i'),(73,'k'),(90,'l'),(102,'a')];at=lambda j:[k for z,k in TURN if z<=j][-1]     # six clean changes, so there is time to read each
    names=['Alos','Earliest tallis and tefillin','Netz','Latest Shema, Magen Avraham','Latest Shema, Vilna Gaon','Latest Shacharis','Chatzos','Mincha Gedolah','Mincha Ketanah','Plag HaMincha','Shkiah','Tzeis']
    for f in both():
        n=DRAWN(f'sill/{f}',N);c=lambda i,f=f:(lambda o:o if isinstance(o,dict) else dict(c=o))(json.load(open(G9+f'sill/{f}-{i:03d}.json')))
        def g(i,f=f):
            j=n(i);q=j/3;a=noon(np.clip(tone(rd(G9+f'sill/{f}-{j:03d}.png')),0,1),j);k=at(j);e=[z for z,_ in TURN[1:]];s=SC[k]
            # the list on the glass moves on over three pictures, with the light
            for z in e:
                if 0<=j-z<3:
                    p=at(z-1);m=float(ease((j-z+1)/4));s=SC[p]*(1-m)+s*m      # the app moves its own mark on; the light of the window is enough of a show
            d=float(np.interp(q,[0,6,9,27,32,36],[.86,.92,1.03,1.03,.94,.88]));return np.clip(ns['onto'](a,s,c(j)['c'],b=d),0,1)
        ks=[at(max(0,i-1)) for i in range(N)]     # the words change when the light is half way over the glass
        runs_=[];z=0
        while z<N:
            y=z
            while y+1<N and ks[y+1]==ks[z]:y+=1
            runs_.append([ks[z],z,y]);z=y+1
        pack('window',g,N,cuts(f),cues=[[round((a-.5)/(N-1),4),round((b+.499)/(N-1),4)] for k,a,b in runs_],zman=[k for k,a,b in runs_])
def DRAWN(stem,N,ext='png'):
    have=[i for i in range(N) if os.path.exists(G9+f'{stem}-{i:03d}.{ext}') and os.path.exists(G9+f'{stem}-{i:03d}.json')]
    assert DR or len(have)==N,(stem,len(have),'of',N);return lambda i:min(have,key=lambda j:abs(j-i))
TURN=dict(desk=44,port=51)                                                            # the page on the phone turns in the picture after this one, as the light comes over it
def KG(f):
    pages=[ns['screen']('kedusha-'+k) for k in 'as'];Y=np.linspace(0,1,2622,dtype=np.float32)[:,None,None];top=np.clip((1745/2622-Y)/.012,0,1);pages[1]=pages[0]*(1-top)+pages[1]*top
    def grade(a):
        a=np.clip(tone(a),0,1);g=cv2.GaussianBlur(np.clip((a[...,0]-a[...,2]-.10)/.18,0,1),(0,0),.6)[...,None];l=a**1.16*np.array([.97,1.,.88],np.float32);y=l.mean(2,keepdims=True);l=y+(l-y)*1.12;return np.clip(a*np.array([1.05,.985,.86],np.float32)*g+(1-g)*l,0,1)
    na=DRAWN(f'ked2/{f}-a',67);have=[i for i in range(36,96) if os.path.exists(G9+f'ked2/{f}-s-{i:03d}.json')];near=lambda i:min(have,key=lambda z:abs(z-i))
    path=lambda k,i:G9+f'ked2/{f}-{"as"[k]}-{(na(i) if k==0 else near(i)):03d}'
    @functools.lru_cache(4)
    def pic(k,i):return grade(rd(path(k,i)+'.png'))
    at=lambda k,i:json.load(open(path(k,i)+'.json'))['c']
    def phone(c,w,h,by,soft):
        ph=np.zeros((h,w),np.float32);q=np.float32([[x*w,y*h] for x,y in c]);cv2.fillConvexPoly(ph,((q-q.mean(0))*by+q.mean(0)).astype(np.int32),1.0);return cv2.GaussianBlur(ph,(0,0),soft)
    def put(a,k,c):
        h,w=a.shape[:2];mk=cv2.warpPerspective(ns['rmask'](1311,603,90),cv2.getPerspectiveTransform(np.float32([[0,0],[603,0],[603,1311],[0,1311]]),np.float32([[x*w,y*h] for x,y in c])),(w,h),flags=cv2.INTER_AREA)[...,None]
        return np.clip(ns['onto'](a*(1-mk*.85),(pages[0]*(1-k)+pages[1]*k)*.94,c),0,1)
    @functools.lru_cache(None)
    def way(i,j):
        # how the leather, a flat thing, moves from picture i to picture j
        if i==j:return np.eye(3)
        A,B=pic(1,i),pic(1,j);h,w=A.shape[:2];gr=lambda a:cv2.createCLAHE(3,(8,8)).apply((np.clip(a.mean(2)*1.6,0,1)*255).astype(np.uint8));sift=cv2.SIFT_create(5000)
        ma,mb=[((1-phone(at(1,z),w,h,1.12,1))*255).astype(np.uint8) for z in(i,j)];ka,da=sift.detectAndCompute(gr(A),ma);kb,db=sift.detectAndCompute(gr(B),mb)
        m=[p for p,q in cv2.BFMatcher().knnMatch(da,db,k=2) if p.distance<.75*q.distance];H,ok=cv2.findHomography(np.float32([ka[p.queryIdx].pt for p in m]),np.float32([kb[p.trainIdx].pt for p in m]),cv2.RANSAC,1.2);assert ok.sum()>60,(i,j,ok.sum());return H
    def lay(a,i,j):return cv2.warpPerspective(a,way(i,j),(a.shape[1],a.shape[0]),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    @functools.lru_cache(None)
    def foil(k):
        # where the letters are, whole: from the pictures in which they are fully lit
        i=36 if k==0 else 66;p=np.clip(tone(rd(path(k,i)+'.png')),0,1);h,w=p.shape[:2];m=np.clip((p[...,0]-p[...,1]*.98-.02)/.05,0,1)*(p.max(2)>.10);y=cv2.GaussianBlur(p[...,0],(0,0),1.2);K=int(w*(.034 if f=='desk' else .055))|1;hat=y-cv2.GaussianBlur(cv2.morphologyEx(y,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(K,K))),(0,0),6);m=np.maximum(m*np.clip((hat-.03)/.04,0,1),np.clip((hat-.13)/.06,0,1));m=cv2.morphologyEx(m.astype(np.float32),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(13,13)));m=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11)));return i,cv2.GaussianBlur(m,(0,0),1.2)*(1-phone(at(k,i),w,h,1.045,1))
    A0,A1=37,65                                                                         # the light sets out and arrives
    def g(i):
        i=int(i)
        if i<A0:return put(pic(0,i),0,at(0,i))
        if i>A1:return put(pic(1,i),1,at(1,i))
        j=near(i);new=pic(1,i);h,w=new.shape[:2];X=(np.arange(w,dtype=np.float32)/w)[None,:];old=lay(pic(0,36),36,j)
        i0,m0=foil(0);i1,m1=foil(1);m0=np.clip(lay(m0,i0,j),0,1);m1=np.clip(lay(m1,i1,j),0,1);ph=phone(at(1,i),w,h,1.0,1);out=1-phone(at(1,i),w,h,1.045,1);m0*=out;m1*=out;both=np.minimum(m0,m1)
        low=lambda a:cv2.GaussianBlur(a*(1-np.maximum(m0,m1))[...,None],(0,0),28)/(cv2.GaussianBlur(1-np.maximum(m0,m1),(0,0),28)[...,None]+1e-3)+.004
        u=(i-A0)/(A1-A0);x0=1.20-1.42*u;d=X-x0                                           # the edge of the light, from the right to the left, as the words are read
        s=ease(np.clip((d+.10)/.24,0,1))[...,None]          # ahead of it the light of the first words, behind it that of the second
        M0,M1,BO=m0[...,None],m1[...,None],both[...,None];r2=np.clip(low(old)/low(new),.05,20)
        smooth=lambda z:cv2.GaussianBlur(z*(1-np.maximum(m0,m1))[...,None],(0,0),16)/(cv2.GaussianBlur(1-np.maximum(m0,m1),(0,0),16)[...,None]+1e-3)
        so,sn=smooth(old),smooth(new)                                                    # where both words cover the leather, its light without its grain
        lo=old*(1-M0)+np.minimum(new*r2,so*1.6)*M0;lo=lo*(1-BO)+so*BO                   # the leather of the first words, without them
        ln=new*(1-M1)+np.minimum(old/r2,sn*1.6)*M1;ln=ln*(1-BO)+sn*BO                   # the leather of the second, without them
        L=lo*(1-s)+ln*s
        on0=1-ease(np.clip((d+.19)/.17,0,1));on1=ease(np.clip((d-.02)/.13,0,1))           # the first foil goes out in the grain, the second catches
        W=L+(old-lo)*(m0*on0)[...,None]+(new-ln)*(m1*on1)[...,None]
        b=ease(np.clip(u/.15,0,1))*ease(np.clip((1-u)/.15,0,1));lit=1-.42*b*np.exp(-((d+.05)/.15)**2)+.20*b*np.exp(-((d-.17)/.10)**2)
        lit=lit*(1-b*.8*(1-ease(np.clip(np.arange(h,dtype=np.float32)/h/.20,0,1)))[:,None])    # the light keeps to the leather: what lies above the picture goes on from its top edge
        W=W*(lit*(1-ph)+ph)[...,None]
        return put(np.clip(W,0,1),float(i>TURN[f]),at(1,i))
    return g
def kedusha():
    # one light crosses the leather: ahead of it the first words, behind it the second (see KG)
    for f in both():
        g=KG(f);G=g if f=='desk' else (lambda i:g(i)[:940])                               # upright, the picture ends above the line with the Name (never higher than .862 of the full height), so that no part of it ever shows
        pack('kedusha',G,96,cuts(f),cues=[[0,TURN[f]/95],[(TURN[f]+1)/95,1]])
def friday():
    from grade import bloom,film,exr
    N=121
    for f in both():
        n=DRAWN(f'fri/{f}',N,'exr');J_=[json.load(open(G9+f'fri/{f}-{n(i):03d}.json')) for i in range(N)]
        os.makedirs(S+'fri9',exist_ok=True)
        for i in sorted({n(i) for i in range(N)}):
            o=S+f'fri9/{f}-{i:03d}{"-dr" if DR else ""}.npy'
            if not os.path.exists(o):np.save(o,exr(G9+f'fri/{f}-{i:03d}.exr').astype(np.float16))
        def g(i,f=f):
            j=n(i);t=j/(N-1);a=np.clip(film(bloom(np.load(S+f'fri9/{f}-{j:03d}{"-dr" if DR else ""}.npy').astype(np.float32))),0,1).astype(np.float32);h,w=a.shape[:2]
            for k,(x,y,l) in enumerate(J_[i]['f']):
                on=float(ease((t-(.84+.045*k))/.045))
                if on<=0:continue
                fh=max(8,int(round(l*h*1.12*(.55+.45*on))));fw=max(4,int(round(fh*.4)));u=C.flame(i/9.1%1,fw,fh,k)*on;C.halo(a,x*w,y*h-fh*.36,fh*2.1,.16*on);x0,y0=int(round(x*w-fw/2)),int(round(y*h-.88*fh))
                X0,Y0=max(0,x0),max(0,y0);X1,Y1=min(w,x0+fw),min(h,y0+fh)
                if X1>X0 and Y1>Y0:a[Y0:Y1,X0:X1]=1-(1-a[Y0:Y1,X0:X1])*(1-np.clip(u[Y0-y0:Y1-y0,X0-x0:X1-x0],0,1))
            return a
        pack('friday',g,N,cuts(f),c=[[round(v,5) for p in j['c'] for v in p] for j in J_])
# ---- release 8's own pictures (full quality, an older camera), for a scene whose new ones are not here yet: add r8 to the command
def friday8():
    from grade import compose,bloom,film
    N=121
    for f in both():
        c=json.load(open(S+f'exr/{f}.json'));c=c.get('c') or c;L=json.load(open(S+f'exr/fl-{f}.json'))['f'];w,h=(1600,900) if f=='desk' else (800,1200)
        def rn(n,f=f,w=w,h=h):a=np.load(S+f'sunN/{f}-{n}.npy').astype(np.float32);return np.maximum(cv2.resize(a,(w,h),interpolation=cv2.INTER_CUBIC if a.shape[1]<w else cv2.INTER_AREA) if a.shape[1]!=w else a,0)
        sun=functools.lru_cache(6)(lambda i,rn=rn:rn(f'{i:03d}'));fill,glow=rn('fill'),rn('glow')
        def light(t,sun=sun,fill=fill,glow=glow):return np.clip(film(bloom(compose(fill,glow,C.cubic(sun,106,min(1,t/.86)*105) if t<.95 else None,t))),0,1).astype(np.float32)
        def g(i,light=light):
            t=i/(N-1);a=light(t).copy();h,w=a.shape[:2]
            for k,(x,y,l) in enumerate(L):
                on=float(ease((t-(.855+.02*k))/.035))
                if on<=0:continue
                fh=max(8,int(round(l*h*1.12*(.55+.45*on))));fw=max(4,int(round(fh*.4)));u=C.flame(i/9.1%1,fw,fh,k)*on;C.halo(a,x*w,y*h-fh*.36,fh*2.1,.16*on);x0,y0=int(round(x*w-fw/2)),int(round(y*h-.88*fh));X0,Y0=max(0,x0),max(0,y0);X1,Y1=min(w,x0+fw),min(h,y0+fh)
                if X1>X0 and Y1>Y0:a[Y0:Y1,X0:X1]=1-(1-a[Y0:Y1,X0:X1])*(1-np.clip(u[Y0-y0:Y1-y0,X0-x0:X1-x0],0,1))
            return a
        pack('friday',g,N,cuts(f))
def kedusha8():
    N=113
    for f in both():
        fr=catch(C.kedusha8,f+'only')['kedusha-'+f][0];pack('kedusha',lambda i:fr((26+2*i-C.KE0)%360),N,cuts(f),cues=[[0,.68],[.70,1]])
def window8():
    N=109;
    ks=[C.nextat(i/3) for i in range(N)];runs_=[];z=0
    while z<N:
        y=z
        while y+1<N and ks[y+1]==ks[z]:y+=1
        runs_.append([ks[z],z,y]);z=y+1
    e=[r[1] for r in runs_[1:]]
    for f in both():
        w,h=(1382,806) if f=='desk' else (800,944)                                         # the arched window of release 8, without a phone in it
        K=functools.lru_cache(5)(lambda i,f=f:np.asarray(Image.open(S+f'v/tmp/nog/window-{f}/{i:02d}.avif').convert('RGB'),np.float32)/255)
        def g(j,K=K,w=w,h=h):return crop(np.clip(C.cubic(K,37,j/3),0,1),0,0,w,h)
        pack('window',g,N,cuts(f),cues=[[round((a-.5)/(N-1),4),round((b+.499)/(N-1),4)] for k,a,b in runs_],zman=[k for k,a,b in runs_])
if 'r8' in A:friday,kedusha,window=friday8,kedusha8,window8
def morning():
    import lean as T
    SC=C.ns['screen']('reader')
    for f in both():
        c=json.load(open(S+f'lean/{f}.json'))['c'];pack('morning',lambda i,f=f,c=c:np.clip(C.ns['onto'](T.base(f,2*i),SC,c,b=.96),0,1),25,cuts(f)) # every second picture; the flow file carries the rest
def nights():
    import nights as T
    ns_=[T.when(i)[0] for i in range(T.N)];cu=[]
    # the words change as each new light takes, not when its candle appears
    st=[0]+[next(i for i in range(T.N) if ns_[i]==k and T.when(i)[1]>=.6) for k in range(2,9)]+[T.N]
    cu=[[round(a/(T.N-1),4),round((b-1)/(T.N-1),4)] for a,b in zip(st,st[1:])]
    for f in both():pack('nights',functools.partial(T.frame,f),T.N,cuts(f),cues=cu)
def compass():
    # the Prayer Compass, from the card (gpu-compass): every STEP-th picture of 97
    D=os.environ.get('CMP',S+'cmp/full/');E=os.environ.get('EXT','avif');st=int(os.environ.get('STEP','1'));N=96//st+1
    for f in both():pack('compass',functools.partial(lambda f,i:np.asarray(Image.open(D+f'{f}-{i*st:03d}.{E}').convert('RGB')).astype(np.float32)/255,f),N,cuts(f))

for n in('friday','days','kedusha','window','watch','shelf','dawn','nights','morning','compass'):
    if n in A:globals()[n]()
