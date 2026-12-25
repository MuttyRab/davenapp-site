# the room above the pictures of the passage from the menorah to the leather: days.avif goes on by 20 cells, days-desk.avif has these 20 alone (small renders of passage.py ROOM=1). Graded as put.py grades the pictures below them. SITE as for library2.py
import sys,os,io,json;sys.argv=['cine'];S='/tmp/claude-0/s/286183541315/scratchpad/';sys.path.insert(0,S+'tools')
from cine import *
from PIL import Image
T=S+'bp/room/';P=320;IN=.22;O=S+os.environ.get('SITE','w23')+'/assets/room/'
def green(a):
    l=a**1.16*np.array([.97,1.,.88],np.float32);y=l.mean(2,keepdims=True);l=y+(l-y)*1.12;return np.clip(l,0,1)
soft=lambda q:(lambda q:q*q*(3-2*q))(float(np.clip(q,0,1)));s_=lambda x:np.clip(x,0,1)**2*(3-2*np.clip(x,0,1))
for f,UP,name,after in(('port',1.05,'days','kedusha'),('desk',.6,'days-desk','kedusha-desk')):
    PH=round((UP+IN)*P);L=[];nxt=np.asarray(Image.open(O+after+'.avif').convert('RGB'),np.float32)[:,:P]/255
    for i in range(20):
        a=np.asarray(Image.open(T+f'{f}-{i:03d}.png').convert('RGB'),np.float32)/255
        if a.shape[:2]!=(PH,P):a=cv2.resize(a[:round((UP+IN)*a.shape[1])],(P,PH),interpolation=cv2.INTER_AREA)
        L.append(np.clip(tone(a),0,1))
    print(f,'last cell against the first of the next scene, mean of 255:',round(float(np.abs(L[-1]-nxt).mean()*255),2))
    # the wall goes over into the leather that lies above the next scene, while the camera looks down
    for i in range(20):
        k=soft((i-8)/10);L[i]=L[i]*(1-k)+nxt*k
    if f=='port':
        old=np.asarray(Image.open(S+'w22/assets/room/days.avif').convert('RGB'),np.float32)/255;print('first cell against the last of the days:',round(float(np.abs(L[0]-old[:,-P:]).mean()*255),2));L=[old]+L
    a=np.concatenate(L,1);d=np.random.default_rng(5).random((*a.shape[:2],1),np.float32)-.5
    Image.fromarray(np.clip(a*255+d*(1 if f=='desk' else np.where(np.arange(a.shape[1])[None,:,None]<36*P,0,1))+.5,0,255).astype(np.uint8)).save(O+name+'.avif','AVIF',quality=58,speed=4);print(name,a.shape,os.path.getsize(O+name+'.avif')//1024,'KB')
    Image.fromarray((np.clip(np.concatenate(L[-20:],1),0,1)*255).astype(np.uint8)).resize((2000,round(PH*2000/(20*P)))).save(S+f'v/tmp/y/room-{f}.png')
