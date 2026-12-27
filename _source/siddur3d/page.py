# the pages of the app laid on the bare paper of a finished picture, in linear light, then through the scene's own view transform
import sys,json,os,numpy as np,cv2,bpy,OpenEXR
def read(p):
    c=OpenEXR.File(p,separate_channels=True).parts[0].channels;return np.stack([c[k].pixels.astype(np.float32) for k in 'RGB'],-1)
def ratio(img):                                                                              # a page as it takes the light away from bare paper: 1 where there is nothing printed
    a=img.astype(np.float32)/255;return np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4).astype(np.float32)
def lay(name,pages):                                                                         # pages: {1:left, 2:right, 3:front of the leaf, 4:its back}, each a ratio in linear light, or none
    a=read(name+'.exr');h,w=a.shape[:2];z=np.load(name+'-uv.npz');ID,U,V=z['id'],z['u']/65535,1-z['v']/65535;K=np.ones(ID.shape+(3,),np.float32);side={4:1,5:1,8:2,9:2,12:4,13:3,20:5,21:5,24:6,25:6}                       # of the leaf on its way, 13 is the face that lies up on the left half, 12 the one that lies up on the right
    for code,k in side.items():
        t=pages.get(k);m=ID==code
        if t is None or not m.any():continue
        ys,xs=np.where(m);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;u=U[y0:y1,x0:x1];v=V[y0:y1,x0:x1]
        if code==12:u=1-u
        # as coarse as the picture needs it: no finer than its points stand apart
        q=m[y0:y1,x0:x1];du=np.abs(np.diff(v,axis=0))[q[1:]&q[:-1]];step=max(1.,float(np.median(du))*t.shape[0]) if du.size else 1.;s=min(1.,1/step);tt=cv2.resize(t,None,fx=s,fy=s,interpolation=cv2.INTER_AREA) if s<1 else t
        r=cv2.remap(tt,(u*tt.shape[1]-.5).astype(np.float32),(v*tt.shape[0]-.5).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);K[y0:y1,x0:x1][q]=r[q]
    return a*cv2.resize(K,(w,h),interpolation=cv2.INTER_AREA)
def view(a,j,out):
    s=bpy.context.scene;v=s.view_settings;s.display_settings.display_device='sRGB';v.view_transform='AgX';v.look,v.exposure,v.gamma=j['view'][1:];h,w=a.shape[:2];s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB';s.render.image_settings.color_depth='8';s.render.dither_intensity=0
    i=bpy.data.images.new('x',w,h,float_buffer=True,alpha=False);i.pixels.foreach_set(np.concatenate([a[::-1],np.ones((h,w,1),np.float32)],-1).astype(np.float32).ravel());i.save_render(out,scene=s);bpy.data.images.remove(i)
