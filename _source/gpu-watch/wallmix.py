# Puts the slab together: wallmix.py <with leaves.png> <without.png> <desk|port> <out.png>. The branch is only as dark as keeps the words over it readable: fainter towards the words than in its own corner.
import sys,cv2,numpy as np
a,b=[(cv2.imread(f).astype('f4')/255)**2.2 for f in sys.argv[1:3]];D=sys.argv[3]=='desk';H,W=a.shape[:2];y,x=np.mgrid[0:H,0:W].astype('f4');x/=W;y/=H
far=np.clip(((x-.62)/.36 if D else (.16-y)/.12),0,1);k=(.22+.34*far)[...,None]
o=b*(1-k)+a*k
# a pool of light where the words stand
pool=np.exp(-(((x-.34)/.55)**2+((y-.5)/.55)**2)) if D else np.full_like(x,.6);o=1-(1-o)*(1-.20*pool[...,None]*np.array([.80,.92,1.],'f4'))
o=o*np.array([.80,.93,1.],'f4')   # the warmth of the Watch's own scene
r=np.random.default_rng(3).normal(0,.35,o.shape);cv2.imwrite(sys.argv[4],np.clip(np.clip(o,0,1)**(1/2.2)*255+r,0,255).round().astype('u1'))
