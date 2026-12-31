# the wall the day's letters hang on, wide: the 1000 x 800 pictures of num3.py lie on it to the pixel, centred at (CX, CY)
import sys;sys.path.insert(0,'/tmp/claude-0/s/286183541315/scratchpad/b3d')
from things import *
spp,scale,th=map(int,sys.argv[1:4]);W,H,CX,CY=2400,1500,1760,730
s=reset(spp=spp,w=W,h=H,threads=th);s.render.resolution_percentage=scale;s.view_settings.look='AgX - Medium High Contrast'
w=mat('wall',hexl('#54422d'),.92);noise_bump(w,14,.35,.02,hexl('#413221'),1.1,12);l=mat('ledge',hexl('#33261a'),.30);noise_bump(l,34,.08,.003,hexl('#281d13'),2.2,12)
import things;_he=things.he
things.he=lambda n:(lambda q:q[0]+'\u00a0'+q[1] if len(q)==2 else q[0])([c for c in _he(n) if c not in '״"׳\''])
bpy.ops.mesh.primitive_plane_add(size=80,location=(0,130*M,0),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(w)
g=antique();g.node_tree.nodes['Principled BSDF'];world((.95,.82,.66),.22);gb,su=gobo(-46,30,(0,130,66),250,290,(1,1),800);su.data.energy=17;su.data.color=(1,.78,.50)
windowcard((-420,-560,300),(0,0,60),420,560,4.5,(1,.90,.70));light('AREA','rim',9,(1,.80,.54),(260,-60,170),size=16,size_y=240,look=(0,100,60));light('AREA','soft',9,(1,.84,.62),(-60,-560,300),size=200,look=(0,120,60))
c=cam((44,-640,74),(0,120,66),92)
c.data.sensor_fit='HORIZONTAL';c.data.lens=92*1000/W;c.data.shift_x=(W/2-CX)/W;c.data.shift_y=(CY-H/2)/W
render(S+(sys.argv[4] if len(sys.argv)>4 else 'num3/wall.png'));print('WALL')
