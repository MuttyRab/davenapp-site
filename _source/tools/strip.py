# pictures from a recording: strip.py <recording> <out> <scene> <from s> <to s> <count> <cols> <width>
import sys,json,subprocess,os
from PIL import Image
r,o,k,a,b,n,c,w=sys.argv[1:9];a,b,n,c,w=float(a),float(b),int(n),int(c),int(w);j=json.load(open(r+'/log.json'));t0=j['shots'][0];m=dict((x[0],x[1]) for x in j['marks']).get(k,0);im=[]
for i in range(n):
    t=m+a+(b-a)*i/(n-1);q=min(range(len(j['shots'])),key=lambda q:abs(j['shots'][q]-t0-t));p=Image.open(f'{r}/{q:05d}.jpg');im.append(p.resize((w,round(p.height*w/p.width))))
h=im[0].height;s=Image.new('RGB',(c*(w+4),((n+c-1)//c)*(h+4)))
for i,p in enumerate(im):s.paste(p,((i%c)*(w+4),(i//c)*(h+4)))
s.save(o)
