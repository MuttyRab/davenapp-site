# ALL OF IT ON ONE TABLE: what is free (Tehillim and the siddur) on the left, the Premium volumes on the right, for the place where the prices stand. One still, no device in it, so no screen to keep apart.
# python row.py <spp> <scale%> <threads> <out.png>     same table, light, leather and gilding as ../gpu-between/between.py
import sys,os;H=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H+'/../gpu-days/b3d']
from seforim import *
spp,scale,th,O=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
s=reset(spp=spp,w=2400,h=960,threads=th);s.render.resolution_percentage=scale;s.view_settings.look='AgX - Medium High Contrast'
w=mat('wall',hexl('#6a5236'),.9);noise_bump(w,14,.35,.02,hexl('#4a3822'),1.1,12)
l=mat('ledge',hexl('#2a1d12'),.24);noise_bump(l,40,.06,.002,hexl('#3a2919'),2.4,12)
bpy.ops.mesh.primitive_plane_add(size=80,location=(0,290*M,0),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(w)
box('ledge',-3500,3500,-420,295,-90,0,l,3)
G,P=gilt(),pages()
L={'green':leather('green','#0c3320','#082217'),'wine':leather('wine','#450e14','#300a0e'),'navy':leather('navy','#182a4e','#101d38'),'tan':leather('tan','#6d3b17','#522a0f'),'black':leather('black','#1a1510','#100d0a'),'olive':leather('olive','#3d3c1e','#2d2c17')}
a=book('סידור',50,236,162,L['green'],G,P,'סידור');b=book('תהלים',38,204,140,L['wine'],G,P,'תהלים')
a.rotation_euler=(0,0,math.radians(58));a.location=(-150*M,0,0);b.rotation_euler=(0,0,math.radians(50));b.location=(-300*M,52*M,0)
x=82
for i,(t,T,h,c) in enumerate([('מחזור',56,228,'wine'),('סליחות',42,214,'black'),('קינות',34,206,'navy'),('דף יומי',58,240,'olive'),('פרק שירה',36,222,'tan')]):
    q=book(t,T,h,158,L[c],G,P);q.location=((x+T/2)*M,(26 if i%2 else 20)*M,0);x+=T+1.6
world((.75,.62,.48),.17)
g,su=gobo(-50,29,(20,60,130),600,470,(2,3),900);su.data.energy=13;su.data.color=(1,.76,.48)
light('AREA','rim',60,(1,.70,.38),(420,120,330),size=160,look=(60,0,120));light('AREA','soft',46,(1,.82,.6),(-60,-620,260),size=320,look=(0,0,110))
light('AREA','key',52,(1,.80,.52),(0,-420,430),size=60,look=(150,0,120));light('AREA','left',24,(1,.80,.52),(-420,-420,430),size=60,look=(-270,0,120))
c=cam((0,-1130,150),(0,-130,150),47,sx=0,sy=-.028);c.data.dof.use_dof=True;c.data.dof.focus_distance=1130*M;c.data.dof.aperture_fstop=5.6
s.render.filepath=os.path.abspath(O);s.render.image_settings.file_format='PNG';s.render.image_settings.color_depth='16';bpy.ops.render.render(write_still=True)
