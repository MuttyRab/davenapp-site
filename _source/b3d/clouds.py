# real cloud volumes marched through the baked skies; same clouds all day, drifting
import sys,math,os,numpy as np
from scipy.ndimage import map_coordinates,zoom,gaussian_filter
S='/tmp/claude-0/s/286183541315/scratchpad/';sys.path.insert(0,S+'b3d')
from times import T
N=224
def field(seed,p,lo=0):
    f=S+f'win/f{seed}.npy'
    if os.path.exists(f):return np.load(f)
    r=np.random.default_rng(seed);k=np.fft.fftfreq(N)*N;kx,ky,kz=np.meshgrid(k,k,np.fft.rfftfreq(N)*N,indexing='ij');q=np.sqrt(kx**2+ky**2+kz**2);q[0,0,0]=1
    a=np.fft.rfftn(r.normal(size=(N,N,N)))*q**(-p/2)*(q>lo);a[0,0,0]=0;v=np.fft.irfftn(a,s=(N,N,N));v=(v-v.mean())/v.std();np.save(f,v.astype(np.float32));return v.astype(np.float32)
A=field(5,3.5,1.5);B=field(9,3.1,2)
def samp(F,x,y,z,L):
    return map_coordinates(F,[(x/L*N).ravel(),(y/L*N).ravel(),(z/L*N).ravel()],order=1,mode='grid-wrap').reshape(x.shape)
Z0,Z1=1500.,3300.
def dens(x,y,z,cover,detail=True):
    h=np.clip((z-Z0)/(Z1-Z0),0,1);prof=np.minimum(h/.10,1)*np.clip((1-h)/.75,0,1)**.7
    c=samp(A,x,y,z*1.5,15000.)
    d=c*.62+cover-(1-prof)*1.25
    if detail:d=d+samp(B,x,y,z,2600.)*.15
    return np.clip(d*1.5,0,1)
