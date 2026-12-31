# passage_flow.py [desk port] : the movement between the 48 pictures that passage_roll.py added to the film of the days, added to the .flow the film already has (its own 209 steps stay as they are).
# The glass from its known corners. ROLLS as for passage_roll.py. The old .flow is always taken from w22, so it can be run again. Afterwards: feel/glasspack.py days
import sys,os,json,zlib;forms=sys.argv[1:] or['desk','port'];S='/tmp/claude-0/s/286183541315/scratchpad/';sys.path[:0]=[S+'tools',S+'v/tmp'];sys.argv=['x']
import numpy as np,cv2;import disp,flow as FL,flowthin as T,flowpack as K
exec(open(S+'feel/src.py').read().split('for n in sys.argv')[0]);NEW=os.environ['ROLLS'];OLD=S+'w22/assets/roll/';M=209
cv2.setNumThreads(3);q=lambda c:[[c[k],c[k+1]] for k in(0,2,4,6)]
for f in forms:
    R=NEW;h,P=pics('days-'+f);n=h['n'];assert n==M+49,n;pic=[dec(P[i]).astype(np.uint8) for i in range(M,n)];W,H=h['w'],h['h'];gw,gh=FL.grid(W,H)
    F=np.stack([FL.field(pic[i],pic[i+1],gw,gh) for i in range(48)]);np.save(S+f'flow/pas-{f}.npy',F.astype(np.float32)/W);bad=[]
    for i in range(2,47,4):
        v=FL.field(pic[i-1],pic[i+1],gw,gh);r=pic[i].astype(np.float32);bad.append((np.abs(FL.draw(pic[i-1],pic[i+1],v,.5)-r).mean(),np.abs(pic[i-1]*.5+pic[i+1]*.5-r).mean()))
    print(f,'held-back picture: drawn %.2f, laid over %.2f'%tuple(np.mean(bad,0)),flush=True)
    disp.load=lambda name:(dict(n=49,w=W,h=H),lambda i:pic[i]);T.places=lambda name:[q(h['c'][i]) for i in range(M,n)]
    for z,r,u in((f,2.0 if f=='port' else 1.6,.7),)+((('mini',2.5,.9),) if f=='port' else()):
        a=zlib.decompress(K.pack('pas-'+f,r,u));l=struct.unpack('>I',a[:4])[0];g=json.loads(a[4:4+l]);b=zlib.decompress(open(OLD+f'days-{z}.flow','rb').read());m=struct.unpack('>I',b[:4])[0];o=json.loads(b[4:4+m])
        assert o['n']==M and o['g']==g['g'],(o['n'],o['g'],g['g']);o.update(n=M+48,s=o['s']+g['s']);hd=json.dumps(o,separators=(',',':')).encode();x=zlib.compress(len(hd).to_bytes(4,'big')+hd+b[4+m:]+a[4+l:],9);open(NEW+f'days-{z}.flow','wb').write(x);print(z,g['g'],len(x)//1024,'KB',flush=True)
