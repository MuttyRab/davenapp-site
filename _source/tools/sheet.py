# sheet.py <prefix> <out> <width of one> <across>
import sys,glob;from PIL import Image
F=sorted(glob.glob(sys.argv[1]+'-*.png'));w=int(sys.argv[3]);n=int(sys.argv[4]);I=[Image.open(f).convert('RGB') for f in F];h=round(w*I[0].height/I[0].width);o=Image.new('RGB',(w*n+4*n,(h+4)*-(-len(I)//n)))
for k,i in enumerate(I):o.paste(i.resize((w,h),Image.LANCZOS),(k%n*(w+4),k//n*(h+4)))
o.save(sys.argv[2])
