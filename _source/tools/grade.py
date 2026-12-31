import numpy as np,os,json
os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'
S='/tmp/claude-0/s/286183541315/scratchpad/'
def exr(p):
    import bpy
    i=bpy.data.images.load(p,check_existing=False);w,h=i.size;a=np.empty(w*h*4,np.float32);i.pixels.foreach_get(a);bpy.data.images.remove(i);return a.reshape(h,w,4)[::-1,:,:3].copy()
def film(x,exp=1.0):
    # filmic shoulder with gentle desaturation of highlights
    x=np.maximum(x*exp,0);l=x@np.array([.2126,.7152,.0722],np.float32);l=l[...,None]
    k=np.clip((l-.55)/3.0,0,1)**.8*.55;x=x*(1-k)+l*k
    a,b,c,d,e=2.51,.03,2.43,.59,.14;y=np.clip((x*.62*(a*x*.62+b))/(x*.62*(c*x*.62+d)+e),0,1)
    return np.where(y<=.0031308,12.92*y,1.055*y**(1/2.4)-.055)
def lerp(keys,t):
    ts=[k[0] for k in keys];return np.array([np.interp(t,ts,[k[1][j] for k in keys]) for j in range(len(keys[0][1]))],np.float32)
# t: 0 = 8:02 AM ... .8 = 4:04 PM, .88 candle lighting, 1 = night
SUN=[(0,(1.22,.92,.66)),(.18,(1.22,1.02,.82)),(.42,(1.16,1.05,.92)),(.62,(1.16,.94,.68)),(.78,(1.15,.66,.34)),(.86,(.70,.32,.14)),(.92,(.10,.038,.016)),(.95,(0,0,0)),(1,(0,0,0))]
SKY=[(0,(.40,.40,.44)),(.42,(.50,.49,.49)),(.7,(.38,.36,.37)),(.80,(.24,.23,.27)),(.88,(.13,.15,.24)),(.95,(.055,.075,.145)),(1,(.040,.055,.115))]
CAN=[(0,(0,0,0)),(.845,(0,0,0)),(.875,(1.1,.60,.25)),(.93,(2.2,1.20,.50)),(1,(2.5,1.36,.56))]
def compose(fill,can,sun,t,sg=1.0,fg=1.0,cg=1.0):
    x=fill*lerp(SKY,t)*fg
    if sun is not None:x=x+sun*lerp(SUN,t)*sg
    c=lerp(CAN,t)
    if c[0]>0:x=x+can*c*cg
    return x
def bloom(x,amt=.10):
    import cv2
    H,W=x.shape[:2];h=np.minimum(np.maximum(x-1.4,0),14)
    if h.max()<=0:return x
    h=cv2.resize(h,(W//4,H//4),interpolation=cv2.INTER_AREA);o=0
    for s,w in((H/640,.5),(H/180,.3),(H/56,.2)):o=o+cv2.GaussianBlur(h,(0,0),s)*w
    o=cv2.resize(o,(W,H),interpolation=cv2.INTER_CUBIC)
    return x+o*amt*np.array([1,.74,.44],np.float32)*3
