import sys;args=sys.argv[1:];sys.argv=['x'];exec(open('/tmp/claude-0/s/286183541315/scratchpad/feel/src.py').read().split('for n in sys.argv')[0])
T=[];c={}
for a in args:
    n,i=a.split(':');i=int(i)
    if n not in c:c[n]=(pics(n),flow(n))
    (h,P),(F,s)=c[n];W,H=640,int(640*h['h']/h['w']);gy,gx=np.mgrid[0:H,0:W].astype(np.float32);A0,B0=[cv2.resize(dec(P[k]),(W,H),interpolation=3) for k in(i,i+1)];f=F[i].astype(np.float32);v=cv2.resize(np.dstack([f[0],f[1]]),(W,H)).astype(np.float32)*W
    A=cv2.remap(A0,gx-v[...,0]*.5,gy-v[...,1]*.5,1,borderMode=1);C=cv2.remap(B0,gx+v[...,0]*.5,gy+v[...,1]*.5,1,borderMode=1);e=cv2.blur(np.abs(A-C).mean(2),(5,5));M=(A+C)/2;M=M.clip(0,255).astype(np.uint8).copy();cv2.putText(M,a,(6,20),0,.6,(255,255,0),2);E=np.dstack([np.clip(e*4,0,255)]*3);T.append(cv2.resize(np.vstack([M,E]).astype(np.float32),(560,640)))
print(F.shape);k=4;T+= [np.zeros_like(T[0])]*(-len(T)%k);Image.fromarray(np.vstack([np.hstack(T[r:r+k]) for r in range(0,len(T),k)]).clip(0,255).astype(np.uint8)).save('gmap.png')
