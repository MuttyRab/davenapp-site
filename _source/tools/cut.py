import sys
from PIL import Image
f,h,cols,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
i=Image.open(f).convert('RGB');n=-(-i.height//h);print(i.size,n)
for k in range(0,n,cols):
    s=Image.new('RGB',((i.width+16)*cols,h),(255,0,255))
    for j in range(cols):
        if k+j<n:s.paste(i.crop((0,(k+j)*h,i.width,min(i.height,(k+j+1)*h))),((i.width+16)*j,0))
    s.save(f'{out}-{k//cols}.png')
