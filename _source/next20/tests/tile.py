import sys,glob;from PIL import Image as I
d,c,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);f=sorted(glob.glob(d+'/s*.png'));m=[I.open(x).convert('RGB') for x in f];h=round(w*m[0].height/m[0].width);r=-(-len(m)//c);o=I.new('RGB',(c*(w+4),r*(h+4)),'red')
for i,x in enumerate(m):o.paste(x.resize((w,h),1),(i%c*(w+4),i//c*(h+4)))
o.save(d+'/t.png')
