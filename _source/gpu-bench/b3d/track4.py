# one move along one shelf: the siddur and Tehillim, past the rest of the library, and home to the one phone that holds it all.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import json
from seforim import *
spp,scale,th,N=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);only=[int(a) for a in sys.argv[5].split(',')]
s=reset(spp=spp,w=1600,h=900,threads=th);s.render.resolution_percentage=scale;s.view_settings.look='AgX - Medium High Contrast'
w=mat('wall',hexl('#6a5236'),.9);noise_bump(w,14,.35,.02,hexl('#4a3822'),1.1,12)
l=mat('ledge',hexl('#2a1d12'),.24);noise_bump(l,40,.06,.002,hexl('#3a2919'),2.4,12)
bpy.ops.mesh.primitive_plane_add(size=80,location=(0,290*M,0),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(w)
box('ledge',-3500,3500,-420,295,-90,0,l,3)
G,P=gilt(),pages()
L={'green':leather('green','#0c3320','#082217'),'wine':leather('wine','#450e14','#300a0e'),'navy':leather('navy','#182a4e','#101d38'),'tan':leather('tan','#6d3b17','#522a0f'),'black':leather('black','#1a1510','#100d0a'),'olive':leather('olive','#3d3c1e','#2d2c17')}
a=book('סידור',50,236,162,L['green'],G,P,'סידור');b=book('תהלים',38,204,140,L['wine'],G,P,'תהלים')
a.rotation_euler=(0,0,math.radians(58));a.location=(110*M,10*M,0);b.rotation_euler=(0,0,math.radians(50));b.location=(-48*M,70*M,0)
X0=410;B=[('מחזור',56,228,'wine'),('סליחות',42,214,'black'),('קינות',34,206,'navy'),('הגדה',36,222,'tan'),('מגילות',40,200,'green'),('דף יומי',58,240,'olive')];x=X0
for i,(t,T,h,c) in enumerate(B):
    q=book(t,T,h,158,L[c],G,P);q.location=((x+T/2)*M,(136 if i%2 else 130)*M,0);x+=T+1.6
    if i==5:q.location.x+=.25;q.rotation_euler=(0,math.radians(-4.2),0)
PX,PY=612,-250
lean=math.radians(9);p,sc=iphone(S+'cap3/shalom.png',.30);p.rotation_euler=(math.pi/2-lean,0,math.radians(-9));p.location=(PX*M,PY*M,(74.8*math.cos(lean)+4*math.sin(lean)+.2)*M)
world((.75,.62,.48),.20)
g,su=gobo(-50,29,(70,90,140),440,430,(1,3),900);su.data.energy=15;su.data.color=(1,.76,.48);g0=g.location.copy()
rim=light('AREA','rim',60,(1,.70,.38),(420,120,330),size=160,look=(60,0,120));soft=light('AREA','soft',70,(1,.82,.6),(-60,-620,260),size=320,look=(0,0,110));r0,s0=rim.location.copy(),soft.location.copy()
light('AREA','edge',10,(1,.80,.55),(PX+150,PY-20,150),size=14,size_y=220,look=(PX,PY,75))
c=cam((20,-980,170),(0,0,112),47,sx=-.237,sy=-.012);c0=c.location.copy();R0=c.rotation_euler.copy()
E0,E1=Vector((90*M,-980*M,170*M)),Vector((505*M,-690*M,108*M))
c.data.dof.use_dof=True;c.data.dof.aperture_fstop=.8
for i in only:
    u=i/(N-1);e=u*u*(3-2*u);z=e**1.6
    c.location=Vector((E0.x+(E1.x-E0.x)*e,E0.y+(E1.y-E0.y)*z,E0.z+(E1.z-E0.z)*z));c.rotation_euler=(R0.x+math.radians(1.5)*z,R0.y,R0.z*(1-z)+math.radians(5*math.sin(2*math.pi*u)*-.6));c.data.shift_x=-.237*(1-z);c.data.dof.focus_distance=(lambda f:(math.hypot(130-c.location.y/M,0)*(1-f)+438*f))(min(1,max(0,(u-.62)/.30))**1.5)*M
    q=min(1,max(0,u*1.18-.06));q=q*q*(3-2*q);d=Vector((q*410*M,0,0));g.location=g0+d;rim.location=r0+d;soft.location=s0+d
    O=sys.argv[6] if len(sys.argv)>6 else 'track4';json.dump({'c':corners(sc),'f':min(1,max(0,(u-.62)/.30))**1.5},open(OUT(S+f'{O}/{i:03d}.json',S),'w'));render(S+f'{O}/{i:03d}.png');print('TRACK',i,flush=True)
