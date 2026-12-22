# one move along one shelf: the free siddur and Tehillim first, then the rest of the library. The window's light travels with us.
import sys,json;sys.path.insert(0,'/tmp/claude-0/s/286183541315/scratchpad/b3d')
from seforim import *
spp,scale,th,N=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);only=[int(a) for a in sys.argv[5].split(',')]
s=reset(spp=spp,w=1600,h=900,threads=th);s.render.resolution_percentage=scale;s.view_settings.look='AgX - Medium High Contrast'
w=mat('wall',hexl('#5a452d'),.9);noise_bump(w,14,.35,.02,hexl('#3f2f1c'),1.1,12)
l=mat('ledge',hexl('#2a1d12'),.24);noise_bump(l,40,.06,.002,hexl('#3a2919'),2.4,12)
bpy.ops.mesh.primitive_plane_add(size=80,location=(0,240*M,0),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(w)
box('ledge',-3500,3500,-330,245,-90,0,l,3)
G,P=gilt(),pages()
L={'green':leather('green','#0c3320','#082217'),'wine':leather('wine','#450e14','#300a0e'),'navy':leather('navy','#182a4e','#101d38'),'tan':leather('tan','#6d3b17','#522a0f'),'black':leather('black','#1a1510','#100d0a'),'olive':leather('olive','#3d3c1e','#2d2c17')}
# the free ones
a=book('סידור',50,236,162,L['green'],G,P,'סידור');b=book('תהלים',38,204,140,L['wine'],G,P,'תהלים')
a.rotation_euler=(0,0,math.radians(58));a.location=(8*M,10*M,0);b.rotation_euler=(0,0,math.radians(50));b.location=(-150*M,70*M,0)
lean=math.radians(11);p,sc=iphone(S+'cap3/%s.png'%sys.argv[6],.42);p.rotation_euler=(math.pi/2-lean,0,math.radians(-14));p.location=(112*M,-120*M,(74.8*math.cos(lean)+4*math.sin(lean)+.2)*M)
# the rest of the shelf
X1=760;B=[('מחזור',56,228,'wine'),('סליחות',42,214,'black'),('קינות',34,206,'navy'),('הגדה',36,222,'tan'),('מגילות',40,200,'green'),('דף יומי',58,240,'olive')];x=X1-190
for i,(t,T,h,c) in enumerate(B):
    q=book(t,T,h,158,L[c],G,P);q.location=((x+T/2)*M,(0 if i%2 else -7)*M,0);x+=T+1.6
    if i==5:q.location.x+=.25;q.rotation_euler=(0,math.radians(-4.2),0)
p2,sc2=iphone(S+'cap3/%s.png'%sys.argv[7],.42);p2.rotation_euler=(math.pi/2-lean,0,math.radians(-14));p2.location=((X1+158)*M,-118*M,p.location.z)
world((.75,.62,.48),.20)
g,su=gobo(-50,29,(0,70,140),440,430,(2,3),900);su.data.energy=15;su.data.color=(1,.76,.48);g0=g.location.copy()
rim=light('AREA','rim',60,(1,.70,.38),(420,120,330),size=160,look=(60,0,120));soft=light('AREA','soft',70,(1,.82,.6),(-60,-620,260),size=320,look=(0,0,110));r0,s0=rim.location.copy(),soft.location.copy()
c=cam((20,-980,170),(0,0,112),47,sx=-.237,sy=-.012);c0=c.location.copy();R0=c.rotation_euler.copy()
for i in only:
    u=i/(N-1);e=u*u*(3-2*u);X=e*(X1+58)*M
    c.location=c0+Vector((X,math.sin(math.pi*u)*.9*-1,0));c.rotation_euler=(R0.x,R0.y,R0.z+math.radians(5*math.sin(2*math.pi*u)*-.6))
    # the light runs a little ahead and arrives first
    q=min(1,max(0,u*1.18-.06));q=q*q*(3-2*q);d=Vector((q*X1*M,0,0));g.location=g0+d;rim.location=r0+d;soft.location=s0+d
    json.dump([corners(sc),corners(sc2)],open(S+f'track2/{i:02d}.json','w'));render(S+f'track2/{i:02d}.png');print('TRACK',i,flush=True)
