# phone lying on the ivory ledge in window light
import sys;sys.path.insert(0,'/tmp/claude-0/s/286183541315/scratchpad/b3d')
from room import *
fmt,spp,scale,th=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);D=fmt=='desk'
s=reset(spp=spp,w=1300 if D else 1000,h=1500 if D else 1160,threads=th);s.render.resolution_percentage=scale;s.view_settings.look='AgX - Medium High Contrast'
from seforim import leather;l=mat('desk',hexl('#2a1e14'),.38);noise_bump(l,60,.22,.003,hexl('#372819'),1.6,10);bpy.ops.mesh.primitive_plane_add(size=80);bpy.context.object.data.materials.append(l)
p,sc=iphone(None);p.rotation_euler=(0,0,math.radians(-24));p.location=(6*M,0,5.6*M)
world((.80,.66,.5),.4)
g,su=gobo(-62,34,(10,6,0),180,260,(2,3),700);su.data.energy=19;su.data.color=(1,.74,.46)
c=cam((-20,-250,330),(4,-2,0),78 if D else 74)
json.dump({'c':corners(sc)},open(S+f'exr/flatd-{fmt}.json','w'));render(S+f'look/desk-{fmt}.png')
