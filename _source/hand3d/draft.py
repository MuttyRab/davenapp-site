import sys,os,json
sys.argv=['x'];from handlay import *
S='/tmp/claude-0/s/286183541315/scratchpad/';D=os.environ.get('D','d1');tx=lambda n:ratio(cv2.imread(f'{S}sid3/tex3/{n}.png')[...,::-1]);sc=lambda n:ratio(cv2.imread(f'{S}handp/s-{n}.png')[...,::-1])
NM=['shach','teh','hag'];SC=['teh','teh','hag'];out=[]
for n in os.environ.get('L','r6,t6').split(','):
    k=0 if n[0]=='r' else 1 if n[0]=='t' else 2 if n in('h2',) or n[0]=='a' else 1;turn=n[0] in 'rt';row=[]
    for F in ('desk','port'):
        a=f'{S}handp/{D}/{F}-{n}'
        pg={1:tx(NM[k+turn]+'-l'),2:tx(NM[k]+'-r'),3:tx(NM[k]+'-l'),4:tx(NM[k+turn]+'-r'),7:sc(SC[k+turn])};j=json.load(open(a+'.json'));b=read(a+'.exr');h,w=b.shape[:2];K,Q=cover(np.load(a+'-uv.npz'),pg)
        x=(b+read(a+'-lit.exr')*float(os.environ.get('ST','.5'))/.30*pg[7].reshape(-1,3).mean(0))*small(K,h,w)+small(Q,h,w)*float(os.environ.get('ST','.5'));view(x,j,a+'.png');row.append(cv2.imread(a+'.png'))
    H=450;out.append(np.hstack([cv2.resize(i,(int(i.shape[1]*H/i.shape[0]),H)) for i in row]))
cv2.imwrite(S+'v/tmp/q.png',np.vstack(out))
