# Three phones on one ledge in morning sun, for the guide's three questions. One wide picture whose thirds stand on their own.   three.py <out.png> <spp> <scale%> <threads>
import os,sys,json;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from things import *
out,spp,scale,th=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
s=reset(spp=spp,w=2400,h=1000,threads=th);s.view_settings.look='AgX - Medium High Contrast';s.cycles.sample_clamp_indirect=4
w=mat('wall',hexl('#c3a06a'),.92);noise_bump(w,5,.35,.02,hexl('#a98752'),1.6,12);l=mat('ledge',hexl('#7a5a34'),.34);noise_bump(l,9,.08,.003,hexl('#5e4326'),5,12)
bpy.ops.mesh.primitive_plane_add(size=60,location=(0,150*M,0),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(w);box('ledge',-3000,3000,-420,155,-90,0,l,3)
g,su=gobo(-38,33,(10,120,85),560,360,(4,1),800);su.data.energy=8;su.data.color=(1,.87,.62)
windowcard((-1150,-420,330),(0,0,60),420,560,4,(1,.92,.72),(3,1));world((1,.90,.72),.30)
STEP=146;C=[]
for i in(-1,0,1):
    p,sc=iphone(None);a=math.radians(6);p.location=((i*STEP)*M,-62*M,(74.8*math.cos(a)+4*math.sin(a)+.2)*M);p.rotation_euler=(math.pi/2-a,0,math.radians(-9));C.append(sc)
for m in bpy.data.materials:
    if m.name.startswith('bezel'):m.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=.12
light('AREA','rimR',9,(1,.86,.68),(420,-130,150),size=14,size_y=260,look=(0,-60,70))
LENS=110;H=184;W_=H*2.4;dist=W_*LENS/36;c=cam((0,-62-dist,100),(0,-62,75),LENS);c.data.sensor_fit='HORIZONTAL';c.data.dof.use_dof=True;c.data.dof.focus_distance=(dist)*M;c.data.dof.aperture_fstop=.9
s.render.resolution_percentage=scale;bpy.context.view_layer.update();json.dump([corners(x) for x in C],open(out[:-4]+'.json','w'));render(out);print('THREE',out,flush=True)
