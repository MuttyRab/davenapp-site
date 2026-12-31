# the ten pages of the open siddur, from the app's captures (tools/set20.cjs, F=1): python tex.py <out>
import cv2,numpy as np,sys,os
S='/tmp/claude-0/s/286183541315/scratchpad/';O=sys.argv[1];os.makedirs(O,exist_ok=True)
W,H=1180,1716   # a page of the book, 162 x 236 less its margins
# (capture, from, to) in points of the capture, right page then left, cut between lines
P=dict(shach=((353,777),(777,1201)),maa=((616,1036),(1036,1418)),teh=((226,867),(867,1516)),hag=((88,560),(572,1156)),est=((226,848),(848,1465)),kol2=((229,819),(819,1333))) # shach: the Shema, 'and these words shall be', and the lines after it in the app's Shacharis (tools/set31.cjs, F=1.25; 28 December 2026; before it Eizehu Mekoman); kol2: Kol Nidrei in the app's largest type (set27.cjs, F=1.5), for the machzor
SRC=dict(shach='shema');SIDE=dict(shach=17)       # the capture a page is cut from, and how much of its margin at the sides goes
for n,two in P.items():
    if len(sys.argv)>2 and n not in sys.argv[2:]:continue
    a=cv2.imread(S+f'cap/t-{SRC.get(n,n)}.png').astype(np.float32)
    for side,(y0,y1) in zip('rl',two):
        q=SIDE.get(n,0)*3;c=a[y0*3:y1*3,q:a.shape[1]-q];g=np.median(c.reshape(-1,3),0);row=np.percentile(c,75,axis=1);row=np.stack([np.convolve(np.pad(row[:,k],40,'edge'),np.ones(81)/81,'valid') for k in range(3)],1);c=np.clip(c/row[:,None],0,1)
        w=round(W*.825);h=round(w*c.shape[0]/c.shape[1]);c=cv2.resize(c,(w,h),interpolation=cv2.INTER_AREA);p=np.ones((H,W,3),np.float32);x=(W-w)//2+round(W*(.028 if side=='r' else -.028));y=round((H-h)*.36) if h<H*.8 else round((H-h)*.5);p[y:y+h,x:x+w]=c;p=1-(1-p)*1.0
        cv2.imwrite(f'{O}/{n}-{side}.png',(p*255+.5).astype(np.uint8));print(n,side,h,'of',H)
