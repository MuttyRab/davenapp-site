# the pictures behind the scroll: one file a scene and size. python roll.py <friday|days|kedusha|window|watch|shelf|dawn> [desk port mini] [draft] [n=<every nth>]
# file: 4 bytes heading length, heading (JSON), then the pictures as AVIF, a few first and then the ones between (see scroll.js)
import sys,os,json,struct,io,functools,time;A=sys.argv[1:];sys.argv=['cine']+(['draft'] if 'draft' in A else [])
S='/tmp/claude-0/s/286183541315/scratchpad/';sys.path.insert(0,S+'tools')
import cine as C;from cine import *;from noon import noon;ns=C.ns
from concurrent.futures import ProcessPoolExecutor
import multiprocessing as mp
R='/home/user/davenapp-site/assets/roll/';os.makedirs(R,exist_ok=True);G9=os.environ.get('R9',S+'gpu/r9/got/full/');DR='draft' in A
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
        M=109;n=DRAWN('shelf/port',M)                                                      # the phone's own camera move, tall
        def t(i):j=n(i);u=j/(M-1);return ns['glass'](tone(rd(G9+f'shelf/port-{j:03d}.png')),0,dict(c=json.load(open(G9+f'shelf/port-{j:03d}.json'))['c'],f=min(1,max(0,(u-.60)/.30))**1.4))
        pack('shelf',t,M,cuts('port'))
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
            d=float(np.interp(q,[0,6,9,27,32,36],[.74,.80,.93,.93,.80,.74]));return np.clip(ns['onto'](a,s,c(j)['c'],b=d),0,1)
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
def kedusha():
    N=96;pages=[ns['screen']('kedusha-'+k) for k in 'as'];Y=np.linspace(0,1,2622,dtype=np.float32)[:,None,None];top=np.clip((1745/2622-Y)/.012,0,1);pages[1]=pages[0]*(1-top)+pages[1]*top
    def grade(a):
        a=np.clip(tone(a),0,1);g=cv2.GaussianBlur(np.clip((a[...,0]-a[...,2]-.10)/.18,0,1),(0,0),.6)[...,None];l=a**1.16*np.array([.97,1.,.88],np.float32);y=l.mean(2,keepdims=True);l=y+(l-y)*1.12;return np.clip(a*np.array([1.05,.985,.86],np.float32)*g+(1-g)*l,0,1)
    for f in both():
        na=DRAWN(f'ked2/{f}-a',67);have=[i for i in range(36,96) if os.path.exists(G9+f'ked2/{f}-s-{i:03d}.json')];assert DR or len(have)==60
        def side(k,i,f=f):
            j=na(i) if k==0 else min(have,key=lambda z:abs(z-i));p=G9+f'ked2/{f}-{"as"[k]}-{j:03d}';a=grade(rd(p+'.png'));h,w=a.shape[:2];o=json.load(open(p+'.json'));c=o['c']
            mk=cv2.warpPerspective(ns['rmask'](1311,603,90),cv2.getPerspectiveTransform(np.float32([[0,0],[603,0],[603,1311],[0,1311]]),np.float32([[x*w,y*h] for x,y in c])),(w,h),flags=cv2.INTER_AREA)[...,None]
            return np.clip(ns['onto'](a*(1-mk*.85),pages[k]*.94,c),0,1),o['light']
        def g(i):
            # the gold goes out in the leather, and the light that comes over strikes the other words out of the dark
            if i<=36:return side(0,i)[0]
            if i>=66:return side(1,i)[0]
            u=float(np.clip((i-40)/22,0,1));w0,w1=side(0,i)[0],side(1,i)[0];h,w=w0.shape[:2];X=(np.arange(w,dtype=np.float32)/w)[None,:,None];x0=LIGHTX(f,u)
            j=min(have,key=lambda z:abs(z-i));c=json.load(open(G9+f'ked2/{f}-s-{j:03d}.json'))['c'];z=2;B=np.zeros((900*z,430*z),np.float32);R=66*z
            for a0,b0,a1,b1 in((R,0,424*z-R,896*z),(0,R,424*z,896*z-R)):cv2.rectangle(B,(a0,b0),(a1-1,b1-1),1,-1)
            for x_,y_ in((R,R),(424*z-R,R),(R,896*z-R),(424*z-R,896*z-R)):cv2.circle(B,(x_,y_),R,1,-1)
            P=np.float32([[x*w,y*h] for x,y in c]);ph=cv2.warpPerspective(B,cv2.getPerspectiveTransform(np.float32([[11,11],[413,11],[413,885],[11,885]])*z,P),(w,h),flags=cv2.INTER_AREA);ph=cv2.GaussianBlur(ph,(0,0),1.1)[...,None]        # the phone itself, with its frame, keeps its own light
            e=float(np.clip((i-36)/10,0,1));out=1-.985*ease(np.clip(e*1.7-.7*(1-X),0,1));m=ease((X-x0)/.16+.62);calm=1-.42*np.exp(-((X-x0)/.13)**2)*float(np.clip((66-i)/6,0,1))
            wall=np.maximum(w0*out*(1-m),0)+w1*calm*(m+(1-m)*.0)
            x1,x2=min(p[0] for p in c),max(p[0] for p in c);s=ease(((X-x1)/(x2-x1)-(1.12-1.24*float(np.clip((i-40)/8,0,1))))/.10+.5);return wall*(1-ph)+ph*(w0*(1-s)+w1*s)
        G=g if f=='desk' else (lambda i:g(i)[:940])                               # upright, the picture ends above the line with the Name (never higher than .862 of the full height), so that no part of it ever shows
        pack('kedusha',G,N,cuts(f),cues=[[0,45/95],[47/95,1]])
LIGHTX=lambda f,u:1.12-1.24*u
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
for n in('friday','days','kedusha','window','watch','shelf','dawn','nights','morning'):
    if n in A:globals()[n]()
