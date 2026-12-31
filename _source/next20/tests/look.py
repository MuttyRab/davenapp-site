# look.py <film.mp4> : blank, stalled and broken moments of a filmed ride, with the film's own time. Rules are the same for every film.
#   blank   : the picture has almost nothing on it (95 of 100 points within 10 of one another) for 0.4 s or longer
#   stalled : the page moves 60 points or more in half a second and the picture stays the same for 0.5 s or longer
import sys,json,cv2,numpy as np
f=sys.argv[1];J=json.load(open(f.replace('.mp4','.json')));v=cv2.VideoCapture(f);fps=v.get(5);D=[];B=[];L=[];o=None
while 1:
    k,im=v.read()
    if not k:break
    g=cv2.cvtColor(cv2.resize(im,(96,round(96*im.shape[0]/im.shape[1])),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY).astype(np.float32);D.append(0 if o is None else float(np.abs(g-o).mean()));o=g;q=np.percentile(g,[2.5,97.5]);B.append(q[1]-q[0]<10);L.append(float(g.mean()))
D=np.array(D);n=len(D);t=np.arange(n)/fps;y=np.array(J['y'],float);best=None
for lag in np.arange(-1.5,3.01,1/30):                                        # the log's clock against the film's
    p=np.interp(t+lag,y[:,0],y[:,1]);m=np.abs(np.gradient(p))>1;c=np.corrcoef(m,D>.25)[0,1] if m.any() else 0
    if best is None or c>best[0]:best=(c,lag,p)
c,lag,p=best;half=round(fps/2);mv=np.abs(np.concatenate([p[half:],np.full(half,p[-1])])-p)
def runs(z,least,after):
    r=[];i=0
    while i<n:
        if z[i]:
            j=i
            while j<n and z[j]:j+=1
            if (j-i)/fps>=least and t[i]>=after:r.append((i,j))
            i=j
        else:i+=1
    return r
place=lambda i:next((h for a,h in reversed(J['places']) if p[i]+0>=a-200 and h),'top')
tc=lambda s:f'{int(s//60):02d}:{s%60:05.2f}'
start=next(i for i in range(n) if L[i]<240 and not B[i])/fps                # the empty browser window at the beginning is not the site
R={'film':f,'seconds':round(n/fps,1),'agreement of clocks':round(c,2),'shown first at':round(start,2),
 'blank':[[tc(t[a]),round((b-a)/fps,2),place(a),int(p[a])] for a,b in runs(np.array(B),.4,start)],
 'stalled':[[tc(t[a]),round((b-a)/fps,2),place(a),int(p[a])] for a,b in runs((D<.12)&(mv>60),.5,start)],
 'broken':J['bad'][:12],'pictures that changed in a second of scrolling':round(float((D[mv>60]>.12).mean()*fps),1),'marks':J['marks']}
json.dump(R,open(f.replace('.mp4','.look.json'),'w'),indent=1);print(json.dumps(R,ensure_ascii=False,indent=1))
