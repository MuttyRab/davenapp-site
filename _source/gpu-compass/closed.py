import numpy as np,sys
from collections import Counter
Z=np.load(sys.argv[1])
for n in('hand','inlay'):
    v,t=Z[n+'_v'].astype(float),Z[n+'_t'];e=Counter()
    for a,b,c in t:
        for x,y in((a,b),(b,c),(c,a)):e[(x,y)]+=1
    bad=sum(1 for (x,y),k in e.items() if k!=1 or e.get((y,x))!=1);p=v[t];print(n,len(t),'triangles, edges that do not close:',bad,'volume %.2f'%(np.einsum('ij,ij->i',p[:,0],np.cross(p[:,1],p[:,2])).sum()/6))
