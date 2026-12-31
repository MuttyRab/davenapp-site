# the plain wall of the same room with the window's light on it, for the parts of the page that are only read
import sys;sys.path.insert(0,'/tmp/claude-0/s/286183541315/scratchpad/b3d')
from seforim import *
spp,scale=int(sys.argv[1]),int(sys.argv[2])
s=reset(spp=spp,w=2400,h=1500,threads=4);s.render.resolution_percentage=scale;s.view_settings.look='AgX - Medium High Contrast'
w=mat('wall',hexl('#6a5236'),.9);noise_bump(w,14,.35,.02,hexl('#4a3822'),1.1,12)
bpy.ops.mesh.primitive_plane_add(size=80,location=(0,290*M,0),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(w)
world((.75,.62,.48),.10)
g,su=gobo(-56,33,(110,290,150),250,390,(1,3),1300);su.data.energy=9;su.data.color=(1,.76,.48);su.data.angle=math.radians(1.6)
light('AREA','rim',30,(1,.70,.38),(520,-120,430),size=260,look=(160,290,120))
cam((0,-980,120),(0,290,120),40)
render(S+'lit/wall.png')
