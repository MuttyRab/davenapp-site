# the leather above the picture in the Kedusha scene, under the same light that crosses the words (see KG in roll.py): one strip of 20 pictures each for tall and wide screens
import sys,os,io;sys.argv=['cine'];S='/tmp/claude-0/s/286183541315/scratchpad/';sys.path.insert(0,S+'tools')
from cine import *
T=S+'tall/out/ked2/';P=320;IN=.22;O='/home/user/davenapp-site/assets/room/'
def grade(a):
    a=np.clip(tone(a),0,1);l=a**1.16*np.array([.97,1.,.88],np.float32);y=l.mean(2,keepdims=True);l=y+(l-y)*1.12;return np.clip(l,0,1)
for f,UP,HW,name in(('port',1.05,1.25,'kedusha'),('desk',.6,.45,'kedusha-desk')):
    PH=round((UP+IN)*P)
    def plate(c,i):
        a=np.asarray(Image.open(T+f'{f}-{c}-{i:03d}.png').convert('RGB'),np.float32)/255;w=a.shape[1];return cv2.resize(a[:round((UP+IN)*w)],(P,PH),interpolation=cv2.INTER_AREA)
    have={c:sorted(int(n[7:10]) for n in os.listdir(T) if n.startswith(f'{f}-{c}') and n.endswith('.png')) for c in 'as'}
    def at(c,i):
        h=have[c];a=max([x for x in h if x<=i] or [h[0]]);b=min([x for x in h if x>=i] or [h[-1]]);t=(i-a)/(b-a) if b>a else 0;return grade(plate(c,a)*(1-t)+plate(c,b)*t)
    Y=(np.arange(PH,dtype=np.float32)/P-UP)[:,None];X=(np.arange(P,dtype=np.float32)/P)[None,:];L=[]
    for q in range(20):
        i=q*95/19
        k=float(1-ease((i-40)/14));far=(1-k*(1-np.clip((np.linspace(0,1,PH)[:,None]-.31)/.14,0,1)))[...,None]              # beyond the far edge of the cover it is dark
        if i<37:L.append(at('a',i)*far);continue
        if i>65:L.append(at('s',i));continue
        u=(i-37)/28;x0=1.20-1.42*u;d=X-x0;s=ease(np.clip((d+.10)/.24,0,1))[...,None];b=ease(np.clip(u/.15,0,1))*ease(np.clip((1-u)/.15,0,1))
        lit=(1-.42*b*np.exp(-((d+.05)/.15)**2)+.20*b*np.exp(-((d-.17)/.10)**2))*(1-b*.8*(1-ease(np.clip(Y/HW/.20,0,1))))
        L.append((at('a',36)*(1-s)+at('s',max(54,i))*s)*far*lit[...,None])
    if f=='port':
        Q=(UP-np.linspace(0,UP+IN,PH,dtype=np.float32))[:,None,None];s_=lambda x:np.clip(x,0,1)**2*(3-2*np.clip(x,0,1));gain=1+4.2*s_((Q-.10)/.30);L=[np.clip(a*gain,0,.30+.7*(1-s_((Q-.02)/.12))) for a in L]   # the lamp reaches further up the cover, so the leather is there behind the words
    a=np.concatenate(L,1);d=np.random.default_rng(5).random((*a.shape[:2],1),np.float32)-.5
    Image.fromarray(np.clip(a*255+d+.5,0,255).astype(np.uint8)).save(O+name+'.avif','AVIF',quality=52,speed=4);print(name,a.shape,os.path.getsize(O+name+'.avif')//1024,'KB');Image.fromarray(np.clip(a*255,0,255).astype(np.uint8)).resize((1920,round(PH*.3))).save(S+f'v/tmp/room-{name}.png')
