import os;os.chdir(os.path.dirname(os.path.abspath(__file__)))
# the stone: height and colour for the paving (1.6 m square) and for the Wall's courses. Everything is made here, nothing is a photograph
import numpy as np
from PIL import Image,ImageFilter
rng=np.random.default_rng(5)
def fbm(n,beta,seed,lo=1,hi=1e9):
    r=np.random.default_rng(seed);f=np.fft.rfft2(r.standard_normal((n,n)));ky=np.fft.fftfreq(n)*n;kx=np.fft.rfftfreq(n)*n;k=np.hypot(*np.meshgrid(ky,kx,indexing='ij'));k[0,0]=1
    a=k**(-beta/2)*(k>=lo)*(k<=hi);x=np.fft.irfft2(f*a,s=(n,n));return ((x-x.mean())/x.std()).astype('f4')
def ss(a,b,x):t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
N=4096;W=1600. # mm
px=W/N;y,x=np.mgrid[0:N,0:N].astype('f4')*px
wob=fbm(N,3.2,1)*3.5;wob2=fbm(N,3.2,2)*3.5;X=(x+wob)%W;Y=(y+wob2)%W
rows=[0,310,560,900,1190,1600];d=np.full((N,N),1e9,'f4');idx=np.zeros((N,N),'i4');k=0
cuts=[[180,640,1130],[0,420,980,1310],[260,760,1240],[90,520,900,1400],[330,840,1290]]
for r in range(5):
    m=(Y>=rows[r])&(Y<rows[r+1]);dy=np.minimum(Y-rows[r],rows[r+1]-Y);c=cuts[r]
    for i in range(len(c)):
        a,b=c[i],c[(i+1)%len(c)];w=(b-a)%W;u=(X-a)%W;q=m&(u<w);k+=1
        # rounded corners
        e=np.minimum(u,w-u);ro=26;ex=np.maximum(ro-e,0);ey=np.maximum(ro-dy,0);dd=np.where((ex>0)&(ey>0),ro-np.hypot(ex,ey),np.minimum(e,dy));d=np.where(q,dd,d);idx=np.where(q,k,idx)
big=fbm(N,3.4,3);mid=fbm(N,2.4,4,lo=12);fine=fbm(N,1.5,5,lo=90);pitn=fbm(N,2.0,6,lo=60,hi=700);pitw=fbm(N,3.0,7)
pit=ss(2.3,3.1,pitn*.75+pitw*.9)*.8;chip=ss(0,1,fbm(N,2.2,8,lo=30)-1.0)*ss(34,4,d)
tone=np.random.default_rng(3).uniform(-1,1,k+2)[idx]
H=ss(2,13,d)*7.5+ss(10,60,d)*1.6+big*.7+mid*.24+fine*.035-pit*1.7-chip*3.2+tone*.9  # mm
np.save('pave.npy',H.astype('f4'));lo,hi=H.min(),H.max();print('pave',lo,hi)
Image.fromarray(((H-lo)/(hi-lo)*65535).astype('u2')).save('pave-h.png')
def col(v,a,b):return a+(b-a)*v[...,None]
v=np.clip(.5+big*.13+mid*.10+tone*.16,0,1);C=col(v,np.array([.50,.41,.30]),np.array([.86,.77,.62]))
rust=ss(.6,2.2,fbm(N,3,9)+mid*.4)[...,None];C=C*(1-rust*.45)+np.array([.62,.42,.24])*rust*.45
C*=(1-pit*.30)[...,None];C*=(.30+.70*ss(1,16,d))[...,None];C*=(1+fine*.035)[...,None]
Image.fromarray((np.clip(C,0,1)**(1/1.0)*255).astype('u1')).save('pave-c.png')
R=np.clip(.52-ss(8,110,d)*.17-big*.05+pit*.4+mid*.045+fine*.03,.22,.95);Image.fromarray((R*255).astype('u1')).save('pave-r.png')
# one tile of dressed face for the Wall, worked with a claw chisel
n=2048;b=fbm(n,3.1,21);m=fbm(n,2.3,22,lo=10);f=fbm(n,1.6,23,lo=70);er=ss(1.5,2.7,fbm(n,2.4,24,lo=16)+b*.5);h=b*.35+m*.35+f*.08-er*1.1
np.save('wall.npy',h.astype('f4'));Image.fromarray(((h-h.min())/(h.max()-h.min())*65535).astype('u2')).save('wall-h.png')
v=np.clip(.55+b*.15+m*.12,0,1);C=col(v,np.array([.55,.45,.32]),np.array([.90,.81,.66]));C*=(1-er*.2)[...,None];Image.fromarray((np.clip(C,0,1)*255).astype('u1')).save('wall-c.png')
