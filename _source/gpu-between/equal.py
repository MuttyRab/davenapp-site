# equal.py <long clean render> <ordinary full render> <composite> <moment.json>     may the composite stand for a full render of the same page? The judge is a render of the glass and its surroundings with
# very many samples and no denoiser (between.py: TRUTH, ART): the composite has to lie as near to it as the ordinary full render does, inside the glass, on its edge and outside it, each for itself.
# The limits were set before the hard angles were tried and are not moved: at most 1 dB further off, .002 of SSIM, and no patch of 32 pixels off by more than 1.5 of 255 levels, or .6 more than the full render's own. 50 dB with an SSIM of .996 is beyond what can be seen and counts as equal
import sys,json,numpy as np,cv2
def ssim(a,b):
    g=lambda x:cv2.GaussianBlur(x,(11,11),1.5);A,B=g(a),g(b);va,vb,c=g(a*a)-A*A,g(b*b)-B*B,g(a*b)-A*B;return ((2*A*B+6.5)*(2*c+58.5))/((A*A+B*B+6.5)*(va+vb+58.5))
t,o,c=[cv2.imread(p).astype(np.float32) for p in sys.argv[1:4]];j=json.load(open(sys.argv[4]));h,w=t.shape[:2];m=np.zeros((h,w),np.uint8);cv2.fillConvexPoly(m,np.int32([[x*w,y*h] for x,y in j['c']]),255);k=np.ones((13,13),np.uint8);I,Z=cv2.erode(m,k)>0,cv2.dilate(m,k)>0
x0,x1=max(0,min(x for x,_ in j['c'])-.05),min(1,max(x for x,_ in j['c'])+.05);y0,y1=max(0,min(y for _,y in j['c'])-.04),min(1,max(y for _,y in j['c'])+.2)   # what TRUTH renders (between.py)
seen=np.zeros((h,w),bool);cut=lambda v,n,at:int(round(v*n))+(0 if v in(0,1) else at);X=np.s_[cut(y0,h,2):cut(y1,h,-2),cut(x0,w,2):cut(x1,w,-2)];seen[X]=True;bad=0
def far(a,q):
    e=np.where(seen[...,None],a-t,0);return 10*np.log10(65025/max(1e-9,(e**2).mean(2)[q].mean())),ssim(a,t).mean(2)[q].mean(),np.abs(cv2.blur(e.mean(2),(32,32),borderType=cv2.BORDER_REPLICATE)[q]).max()
for n,q in(('glass',I),('edge',Z&~I),('outside',~Z)):
    q=q&seen
    if q.sum()<50:continue
    A,B=far(o,q),far(c,q);ok=B[0]>=min(50,A[0]-1) and B[1]>=min(.996,A[1]-.002) and B[2]<=max(1.5,A[2]+.6);bad+=not ok;print(f'{n:8} full render {A[0]:.2f} dB {A[1]:.4f} patch {A[2]:.2f}   composite {B[0]:.2f} dB {B[1]:.4f} patch {B[2]:.2f}   {"equal" if ok else "NOT EQUAL"}')
print('NOT EQUAL' if bad else 'EQUAL TO A FULL RENDER');sys.exit(bad>0)
