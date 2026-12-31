import cv2,numpy as np,sys
# st.py file from to count width perrow out
f,a,b,n,w,per,out=sys.argv[1:];a,b=float(a),float(b);n,w,per=int(n),int(w),int(per)
c=cv2.VideoCapture(f);fps=c.get(5);tot=c.get(7)/fps
if b<=0:b=tot-.05
o=[]
for i in range(n):
    t=a+(b-a)*i/(n-1);c.set(1,int(t*fps));k,m=c.read()
    if not k:m=np.zeros((o[0].shape),'u1')
    else:m=cv2.resize(m,(w,int(w*m.shape[0]/m.shape[1])));cv2.putText(m,f'{t:.2f}',(3,m.shape[0]-4),0,.4,(0,255,255),1)
    o.append(m)
while len(o)%per:o.append(np.zeros_like(o[0]))
cv2.imwrite(out,np.vstack([np.hstack(o[i:i+per]) for i in range(0,len(o),per)]))
