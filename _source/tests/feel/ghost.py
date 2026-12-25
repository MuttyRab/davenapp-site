# ghost.py film... : for every pair of neighbours, do the two halves of the picture between them agree? Where they do not, a double image is seen. (0-255, blurred 9x9, the worst hundredth of the picture)
import sys;args=sys.argv[1:];sys.argv=['x'];exec(open('/tmp/claude-0/s/286183541315/scratchpad/feel/src.py').read().split('for n in sys.argv')[0]);cv2.setNumThreads(1)
for n in args:
    h,P=pics(n);F,s=flow(n);W,H=h['w'],h['h'];w,hh=W//2,H//2;gy,gx=np.mgrid[0:hh,0:w].astype(np.float32);D=[];prev=cv2.resize(dec(P[0]),(w,hh),interpolation=3)
    for i in range(h['n']-1):
        b=cv2.resize(dec(P[i+1]),(w,hh),interpolation=3);f=F[i].astype(np.float32);v=cv2.resize(np.dstack([f[0],f[1]]),(w,hh)).astype(np.float32)*w
        A=cv2.remap(prev,gx-v[...,0]*.5,gy-v[...,1]*.5,1,borderMode=1);C=cv2.remap(b,gx+v[...,0]*.5,gy+v[...,1]*.5,1,borderMode=1);e=cv2.blur(np.abs(A-C).mean(2),(5,5));D.append(float(np.percentile(e,99)));prev=b
    D=np.array(D);bad=np.where(D>22)[0].tolist();runs=[]
    for i in bad:
        if runs and i-runs[-1][1]<=1:runs[-1][1]=i
        else:runs.append([i,i])
    print(f"{n:14s} n={h['n']} median {np.median(D):.1f} over 22: {len(bad)} at {runs} worst {D.max():.0f}@{D.argmax()}",flush=True)
