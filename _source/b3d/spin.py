# phone turntable on transparency: one full turn, dark glass, screen corners per frame
import sys;sys.path.insert(0,'/tmp/claude-0/s/286183541315/scratchpad/b3d')
from room import *
N=int(sys.argv[1]);spp=int(sys.argv[2]);scale=int(sys.argv[3]);th=int(sys.argv[4]);only=[int(x) for x in sys.argv[5].split(',')] if len(sys.argv)>5 else range(N)
s=reset(spp=spp,w=620,h=1000,threads=th);s.render.resolution_percentage=scale;s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA'
s.view_settings.look='AgX - Medium High Contrast'
p,sc=iphone(None)
world((.8,.78,.8),.35)
light('AREA','key',52,(1,.84,.62),(-230,-240,230),size=80,look=(0,0,0))
light('AREA','rim',60,(1,.74,.44),(210,120,60),size=30,size_y=260,look=(0,0,0))
light('AREA','rimL',40,(.86,.92,1),(-200,140,40),size=26,size_y=260,look=(0,0,0))
light('AREA','front',9,(1,.93,.82),(90,-330,40),size=26,size_y=260,look=(0,0,0))
light('AREA','top',26,(1,.90,.74),(0,-60,260),size=160,size_y=40,look=(0,0,0))
c=cam((0,-760,26),(0,0,0),160);C={}
base=-22
for i in range(N):
    a=base+360*i/N;p.rotation_euler=(math.radians(90),0,math.radians(a));bpy.context.view_layer.update()
    cs=corners(sc);n=(sc.matrix_world.to_3x3()@Vector((0,0,1)));v=(c.location-sc.matrix_world.translation).normalized();C[i]={'c':cs,'f':round(n.normalized().dot(v),3)}
json.dump(C,open(S+'exr/spin.json','w'))
import os;os.makedirs(S+'spin',exist_ok=True)
for i in only:
    p.rotation_euler=(math.radians(90),0,math.radians(base+360*i/N));render(S+f'spin/{i:02d}.png');print('DONE',i,flush=True)
