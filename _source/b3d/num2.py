# every day of the Hebrew month as gilt letters standing in the same room
import sys;sys.path.insert(0,'/tmp/claude-0/s/286183541315/scratchpad/b3d')
from things import *
spp,scale,th=map(int,sys.argv[1:4]);days=[int(x) for x in sys.argv[4].split(',')]
s=reset(spp=spp,w=1000,h=800,threads=th);s.render.resolution_percentage=scale;s.view_settings.look='AgX - Medium High Contrast'
w=mat('wall',hexl('#54422d'),.92);noise_bump(w,14,.35,.02,hexl('#413221'),1.1,12);l=mat('ledge',hexl('#33261a'),.30);noise_bump(l,34,.08,.003,hexl('#281d13'),2.2,12)
bpy.ops.mesh.primitive_plane_add(size=80,location=(0,130*M,0),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(w);box('ledge',-3000,3000,-420,135,-90,0,l,3)
g=antique();world((.75,.75,.9),.05);gb,su=gobo(-46,30,(-10,70,70),210,250,(2,3),800);su.data.energy=12;su.data.color=(1,.78,.50)
windowcard((-420,-560,300),(0,0,60),420,560,3.0,(1,.90,.70));light('AREA','rim',10,(1,.80,.54),(260,-60,170),size=16,size_y=240,look=(0,0,60));light('AREA','soft',5,(1,.82,.6),(60,-560,240),size=200,look=(0,0,60))
c=cam((16,-660,104),(0,0,59),97)
for n in days:
    e=letters(n,92 if n%10 and n>10 else 104,g,22,196);e.rotation_euler=(0,0,math.radians(7));e.location=(0,-30*M,0)
    render(S+f'num2/{n}.png')
    for o in list(e.children)+[e]:bpy.data.objects.remove(o,do_unlink=True)
    print('NUM',n,flush=True)
