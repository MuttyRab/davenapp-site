# movement that follows the light instead of the camera is replaced by the camera's own: a plane fitted to the cells that agree with it
import sys,numpy as np
for name,W,lo,hi in(('kedusha-desk',1600,34,67),('kedusha-port',880,34,67)):
    F=np.load(f'flow/{name}.npy')*W;n,gh,gw,_=F.shape;yy,xx=np.mgrid[0:gh,0:gw];A=np.stack([np.ones(gh*gw),xx.ravel()/gw,yy.ravel()/gh,xx.ravel()*yy.ravel()/gw/gh],1);tot=0
    for i in range(lo,hi):
        u=F[i].reshape(-1,2);lim=12 if 'port' in name else 6;ok=np.abs(u).max(1)<lim
        for _ in range(8):
            c=np.linalg.lstsq(A[ok],u[ok],rcond=None)[0];e=np.linalg.norm(u-A@c,axis=1);ok=e<max(.7,2.5*np.median(e[ok]))
        bad=e>2.0;tot+=bad.sum();u[bad]=(A@c)[bad];F[i]=u.reshape(gh,gw,2)
        if i%8==0:print(name,i,'agree %.0f%%'%(100*ok.mean()),'replaced %.0f%%'%(100*bad.mean()),'camera at the corners',np.round((A@c).reshape(gh,gw,2)[[0,0,-1,-1],[0,-1,0,-1]],1).tolist())
    np.save(f'flow/{name}.npy',(F/W).astype(np.float32))
