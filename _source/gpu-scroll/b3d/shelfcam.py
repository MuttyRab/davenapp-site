# The shelf for a phone held upright: the siddur and Tehillim fill the screen, the camera goes along the other books and comes in to the phone that holds them all.
# usage: shelfcam.py port <spp> <scale%> <threads> <frames 0-108,>
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from seforim import *
import json
spp,scale,th=int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);only=[int(a) for a in sys.argv[5].split(',')];N=109
s=reset(spp=spp,w=880,h=1400,threads=th);s.render.resolution_percentage=scale;s.view_settings.look='AgX - Medium High Contrast'
w=mat('wall',hexl('#6a5236'),.9);noise_bump(w,14,.35,.02,hexl('#4a3822'),1.1,12)
l=mat('ledge',hexl('#2a1d12'),.24);noise_bump(l,40,.06,.002,hexl('#3a2919'),2.4,12)
bpy.ops.mesh.primitive_plane_add(size=80,location=(0,290*M,0),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(w)
box('ledge',-3500,3500,-420,295,-90,0,l,3)
G,P=gilt(),pages()
L={'green':leather('green','#0c3320','#082217'),'wine':leather('wine','#450e14','#300a0e'),'navy':leather('navy','#182a4e','#101d38'),'tan':leather('tan','#6d3b17','#522a0f'),'black':leather('black','#1a1510','#100d0a'),'olive':leather('olive','#3d3c1e','#2d2c17')}
a=book('סידור',50,236,162,L['green'],G,P,'סידור');b=book('תהלים',38,204,140,L['wine'],G,P,'תהלים')
a.rotation_euler=(0,0,math.radians(58));a.location=(110*M,10*M,0);b.rotation_euler=(0,0,math.radians(50));b.location=(-48*M,70*M,0)
X0=290;B=[('מחזור',56,228,'wine'),('סליחות',42,214,'black'),('קינות',34,206,'navy'),('הגדה',36,222,'tan'),('מגילות',40,200,'green'),('דף יומי',58,240,'olive')];x=X0
for i,(t,T,h,c) in enumerate(B):
    q=book(t,T,h,158,L[c],G,P);q.location=((x+T/2)*M,(136 if i%2 else 130)*M,0);x+=T+1.6
    if i==5:q.location.x+=.25;q.rotation_euler=(0,math.radians(-4.2),0)
PX,PY=492,-250
lean=math.radians(9);p,sc=iphone(S+'screens/shalom.png',.30);p.rotation_euler=(math.pi/2-lean,0,math.radians(-9));p.location=(PX*M,PY*M,(74.8*math.cos(lean)+4*math.sin(lean)+.2)*M)
world((.75,.62,.48),.20)
g,su=gobo(-50,29,(70,90,140),440,430,(1,3),900);su.data.energy=15;su.data.color=(1,.76,.48);g0=g.location.copy()
rim=light('AREA','rim',60,(1,.70,.38),(420,120,330),size=160,look=(60,0,120));soft=light('AREA','soft',70,(1,.82,.6),(-60,-620,260),size=320,look=(0,0,110));r0,s0=rim.location.copy(),soft.location.copy()
light('AREA','edge',10,(1,.80,.55),(PX+150,PY-20,150),size=14,size_y=220,look=(PX,PY,75))
A,Z=((40,-1090,180),(34,40,92)),((474,-735,116),(484,-100,84))
c=cam(A[0],A[1],62,sy=-.045);c.data.dof.use_dof=True;c.data.dof.aperture_fstop=1.1
for i in only:
    u=i/(N-1);e=u*u*(3-2*u);z=e**1.5;p0=[a+(b-a)*(e if k==0 else z) for k,(a,b) in enumerate(zip(A[0],Z[0]))];q0=[a+(b-a)*(e if k==0 else z) for k,(a,b) in enumerate(zip(A[1],Z[1]))]
    c.location=Vector([v*M for v in p0]);c.rotation_euler=(Vector(q0)-Vector(p0)).to_track_quat('-Z','Y').to_euler();f=min(1,max(0,(u-.60)/.30))**1.4;c.data.dof.focus_distance=((130-p0[1])*(1-f)+(PY-p0[1])*f)*M
    q=min(1,max(0,u*1.18-.06));q=q*q*(3-2*q);d=Vector((q*330*M,0,0));g.location=g0+d;rim.location=r0+d;soft.location=s0+d
    n=f'shelf/port-{i:03d}';json.dump({'c':corners(sc)},open(OUT(S+n+'.json',S),'w'));render(S+n+'.png');print('SHELF',i,flush=True)
