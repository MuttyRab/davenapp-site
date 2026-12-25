import sys
from PIL import Image
out,w,h,src=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4:]
s=Image.new('RGB',((w+12)*len(src),h),(255,0,255))
for k,n in enumerate(src):
    i=Image.open(n).convert('RGB');print(n,i.size);i=i.resize((w,i.height*w//i.width),Image.LANCZOS).crop((0,0,w,min(h,i.height*w//i.width)));s.paste(i,(k*(w+12),0))
s.save(out)
