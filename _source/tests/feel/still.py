import sys,glob,numpy as np;from PIL import Image
fs=sorted(glob.glob(sys.argv[1]+'/*.png'));pv=None;run=[];out=[]
for f in fs:
    a=np.asarray(Image.open(f).convert('RGB').resize((256,int(256*Image.open(f).height/Image.open(f).width)),3),np.float32);y=int(f.split('/')[-1][:-4])
    if pv is not None:
        d=np.abs(a-pv).mean(2);m=d.mean();s=(d>6).mean()*100;out.append((y,m,s))
    pv=a
m=np.array([o[1] for o in out]);print('steps',len(out),'mean change',m.mean().round(2),'median',np.median(m).round(2),'below 0.6:',[(o[0],round(float(o[1]),2),round(float(o[2]),1)) for o in out if o[1]<.6])
