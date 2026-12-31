# what is on the held phone while the film is at a moment: Tehillim, the Haggadah, or the one following the other up the glass under the phone's own status line; as a light, for handlay.py
import numpy as np,cv2,os
H_=os.path.dirname(os.path.abspath(__file__));P=None;BAR=190                                   # the status line: 82 of 1130 on the site's own pages
WARM=np.float32([1,.975,.93])*.93                                                             # as every phone on the site: leaves.py
def lin(a):return np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4).astype(np.float32)
def ease(v):v=min(1,max(0,v));return v*v*(3-2*v)
def screen(v):
    global P
    if P is None:P=[cv2.imread(f'{H_}/s-{n}.png')[...,::-1] for n in('teh','hag')]
    g=ease(v);h=P[0].shape[0];y=int(round(g*h));s=np.concatenate(P)[y:y+h].copy();s[:BAR]=P[int(g>.5)][:BAR];a=lin(s.astype(np.float32)/255*WARM);paper=np.median(a[::40,::40].reshape(-1,3),0);return a*np.clip(a/paper,.002,1)**.25   # this scene's view lifts black ink: it is laid on a little darker
