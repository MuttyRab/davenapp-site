import sys;args=sys.argv[1:];sys.argv=['x'];exec(open('/tmp/claude-0/s/286183541315/scratchpad/feel/src.py').read().split('for n in sys.argv')[0])
w,hh=196,424;Q=np.float32([[0,0],[w,0],[w,hh],[0,hh]])
def rect(im,c):
    q=np.float32(c).reshape(4,2)*[im.shape[1],im.shape[0]];return cv2.warpPerspective(im,cv2.getPerspectiveTransform(q.astype(np.float32),Q),(w,hh),flags=cv2.INTER_AREA).mean(2)
for n in args:
    h,P=pics(n);cs=h['c'];prev=None;print(n,cs[0])
    for i in range(h['n']):
        if not cs[i] or max(map(abs,cs[i]))>1.6:prev=None;continue
        r=rect(dec(P[i]),cs[i])[:,14:-14]
        if prev is not None:
            a,b=prev,r;m=hh//2;D=np.abs(a-b);base=D[30:-10].mean()
            if base>4.5:
                best=(1e9,0)
                for d in range(-90,91):
                    y0=max(26,-d+26);y1=min(hh-14,hh-14-d)
                    e=np.abs(a[y0+d:y1+d]-b[y0:y1]).mean();best=min(best,(e,d))
                rows=cv2.blur(D.mean(1).reshape(-1,1),(1,7)).ravel();cols=cv2.blur(D.mean(0).reshape(1,-1),(5,1)).ravel()
                R=np.where(rows>18)[0];C=np.where(cols>14)[0]
                print(i-1,'diff %.1f'%base,'slide',best[1],'%.1f'%best[0],'rows',(R.min(),R.max(),len(R)) if len(R) else None,'cols',(C.min(),C.max(),len(C)) if len(C) else None)
        prev=r
