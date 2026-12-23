# the watch on the ivory ledge, in window light, seen from the other side
import sys;sys.path.insert(0,'/tmp/claude-0/s/286183541315/scratchpad/b3d')
from watch import *
fmt,spp,scale,th=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);D=fmt=='desk'
s=reset(spp=spp,w=1920 if D else 1000,h=1000 if D else 1250,threads=th);s.render.resolution_percentage=scale;s.view_settings.look='AgX - Medium High Contrast'
w,l=stone('ivory');bpy.ops.mesh.primitive_plane_add(size=60,location=(0,170*M,0),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(w)
box('ledge',-2000,2000,-400,172,-90,0,l,3)
p,sc=watch(None,'#c6a878');X=48 if D else 0;p.rotation_euler=(math.radians(80),0,math.radians(20));p.location=(X*M,0,33.6*M);ground(p)
world((.75,.82,1),.24);windowcard((X-240,-640,260),(X,0,34),260,340,1.5,(.96,.95,1))
g,su=gobo(-48,30,(X+16,90,56),150,190,dist=700);su.data.energy=9;su.data.color=(1,.80,.55)
light('AREA','strip',2.2,(1,.93,.82),(X+120,-240,90),size=12,size_y=190,look=(X,0,34))
light('AREA','rim',12,(1,.86,.66),(X-140,90,120),size=26,size_y=170,look=(X,0,30))
c=cam((X+14,-330,70),(X,0,34),88 if D else 80,sx=-.12 if D else 0,sy=.0 if D else .12)
json.dump({'c':wcorners(sc)},open(S+f'exr/watch2-{fmt}.json','w'));render(S+f'look/watch2-{fmt}.png')
