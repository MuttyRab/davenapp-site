# glasspack.py film : what the glass of the phone does from one picture to the next, measured in the pictures themselves, written into the head of the film's .flow ("k"): [1, d] the page slides up by d of the glass;
# [2, e0, e1, w] an edge goes across it from e0 to e1 (up and down), [3, ...] the same from side to side. e in heights or widths of the glass, w how much of the way the edge itself is wide.
import sys;args=sys.argv[1:];sys.argv=['x'];exec(open('/tmp/claude-0/s/286183541315/scratchpad/feel/src.py').read().split('for n in sys.argv')[0]);cv2.setNumThreads(1)
w,hh=196,424;Q=np.float32([[0,0],[w,0],[w,hh],[0,hh]])
def rect(im,c):
    q=np.float32(c).reshape(4,2)*np.float32([im.shape[1],im.shape[0]]);return cv2.warpPerspective(im,cv2.getPerspectiveTransform(q,Q),(w,hh),flags=cv2.INTER_AREA).mean(2)
def slide(a,b):
    r=[]
    for d in range(-150,151):
        y0=max(30,30-d);y1=min(hh-16,hh-16-d);r.append((float(np.abs(a[y0+d:y1+d]-b[y0:y1]).mean()),d))
    r.sort();e,d=r[0];q=dict((k,v) for v,k in r);
    if abs(d)<150:
        l,m,o=q[d-1],q[d],q[d+1];den=l-2*m+o;d=d+(.5*(l-o)/den if den>1e-6 else 0)
    return e,d
def wipes(D,axis,L):
    p=D.mean(1-axis);p=cv2.blur(p.reshape(-1,1).astype(np.float32),(1,5)).ravel();I=np.where(p>max(9,.3*np.percentile(p,97)))[0];return I.min()+2,I.max()-2
def measure(n):
    h,P=pics(n);cs=h['c'];pr=None;K={};W=[]
    for i in range(h['n']):
        if not cs[i] or min(cs[i])<-.35 or max(cs[i])>1.35:pr=None;continue
        r=rect(dec(P[i]),cs[i])[:,14:-14]
        if pr is not None:
            D=np.abs(pr-r);base=D[34:-16].mean()
            if n.startswith('shelf') and base>4.5:
                e,d=slide(pr,r)
                if abs(d)>2 and e<base*.62:K[i-1]=[1,round(d/hh,4)]
                else:print('  not a slide',n,i-1,round(base,1),round(e,1),d)
            elif not n.startswith('shelf') and base>6.9:W.append((i-1,D))
        pr=r
    while W:
        run=[W.pop(0)]
        while W and W[0][0]==run[-1][0]+1:run.append(W.pop(0))
        ax=0 if n.startswith('window') else 1;L=hh if ax==0 else w-28;B=[wipes(D,ax,L) for _,D in run];mid=[(a+b)/2 for a,b in B];up=-1 if mid[-1]<mid[0] else 1
        # the edges between the bands: every band ends where the next begins, each by half the width of the edge itself over that place
        E=[]
        for a,b in zip(B,B[1:]):E.append(((a[0]+b[1])/2 if up<0 else (a[1]+b[0])/2,(b[1]-a[0]) if up<0 else (a[1]-b[0])))
        soft=float(np.median([s for _,s in E])) if E else 12;soft=max(soft,4)
        st=float(np.median([abs(E[k+1][0]-E[k][0]) for k in range(len(E)-1)])) if len(E)>1 else L*.6
        c=[E[0][0]-up*st]+[e for e,_ in E]+[E[-1][0]+up*st]
        off=0 if ax==0 else 14;LL=hh if ax==0 else w
        for k,(i,_) in enumerate(run):
            e0,e1=(c[k]-up*soft/2+off)/LL,(c[k+1]+up*soft/2+off)/LL;K[i]=[2+ax,round(e0,4),round(e1,4),round(min(.8,soft/(abs(c[k+1]-c[k])+soft)),3)]
        print('  wipe',n,run[0][0],run[-1][0],'edges',[round((x+off)/LL,3) for x in c],'soft',round(soft,1))
    return K
def put(n,K):
    a=zlib.decompress(open(R+n+'.flow','rb').read());l=struct.unpack('>I',a[:4])[0];h=json.loads(a[4:4+l]);h['k']={str(k):v for k,v in K.items()};hd=json.dumps(h,separators=(',',':')).encode();open(R+n+'.flow','wb').write(zlib.compress(len(hd).to_bytes(4,'big')+hd+a[4+l:],9))
n=args[0]
for f in('desk','port'):
    K=measure(n+'-'+f);print(n,f,K);put(n+'-'+f,K)
    if f=='port':put(n+'-mini',K)
