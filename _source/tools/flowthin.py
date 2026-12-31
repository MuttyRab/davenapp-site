# thins a movement field to a smaller grid, letting the edges and the lettering decide, so the companion stays light. used by flowpack.py
import sys,numpy as np,cv2;S='/tmp/claude-0/s/286183541315/scratchpad/';sys.path[:0]=[S+'v/tmp']
def thin(name,r=2.0):
    from disp import load
    F=np.load(S+f'flow/{name}.npy');h,g=load(name);n,gh,gw,_=F.shape;w,H=round(gw/r),round(gh/r);T=[]
    def tex(i):
        a=cv2.cvtColor(cv2.resize(g(i),(gw*8,gh*8),interpolation=cv2.INTER_AREA),cv2.COLOR_RGB2GRAY).astype(np.float32);e=cv2.GaussianBlur(cv2.Sobel(a,cv2.CV_32F,1,0)**2+cv2.Sobel(a,cv2.CV_32F,0,1)**2,(0,0),2);return cv2.resize(e,(gw,gh),interpolation=cv2.INTER_AREA)
    T=[tex(i) for i in range(n+1)];o=np.empty((n,H,w,2),np.float32)
    for i in range(n):
        c=T[i]+T[i+1]+4.0;num=np.dstack([cv2.GaussianBlur(F[i,...,k]*c,(0,0),.42*r) for k in(0,1)]);den=cv2.GaussianBlur(c,(0,0),.42*r)
        wide=np.dstack([cv2.GaussianBlur(F[i,...,k]*c,(0,0),2.2*r) for k in(0,1)])/cv2.GaussianBlur(c,(0,0),2.2*r)[...,None]
        a=np.clip(den/(np.median(den)*1.2),0,1)[...,None];v=num/den[...,None]*a+wide*(1-a);o[i]=cv2.resize(v,(w,H),interpolation=cv2.INTER_LINEAR) if r<2 else cv2.resize(v,(w,H),interpolation=cv2.INTER_AREA)
    return o

def places(name):
    """where the glass stands in every picture, from the render itself: n x 4 corners, in widths and heights. None if the scene has none that moves"""
    import re,json,os
    k,f=name.split('-')
    G=S+'gpu/r9/got/full/';get=lambda q:(lambda o:o['c'] if isinstance(o,dict) else o)(json.load(open(q)))
    if k=='compass':return json.load(open(S+f'cmp/corners-{f}.json'))[::int(__import__('os').environ.get('STEP','1'))]
    if k=='friday':return [get(G+f'fri/{f}-{i:03d}.json') for i in range(121)]
    if k=='window':return [get(G+f'sill/{f}-{i:03d}.json') for i in range(109)]
    if k=='kedusha':
        y=1100/940 if f=='port' else 1
        return [[[a,b*y] for a,b in get(G+f'ked2/{f}-{"a" if i<67 else "s"}-{i:03d}.json')] for i in range(96)]
    if k=='shelf' and os.path.exists(S+f'rollib/corners-{f}.json'):return [[c[z:z+2] for z in(0,2,4,6)] for c in json.load(open(S+f'rollib/corners-{f}.json'))]
    if k=='shelf' and f=='port':return [get(G+f'shelf/port-{i:03d}.json') for i in range(109)]
    if k=='shelf':
        from PIL import Image
        w,h=Image.open(S+'track5/000.png').size;y=h/w*1200/674
        return [[[a,b*y] for a,b in get(S+f'track5/{i:03d}.json')] for i in range(133)]
    if k!='days':return None
    src=open(S+'tools/roll.py').read();cine=open(S+'tools/cine.py').read();DAY=252;ns={'np':np}
    exec(re.search(r'def even_by.*?(?=\ndef )',src,re.S).group(0),ns);exec(re.search(r'def pch.*?(?=\ndef )',src+'\n'+cine,re.S).group(0),ns)
    a,b=19,2*DAY+156;path=ns['pch']([0,20,56,80,158,184,200,251],[0,7,33,41,50,69,83,132]);pos=np.array([path(m%DAY)+132*(m//DAY) for m in range(a,b+1)]);w=np.diff(pos)/(pos[-1]-pos[0])*.62+.38/(b-a)
    return [json.load(open(S+f'gpu/dates/full/dates/{f}-{(a+i)%756:03d}.json'))['c'] for i in ns['even_by'](w,210)]
def glass(name,o):
    """inside the phone nothing has to be guessed: the glass is flat, and its corners are known"""
    P=places(name)
    if P is None:return o
    n,h,w,_=o.shape;from disp import load;q,_=load(name);W,H=q['w'],q['h'];T=np.float32([[0,0],[1,0],[1,1],[0,1]]);gx,gy=np.meshgrid((np.arange(w)+.5)/w*W,(np.arange(h)+.5)/h*H);X=np.stack([gx.ravel(),gy.ravel()],1).astype(np.float32)[None]
    for i in range(n):
        a,b=np.float32(P[i])*[W,H],np.float32(P[i+1])*[W,H];a,b=a.astype(np.float32),b.astype(np.float32);m=(a+b)/2
        uv=cv2.perspectiveTransform(X,cv2.getPerspectiveTransform(m,T));A=cv2.perspectiveTransform(uv,cv2.getPerspectiveTransform(T,a))[0];B=cv2.perspectiveTransform(uv,cv2.getPerspectiveTransform(T,b))[0]
        u=uv[0];inn=(u[:,0]>-.07)&(u[:,0]<1.07)&(u[:,1]>-.035)&(u[:,1]<1.035);f=((B-A)/W).reshape(h,w,2);k=inn.reshape(h,w)
        o[i][k]=f[k]
    return o
