# Al HaNissim comes into the page. From the app's own weekday Amidah and its own Purim Amidah (tools/set15.cjs), cut where they part: what stands before (t), what is added (g), what goes on after (d); head and bar of the page (h, b); the home page of Purim (o). Letters are lifted from the paper exactly (paper*(1-a)+ink*a gives the picture back).
import numpy as np;from PIL import Image,ImageDraw
S='/tmp/claude-0/s/286183541315/scratchpad/';T=np.array([.967,.972,.964]);O=S+'next31/'
A=np.asarray(Image.open(S+'cap/t-day.png').convert('RGB'),float);G=np.asarray(Image.open(S+'cap/t-purim.png').convert('RGB'),float);P=np.asarray(Image.open(S+'cap3/purim-page.png').convert('RGB'),float)
def rows(a,y,h):  # find the label: rows with ink
    b=a[y*3:(y+h)*3];m=(np.abs(b-np.median(b,axis=1,keepdims=True)).max(-1)>40).any(1);i=np.where(m)[0];return y+i[0]/3,y+i[-1]/3
la,lb=rows(A,1069,30),rows(G,80,28);print('label day',la,'purim',lb,'page',rows(P[186:],80,28));print('paper',A[2100,20],A[4000,20],G[900,20],G[2000,20],P[1000,20],P[2300,20],P[250,300])
def lift(a,y0,y1,n):
    a=a[round(y0*3):round(y1*3)];bg=np.median(a[:,3:21],axis=1,keepdims=True)[:,:,:];al=np.clip(((bg-a)/bg).max(-1),0,1);al[al<.012]=0;c=np.where(al[...,None]>0,(a-bg*(1-al[...,None]))/np.maximum(al[...,None],1e-3),0)
    im=Image.fromarray(np.dstack([np.clip(c*T,0,255),al*255]).round().astype(np.uint8),'RGBA');w,h=im.size;im=im.convert('RGBa').resize((804,round(h*2/3)),Image.LANCZOS).convert('RGBA');im.save(O+f'add-{n}.webp',quality=80,alpha_quality=60,method=6);print(n,im.size,(y1-y0))
lift(A,777,1100,'t');lift(G,lb[1]+3,770,'g');lift(A,1099,1469,'d')
def solid(a,n):
    im=Image.fromarray(np.clip(a*T,0,255).round().astype(np.uint8));w,h=im.size;d=ImageDraw.Draw(im)
    if n!='b':d.rounded_rectangle((417,40,789,148),54,fill=(0,0,0))
    im.resize((804,round(h*2/3)),Image.LANCZOS).save(O+f'add-{n}.avif',quality=66,speed=3);print(n,im.size)
solid(P[:372],'h');B=P[2360:2573,51:1155];D=np.asarray(Image.open(S+'cap/t-day.png').convert('RGB'),float);i=6780+(686-530);D=D[i:i+213,51:1155]
for n,a in(('b',B),('c',np.maximum(B,D))):Image.fromarray(np.clip(a*T,0,255).round().astype(np.uint8)).resize((736,142),Image.LANCZOS).save(O+f'add-{n}.avif',quality=66,speed=3)
solid(np.asarray(Image.open(S+'cap3/purim.png').convert('RGB'),float),'o')
import glob,os;print({os.path.basename(f):os.path.getsize(f)//1024 for f in glob.glob(O+'add-*')})
