import sys;from PIL import Image
R=[]
for a in sys.argv[1:]:
    n,x0,y0,x1,y1=a.split(',');box=[float(v) for v in(x0,y0,x1,y1)]
    for k in range(6):
        i=Image.open(f'pr/{n}-{k}.jpg');W,H=i.size;c=i.crop((int(box[0]*W),int(box[1]*H),int(box[2]*W),int(box[3]*H)));R.append(c.resize((380,int(380*c.height/c.width)),1))
w=6*384;rows=[max(R[r*6+k].height for k in range(6)) for r in range(len(R)//6)];s=Image.new('RGB',(w,sum(rows)+4*len(rows)));y=0
for r,h in enumerate(rows):
    for k in range(6):s.paste(R[r*6+k],(k*384,y))
    y+=h+4
s.save('prs.png');print(s.size)
