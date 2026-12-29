# lay an app screen (1206 x 2622) into the evening's pictures. python put.py <folder> <screen.png> <out folder> <desk|port> [strength]. All in linear light, before the view transform: rest + what the screen throws, in its own mean colour, + the screen itself on its corners.
import sys,os,json,glob;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../siddur3d')
from page import *
src,shot,dst,F=sys.argv[1:5];ST=float(sys.argv[5]) if len(sys.argv)>5 else .62;os.makedirs(dst,exist_ok=True)
t=ratio(cv2.imread(shot)[...,::-1]);H,W=t.shape[:2]
# the glass has round corners, and the island is glass too: no light comes from there
m=np.zeros((H,W),np.uint8);r=179;cv2.rectangle(m,(r,0),(W-r,H),255,-1);cv2.rectangle(m,(0,r),(W,H-r),255,-1);[cv2.circle(m,p,r,255,-1,cv2.LINE_AA) for p in((r,r),(W-r-1,r),(r,H-r-1),(W-r-1,H-r-1))]
x0,x1,y=603-186,603+186,94;cv2.line(m,(x0+54,y),(x1-54,y),0,108,cv2.LINE_AA);m=m.astype(np.float32)/255;tm=np.dstack([t*m[...,None],m]);mean=t.mean((0,1))
for p in sorted(glob.glob(f'{src}/{F}-??.exr')):
    if not os.path.exists(p[:-4]+'.json'):continue
    j=json.load(open(p[:-4]+'.json'));rest,th=read(p),read(p[:-4]+'-throw.exr');h,w=rest.shape[:2];q=np.float32([[a*w,b*h] for a,b in j['c']]);A=3
    M=cv2.getPerspectiveTransform(np.float32([[0,0],[W,0],[W,H],[0,H]]),q*A)
    # the screen made about as coarse as the picture needs it, then nine points to a pixel
    k=min(1.,A*float(np.linalg.norm(q[3]-q[0]))/H);s_=cv2.resize(tm,None,fx=k,fy=k,interpolation=cv2.INTER_AREA) if k<1 else tm;M=M@np.diag([W/s_.shape[1],H/s_.shape[0],1])
    o=cv2.resize(cv2.warpPerspective(s_,M,(w*A,h*A),flags=cv2.INTER_LINEAR),(w,h),interpolation=cv2.INTER_AREA)
    a=rest+th*mean*ST/.62+o[...,:3]*ST;n=os.path.basename(p)[:-4];j['view']=['AgX',j['look'],0,1];view(a,j,f'{dst}/{n}.png');json.dump({'c':j['c']},open(f'{dst}/{n}.json','w'));print(n,flush=True)
