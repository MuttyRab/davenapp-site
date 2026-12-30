# finds single frames that differ from both their neighbours far more than the neighbours differ from each other
import sys,cv2,numpy as np
c=cv2.VideoCapture(sys.argv[1]);f=c.get(cv2.CAP_PROP_FPS);L=[]
while True:
    ok,a=c.read()
    if not ok:break
    L.append(cv2.resize(a,(97,211) if a.shape[0]>a.shape[1] else (200,125),interpolation=cv2.INTER_AREA).astype(np.float32))
print(len(L),'frames',f,'fps');d=lambda i,j:float(np.abs(L[i]-L[j]).mean())
R=[(d(i,i-1)+d(i,i+1)-2*d(i-1,i+1),i) for i in range(1,len(L)-1)];R.sort(reverse=True)
for s,i in R[:8]:print(round(i/f,2),'s frame',i,'out by',round(s,1))
print('mean by second:',' '.join(str(round(float(np.mean([x.mean() for x in L[int(k*f):int((k+1)*f)]])))) for k in range(int(len(L)/f))))