SUN={'night':(.030,.034,.05)}
def make(i,w=1100,h=900,steps=44):
    name,el,az,_=T[i];sky=np.load(S+f'win/clear-{i:02d}.npy')      # rows from -90 to 90, centre column looks along +y
    az0,az1,el0,el1=-38,38,-3,54
    AZ,EL=np.meshgrid(np.radians(np.linspace(az0,az1,w)),np.radians(np.linspace(el0,el1,h)))
    H,W=sky.shape[:2]
    col=np.stack([map_coordinates(sky[...,c],[(np.degrees(EL)+90)/180*H-.5,(np.degrees(AZ)+180)/360*W-.5],order=1) for c in range(3)],-1)
    D=np.stack([np.sin(AZ)*np.cos(EL),np.cos(AZ)*np.cos(EL),np.sin(EL)],-1);up=np.maximum(D[...,2],.035)
    e,a=math.radians(max(el,-1.2)),math.radians(az);s=np.array([math.sin(a)*math.cos(e),math.cos(a)*math.cos(e),math.sin(e)])
    mu=(D*s).sum(-1)
    # what reaches the clouds from the sun, and from the sky above
    amb=sky[430:640,360:1080].mean((0,1));hor=sky[362:384,600:840].mean((0,1))
    air=1/max(math.sin(math.radians(max(el,.0)))+.045,.045);tau=np.array([.055,.12,.27]);sunc=np.exp(-tau*air)*np.array([1,.97,.92])*120
    if el<0:sunc=sunc*np.exp(el*1.15)*np.array([1,.72,.62])
    if name in('night','night+'):sunc=np.array([.010,.013,.02]);amb=amb+np.array([.0016,.0014,.0016])*1.0
    # twilight: less of the model's pure blue, and the band of rose and amber where the sun is
    if el<0 and name not in('night','night+'):
        for q in(sky,col):
            m=q.mean(-1,keepdims=True);q[...]=m+(q-m)*.62
        k=np.exp(-np.maximum(np.degrees(EL),0)/7.5)*(.30+.70*np.exp(-((np.degrees(AZ)-az*.62)/30)**2));base=col[(np.degrees(EL)>0)&(np.degrees(EL)<4)].mean()
        r=min(1,(-el)/9);warm=np.array([1.25,.50,.20])*(1-r)+np.array([1.0,.42,.30])*r;col=col+k[...,None]*warm*base*(1.0 if el>-6 else .85)
        amb=amb.mean()*.45+amb*.55
    # soft glow of the sun in the haze
    g=lambda k:(1-k*k)/(1+k*k-2*k*mu)**1.5/(4*math.pi)
    if name not in('night','night+'):col=col+sunc*(g(.86)[...,None]*.030+g(.97)[...,None]*.0035)
    ph=.62*g(.55)+.38*g(-.22)+.05*g(.93)
    cover=-.20;off=np.array([i*190.,i*75.])
    t0,t1=Z0/up,np.minimum(Z1/up,Z0/up+16000);dt=(t1-t0)/steps
    Tr=np.ones((h,w),np.float32);L=np.zeros((h,w,3),np.float32);dist=np.zeros((h,w),np.float32);rng=np.random.default_rng(i);j=rng.random((h,w)).astype(np.float32)
    sg=.0062
    for n in range(steps):
        t=t0+(n+j)*dt;x,y,z=D[...,0]*t+off[0],D[...,1]*t+off[1],up*t
        d=dens(x,y,z,cover);on=(d>.004)&(Tr>.01)
        if not on.any():continue
        xo,yo,zo,do=x[on],y[on],z[on],d[on];od=np.zeros_like(xo)
        st=70.
        for q in range(5):
            r=st*(1.9**q);qx,qy,qz=xo+s[0]*r,yo+s[1]*r,zo+s[2]*r;ins=(qz<Z1)&(qz>Z0);od+=np.where(ins,dens(qx,qy,qz,cover,q<2),0)*r*.95
        o=od*sg;lt=np.exp(-o)*.75+np.exp(-o*.22)*.25*.8;pw=1-np.exp(-do*sg*320*2)*.55
        hh=np.clip((zo-Z0)/(Z1-Z0),0,1);ab=np.exp(-dens(xo,yo,zo+260,cover,False)*1.3)*(.45+.55*hh)
        e_=(lt*pw*ph[on]*5.2)[:,None]*sunc+(ab*1.05)[:,None]*amb*2.0+hor*.10*(1-hh)[:,None]
        a_=1-np.exp(-do*sg*dt[on]);T0=Tr[on];L[on]+=(T0*a_)[:,None]*e_;dist[on]+=T0*a_*t[on];Tr[on]=T0*(1-a_)
    al=1-Tr;md=np.where(al>1e-3,dist/np.maximum(al,1e-3),0);hz=(1-np.exp(-md/26000.))[...,None]
    # distance fades clouds back into the sky
    fade=np.clip((np.degrees(EL)-1)/6,0,1)[...,None]
    c=L*(1-hz)+col*al[...,None]*hz;out=col*(1-al[...,None]*fade)+c*fade
    out=np.stack([gaussian_filter(out[...,c],.7) for c in range(3)],-1)
    # into the full round, at 1/14 of a degree in the part that is seen
    BW,BH=5040,2520;full=np.stack([zoom(np.pad(sky[...,c],((0,0),(1,1)),mode='wrap'),(BH/H,BW/W),order=1)[:, int(BW/W):int(BW/W)+BW] for c in range(3)],-1).astype(np.float32)
    xs=np.arange(int((az0+180)/360*BW)+1,int((az1+180)/360*BW)-1);ys=np.arange(int((el0+90)/180*BH)+1,int((el1+90)/180*BH)-1)
    gx=((xs+.5)/BW*360-180-az0)/(az1-az0)*(w-1);gy=((ys+.5)/BH*180-90-el0)/(el1-el0)*(h-1);GY,GX=np.meshgrid(gy,gx,indexing='ij')
    edge=np.minimum(np.minimum(GX/60,(w-1-GX)/60),np.minimum(1,(h-1-GY)/60)).clip(0,1)[...,None]
    pt=np.stack([map_coordinates(out[...,c],[GY,GX],order=1) for c in range(3)],-1);sl=np.s_[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1];full[sl]=full[sl]*(1-edge)+pt*edge
    full[:int(BH*.5)]=full[int(BH*.5)]*.35
    np.save(S+f'win/sky-{i:02d}.npy',full.astype(np.float16));return out
def tone(c,ex):
    c=c*ex;c=c/(1+c);return (np.clip(c,0,1)**(1/2.2)*255).astype(np.uint8)
if __name__=='__main__':
    from PIL import Image
    for i in [int(a) for a in sys.argv[1].split(',')]:
        o=make(i);ex=.55/np.percentile(o.mean(-1),60);Image.fromarray(tone(o[::-1],ex)).save(S+f'win/p-{i:02d}.png');print(i,T[i][0],float(ex),flush=True)
