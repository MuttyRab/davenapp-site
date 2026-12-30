# python enc.py <folder with v-room.png, v-lit.png> <assets/film>
import sys,os
from PIL import Image
d,o=sys.argv[1:3]
for k in ('room','lit'):
    a=Image.open(f'{d}/v-{k}.png').convert('RGB').resize((2000,900),Image.LANCZOS)
    for n,im in (('desk',a),('port',a.crop((520,60,1480,828)))):
        f=f'{o}/keepday2-{k}-{n}.avif';im.save(f+'.t','AVIF',quality=82,speed=3);os.replace(f+'.t',f);print(f.split('/')[-1],os.path.getsize(f)//1024,'KB',im.size)
