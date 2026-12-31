# the movement of Kedusha while its light changes: taken from the same pictures in full light, not from the half-lit ones
import sys,numpy as np,cv2,os;sys.path[:0]=['tools','v/tmp']
from flow import field,load
src=open('tools/roll.py').read();import re
G9=re.search(r"G9=([^\n;]+)",src);print(G9.group(0));S='/tmp/claude-0/s/286183541315/scratchpad/';G9=eval(G9.group(1))
for f in sys.argv[1:]:
    name='kedusha-'+f;h,g=load(name);W,H=h['w'],h['h'];F=np.load(f'v/tmp/oldflow/{name}.npy');n,gh,gw,_=F.shape;P={}
    def pic(i):
        a=cv2.imread(G9+f'ked2/{f}-s-{i:03d}.png',cv2.IMREAD_UNCHANGED)[...,2::-1].astype(np.float32)
        if a.max()>300:a/=257
        s=W/a.shape[1];a=cv2.resize(a,(W,round(a.shape[0]*s)),interpolation=cv2.INTER_AREA);y=a.shape[0];return np.clip(a[:H]*1.6,0,255).astype(np.uint8)
    have=[i for i in range(36,67) if os.path.exists(G9+f'ked2/{f}-s-{i:03d}.png')];print(f,W,H,'full pictures',len(have))
    for i in range(36,66):F[i]=field(pic(i),pic(i+1),gw,gh).astype(np.float32)/W
    np.save(f'flow/{name}.npy',F)
