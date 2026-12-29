import sys;sys.path.insert(0,'/tmp/claude-0/s/286183541315/scratchpad/b3d')
from kit import *
s=reset(spp=48,w=1200,h=900)
world((.05,.05,.055),1)
p,sc=iphone(S+'cap3/fri-am.png',1.0);p.rotation_euler=(math.radians(90),0,math.radians(-28));p.location=(-.45,0,.75)
q,s2=iphone(S+'cap3/fri-gate.png',1.0);q.rotation_euler=(math.radians(90),0,math.radians(152));q.location=(.5,.2,.75)
f=mat('floor',(.03,.03,.028),.35);bpy.ops.mesh.primitive_plane_add(size=40);bpy.context.object.data.materials.append(f)
light('AREA','k',14,(1,.86,.66),(-220,-160,260),size=120,look=(0,0,70));light('AREA','r',12,(.8,.88,1),(260,120,160),size=40,size_y=240,look=(0,0,70));light('AREA','t',6,(1,1,1),(0,-60,330),size=200,size_y=30,look=(0,0,70))
cam((0,-620,120),(0,0,72),105);render(S+'look.png')
