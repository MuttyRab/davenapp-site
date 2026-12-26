# writes where the glass of the phone stands in every picture of the window film into the heading of its rolls (nothing is drawn again), and the lists themselves as pictures
import json,struct,os,sys
from PIL import Image,ImageDraw
S='/tmp/claude-0/s/286183541315/scratchpad/';G9=S+'gpu/r9/got/full/';R=S+'w21/assets/roll/'
for f,src in(('desk','desk'),('port','port'),('mini','port')):
    p=R+f'window-{f}.roll';b=open(p,'rb').read();k=struct.unpack('>I',b[:4])[0];h=json.loads(b[4:4+k]);c=[]
    for i in range(h['n']):
        o=json.load(open(G9+f'sill/{src}-{i:03d}.json'));o=o if isinstance(o,dict) else dict(c=o);c.append([round(v,4) for q in o['c'] for v in q])
    h['c']=c;j=json.dumps(h,separators=(',',':')).encode();open(p,'wb').write(struct.pack('>I',len(j))+j+b[4+k:]);print(f,len(c),c[0],c[60],len(j)-k)
for k in 'aceikl':
    o=S+f'w21/assets/app/zman-{k}.avif';i=Image.open(S+f'cap3/w-{k}.png').convert('RGB');ImageDraw.Draw(i).rounded_rectangle((417,40,789,148),54,fill=(0,0,0));i.resize((804,1748),Image.LANCZOS).save(o,quality=62,speed=3);print(k,os.path.getsize(o))
