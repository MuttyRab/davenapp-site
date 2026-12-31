# Pauses and jumps in a screen recording: still.py file.mp4
import cv2,numpy as np,sys
v=cv2.VideoCapture(sys.argv[1]);p=None;d=[]
while 1:
    ok,a=v.read()
    if not ok:break
    a=cv2.resize(a,(200,125) if a.shape[1]>a.shape[0] else (125,250),interpolation=cv2.INTER_AREA).astype(np.float32)
    if p is not None:d.append(np.abs(a-p).mean())
    p=a
d=np.array(d);fps=v.get(5);print(len(d),'pictures at',fps)
runs=[];s=None
for i,q in enumerate(d<.02):
    if q and s is None:s=i
    if not q and s is not None:
        if i-s>=4:runs.append((round(s/fps,1),round((i-s)/fps,2)))
        s=None
print('pauses of 0.13 s or more (start, length):',runs)
m=np.array([max(np.median(d[max(0,i-6):i+7]),.5) for i in range(len(d))]);r=d/m
print('jumps (time, change, times its neighbours):',[(round(i/fps,2),round(float(d[i]),1),round(float(r[i]),1)) for i in np.where((r>6)&(d>4))[0]])
