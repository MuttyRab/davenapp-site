import sys,glob
from PIL import Image
pre,w,cols=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);F=sorted(glob.glob(pre+'-*.png'));I=[Image.open(f).convert('RGB') for f in F];h=round(I[0].height*w/I[0].width)
im=Image.new('RGB',(cols*(w+4),-(-len(I)//cols)*(h+4)))
for i,x in enumerate(I):im.paste(x.resize((w,h),1),(i%cols*(w+4),i//cols*(h+4)))
im.save(pre+'.png')
