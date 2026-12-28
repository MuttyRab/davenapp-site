# the empty wall, with the window's light on it: headers for the quiet pages
import sys;sys.path.insert(0,'/tmp/claude-0/s/286183541315/scratchpad/b3d')
from room import *
fmt,spp,scale,th=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);D=fmt=='desk'
s=reset(spp=spp,w=1920 if D else 1000,h=760 if D else 1000,threads=th);s.render.resolution_percentage=scale;s.view_settings.look='AgX - Medium High Contrast'
w,l=stone('ivory');bpy.ops.mesh.primitive_plane_add(size=60,location=(0,130*M,0),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(w)
box('ledge',-2000,2000,-300,135,-90,0,l,3)
world((.75,.80,1),.07)
g,su=gobo(-46,24,((130 if D else 40),130,(96 if D else 60)),200,230);su.data.energy=9;su.data.color=(1,.76,.50)
c=cam((0,-760,90),(0,130,92 if D else 100),62 if D else 82);render(S+f'look/wall-{fmt}.png')
