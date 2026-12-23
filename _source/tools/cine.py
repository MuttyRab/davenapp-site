# the site's films, 30 pictures a second, each as H.264 (phones and Safari decode it in hardware) and VP9.
# usage: python cine.py [friday days gold window watch shelf] [draft]
import sys,os,subprocess,json,functools;sys.path.insert(0,'/tmp/claude-0/s/286183541315/scratchpad/tools')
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
    l=a.mean(2);m=np.clip((l-.30)/.35,0,1);m[:,:700]=0;k=np.ones((17,17),np.uint8);b=cv2.dilate(cv2.erode(m,k),np.ones((23,23),np.uint8));b=cv2.GaussianBlur(b,(0,0),5)[...,None];return a*(1-b*(1-np.array([.27,.215,.15],np.float32)))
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
# ---- the window: a day, from first light to dark
def window():
    N=37;T=5.2;ns['GRAIN']=0;ns['QUAL']=94;ns['A']=S+'v/tmp/nog/'                          # the same pictures without their grain, which a film cannot carry
    for f in('desk','port'):
        with ThreadPoolExecutor(2) as e:list(e.map(lambda i:ns['one'](f'window-{f}',i),range(N)))
    for f,w,h in(('desk',1382,806),('port',800,944)):
        @functools.lru_cache(8)
        def G(i):
            a=np.asarray(Image.open(S+f'v/tmp/nog/window-{f}/{i:02d}.avif').convert('RGB'),np.float32)/255
            return a
        encode('window-'+f,w,h,(crop(cubic(G,N,min(N-1,i/FPS/T*(N-1))),0,0,w,h) for i in range(int(T*FPS)+1)),21 if f=='desk' else 22)
