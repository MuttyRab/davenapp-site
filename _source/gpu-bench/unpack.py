# skies/*.xz -> win/sky-NN.npy, bit for bit (checked)
import lzma,json,glob,os,hashlib,numpy as np
H=os.path.dirname(os.path.abspath(__file__));os.makedirs(H+'/win',exist_ok=True);sums=json.load(open(H+'/skies/sums.json'))
for p in sorted(glob.glob(H+'/skies/sky-*.xz')):
    n=os.path.basename(p)[4:6];o=f'{H}/win/sky-{n}.npy'
    if os.path.exists(o):continue
    b=np.frombuffer(lzma.decompress(open(p,'rb').read()),np.uint8);k=b.size//2;d=(b[:k].astype(np.uint16)<<8|b[k:]).reshape(3,2520,5040);a=np.cumsum(d,axis=2,dtype=np.uint16).transpose(1,2,0).copy().view(np.float16)
    assert hashlib.sha256(a.tobytes()).hexdigest()==sums[n],p;np.save(o,a);print('sky',n,'ok')
