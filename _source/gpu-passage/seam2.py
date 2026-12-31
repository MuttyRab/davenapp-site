import json,struct,io,sys,numpy as np,cv2
from PIL import Image
S='/tmp/claude-0/s/286183541315/scratchpad/'
def pic(n,k):
    b=open(S+n+'.roll','rb').read();l=struct.unpack('>I',b[:4])[0];h=json.loads(b[4:4+l]);b=b[4+l:]+open(S+n+'.more','rb').read();o=0
    for i,z in zip(h['order'],h['size']):
        if i==k%h['n']:return np.asarray(Image.open(io.BytesIO(b[o:o+z])).convert('RGB')),h
        o+=z
out=[]
for n,q,k in(('w22/assets/roll/kedusha-desk','desk-048',0),('w22/assets/roll/days-port','port-000',209)):
    a,h=pic(n,k);p=np.asarray(Image.open(S+'pas/real/'+q+'.png').convert('RGB'));j=json.load(open(S+'pas/real/'+q+'.json'));H,W=p.shape[:2]
    if q=='desk-048':
        x,y,w,hh=j['ked'];p=cv2.warpAffine(p,np.float32([[a.shape[1]/(w*W),0,-x*a.shape[1]/w],[0,a.shape[0]/(hh*H),-y*a.shape[0]/hh]]),a.shape[1::-1],flags=cv2.INTER_CUBIC)
    elif a.shape!=p.shape:p=cv2.resize(p,a.shape[1::-1],interpolation=cv2.INTER_AREA)
    d=np.abs(a.astype(int)-p).mean(2);g=lambda q:cv2.cvtColor(q,cv2.COLOR_RGB2GRAY).astype(np.float32);print(q,a.shape,'mean',d.mean(),'p99',np.percentile(d,99),'signed',(p.astype(int)-a).mean((0,1)),'shift',cv2.phaseCorrelate(g(a),g(p)))
    out.append(np.hstack([cv2.resize(v,(int(700*v.shape[1]/v.shape[0]),700),interpolation=cv2.INTER_AREA) for v in(a,p)]))
m=max(o.shape[1] for o in out);Image.fromarray(np.vstack([cv2.copyMakeBorder(o,0,0,0,m-o.shape[1],0) for o in out])).save(S+'v/tmp/y/x.png')
a,h=pic('w22/assets/roll/days-port',209);p=Image.open(S+'pas/real/port-000.png');print(p.size,h['w'],h['h'],h['c'][-1]);print(json.load(open(S+'pas/real/port-000.json')));j=json.load(open(S+'bp/passage/port-000.json'));print({k:j[k] for k in('lens','shift','camera','size','focus')})
p=np.asarray(p.convert('RGB'));p=cv2.resize(p,a.shape[1::-1],interpolation=cv2.INTER_AREA)
g=lambda q:cv2.cvtColor(q,cv2.COLOR_RGB2GRAY).astype(np.float32)
for n,y,x in(('menorah',slice(700,1000),slice(20,410)),('phone top',slice(80,400),slice(430,850)),('phone low',slice(700,1060),slice(430,850)),('wall',slice(500,760),slice(20,400)),('edge r',slice(100,1050),slice(800,880))):print(n,cv2.phaseCorrelate(g(a[y,x]),g(p[y,x])))
d=np.clip(np.abs(a.astype(int)-p).mean(2)*3,0,255).astype(np.uint8);Image.fromarray(np.hstack([a,p,np.dstack([d]*3)])).save(S+'v/tmp/y/x.png')
