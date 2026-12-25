# equal.py <full render> <composite> <moment.json>     may the composite stand for the full render? inside the glass, on its edge and outside it, each for itself
import sys,json,numpy as np,cv2
def ssim(a,b):
    g=lambda x:cv2.GaussianBlur(x,(11,11),1.5);A,B=g(a),g(b);va,vb,c=g(a*a)-A*A,g(b*b)-B*B,g(a*b)-A*B;return ((2*A*B+6.5)*(2*c+58.5))/((A*A+B*B+6.5)*(va+vb+58.5))
a,b=[cv2.imread(p).astype(np.float32) for p in sys.argv[1:3]];j=json.load(open(sys.argv[3]));h,w=a.shape[:2];m=np.zeros((h,w),np.uint8);cv2.fillConvexPoly(m,np.int32([[x*w,y*h] for x,y in j['c']]),255);k=np.ones((13,13),np.uint8);I,Z=cv2.erode(m,k)>0,cv2.dilate(m,k)>0
seen=a.max(2)>0 if '--part' in sys.argv else np.ones((h,w),bool);seen=cv2.erode(seen.astype(np.uint8),np.ones((33,33),np.uint8),borderValue=1)>0 if '--part' in sys.argv else seen;S=ssim(a,b).mean(2);d=((a-b)**2).mean(2);P=cv2.blur((a-b).mean(2),(32,32));bad=0
for n,q in(('glass',I),('edge',Z&~I),('outside',~Z)):
    q=q&seen
    if q.sum()<50:continue
    p=10*np.log10(65025/max(1e-9,d[q].mean()));s=S[q].mean();t=np.abs(P[q]).max();ok=p>=45 and s>=.995 and t<=2;bad+=not ok;print(f'{n:8} PSNR {p:.2f}  SSIM {s:.5f}  worst patch {t:.2f}  {"ok" if ok else "NOT EQUAL"}')
sys.exit(bad>0)
