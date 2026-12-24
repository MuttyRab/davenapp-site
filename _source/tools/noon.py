# the low sun of a winter day: the middle of the day in the sill scene is given its warmth, before the app's own screen is laid in
import numpy as np
def noon(a,i):
    s=lambda x:np.clip(x,0,1)**2*(3-2*np.clip(x,0,1))
    k=float(s((i-28)/12)*s((96-i)/24))
    if k<=0:return a
    y=(a*np.array([.3,.59,.11],np.float32)).sum(2,keepdims=True)
    warm=np.where(y<.5,y*2,1+(y-.5)*2)                                             # 0..2: shade, middle, light
    lo=np.array([1.05,.975,.89],np.float32);mid=np.array([1.10,.965,.81],np.float32);hi=np.array([1.03,.962,.862],np.float32)
    g=np.where(warm<1,lo+(mid-lo)*warm,mid+(hi-mid)*(warm-1));b=a*g
    b=b+(b-b.mean(2,keepdims=True))*.03;b=np.clip(b,0,1);b=b*b*(3-2*b)*.14+b*.86   # and a little more depth
    return np.clip(a*(1-k)+b*k,0,1).astype(np.float32)
