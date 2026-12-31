src=open('/tmp/claude-0/s/286183541315/scratchpad/v/tmp/seam2.py').read().split('out=[]')[0];exec(src)
import sys as _s
F=_s.argv[1]
a,h=pic('w22/assets/roll/kedusha-'+F,0);p=np.asarray(Image.open(S+f'pas/real/{F}-048.png').convert('RGB'));j=json.load(open(S+f'pas/real/{F}-048.json'));H,W=p.shape[:2];x,y,w,hh=j['ked']
p=cv2.warpAffine(p,np.float32([[a.shape[1]/(w*W),0,-x*a.shape[1]/w],[0,a.shape[0]/(hh*H),-y*a.shape[0]/hh]]),a.shape[1::-1],flags=cv2.INTER_CUBIC)
g=lambda q:cv2.GaussianBlur(cv2.cvtColor(q,cv2.COLOR_RGB2GRAY).astype(np.float32)/255,(0,0),1);d=np.abs(a.astype(int)-p).mean(2)
print('mean',d.mean(),'p99',np.percentile(d,99),'signed',(p.astype(int)-a).mean((0,1)),'shift',cv2.phaseCorrelate(g(a),g(p)))
M=np.float32([[1,0,0],[0,1,0]]);cc,M=cv2.findTransformECC(g(a),g(p),M,cv2.MOTION_AFFINE,(3,300,1e-7),None,5);print(cc,M.tolist())
Image.fromarray(np.hstack([a,p,np.dstack([np.clip(d*3,0,255).astype(np.uint8)]*3)])).save(S+'v/tmp/y/x.png')