# ---- the two wordings, and the light that passes between them
def gold():
    N=25;P=3.6;R=4.8
    for f,w,h in(('desk',1440,690),('port',800,1000)):
        def grade(name,i):
            a=tone(rd(S+f'gold4/{name}-{f}-{i:02d}.png',w));a=np.clip(a,0,1)
            if f=='port':a=a[-1000:]
            g=np.clip((a[...,0]-a[...,2]-.12)/.16,0,1)[...,None];l=a**1.42*np.array([.98,.97,.80],np.float32);y=l.mean(2,keepdims=True);l=y+(l-y)*.92;return np.clip(a*g*1.08+(1-g)*l,0,1)[:h].astype(np.float16)
        K={(n,i):grade(n,i) for n in('ash','sef') for i in range(N)};lit=lambda n,p:cubic(lambda i:K[n,i].astype(np.float32),N,p*3)
        x=np.linspace(0,100,w,dtype=np.float32)[None,:,None];C=P+R
        def pose(t):
            # t from the start of a pass: across, back to rest over the finished line, a slow breath there, and away
            b,o=ease((t-P*.93)/1.9),ease((t-(C-1.5))/1.5);p=7.7*(t/P if t<P*.0 else ease(t/P)*.35+t/P*.65) if t<P else 7.7
            return min(8.,p-b*3.1+o*3.4+.35*np.sin(np.clip((t-P-1.2)/(C-P-1.2),0,1)*np.pi)*b)
        def at(t):
            t=t%(2*C);n=int(t//C);t-=n*C;now,old=('ash','sef')[::1 if n==0 else -1];p=pose(t);a=lit(now,p)
            if t<P+.3:
                seam=110-122*(ease(t/P)*.35+np.clip(t/P,0,1)*.65);m=ease((x-(seam-4))/8);b=lit(old,p)
                k=ease(t/.55);q=lit(old,8.) if k<1 else 0                                  # the light that leaves on one side fades as the next comes in on the other
                b=b*k+q*(1-k) if k<1 else b;a=a*m+b*(1-m)
            return a
        t0=P+2.6;encode('gold-'+f,w,h,spread(lambda i:at(t0+i/FPS),int(round(2*C*FPS))),22,33);still('gold-'+f,at(t0))
    print('gold clock',dict(C=C,t0=t0,P=P))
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
# ---- the year on one table
LEG,RESTS=78,4.8
def days():
    WW,HH=1600,1450;REST=int(RESTS*FPS);TOT=3*(LEG+REST);scr=[ns['screen'](n) for n in('purim','av','chan')]
    @functools.lru_cache(6)
    def base(l,i):
        j=json.load(open(S+f'days4/{l}-{i:03d}.json'));p=S+f'days4/{l}-{i:03d}.png';a=rd(p);return np.clip(tone(cv2.resize(a,(WW,HH),interpolation=cv2.INTER_CUBIC if a.shape[1]<WW else cv2.INTER_AREA)),0,1),j
    def frame(n,flames=True):
        # the film opens half way through the first rest
        n=(n+REST//2)%TOT;k,m=divmod(n,LEG+REST);t=n/TOT
        if m<REST:
            a,ja=base((k-1)%3,LEG-1);b,jb=base(k,0);q=ease(m/(REST-1));img=a*(1-q)+b*q;j=jb;scrn=scr[k];fl=j['fl'];v=0
            if k==0 or True:fl=[f for f in fl if -.2<f[0]<1.2]
        else:
            i=m-REST;img,j=base(k,i);q=ease((j['e']-.30)/.40);scrn=scr[k]*(1-q)+scr[(k+1)%3]*q;fl=[f for f in j['fl'] if -.3<f[0]<1.3];v=j['v']*WW/1280
        img=ns['onto'](img,scrn,j['c'])
        ident=lambda f:int(round((f[0]*1280/437*0+f[1])*1000))
        for f_i,(x,y,h) in enumerate(fl):
            fh=max(8,int(round(h/.70*HH)));fw=max(4,int(round(fh*.4)));L=int(round(v*.5));q=flame(t,fw,fh,f_i);r=fh*1.5;halo(img,x*WW,y*HH-fh*.36,r,.17)
            if L>1:q=cv2.blur(cv2.copyMakeBorder(q,0,0,L,L,cv2.BORDER_CONSTANT),(L,1))
            x0,y0=int(round(x*WW-q.shape[1]/2)),int(round(y*HH-.88*q.shape[0]));X0,Y0=max(0,x0),max(0,y0);X1,Y1=min(WW,x0+q.shape[1]),min(HH,y0+q.shape[0])
            if X1>X0 and Y1>Y0:img[Y0:Y1,X0:X1]=1-(1-img[Y0:Y1,X0:X1])*(1-np.clip(q[Y0-y0:Y1-y0,X0-x0:X1-x0],0,1))
        return img
    DK=lambda a:a[HH-1200:];PX,PW=412,1170;PT=lambda a:cv2.resize(a[:,PX:PX+PW],(800,992),interpolation=cv2.INTER_AREA)
    if DRAFT and 'one' in sys.argv:
        for n in(0,):Image.fromarray((frame(n)*255).astype(np.uint8)).save(S+f'v/tmp/dz{n}.png')
        return
    c=json.load(open(S+'days4/0-000.json'))['c'];print('glass desk',*(f'{x:.5f} {(y*HH-(HH-1200))/1200:.5f}' for x,y in c));print('glass port',*(f'{(x*WW-PX)/PW:.5f} {y:.5f}' for x,y in c))
    many([('days-desk',WW,1200,24,34,DK),('days-port',800,992,23,33,PT)],spread(frame,TOT))
    for k,n in enumerate(('purim','av','chan')):
        a=frame((k*(LEG+REST)));still(f'day-{n}-desk',DK(a));still(f'day-{n}-port',PT(a))
        if n=='purim':Image.fromarray((DK(a)*255+.5).astype(np.uint8)).save(OUT+'day-purim-desk.jpg',quality=80,optimize=True,progressive=True)
    print('days clock',dict(rest=RESTS,leg=LEG/FPS,total=TOT/FPS))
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
        n=int(FT*FPS);encode('friday-'+f,w,h,spread(lambda i:at(clock(i/(n-1))),n),21 if f=='desk' else 22,32)
        Image.fromarray((at(0)*255+.5).astype(np.uint8)).save(S+f'v/tmp/fr0-{f}.png')
def main():
    for n in('watch','shelf','window','gold','days','friday'):
        if n in sys.argv[1:]:globals()[n]()
if __name__=='__main__':main()
