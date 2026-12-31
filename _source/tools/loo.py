# how good is an in-between made from its neighbours? leave each real picture out, make it again, compare
import cv2,numpy as np,glob,sys
S='/tmp/claude-0/s/286183541315/scratchpad/'
def inter(a,b,t):
    g=lambda x:cv2.cvtColor((np.clip(x,0,1)**.6*255).astype(np.uint8),cv2.COLOR_BGR2GRAY)
    d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);d.setFinestScale(0);A,B=g(a),g(b);f=d.calc(A,B,None);r=d.calc(B,A,None);h,w=A.shape;y,x=np.mgrid[0:h,0:w].astype(np.float32)
    m=lambda i,u,v:cv2.remap(i,x+u,y+v,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    p=m(a,-t*f[...,0],-t*f[...,1]);q=m(b,-(1-t)*r[...,0],-(1-t)*r[...,1]);return p*(1-t)+q*t
def rd(p):return cv2.resize(cv2.imread(p)[:,:,:3],None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA).astype(np.float32)/255
if __name__=='__main__':
    for n,pat,ks in(('window desk','win/desk-{:02d}.png',(4,9,15,22,29,33)),('gold desk','gold/ash-desk-{:02d}.png',(2,4,6)),('shelf','track3/{:02d}.png',(8,20,30)),('watch','turn3/{:02d}.png',(6,14,20))):
        for k in ks:
            a,m,b=[rd(S+pat.format(i)) for i in(k-1,k,k+1)];e=lambda x:float(np.abs(x-m).mean()*255);p=lambda x:float(np.percentile(np.abs(x-m).max(2),99.5)*255);l,f=(a+b)/2,inter(a,b,.5)
            print(f'{n:12s} {k:2d} step {np.abs(a-m).mean()*255:5.2f} | blend mean {e(l):4.2f} worst {p(l):5.1f} | flow mean {e(f):4.2f} worst {p(f):5.1f}')
