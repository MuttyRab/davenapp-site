# push.py <days|kedusha> <desk|port> : the pictures in which one page on the phone goes out to the side and the next comes in beside it, put into the packed films in ROLLS; every other picture stays byte for byte. (Before: paper.py.)
# days: from gpu-passage/put.py (folder pas35/out). kedusha: from the scene's own pictures, as roll.py makes them.
import sys,os,zlib;WHAT,F=sys.argv[1:3];S='/tmp/claude-0/s/286183541315/scratchpad/';R=os.environ['ROLLS']
src=open(S+'tools/roll.py').read().split("\nfor n in('friday'")[0]
s="return np.clip(ns['onto'](a*(1-mk*.85),(pages[0]*(1-k)+pages[1]*k)*.94,c),0,1)";assert s in src
src=src.replace(s,"dark=a*(1-mk*.85);return np.clip(dark+ns['onto'](dark,shown(pages,LIT[0])*.94,c)-dark,0,1)")
ISLE=(.0100,.0590,.330,.670)                                                                  # the camera in the glass stays where it is while the pages go by under it
def bare(p):
    h,w=p.shape[:2];y0,y1,x0,x1=[int(v*k) for v,k in zip(ISLE,(h,h,w,w))];r=p.copy();r[y0:y1,x0:x1]=np.linspace(p[y0:y1,x0-3:x0].mean(1),p[y0:y1,x1:x1+3].mean(1),x1-x0,axis=1);return r
def shown(P,q):
    if q<=0:return P[0]
    if q>=1:return P[1]
    h,w=P[0].shape[:2];b=P[1] if P[1].shape==P[0].shape else cv2.resize(P[1],(w,h),interpolation=cv2.INTER_AREA);x=int(round(q*w));r=np.concatenate([bare(P[0])[:,x:],bare(b)[:,:x]],1).copy();e=w-x;n=min(e,round(w*.03));r[:,e-n:e]*=np.linspace(1,.86,n,dtype=np.float32)[None,:,None] if n>1 else 1;y0,y1,x0,x1=[int(v*k) for v,k in zip(ISLE,(h,h,w,w))];c=P[0][y0:y1,x0:x1];m=np.clip((.75-c.mean(2,keepdims=True))/.5,0,1);r[y0:y1,x0:x1]=r[y0:y1,x0:x1]*(1-m)+c*m;return r
sys.argv=['roll',F]+(['mini','port'] if F=='port' else []);exec(src);cv2.setNumThreads(2)
soft=lambda q:(lambda q:q*q*(3-2*q))(float(np.clip(q,0,1)));LIT=[1.];JOB={}
if WHAT=='kedusha':
    G=KG(F);A0=TURN[F]-5;SH=lambda i:soft((i-A0)/11)
    for i in range(96):LIT[0]=SH(i);JOB[i]=G(i);i or Image.fromarray((np.clip(JOB[0],0,1)*255+.5).astype(np.uint8)).save(S+f"v/tmp/kend-{F}.png")
else:
    A0=229;SH=lambda i:soft((i-A0)/11)
    for i in range(18,49):JOB[209+i]=np.asarray(Image.open(S+f'pas39/{F}-{i:03d}.png').convert('RGB'),np.float32)/255
for z in(('desk',) if F=='desk' else('port','mini')):
    p=R+f'{WHAT}-{z}';b=open(p+'.roll','rb').read();l=struct.unpack('>I',b[:4])[0];h=json.loads(b[4:4+l]);b=b[4+l:]+open(p+'.more','rb').read();P={};o=0
    for i,n in zip(h['order'],h['size']):P[i]=b[o:o+n];o+=n
    assert o==len(b)
    for i,a in JOB.items():
        P[i],w,hh=avif(a,Q[z][0],W[z],Q[z][1]);assert (w,hh)==(h['w'],h['h']),(w,hh,h['w'],h['h'])
        if WHAT=='kedusha' and z!='mini' and i%12==0:Image.open(io.BytesIO(P[i])).convert('RGB').save(S+f'v/tmp/kd-{z}-{i:02d}.png')
    h['size']=[len(P[i]) for i in h['order']];hd=json.dumps(h,separators=(',',':')).encode();k=h['half']
    for e,t in(('.roll',struct.pack('>I',len(hd))+hd+b''.join(P[i] for i in h['order'][:k])),('.more',b''.join(P[i] for i in h['order'][k:]))):open(p+e+'.t','wb').write(t);os.replace(p+e+'.t',p+e)
    a=zlib.decompress(open(p+'.flow','rb').read());l=struct.unpack('>I',a[:4])[0];h=json.loads(a[4:4+l]);h.setdefault('k',{})       # on the glass the sheet goes on by so much of its width from this picture to the next
    for i in range(A0,A0+11):h['k'][str(i)]=[4,round(SH(i+1)-SH(i),4)]
    hd=json.dumps(h,separators=(',',':')).encode();open(p+'.flow.t','wb').write(zlib.compress(len(hd).to_bytes(4,'big')+hd+a[4+l:],9));os.replace(p+'.flow.t',p+'.flow')
    print(WHAT,z,sorted(JOB),flush=True)
