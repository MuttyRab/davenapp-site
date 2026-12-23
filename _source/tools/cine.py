# the site's films, 30 pictures a second, each as H.264 (phones and Safari decode it in hardware) and VP9.
# usage: python cine.py [friday days gold window watch shelf dawn] [draft]
import sys,os,subprocess,json,functools;sys.path.insert(0,'/tmp/claude-0/s/286183541315/scratchpad/tools')
import math
import numpy as np,cv2
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
cv2.setNumThreads(0)
S='/tmp/claude-0/s/286183541315/scratchpad/';OUT='/home/user/davenapp-site/assets/film/';FPS=30;DRAFT='draft' in sys.argv
import builtins;_a=sys.argv;sys.argv=['x','none'];ns={};exec(compile(open(S+'tools/films.py').read(),'films','exec'),ns);exec(compile(open(S+'tools/assets2.py').read().split("if what=='flame':")[0],'assets2','exec'),ns);sys.argv=_a
RNG=np.random.default_rng(3)
def encode(name,w,h,frames,crf=21,vcrf=31,key=None):many([(name,w,h,crf,vcrf,None)],frames,key)
def many(outs,frames,key=None):
    # one pass over the pictures, several cuts of it. A fine, still dither before eight bits keeps dark walls smooth
    os.makedirs(OUT,exist_ok=True);tag=['-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv'];vf=['-vf','scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p'];kf=['-force_key_frames',key] if key else [];P=[]
    for name,w,h,crf,vcrf,cut in outs:
        d=(RNG.random((h,w,1),np.float32)+RNG.random((h,w,1),np.float32)-1)*.9
        P.append((d,cut,w,h,subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r',str(FPS),'-i','-']+vf+['-c:v','libx264','-preset','medium' if DRAFT else 'veryslow','-profile:v','high','-crf',str(crf),'-g','300',*kf,'-bf','2','-x264-params','aq-mode=3:aq-strength=1.1:deblock=1,1',*tag,'-movflags','+faststart','-an',OUT+name+'.mp4']+vf+['-c:v','libvpx-vp9','-crf',str(vcrf),'-b:v','0','-g','300',*kf,'-row-mt','1','-cpu-used','5' if DRAFT else '2',*tag,'-an',OUT+name+'.webm'],stdin=subprocess.PIPE)))
    n=0
    for a in frames:
        for d,cut,w,h,p in P:
            f=cut(a) if cut else a;assert f.shape[:2]==(h,w),(f.shape,h,w);p.stdin.write((np.clip(f*255+d+.5,0,255)).astype(np.uint8).tobytes())
        n+=1
    for o,q in zip(outs,P):q[4].stdin.close();assert q[4].wait()==0;print(o[0],n,'frames',round(n/FPS,2),'s',*(os.path.getsize(OUT+o[0]+e)//1024 for e in('.mp4','.webm')),'KB',flush=True)
def spread(f,n):
    # the pictures made on every core, handed on in order
    import multiprocessing as mp
    global _f;_f=f
    with mp.get_context('fork').Pool(4) as p:yield from p.imap(_g,range(n),4)
def _g(i):cv2.setNumThreads(1);return _f(i).astype(np.float32)
def still(name,a,q=60):Image.fromarray((np.clip(a+RNG.normal(0,.0035,a.shape[:2])[...,None],0,1)*255+.5).astype(np.uint8)).save(OUT+name+'.avif',quality=q,speed=4);print('  still',name,os.path.getsize(OUT+name+'.avif')//1024,'KB')
def rd(p,w=None):
    im=Image.open(p).convert('RGB')
    if w and im.width!=w:im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    return np.asarray(im,np.float32)/255
def tone(a):a=np.clip(a,0,1)**.93;return a+.024*np.sin((a-.5)*np.pi)
def any3(d,i,w):
    # a picture that is not rendered yet is stood in for only in a draft
    p=S+f'{d}/{i:03d}.png'
    if os.path.exists(p):return rd(p,w)
    assert DRAFT,p
    a=i//3*3;return flow(rd(S+f'{d}/{a:03d}.png',w),rd(S+f'{d}/{a+3:03d}.png',w),(i-a)/3)
even=lambda v:int(v)//2*2
def crop(a,x0,y0,w,h):return a[y0:y0+h,x0:x0+w]
ease=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
def cubic(get,n,at):
    # Catmull-Rom through the real pictures: the light passes through each one and never changes speed at it
    i=min(int(at),n-2);t=at-i
    if t<1e-3:return get(i)
    if t>1-1e-3:return get(i+1)
    p=[get(min(n-1,max(0,j))) for j in(i-1,i,i+1,i+2)];return np.clip(.5*(2*p[1]+(p[2]-p[0])*t+(2*p[0]-5*p[1]+4*p[2]-p[3])*t*t+(3*p[1]-p[0]-3*p[2]+p[3])*t**3),0,None)
def flow(a,b,t):
    from loo import inter
    return a if t<.01 else b if t>.99 else inter(a,b,t)
def sheen(a,i):
    # as the glass comes round it mirrors the lamp for a moment; that is brought down from white to a sheen, and thin glints are left alone
    if not 3<=i<=16:return a
    l=a.mean(2);m=np.clip((l-.30)/.35,0,1);m[:,:700]=0;k=np.ones((17,17),np.uint8);b=cv2.dilate(cv2.erode(m,k),np.ones((23,23),np.uint8));b=cv2.GaussianBlur(b,(0,0),5)[...,None];return a*(1-b*(1-np.array([.13,.103,.072],np.float32)))
# ---- the watch turns to you. Real pictures, 82 of them; only its first half second is slowed, so it starts from rest.
def watch():
    G=functools.lru_cache(8)(lambda i:sheen(tone(any3('turn4',i,1200)),i));N=82
    A=8;pos=[i*i/(2*A) for i in range(A)]+[A/2+i for i in range(N-A//2)]+[N-1]*6              # a moment to get under way, then every picture is a real one
    def get(p):i=min(N-2,int(p));return flow(G(i),G(i+1),p-i)
    encode('watch-desk',1200,674,(crop(get(p),0,0,1200,674) for p in pos));x=round(.82*(1200-674));encode('watch-port',674,674,(crop(get(p),x,0,674,674) for p in pos),22,32);still('watch-rest',G(N-1),62)
# ---- along the shelf. Every picture is a real one.
def shelf():
    N=118;W4=540;ns['TRACK4']=True;hold=6;G=lambda i:ns['glass'](tone(any3('track4',i,1200)),i)[:674]
    F=[0]*hold+list(range(N))+[N-1]*hold;K=list(spread(lambda i:G(i),N));K=[k.astype(np.float16) for k in K]
    def port(i):u=i/(N-1);x=round((.68+.24*(u*u*(3-2*u)))*(1200-W4));return K[i][:,x:x+W4].astype(np.float32)
    encode('shelf-desk',1200,674,(K[i].astype(np.float32) for i in F+F[::-1]),22,33,key='0,%.4f'%(131/30));encode('shelf-port',W4,674,(port(i) for i in F),22,32)
    for n,i in(('first',0),('last',N-1)):still('shelf-'+n,ns['glass'](tone(rd(S+f'track4hi/{i:03d}.png')),i),58)            # the same two pictures, larger: track4.py 40 125 4 118 0,117 track4hi
# ---- the sill: one winter day in New York passes over the phone, and the app's own zmanim list moves on with it. 23 December 2026.
ZT=[349,374,437,532,576,622,715,745,877,935,992,1038]      # alos, tallis, netz, shema x2, shacharis, chatzos, gedolah, ketanah, plag, shkiah, tzeis, as the app shows them
ZK=[(ZT[0]-30,0),(ZT[0],2),(ZT[2],8),(ZT[2]+150,13),(ZT[6],18),(ZT[9],25),(ZT[10],30),(ZT[11],34),(ZT[11]+40,36)]   # the same places film.js uses
ROUND=14.
def sillscreens():
    # a real capture for every zman that can be next; before netz and after shkiah the phone is in its dark appearance
    from device import make
    AT=dict(a='5:20',b='6:00',c='6:50',d='8:10',e='9:10',f='10:00',g='11:10',h='12:10',i='1:40',j='3:05',k='4:05',l='4:52')
    for k,t in AT.items():
        n='w-'+k+('-dark' if k in 'abl' else '');o=S+f'cap3/w-{k}.png'
        if not os.path.exists(o):make(n,t,o)
    return {k:ns['screen']('w-'+k) for k in AT}
def minute(q):
    for (a,x),(b,y) in zip(ZK,ZK[1:]):
        if q<=y:return a+(b-a)*(q-x)/(y-x)
    return ZK[-1][0]
def nextat(q):m=minute(q)+1e-6;k=[i for i,t in enumerate(ZT) if t>m];return 'abcdefghijkl'[k[0]] if k else 'a'
def window():
    N=37;JOIN=5;L=N-1+JOIN;SC=sillscreens()
    STEPS=[(0,'a'),(4.2,'c'),(8,'e'),(13,'g'),(18.6,'i'),(25,'k'),(30,'l'),(35,'a')]     # what the phone shows as the day goes by: no more than one change in a second and a half
    for f,w,h in(('desk',1600,900),('port',880,1100)):
        c=json.load(open(S+f'sill/{f}.json'));os.makedirs(OUT+'window-'+f,exist_ok=True)
        G=[]
        have=[i for i in range(N) if os.path.exists(S+f'sill/{f}-{i:02d}.png')];assert 'peek' in sys.argv or len(have)==N,have
        for i in range(N):G.append(np.clip(tone(rd(S+f'sill/{f}-{i:02d}.png')),0,1).astype(np.float16) if i in have else None)
        def light(q):
            if q<=N-1:return cubic(lambda i:G[i].astype(np.float32),N,q)
            u=ease((q-(N-1))/JOIN);return G[N-1].astype(np.float32)*(1-u)+G[0].astype(np.float32)*u
        def put(a,s,q):
            # the glass is dimmed with the room, as the phone does it by itself
            d=float(np.interp(q%L,[0,6,9,27,32,36,L],[.74,.80,.93,.93,.80,.74,.74]));return np.clip(ns['onto'](a,s,c,b=d),0,1)
        X=np.linspace(0,1,1206,dtype=np.float32)[None,:,None]
        def frame(n):
            q=n/FPS/ROUND*L;a=light(q);k=max(i for i,(x,_) in enumerate(STEPS) if x<=q);s=SC[STEPS[k][1]];u=(q-STEPS[k][0])/L*ROUND/.75
            if k and u<1:
                e=u*u*(3-2*u);b=1.16-1.32*e;g=ease((X-b)/.10+.5);s=np.clip(SC[STEPS[k-1][1]]*(1-g)+s*g+.5*np.exp(-((X-b)/.05)**2)*np.array([1,.92,.76],np.float32),0,1)
            return put(a,s,q)
        if 'peek' in sys.argv:
            for i in have:
                if os.path.exists(S+f'sill/{f}-{i:02d}.png'):Image.fromarray((put(G[i].astype(np.float32),SC[nextat(i)],i)*255+.5).astype(np.uint8)).save(S+f'v/tmp/si-{f}-{i:02d}.png')
            continue
        for i in range(N):
            a=put(G[i].astype(np.float32),SC[nextat(i)],i);Image.fromarray((np.clip(a+RNG.normal(0,.0035,a.shape[:2])[...,None],0,1)*255+.5).astype(np.uint8)).save(OUT+f'window-{f}/{i:02d}.avif',quality=58,speed=4)
        encode('window-'+f,w,h,spread(frame,round(ROUND*FPS)),23,34)
# ---- Kedusha: one opening at a time. The camera keeps still; a light crosses from right to left, and where it has passed the cover and the page carry the other wording.
KH,KX=3.9,1.75
def kedusha():
    NS=18;T=2*(KH+KX);pages=[ns['screen']('kedusha-'+k) for k in 'as'];Y=np.linspace(0,1,2622,dtype=np.float32)[:,None,None];top=np.clip((1745/2622-Y)/.012,0,1);pages[1]=pages[0]*(1-top)+pages[1]*top     # the Kadosh with the Name is one line on both pages, and stands still
    for f,w,h,view,off in(('desk',1600,720,312,-4),('port',880,1100,152,0)):
        c=json.load(open(S+f'ked2/{f}.json'))['c'];W=420 if f=='desk' else 220
        mk=cv2.warpPerspective(ns['rmask'](1311,603,90),cv2.getPerspectiveTransform(np.float32([[0,0],[603,0],[603,1311],[0,1311]]),np.float32([[x*w,y*h] for x,y in c])),(w,h),flags=cv2.INTER_AREA)[...,None]
        def grade(a):
            a=np.clip(tone(a),0,1);g=cv2.GaussianBlur(np.clip((a[...,0]-a[...,2]-.10)/.18,0,1),(0,0),.6)[...,None];l=a**1.16*np.array([.97,1.,.88],np.float32);y=l.mean(2,keepdims=True);l=y+(l-y)*1.12;return np.clip(a*np.array([1.05,.985,.86],np.float32)*g+(1-g)*l,0,1)
        def one(k,i):
            q=S+f'ked2/{f}-{"as"[k]}-{i:03d}.png'
            if DRAFT and not os.path.exists(q):return None
            a=grade(rd(q));return np.clip(ns['onto'](a*(1-mk*.85),pages[k]*.94,c),0,1).astype(np.float16)
        G={(k,i):one(k,i) for k in(0,1) for i in list(range(NS))+[100,101,102,103,104]}
        X=(np.arange(w,dtype=np.float32)/w)[None,:,None]
        def rest(k,v):return cubic(lambda i:G[k,100+i].astype(np.float32),5,v*4)
        def frame(n):
            t=n/FPS%T;k=int(t//(KH+KX));t-=k*(KH+KX)
            if t<KH:return rest(k,math.sin(math.pi*t/KH)**2)
            u=(t-KH)/KX;p=.72*u+.28*ease(u);on=ease(u/.16)*(1-ease((u-.84)/.16));pic=lambda j:G[j,100].astype(np.float32)*(1-on)+cubic(lambda i:G[j,i].astype(np.float32),NS,p*(NS-1))*on
            x=((1-2*p)*(W*.5+30)-off)/view+.5;g=ease((X-x)/.09+.5)
            return np.clip(pic(k)*(1-g)+pic(1-k)*g,0,1) if 0<g.max() and g.min()<1 else pic(1-k) if g.min()>=1 else pic(k)
        if 'peek' in sys.argv:
            for n in(0,round((KH+KX*.35)*FPS),round((KH+KX*.55)*FPS),round((KH+KX+2)*FPS)):Image.fromarray((frame(n)*255+.5).astype(np.uint8)).save(S+f'v/tmp/kk-{f}-{n:03d}.png')
            continue
        encode('kedusha-'+f,w,h,spread(frame,round(T*FPS)),22,33);still('kedusha-'+f,frame(0),62)
# ---- the window as it was until release 8
def window8():
    N=37;JOIN=5;L=N-1+JOIN;T=9.2;ns['GRAIN']=0;ns['QUAL']=94;ns['A']=S+'v/tmp/nog/'                          # the same pictures without their grain, which a film cannot carry
    for f in('desk','port'):
        with ThreadPoolExecutor(2) as e:list(e.map(lambda i:ns['one'](f'window-{f}',i),range(N)))
    for f,w,h in(('desk',1382,806),('port',800,944)):
        @functools.lru_cache(8)
        def G(i):
            a=np.asarray(Image.open(S+f'v/tmp/nog/window-{f}/{i:02d}.avif').convert('RGB'),np.float32)/255
            return a
        def day(p):
            # one whole round: the day, then the night gives way to the next first light, so it can start and stop at any hour
            if p<=N-1:return cubic(G,N,p)
            u=ease((p-(N-1))/JOIN);return G(N-1)*(1-u)+G(0)*u
        encode('window-'+f,w,h,(crop(day(i/FPS/T*L),0,0,w,h) for i in range(round(T*FPS))),22 if f=='desk' else 23,33)
# ---- the two wordings of Kedusha on one cover, and a light that goes round them
def turning(get,n,at):
    # as cubic(), for pictures that come round again
    i=int(np.floor(at));t=at-i
    if t<1e-3:return get(i%n)
    p=[get(q%n) for q in(i-1,i,i+1,i+2)];return np.clip(.5*(2*p[1]+(p[2]-p[0])*t+(2*p[0]-5*p[1]+4*p[2]-p[3])*t*t+(3*p[1]-p[0]-3*p[2]+p[3])*t**3),0,None)
def gold():
    N=64;LEG=[(0,18,4.4),(18,32,2.6),(32,50,4.4),(50,64,2.6)];T=sum(q[2] for q in LEG)      # along one wording, over to the next, along it, and back
    def light(t):
        t%=T
        for a,b,d in LEG:
            if t<d:u=t/d;return a+(b-a)*(.35*u+.65*u*u*(3-2*u))
            t-=d
        return 0.
    for f,w,h in(('desk',1440,616),('port',800,1000)):
        if f+'only' not in sys.argv and any(a.endswith('only') for a in sys.argv):continue
        def grade(i):
            a=tone(rd(S+f'gold5/{f}-{i:02d}.png',w));a=np.clip(a,0,1);g=np.clip((a[...,0]-a[...,2]-.12)/.16,0,1)[...,None];l=a**1.42*np.array([.98,.97,.80],np.float32);y=l.mean(2,keepdims=True);l=y+(l-y)*.92;return np.clip(a*g*1.08+(1-g)*l,0,1)[:h].astype(np.float16)
        have=[i for i in range(N) if os.path.exists(S+f'gold5/{f}-{i:02d}.png')];assert DRAFT or len(have)==N;K={i:grade(min(have,key=lambda j:abs(j-i))) for i in range(N)}
        def at(t):
            a=turning(lambda i:K[i].astype(np.float32),N,light(t));u=2*np.pi*t/T
            z=.958-.012*np.cos(2*u);x,y=.5+.010*np.sin(u),.5-.012*np.sin(u+.35)                # the camera leans after the light, a little
            A=np.float32([[1/z,0,w/2-x*w/z],[0,1/z,h/2-y*h/z]]);return np.clip(cv2.warpAffine(a,A,(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT),0,1)
        encode('gold-'+f,w,h,spread(lambda i:at(1.9+i/FPS),int(round(T*FPS))),25,35);still('gold-'+f,at(1.9))
# ---- Kedusha: the light finds one opening in the leather, and the same words stand on the phone; then the other.
KE0=122                                                                                     # the film begins, and its still is, where all of it is seen and the first wording is lit
def kedusha8():
    N=360;src=S+('gpu/run/r8/kedusha/' if os.path.isdir(S+'gpu/run/r8/kedusha') else 'gpu/run/full/kedusha/');pages=[ns['screen']('kedusha-'+k) for k in 'as'];PH,PW=pages[0].shape[:2];LINE=1745/2622
    # below LINE stands the Kadosh with the Name: it is the same line at the same place on both pages, and nothing ever crosses it
    Y=np.linspace(0,1,PH,dtype=np.float32)[:,None,None];top=np.clip((LINE-Y)/.012,0,1);X=np.linspace(0,1,PW,dtype=np.float32)[None,:,None];soft=lambda q:(lambda q:q*q*(3-2*q))(np.clip(q,0,1))
    pages[1]=pages[0]*(1-top)+pages[1]*top                                                      # the same words, one point apart in the two captures: they stand still
    def page(i):
        t=i/N;q,a,b=(soft((t-.455)/.10),0,1) if t<.70 else (soft((t-.86)/.10),1,0);a,b=pages[a],pages[b]
        if q<=0:return a
        if q>=1:return b
        d=X-(1.14-1.28*q);g=ease(d/.06+.5)*top;return np.clip(a*(1-g)+b*g+.30*np.exp(-(d/.05)**2)*top*np.array([1,.90,.70],np.float32),0,1)
    def grade(a):
        a=np.clip(tone(a),0,1);g=cv2.GaussianBlur(np.clip((a[...,0]-a[...,2]-.10)/.18,0,1),(0,0),.6)[...,None];l=a**1.34*np.array([.96,.99,.86],np.float32);y=l.mean(2,keepdims=True);l=y+(l-y)*1.04
        k=a*np.array([1.06,.985,.84],np.float32);return np.clip(k*g+(1-g)*l,0,1)
    def frame(f,n):
        i=(n+KE0)%N;a=rd(src+f'{f}-{i:03d}.png');j=json.load(open(src+f'{f}-{i:03d}.json'));h,w=a.shape[:2];c=j['c']
        mk=cv2.warpPerspective(ns['rmask'](1311,603,90),cv2.getPerspectiveTransform(np.float32([[0,0],[603,0],[603,1311],[0,1311]]),np.float32([[x*w,y*h] for x,y in c])),(w,h),flags=cv2.INTER_AREA)[...,None]
        a=grade(a);o=ns['onto'](a*(1-mk*.9),page(i)*.95,c)
        return np.clip(o,0,1)
    if 'peek' in sys.argv:
        for q in sys.argv[-1].split(','):f,i=q.split('-');Image.fromarray((frame(f,(int(i)-KE0)%N)*255+.5).astype(np.uint8)).save(S+f'v/tmp/ke-{f}-{i}.png')
        return
    for f,w,h in(('desk',1600,900),('port',880,1320)):
        if f+'only' not in sys.argv and any(a.endswith('only') for a in sys.argv):continue
        encode('kedusha-'+f,w,h,spread(functools.partial(frame,f),N),23,33);still('kedusha-'+f,frame(f,0),62)
# ---- daybreak at the window: the light comes up, and the phone wakes to Shacharis
def dawn():
    A0,A1,T=1,7,6.4;scr=ns['screen']('dawn')
    for f,w,h in[z for z in(('desk',1600,900),('port',800,1000)) if os.environ.get('FORM',z[0])==z[0]]:
        c0=np.array(json.load(open(S+f'dawn/{f}.json')));K={i:tone(np.clip(rd(S+f'dawn/{f}-{i:02d}.png'),0,1)) for i in range(A0,A1+1)}
        def at(t):
            u=min(1,t/T);k=.55*u+.45*ease(u);p=k*(A1-A0);a=cubic(lambda i:K[A0+i],A1-A0+1,p);z=.90+.10*(1-k)**1.6 if f=='desk' else .74+.26*(1-k)**1.3
            cx,cy=(c0[:,0].mean()*.6+.2,c0[:,1].mean()*.7+.15) if f=='desk' else (.45,1.);x,y=(1-z)*cx,(1-z)*cy
            R_=w/a.shape[1];M_=np.float32([[R_/z,0,-x*w/z],[0,R_/z,-y*h/z]]);a=np.clip(cv2.warpAffine(cv2.GaussianBlur(a,(0,0),.35) if R_/z<.95 else a,M_,(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),0,1);c=[((X-x)/z,(Y-y)/z) for X,Y in c0]
            wake=float(ease((t-.3)/1.0))
            if wake>0:
                # the screen lights the wood and the room a little as it comes on
                mk=cv2.warpPerspective(ns['rmask'](1311,603,90),cv2.getPerspectiveTransform(np.float32([[0,0],[603,0],[603,1311],[0,1311]]),np.float32([[X*w,Y*h] for X,Y in c])),(w,h),flags=cv2.INTER_AREA)
                g=cv2.GaussianBlur(mk,(0,0),w*.030)[...,None]*(1-mk[...,None]);a=1-(1-a)*(1-np.clip(g*.16*wake*np.array([1,.93,.80],np.float32),0,1))
                a=ns['onto'](a,scr*(.94*wake),c)
            return np.clip(a,0,1)
        if 'peek' in sys.argv:
            for t in(0,2.1,T):Image.fromarray((at(t)*255).astype(np.uint8)).save(S+f'v/tmp/dw-{f}-{t:.0f}.png')
            continue
        encode('dawn-'+f,w,h,spread(lambda i:at(i/FPS),int(T*FPS)+1),22 if f=='desk' else 21,32);a=at(T);still('dawn-'+f,a,64)
        if f=='desk':Image.fromarray((a*255+.5).astype(np.uint8)).save(OUT+'dawn-desk.jpg',quality=82,optimize=True,progressive=True)
# ---- a flame, drawn from the same shape as the site's others, for any moment
def flame(t,w,h,k):
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32);v=(h*.88-yy)/(h*.70);x=(xx-w/2)/w;W=2*np.pi
    s=lambda m,p:np.sin(W*(m+k%3)*t+p+k*2.1)                                              # whole turns in one round of the film, so it closes on itself
    hh=1+.040*s(17,.6)+.026*s(31,2.1)+.014*s(47,.3);u=v/hh;c=np.clip(u,0,1.2);f=lambda m,p,d,q:np.sin(W*(m+k%3)*t+p+k*1.7-d*c)*q
    dx=c**1.8*(f(17,0,1.6,.040)+f(29,1.3,2.6,.026)+f(43,.4,5,.010));r=.150*np.clip(u+.05,0,None)**.40*np.clip(1-u,0,None)**.98*1.86;r=np.where((u<-.05)|(u>1.02),0,r)
    q=np.clip(1-np.abs(x-dx)/np.maximum(r,1e-4),0,1)*(r>.004);fade=np.clip((1.02-c)/.55,0,1);body=np.clip((c-.03)/.24,0,1);body=body*body*(3-2*body);cone=np.exp(-((x-dx)/.040)**2-((c-.09)/.12)**2)
    I=(1-np.exp(-(q/.30)**1.35))*(.10+2.9*body)*(1-.55*cone)*(.42+.58*fade);col=1-np.exp(-I[...,None]*np.array([2.5,1.42,.74],np.float32));sk=np.exp(-((c-.035)/.055)**2)*np.clip(q*1.6,0,1);col+=sk[...,None]*np.array([.03,.05,.13],np.float32)
    col=np.clip(col,0,1)+cv2.GaussianBlur(col,(0,0),w*.11)*.34*np.array([1,.60,.27],np.float32);e=np.minimum(np.clip(np.minimum(xx,w-1-xx)/(w*.16),0,1),np.clip(np.minimum(yy,h-1-yy)/(h*.07),0,1));return col*(e*e*(3-2*e))[...,None]
def halo(o,x,y,r,g):
    H,W=o.shape[:2];x0,x1,y0,y1=[int(v) for v in(max(0,x-r),min(W,x+r),max(0,y-r),min(H,y+r))]
    if x1<=x0 or y1<=y0:return
    yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32);d=np.clip(1-np.hypot(xx-x,yy-y)/r,0,1)**2.2;o[y0:y1,x0:x1]=1-(1-o[y0:y1,x0:x1])*(1-d[...,None]*g*np.array([1,.62,.27],np.float32))
# ---- the year on one table: the camera closes in on the phone, draws back, and travels on to the next day
SEE,NT=20,72;DAY=252                                                                      # the wide look, the way on, one whole day
def pch(X,Y):
    # one speed curve through the marks, never standing still between them and never turning back (Fritsch-Carlson)
    X=np.array(X,float);Y=np.array(Y,float);h=np.diff(X);d=np.diff(Y)/h;m=np.zeros(len(X));m[0]=d[0];m[-1]=d[-1]
    for i in range(1,len(X)-1):w1,w2=2*h[i]+h[i-1],h[i]+2*h[i-1];m[i]=(w1+w2)/(w1/d[i-1]+w2/d[i])
    def f(x):
        i=int(np.clip(np.searchsorted(X,x,side='right')-1,0,len(h)-1));t=(x-X[i])/h[i];t2=t*t;t3=t2*t
        return Y[i]*(2*t3-3*t2+1)+h[i]*m[i]*(t3-2*t2+t)+Y[i+1]*(3*t2-2*t3)+h[i]*m[i+1]*(t3-t2)
    return f
def dates():
    TOT=3*DAY;OPEN=(88,104);names=('purim','av','chan');scr=[ns['screen'](n) for n in names];page=[ns['screen'](n+'-page') for n in names]
    path=pch([0,20,56,80,158,184,200,251],[0,7,33,41,50,69,83,132])
    # the reshoot: every picture is a real one, DAY of them a day, with the whole date and the whole phone in it
    DS=next((d for d in(os.environ.get('DATES',''),S+'gpu/dates/full/dates/') if d and os.path.isdir(d)),'');SZ=dict(desk=(1600,1000),port=(880,1100))
    def edge(a,b,q):
        if q<=0:return a
        if q>=1:return b
        X=np.linspace(0,1,a.shape[1],dtype=np.float32)[None,:,None];d=X-(1.12-1.24*q);g=ease(d/.05+.5);return np.clip(a*(1-g)+b*g+.42*np.exp(-(d/.045)**2)*np.array([1,.90,.70],np.float32),0,1)
    soft=lambda q:(lambda q:q*q*(3-2*q))(np.clip(q,0,1))
    RAMP=26
    @functools.lru_cache(8)
    def step(f,k):
        # what is left between one leg's last picture and the next one's first: the same place, a shade of light apart
        a,b=[np.clip(tone(rd(DS+f'{f}-{i%TOT:03d}.png')),0,1) for i in(k*DAY-1,k*DAY)];return cv2.resize(cv2.GaussianBlur(cv2.resize(a-b,(160,int(160*SZ[f][1]/SZ[f][0])),interpolation=cv2.INTER_AREA),(0,0),7),SZ[f],interpolation=cv2.INTER_CUBIC)
    def frame(f,n):
        n=n%TOT;k,m=divmod(n,DAY);t=n/TOT;W_,H_=SZ[f];a=np.clip(tone(rd(DS+f'{f}-{n:03d}.png')),0,1);j=json.load(open(DS+f'{f}-{n:03d}.json'))
        if m<RAMP:a=np.clip(a+step(f,k)*float(.5*(1-ease((m+.5)/RAMP))),0,1)
        if m>=DAY-RAMP:a=np.clip(a-step(f,k+1)*float(.5*(1-ease((DAY-m-.5)/RAMP))),0,1)
        # first the day, then its page: a light crosses the glass and the prayer stands where it has passed. On the way to the next day it crosses again.
        q=soft((path(m)-61-27)/15);scrn=edge(edge(scr[k],page[k],soft((m-OPEN[0])/(OPEN[1]-OPEN[0]))),scr[(k+1)%3],q)
        c=[tuple(p) for p in j['c']];mk=cv2.warpPerspective(ns['rmask'](1311,603,90),cv2.getPerspectiveTransform(np.float32([[0,0],[603,0],[603,1311],[0,1311]]),np.float32([[X*W_,Y*H_] for X,Y in c])),(W_,H_),flags=cv2.INTER_AREA)[...,None]
        img=ns['onto'](a*(1-mk*.9),scrn,c);v=j['v']
        for i,(X,Y,hh) in enumerate(j['fl']):
            if not -.2<X<1.2 or c[0][0]<X<c[1][0]:continue                                 # out of sight, or behind the phone
            fh=max(8,int(round(hh/.70*H_)));fw=max(4,int(round(fh*.4)));L=int(round(v*.5));u=flame(t,fw,fh,i);sft=(.3+j['z'])*W_*.0011;halo(img,X*W_,Y*H_-fh*.36,fh*1.5,.17)
            if sft>.6:u=cv2.GaussianBlur(cv2.copyMakeBorder(u,8,8,8,8,cv2.BORDER_CONSTANT),(0,0),sft)
            if L>1:u=cv2.blur(cv2.copyMakeBorder(u,0,0,L,L,cv2.BORDER_CONSTANT),(L,1))
            x0,y0=int(round(X*W_-u.shape[1]/2)),int(round(Y*H_-.88*fh-(u.shape[0]-fh)/2));X0,Y0=max(0,x0),max(0,y0);X1,Y1=min(W_,x0+u.shape[1]),min(H_,y0+u.shape[0])
            if X1>X0 and Y1>Y0:img[Y0:Y1,X0:X1]=1-(1-img[Y0:Y1,X0:X1])*(1-np.clip(u[Y0-y0:Y1-y0,X0-x0:X1-x0],0,1)*(1-mk[Y0:Y1,X0:X1]))
        return img
    if 'peek' in sys.argv:
        if 1:
            for f,i in((q.split('-')[0],int(q.split('-')[1])) for q in sys.argv[-1].split(',')):Image.fromarray((np.clip(frame(f,i),0,1)*255).astype(np.uint8)).save(S+f'v/tmp/da-{f}-{i}.png')
        return
    for f in('desk','port'):
        if f+'only' not in sys.argv and any(a.endswith('only') for a in sys.argv):continue
        encode('days-'+f,*SZ[f],spread(functools.partial(frame,f),TOT),25 if f=='desk' else 24,35 if f=='desk' else 34)
        a=frame(f,SEE-1);still('day-purim-'+f,a);still('day-purim-page-'+f,frame(f,110))
        if f=='desk':Image.fromarray((a*255+.5).astype(np.uint8)).save(OUT+'day-purim-desk.jpg',quality=80,optimize=True,progressive=True)
    print('day',DAY/FPS,'s; page at',OPEN[1]/FPS,'; next day at',next(m for m in range(DAY) if path(m)>=61+34)/FPS)
# ---- one Friday, from Shacharis until the candles
FT=12.4
def days():
    TOT=3*DAY;OPEN=(88,104);names=('purim','av','chan');scr=[ns['screen'](n) for n in names];page=[ns['screen'](n+'-page') for n in names]
    # the pictures of one leg in a row: in to the phone (0-60), then back out and on (61-132). The camera slows to a creep while there is something to read, and does not stop.
    path=pch([0,20,56,80,158,184,200,251],[0,7,29,35,45,69,83,132]);LAST=132
    def raw(l,n):
        p=S+f'days5/{l}-{n}.png';return rd(p) if os.path.exists(p) else None
    big=lambda a:a if a.shape[1]==1280 else cv2.resize(a,(1280,960),interpolation=cv2.INTER_CUBIC)
    nm=lambda i:f'p{i:02d}' if i<61 else f't{i-61:02d}'
    @functools.lru_cache(8)
    def get(l,i):
        a=raw(l,nm(i))
        if a is None:a=flow(big(raw(l,nm(i-1))),big(raw(l,nm(i+1))),.5)
        return np.clip(tone(big(a)),0,1)
    def mixed(a,b,t):return dict(c=(np.array(a['c'])*(1-t)+np.array(b['c'])*t).tolist(),fl=[[x*(1-t)+y*t for x,y in zip(f,g)] for f,g in zip(a['fl'],b['fl'])],**{k:a[k]*(1-t)+b[k]*t for k in('v','z')})
    @functools.lru_cache(64)
    def info(l,i):
        p=S+f'days5/{l}-{nm(i)}.json'
        return json.load(open(p)) if os.path.exists(p) else mixed(info(l,i-1),info(l,i+1),.5)
    def at(l,s):
        s=float(s);i=min(LAST-1,int(s));t=s-i
        return (get(l,i) if t<.02 else get(l,i+1) if t>.98 else flow(get(l,i),get(l,i+1),t)),mixed(info(l,i),info(l,i+1),t)
    def win(f,j):
        # what each cut sees of the picture. A phone comes closer to the glass, but never so close that the day's own things leave the picture.
        if f=='desk':return 0,0,1,1
        z=j['z'];c=np.array(j['c']);w=.667-.06*z;h=w*1.5;x=(1-w)*(1-z)+(c[:,0].mean()-w*.645)*z
        ty,by=c[:2,1].mean(),c[2:,1].mean();top=ty+(by-ty)*(118/874)*.55;return min(x,1-w),(1-h)*(1-z)+top*z,w,h
    def edge(a,b,q):
        if q<=0:return a
        if q>=1:return b
        X=np.linspace(0,1,a.shape[1],dtype=np.float32)[None,:,None];d=X-(1.12-1.24*q);g=ease(d/.05+.5);return np.clip(a*(1-g)+b*g+.42*np.exp(-(d/.045)**2)*np.array([1,.90,.70],np.float32),0,1)
    soft=lambda q:(lambda q:q*q*(3-2*q))(np.clip(q,0,1))
    def frame(f,n):
        n=n%TOT;k,m=divmod(n,DAY);t=n/TOT;W_,H_=(1600,1200) if f=='desk' else (864,972);s=path(m)
        a,j=at(k,s)
        # first the day, then its page: a light crosses the glass and the prayer stands where it has passed. On the way to the next day it crosses again.
        q=soft((s-61-27)/15);scrn=edge(edge(scr[k],page[k],soft((m-OPEN[0])/(OPEN[1]-OPEN[0]))),scr[(k+1)%3],q)
        # one leg's last picture and the next one's first are the same place seen with other lamps still burning far off
        if m<SEE:
            g=ease((m+1)/SEE)
            if g<1:a=get((k-1)%3,LAST)*(1-g)+a*g
        x,y,w,h=win(f,j);A=np.float32([[W_/(w*1280),0,-x*W_/w],[0,H_/(h*960),-y*H_/h]]);A[:,2]+=(A[0,0]-1)/2,(A[1,1]-1)/2
        img=np.clip(cv2.warpAffine(a,A,(W_,H_),flags=cv2.INTER_CUBIC if A[0,0]>1 else cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE),0,1)
        T=lambda X,Y:((X-x)/w,(Y-y)/h);c=[T(*p) for p in j['c']];mk=cv2.warpPerspective(ns['rmask'](1311,603,90),cv2.getPerspectiveTransform(np.float32([[0,0],[603,0],[603,1311],[0,1311]]),np.float32([[X*W_,Y*H_] for X,Y in c])),(W_,H_),flags=cv2.INTER_AREA)[...,None]
        img=ns['onto'](img*(1-mk*.82),scrn,c);v=j['v']*W_/w/1280
        for i,(X,Y,hh) in enumerate(j['fl']):
            X,Y=T(X,Y);hh/=h
            if not -.2<X<1.2:continue
            if c[0][0]<X<c[1][0]:continue                                                 # behind the phone
            fh=max(8,int(round(hh/.70*H_)));fw=max(4,int(round(fh*.4)));L=int(round(v*.5));u=flame(t,fw,fh,i);sft=j['z']*W_/w*.0022;halo(img,X*W_,Y*H_-fh*.36,fh*1.5,.17)
            if sft>.6:u=cv2.GaussianBlur(cv2.copyMakeBorder(u,8,8,8,8,cv2.BORDER_CONSTANT),(0,0),sft)
            if L>1:u=cv2.blur(cv2.copyMakeBorder(u,0,0,L,L,cv2.BORDER_CONSTANT),(L,1))
            x0,y0=int(round(X*W_-u.shape[1]/2)),int(round(Y*H_-.88*fh-(u.shape[0]-fh)/2));X0,Y0=max(0,x0),max(0,y0);X1,Y1=min(W_,x0+u.shape[1]),min(H_,y0+u.shape[0])
            if X1>X0 and Y1>Y0:img[Y0:Y1,X0:X1]=1-(1-img[Y0:Y1,X0:X1])*(1-np.clip(u[Y0-y0:Y1-y0,X0-x0:X1-x0],0,1)*(1-mk[Y0:Y1,X0:X1]))
        return img
    if 'peek' in sys.argv:
        for f in('desk','port'):
            for i in map(int,sys.argv[-1].split(',')):Image.fromarray((np.clip(frame(f,i),0,1)*255).astype(np.uint8)).save(S+f'v/tmp/dz-{f}-{i}.png')
        return
    for f in('desk','port'):
        if f+'only' not in sys.argv and any(a.endswith('only') for a in sys.argv):continue
        encode('days-'+f,*((1600,1200) if f=='desk' else (864,972)),spread(functools.partial(frame,f),TOT),25 if f=='desk' else 24,35 if f=='desk' else 34)
        a=frame(f,SEE-1);still('day-purim-'+f,a)
        if f=='desk':Image.fromarray((a*255+.5).astype(np.uint8)).save(OUT+'day-purim-desk.jpg',quality=80,optimize=True,progressive=True)
    print('day',DAY/FPS,'s; page at',OPEN[1]/FPS,'; next day at',next(m for m in range(DAY) if path(m)>=61+34)/FPS)
# ---- one Friday, from Shacharis until the candles
FT=12.4
def clock(u):return .62*u+.38*(u*u*(3-2*u))                                              # it leaves gently and comes gently to rest
def friday():
    # Blender reads its own light files, in a process of its own; the rest is done on every core
    subprocess.run([sys.executable,'-c',"""
import sys,os,glob;sys.path.insert(0,'%stools')
from grade import *
os.makedirs(S+'sunN',exist_ok=True)
for p in sorted(glob.glob(S+'sun/*.exr'))+[S+f'exr/{f}-{k}.exr' for f in('desk','port') for k in('fill','glow')]:
    o=S+'sunN/'+os.path.basename(p)[:-4]+'.npy'
    if not os.path.exists(o):np.save(o,np.clip(exr(p),0,6e4).astype(np.float16))
"""%S],check=True,stdout=subprocess.DEVNULL)
    from grade import compose,bloom,film
    N=106
    for f,w,h in(('desk',1600,900),('port',800,1200)):
        if f+'only' not in sys.argv and any(a.endswith('only') for a in sys.argv):continue
        fit=lambda a:cv2.resize(a,(w,h),interpolation=cv2.INTER_CUBIC if a.shape[1]<w else cv2.INTER_AREA) if a.shape[1]!=w else a
        rn=lambda n:np.maximum(fit(np.load(S+f'sunN/{f}-{n}.npy').astype(np.float32)),0)
        F,C=rn('fill'),rn('glow');G=functools.lru_cache(6)(lambda i:rn(f'{i:03d}'))
        def at(t):return np.clip(film(bloom(compose(F,C,cubic(G,N,min(1,t/.86)*(N-1)) if t<.95 else None,t))),0,1).astype(np.float32)
        n=int(FT*FPS);encode('friday-'+f,w,h,spread(lambda i:at(clock(i/(n-1))),n),23,33)
        Image.fromarray((at(0)*255+.5).astype(np.uint8)).save(S+f'v/tmp/fr0-{f}.png')
def main():
    for n in('watch','shelf','window','gold','kedusha','days','dates','dawn','friday'):
        if n in sys.argv[1:]:globals()[n]()
if __name__=='__main__':main()
