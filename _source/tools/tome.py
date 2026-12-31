# what a volume taken off the shelf is made of: the shelf without it, its spine as it stands there, its board, and the app's page. python tome.py  (from S/tome, b3d/libplate.py and b3d/tome.py)
import os,sys,json;S='/tmp/claude-0/s/286183541315/scratchpad/';sys.argv=['x','a','b'];sys.path.insert(0,S+'tools');os.environ.setdefault('ROLLS',S+'rollib/')
import numpy as np,cv2
from PIL import Image as I
import library as L
from library import tone,rd,under
O=S+'w21/assets/tome/';os.makedirs(O,exist_ok=True);B=[('kol',40,56,228,'kol'),('selichos',55,42,214,'sel'),('kinnos',70,34,206,'kin'),('daf',85,58,240,'daf')]
M='/home/user/davenapp-site/_source/library-masters/full/';u8=lambda a:I.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8))
save=lambda im,n,q:im.save(O+n+'.webp',quality=q,method=6)
for k,(n,f,T,H,c) in enumerate(B):
    for F,z in(('desk',(1600,900)),('port',(1080,1000))):
        p=S+f'tome/{F}-miss{k}.png';draft=not os.path.exists(p) or I.open(p).size!=z;a=tone(rd(M+f'{F}-{f:03d}.webp' if draft else p)).astype(np.float32)
        if draft:print('DRAFT',F,k)
        save(u8(under(a,json.load(open(M+f'{F}-{f:03d}.json')),f/110)),f'gap-{k}-{F}',80)
    j=json.load(open(S+f'tome/desk-{k}.json'));p=S+f'tome/desk-spine{k}.png';w,h=T*4,H*4
    if os.path.exists(p):
        a=tone(rd(p)).astype(np.float32);q=j['front']+j['mid'];x0=min(v[0] for v in q)-.004;x1=max(v[0] for v in q)+.004;y0=min(v[1] for v in q)-.004;y1=max(v[1] for v in q)+.004
        src=np.float32([[(x-x0)/(x1-x0)*a.shape[1],(y-y0)/(y1-y0)*a.shape[0]] for x,y in(j['front'][3],j['front'][2],j['front'][1],j['front'][0])])
        a=cv2.warpPerspective(a,cv2.getPerspectiveTransform(src,np.float32([[0,0],[w,0],[w,h],[0,h]])),(w,h),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE);save(u8(a),f'spine-{k}',82)
    else:print('DRAFT spine',k);save(I.open(S+f'tome/{k}-spine.png').convert('RGB').resize((w,h),1),f'spine-{k}',82)
    b=I.open(S+f'tome/{k}-board.png').convert('RGBA');g=I.new('RGBA',b.size,b.getpixel((b.width//2,b.height//2)));g.alpha_composite(b);g=g.convert('RGB').resize((round(H*.56)*4,H*4),1);save(g,f'board-{k}',80)
    low=g.crop((0,round(g.height*.56),g.width,g.height));back=I.new('RGB',(g.width,low.height*2));back.paste(low.transpose(I.FLIP_TOP_BOTTOM),(0,0));back.paste(low,(0,low.height));save(back.resize((g.width//2,g.height//2),1),f'back-{k}',74) # the other board has no title
    x0,y0,x1,y1={'kol':(0,0,402,717),'sel':(0,0,402,717),'kin':(0,0,402,712),'daf':(28,4,374,603)}[c];s=I.open(S+f'cap/m-{c}.png').convert('RGB').crop([v*3 for v in(x0,y0,x1,y1)])
    s=s.resize((780,round(780*s.height/s.width)),1);R,G_,B_=s.split();s=I.merge('RGB',[v.point(lambda t,m=m:round(t*.96*m)) for v,m in((R,1),(G_,.98),(B_,.945))]);save(s,f'page-{n}',84);print(n,s.getpixel((3,3)),s.getpixel((3,s.height-3)))
save(I.open(S+'tome/marble.png').convert('RGB'),'marble',68)
print({f:os.path.getsize(O+f)//1024 for f in sorted(os.listdir(O))})
