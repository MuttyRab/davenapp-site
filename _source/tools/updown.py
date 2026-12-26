import sys,glob,cv2,numpy as np
d=sys.argv[1];out=sys.argv[2];rows=[]
for f in sorted(glob.glob(d+'/d-*.jpg')):
    a=cv2.imread(f);b=cv2.imread(f.replace('/d-','/u-'))
    if b is None: continue
    A=cv2.resize(a,(80,80),interpolation=cv2.INTER_AREA).astype(int);B=cv2.resize(b,(80,80),interpolation=cv2.INTER_AREA).astype(int)
    v=(np.abs(A-B).max(2)>24)[15:].mean()  # the bar of the site stands at the top going up
    if v>.03: rows.append((int(f[-10:-4]),v,a,b))
print(len(rows),'places differ:',[(y,round(100*v)) for y,v,_,_ in rows])
if rows:
    w=300;c=[]
    for y,v,a,b in rows[:36]:
        s=w/2/a.shape[1] if a.shape[1]<700 else w/a.shape[1]
        t=np.hstack([cv2.resize(x,None,fx=s,fy=s,interpolation=cv2.INTER_AREA) for x in (a,b)]);cv2.putText(t,str(y),(4,14),0,.45,(80,255,255),1);c.append(t)
    n=6 if a.shape[1]<700 else 4
    while len(c)%n: c.append(np.zeros_like(c[0]))
    cv2.imwrite(out,np.vstack([np.hstack(c[i:i+n]) for i in range(0,len(c),n)]))
