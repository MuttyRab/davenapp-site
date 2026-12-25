# the siddur that opens: the shelf without it, its spine and front board as they stand there, and the app's own pages inside it. python sid.py  (from tome/*sid*, b3d/sidplate.py, and cap/s-*, tools/set17.cjs)
import os,sys,json;S='/tmp/claude-0/s/286183541315/scratchpad/';sys.argv=['x','a','b'];sys.path.insert(0,S+'tools');os.environ.setdefault('ROLLS',S+'rollib/')
import numpy as np,cv2
from PIL import Image as I
from library import tone,rd
O=S+'w21/assets/tome/';u8=lambda a:I.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8));save=lambda im,n,q:(im.save(O+n+'.webp',quality=q,method=6),print(n,im.size,os.path.getsize(O+n+'.webp')//1024,'KB'))
H,D,T=236,162,50
for F in('desk','port'):
    if not os.path.exists(S+f'tome/{F}-gapsid.png'):print('DRAFT',F);save(I.open(O+f'gap-0-{F}.webp'),f'gap-sid-{F}',80);continue
    save(u8(tone(rd(S+f'tome/{F}-gapsid.png')).astype(np.float32)),f'gap-sid-{F}',80)
j=json.load(open(S+'tome/desk-sid.json'));a=tone(rd(S+'tome/desk-sidbook.png')).astype(np.float32);q=j['board']+j['spine']+j['arc'];x0=min(v[0] for v in q)-.004;x1=max(v[0] for v in q)+.004;y0=min(v[1] for v in q)-.004;y1=max(v[1] for v in q)+.004
def flat(c,w,h):
    src=np.float32([[(x-x0)/(x1-x0)*a.shape[1],(y-y0)/(y1-y0)*a.shape[0]] for x,y in c]);return cv2.warpPerspective(a,cv2.getPerspectiveTransform(src,np.float32([[0,0],[w,0],[w,h],[0,h]])),(w,h),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
save(u8(flat(j['board'],D*4,H*4)),'board-sid',82);save(u8(flat(j['spine'],T*4,H*4)),'spine-sid',80)
g=u8(flat(j['board'],D*4,H*4));low=g.crop((0,round(g.height*.62),g.width,g.height));b=I.new('RGB',(g.width,low.height*2));b.paste(low.transpose(I.FLIP_TOP_BOTTOM),(0,0));b.paste(low,(0,low.height));save(b.resize((D*2,H*2),1),'back-sid',72)
CUT=dict(shach=(603,1173),min=(595,1139),maa=(603,1150),teh=(603,1179),est=(603,1165))
def paper(s,w): # the app's page on this paper: its own ground, which is a little lighter at the top than at the foot, is the paper's
    a=np.asarray(s.resize((w,round(w*s.height/s.width)),1)).astype(np.float32);g=np.percentile(a,72,axis=1);k=np.ones(61)/61;g=np.stack([np.convolve(np.pad(g[:,c],30,'edge'),k,'valid') for c in range(3)],1);return I.fromarray(np.clip(a*np.float32([240,232,218])/g[:,None],0,255).round().astype(np.uint8))
for n,(c1,c2) in CUT.items():
    s=I.open(S+f'cap/s-{n}.png').convert('RGB');f=I.open(S+'cap/s-maa1.png').convert('RGB') if n=='maa' else s
    save(paper(f.crop((0,0,1206,c1*3)),780),f'page-{n}',80);save(paper(s.crop((0,c1*3,1206,c2*3)),600),f'next-{n}',74)
# the board with the window bar's shadow off it, as it is once it has come away from the shelf: its own leather and frame mirrored into the band, and its title set in again from the flat plate
a_=flat(j['board'],D*4,H*4).astype(np.float32);h=a_.shape[0];ys=np.arange(h);m=round(h*.6);r=np.where(ys<m,np.clip(2*m-ys,0,h-1),ys);mir=a_[r];b_=lambda v:v[round(h*.24):round(h*.3)].mean((0,1));mir=mir*(1+(b_(a_)/b_(mir)-1)*np.clip((m-ys)/(m-h*.27),0,1)[:,None,None]).astype(np.float32);w=np.clip((ys/h-.27)/.06,0,1)[:,None,None];a_=a_*(1-w)+mir*w
c=np.asarray(I.open(S+'tome/sid-clean.png').convert('RGB').resize((D*4,h),1)).astype(np.float32)/255;t=np.clip((c[...,0]-.45)/.35,0,1);t[:round(h*.3)]=0;t[round(h*.5):]=0;t[:,:round(D*4*.2)]=0;t[:,round(D*4*.8):]=0
e=np.clip((cv2.GaussianBlur(t,(0,0),1.6)-np.roll(np.roll(cv2.GaussianBlur(t,(0,0),1.6),2,0),2,1))*1.4,-1,1)[...,None];under_=np.roll(np.roll(cv2.GaussianBlur(t,(0,0),2),3,0),2,1)[...,None];a_=a_*(1-.55*under_);g=np.float32([.70,.47,.10])*(1+.45*e);a_=a_*(1-t[...,None])+g*t[...,None]
save(u8(a_),'clean-sid',84)
