import sys;from PIL import Image
B='/tmp/claude-0/s/286183541315/scratchpad/v/tmp/';w,n,per=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);k=1896//per-4
I=[Image.open(B+f'ss/sh-{w}-{i:02d}.png').convert('RGB') for i in range(n)]
h=int(I[0].height*k/I[0].width);s=Image.new('RGB',(1896,(h+3)*((n+per-1)//per)))
for i,im in enumerate(I): s.paste(im.resize((k,h)),((i%per)*(k+4),(i//per)*(h+3)))
s.save(B+'q.png')
