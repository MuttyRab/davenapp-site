import sys;from PIL import Image
o,w,cols=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);I=[Image.open(f).convert('RGB') for f in sys.argv[4:]]
I=[i.resize((w,round(i.height*w/i.width)),Image.LANCZOS) for i in I];h=max(i.height for i in I);r=-(-len(I)//cols)
c=Image.new('RGB',(cols*(w+8),r*(h+8)),(255,0,255))
for k,i in enumerate(I):c.paste(i,(k%cols*(w+8),k//cols*(h+8)))
c.save(o)
