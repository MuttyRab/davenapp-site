# how much the picture changes along the path -> times p for each of n pictures, so that equal scrolling brings about equally much
import numpy as np,json
from PIL import Image
L=lambda f:np.asarray(Image.open(f).convert('RGB').resize((64,36) if 'desk' in f else (40,60),Image.BOX)).astype(float)
P=np.arange(0,145,4)/144;D=[]
for f in('desk','port'):
    I=[L(f'mv/{f}-{i:03d}.png') for i in range(0,145,4)];d=np.array([np.abs(a-b).mean() for a,b in zip(I,I[1:])]);print(f,' '.join('%.1f'%v for v in d));D.append(d/d.sum())
d=sum(D)/2
for mix in(.75,):
    w=mix*d+(1-mix)/len(d);w=np.convolve(np.r_[w[0],w[0],w,w[-1],w[-1]],[.1,.2,.4,.2,.1],'valid');C=np.r_[0,np.cumsum(w)];C/=C[-1]
    u=np.linspace(0,1,13);p=np.interp(u,C,P);print('table',[round(float(x),4) for x in p]);v=np.interp(np.interp(np.linspace(0,1,37),u,p),P,np.r_[0,np.cumsum(d)]);print('share per step x1000',' '.join('%d'%(x*1000) for x in np.diff(v)))
