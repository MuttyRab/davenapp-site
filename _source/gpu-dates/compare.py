#!/usr/bin/env python3
# frame against frame: compare.py <reference folder> <new folder> [--floor <folder of the same frames from the processor with another seed>] [--sheet out.png]
# light  : mean difference of the whole picture and the worst of 12x8 patches (0-255)
# texture: fine detail kept, as a ratio of energy above 1/6 of the finest scale (1 = same)
# faults : largest difference after a 9 px blur (0-255): noise is gone by then, so what is left is a real change of shape, a blotch or a firefly
# ssim   : 1 = the same
import os,sys,json,argparse
import cv2,numpy as np
def load(p):
    if p.endswith('.exr'):                                                                  # OpenCV is often built without this format; Blender always reads it
        import bpy
        i=bpy.data.images.load(os.path.abspath(p));i.colorspace_settings.name='Non-Color';w,h=i.size;a=np.empty(w*h*4,np.float32);i.pixels.foreach_get(a);a=a.reshape(h,w,4)[::-1,:,2::-1].copy()
    else:
        a=cv2.imread(p,cv2.IMREAD_UNCHANGED)
        if a is None:raise SystemExit('cannot read '+p)
        a=a[...,:3].astype(np.float32)
    if p.endswith('.exr'):a=255*np.clip(1-np.exp(-np.maximum(a,0)*1.1),0,1)**(1/2.2)       # linear light, seen through a plain film curve
    elif a.max()>300:a/=257
    return a
def ssim(a,b):
    a,b=(cv2.cvtColor(x,cv2.COLOR_BGR2GRAY) for x in(a,b));g=lambda x:cv2.GaussianBlur(x,(11,11),1.5);A,B=g(a),g(b);va,vb,c=g(a*a)-A*A,g(b*b)-B*B,g(a*b)-A*B
    return float((((2*A*B+6.5)*(2*c+58.5))/((A*A+B*B+6.5)*(va+vb+58.5))).mean())
def cmp(a,b):
    d=b-a;m=cv2.resize(d,(12,8),interpolation=cv2.INTER_AREA);hi=lambda x:float(((x-cv2.GaussianBlur(x,(0,0),2))**2).mean());bl=np.abs(cv2.blur(d,(9,9))).max(2)
    return dict(psnr=round(float(10*np.log10(255**2/max(1e-6,(d*d).mean()))),2),ssim=round(ssim(a,b),5),light=round(float(d.mean()),3),light_patch=round(float(np.abs(m).max()),2),texture=round(hi(b)/max(1e-9,hi(a)),4),fault_max=round(float(bl.max()),2),fault_999=round(float(np.percentile(bl,99.9)),2))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('ref');p.add_argument('new');p.add_argument('--floor');p.add_argument('--sheet');q=p.parse_args();out={};tiles=[]
    for r,_,fs in sorted(os.walk(q.ref)):
        for f in sorted(fs):
            n=os.path.relpath(os.path.join(r,f),q.ref);b=os.path.join(q.new,n)
            if not f.endswith(('.png','.exr')) or not os.path.exists(b):continue
            A,Bb=load(os.path.join(r,f)),load(b)
            if A.shape!=Bb.shape:print(n,'DIFFERENT SIZE',A.shape,Bb.shape);continue
            out[n]={'new':cmp(A,Bb)}
            print(f'{n:20s}',out[n]['new'],flush=True)
            if q.floor and os.path.exists(os.path.join(q.floor,n)):out[n]['floor']=cmp(A,load(os.path.join(q.floor,n)));print(' '*13+'floor  ',out[n]['floor'])
            if q.sheet:s=lambda x:cv2.resize(x,(520,round(520*x.shape[0]/x.shape[1])),interpolation=cv2.INTER_AREA);t=np.hstack([s(A),s(Bb),s(np.clip(128+8*(Bb-A),0,255))]);tiles.append(t)
    json.dump(out,open(os.path.join(q.new,'compare.json'),'w'),indent=1)
    if q.sheet and tiles:cv2.imwrite(q.sheet,np.vstack(tiles).astype(np.uint8))
