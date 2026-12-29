# paper.py <days|kedusha> <desk|port> : the pictures in which the page on the phone empties to its paper and the next stands on it, put into the packed films in ROLLS; every other picture stays byte for byte.
# days: from gpu-passage/put.py (folder pas/dark). kedusha: from the scene's own pictures, as roll.py makes them.
import sys,os,zlib;WHAT,F=sys.argv[1:3];S='/tmp/claude-0/s/286183541315/scratchpad/';R=os.environ['ROLLS']
src=open(S+'tools/roll.py').read().split("\nfor n in('friday'")[0]
s="return np.clip(ns['onto'](a*(1-mk*.85),(pages[0]*(1-k)+pages[1]*k)*.94,c),0,1)";assert s in src
src=src.replace(s,"dark=a*(1-mk*.85);return np.clip(dark+ns['onto'](dark,shown(pages[int(k)],LIT[0],(580,186)[int(k)])*.94,c)-dark,0,1)")
def shown(p,v,top):                                                                       # the page empties to its paper under the clock, and the next stands on it
    if v>=1:return p
    h=p.shape[0];q=p.copy();a=round(h*top/2622);w=np.linspace(np.float32([250,247,238]),np.float32([244,239,230]),h)[:,None,:].astype(np.float32)/255;q[a:]=q[a:]*v+w[a:]*(1-v);return q
sys.argv=['roll',F]+(['mini','port'] if F=='port' else []);exec(src);cv2.setNumThreads(2)
soft=lambda q:(lambda q:q*q*(3-2*q))(float(np.clip(q,0,1)));LIT=[1.];JOB={}
if WHAT=='kedusha':
    G=KG(F);T=TURN[F]+.5
    for i in range(TURN[F]-5,TURN[F]+7):LIT[0]=soft((abs(i-T)-1)/4.5);JOB[i]=G(i)
else:
    for i in range(1,49):JOB[209+i]=np.asarray(Image.open(S+f'pas34/out/{F}-{i:03d}.png').convert('RGB'),np.float32)/255
for z in(('desk',) if F=='desk' else('port','mini')):
    p=R+f'{WHAT}-{z}';b=open(p+'.roll','rb').read();l=struct.unpack('>I',b[:4])[0];h=json.loads(b[4:4+l]);b=b[4+l:]+open(p+'.more','rb').read();P={};o=0
    for i,n in zip(h['order'],h['size']):P[i]=b[o:o+n];o+=n
    assert o==len(b)
    for i,a in JOB.items():
        P[i],w,hh=avif(a,Q[z][0],W[z],Q[z][1]);assert (w,hh)==(h['w'],h['h']),(w,hh,h['w'],h['h'])
        if WHAT=='kedusha' and z!='mini':Image.open(io.BytesIO(P[i])).convert('RGB').save(S+f'v/tmp/kd-{z}-{i:02d}.png')
    h['size']=[len(P[i]) for i in h['order']];hd=json.dumps(h,separators=(',',':')).encode();k=h['half']
    for e,t in(('.roll',struct.pack('>I',len(hd))+hd+b''.join(P[i] for i in h['order'][:k])),('.more',b''.join(P[i] for i in h['order'][k:]))):open(p+e+'.t','wb').write(t);os.replace(p+e+'.t',p+e)
    if WHAT=='days':                                                                     # the movement between the pictures: no edge goes over the glass any more
        a=zlib.decompress(open(p+'.flow','rb').read());l=struct.unpack('>I',a[:4])[0];h=json.loads(a[4:4+l])
        for i in range(231,238):h['k'].pop(str(i),None)
        hd=json.dumps(h,separators=(',',':')).encode();open(p+'.flow.t','wb').write(zlib.compress(len(hd).to_bytes(4,'big')+hd+a[4+l:],9));os.replace(p+'.flow.t',p+'.flow')
    print(WHAT,z,sorted(JOB),flush=True)
