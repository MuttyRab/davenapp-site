# swap.py <layers.exr> <moment.json> <screen art> <out.png> [strength]     a screen put into a finished moment, in scene-linear light, then through the scene's own view transform
# picture = base + strength x gain x page(u, v) + the sum over the zones of the screen of spill x (the page's mean light in that zone)
import sys,json,numpy as np,cv2
import bpy,OpenEXR
from glass import crop,look,rays,shown,means
def read(p):
    return {f'{q.name()}.{k}':v.pixels.astype(np.float32) for q in OpenEXR.File(p,separate_channels=True).parts for k,v in q.channels.items()}
def rgb(D,n):return np.stack([D[f'{n}.{c}'] for c in 'RGB'],-1)
def linear(p):
    # the page is read as Cycles reads it: its cubic goes over the colours as they are written in the file, and only then come they into linear light
    a=cv2.imread(p,cv2.IMREAD_COLOR)[...,::-1].astype(np.float32)/255;k=np.float32([1,4,1])/6;a=cv2.sepFilter2D(a,-1,k,k,borderType=cv2.BORDER_REPLICATE);return np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4).astype(np.float32)
def onglass(tex,j,w,h,n=640):
    """the page as this very camera sees it: every pixel a mean over its own small window and over the whole lens, of what shines there, so small text neither shimmers nor goes softer than in a full render"""
    th,tw=tex.shape[:2];o=np.zeros((h,w,3),np.float32);x0,y0,x1,y1=crop(j,w,h);Y,X=np.mgrid[y0:y1,x0:x1].astype(float);W=0;a=0
    for dx,dy,lx,ly,g in rays(n):
        u,v=look(j,w,h,X+.5+dx,Y+.5+dy,lx,ly);q=(g*shown(u,v)).astype(np.float32);W=W+q
        a=a+q[...,None]*cv2.remap(tex,(np.clip(u,0,1)*tw-.5).astype(np.float32),(np.clip(v,0,1)*th-.5).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    o[y0:y1,x0:x1]=a/np.maximum(W,1e-9)[...,None];return o
def compose(D,j,art,strength=None):
    base=rgb(D,'base');h,w=base.shape[:2];t=linear(art) if isinstance(art,str) else art;s=j['strength'] if strength is None else strength;G=np.zeros((h,w,1),np.float32);x0,y0,x1,y1=crop(j,w,h);G[y0:y1,x0:x1,0]=D['gain.Y']
    return base+s*G*onglass(t,j,w,h)+sum(s/j['strength']*rgb(D,f'spill{i}')*q for i,q in enumerate(means(t)))
def view(a,j,out):
    s=bpy.context.scene;v=s.view_settings;v.view_transform,v.look,v.exposure,v.gamma=j['view'];h,w=a.shape[:2];s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB';s.render.image_settings.color_depth='8';s.render.dither_intensity=j.get('dither',1)   # the fine grain a full render is saved with
    i=bpy.data.images.new('x',w,h,float_buffer=True,alpha=False);i.pixels.foreach_set(np.concatenate([a[::-1],np.ones((h,w,1),np.float32)],-1).astype(np.float32).ravel());i.save_render(out,scene=s);bpy.data.images.remove(i)
if __name__=='__main__':
    D=read(sys.argv[1]);j=json.load(open(sys.argv[2]));view(compose(D,j,sys.argv[3],float(sys.argv[5]) if len(sys.argv)>5 else None),j,sys.argv[4])
