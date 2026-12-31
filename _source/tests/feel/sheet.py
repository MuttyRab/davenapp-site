import sys,glob
from PIL import Image
d,o,st,W=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);fs=sorted(glob.glob(d+'/*.jpg'))[::st];w=int(sys.argv[5]) if len(sys.argv)>5 else 320
i=Image.open(fs[0]);h=round(i.height*w/i.width);s=Image.new('RGB',(W*(w+4),((len(fs)+W-1)//W)*(h+4)))
for k,f in enumerate(fs):s.paste(Image.open(f).resize((w,h),1),(k%W*(w+4),k//W*(h+4)))
s.save(o);print(len(fs),s.size)
