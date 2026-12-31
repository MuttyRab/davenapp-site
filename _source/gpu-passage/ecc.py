import re;src=open('/tmp/claude-0/s/286183541315/scratchpad/v/tmp/seam2.py').read().split('out=[]')[0];exec(src)
for f,z in(('port','port'),('desk','desk')):
    a,h=pic('w22/assets/roll/days-'+z,209);p=np.asarray(Image.open(S+f'pas/real/{f}-000.png').convert('RGB'));H,W=p.shape[:2]
    g=lambda q:cv2.GaussianBlur(cv2.cvtColor(q,cv2.COLOR_RGB2GRAY).astype(np.float32)/255,(0,0),1);A,P=g(a),g(p);c=np.array(h['c'][-1]).reshape(4,2)*[W,H]
    m=np.full((H,W),255,np.uint8);cv2.fillPoly(m,[np.int32(c)],0);m=cv2.erode(m,np.ones((3,3)));fl=json.load(open(S+f'bp/passage/{f}-000.json'))['fl']
    for X,Y,hh,_ in fl:cv2.rectangle(m,(int(X*W-hh*H*.5),int(Y*H-hh*H*1.7)),(int(X*W+hh*H*.5),int(Y*H+2)),0,-1)
    M=np.float32([[1,0,0],[0,1,0]]);cc,M=cv2.findTransformECC(A,P,M,cv2.MOTION_AFFINE,(3,400,1e-7),m,5);w=cv2.warpAffine(p,M,(W,H),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP)
    k=m>0;print(f,cc,M.tolist(),'before',np.abs(a.astype(int)-p).mean(2)[k].mean(),'after',np.abs(a.astype(int)-w).mean(2)[k].mean())
    if f=='port':
        d=np.clip(np.abs(a.astype(int)-w).mean(2)*3,0,255).astype(np.uint8);d[~k]=0;Image.fromarray(d).save(S+'v/tmp/y/x.png')
