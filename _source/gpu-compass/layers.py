import numpy as np,sys
Z=np.load(sys.argv[1]);rng=np.random.default_rng(2)
for n in('hand','inlay'):
    v,t,N=Z[n+'_v'].astype(float),Z[n+'_t'],Z[n+'_n'];p=v[t];g=np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0]);a=np.linalg.norm(g,axis=1);ok=a>2e-5;u=g/np.maximum(a,1e-12)[:,None]
    lo,hi=p.min(1)-1e-6,p.max(1)+1e-6;hist={};dn=[];same=0;ex=[]
    for i in np.where(ok)[0]:
        c=np.array([.41,.33,.26])@p[i];m=np.where(ok&np.all((lo<=c)&(hi>=c),axis=1))[0];k=[]
        for j in m:
            if abs((c-p[j,0])@u[j])>2e-5 or abs(abs(u[j]@u[i])-1)>1e-4:continue
            b=np.linalg.lstsq(np.stack([p[j,1]-p[j,0],p[j,2]-p[j,0]],1),c-p[j,0],rcond=None)[0]
            if min(b[0],b[1],1-b.sum())>-1e-6:k.append(j)
        hist[len(k)]=hist.get(len(k),0)+1
        if len(k)>1:
            j=[x for x in k if x!=i][0];sh=set(map(tuple,np.round(p[i],4)))==set(map(tuple,np.round(p[j],4)));same+=sh;dn.append(np.degrees(np.arccos(np.clip(N[i].mean(0)@N[j].mean(0)/np.linalg.norm(N[i].mean(0))/np.linalg.norm(N[j].mean(0)),-1,1))))
            if len(ex)<4 and not sh:ex.append((np.round(c,2).tolist(),np.round(u[i],2).tolist(),np.round(u[j],2).tolist()))
    print(n,'layers at a triangle\'s middle:',hist,'exact twins',same,'normals apart (deg) median/max',np.round([np.median(dn),max(dn)],1) if dn else '','eg',ex)
