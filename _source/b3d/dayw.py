# the watch by daylight: a pale sill, sun through olive leaves, and the watch turns from one side to the other as a wrist does. python dayw.py <spp> <scale> <threads> <N> <frames> <folder> <desk|port>
import sys,json,os;sys.path.insert(0,'/tmp/claude-0/s/286183541315/scratchpad/b3d')
from watch import *
import random
OUT=lambda p,S_:p
spp,scale,th,N=[int(a) for a in sys.argv[1:5]];only=[int(a) for a in sys.argv[5].split(',')];O,F=sys.argv[6:8];D=F=='desk';A=lambda d,p:d if D else p
s=reset(spp=spp,w=A(1600,1080),h=A(900,1000),threads=th);s.render.resolution_percentage=scale;s.view_settings.look='AgX - Medium High Contrast'
w=mat('wall',hexl('#d9c6a2'),.95);noise_bump(w,9,.45,.05,hexl('#c7b189'),.9,12);l=mat('ledge',hexl('#cdb78f'),.62);noise_bump(l,22,.35,.02,hexl('#b79f74'),1.6,12)
bpy.ops.mesh.primitive_plane_add(size=6,location=(0,170*M,0),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(w)
box('sill',-3000,3000,-190,175,-70,0,l,7)
p,sc=watch(S+'v/watch-siddur.png','#cfa35c','#3a2f24');p.location=(0,0,33.6*M);p.rotation_euler=(math.radians(80),0,math.radians(10));ground(p)
world((.86,.86,.84),.55)
sun=light('SUN','sun',5.2,(1,.86,.66),(-600,-520,620),look=(0,60,20));sun.data.angle=math.radians(1.1)
light('AREA','sky',60,(.90,.94,1),(-420,-620,520),size=420,look=(0,0,60))
wc=windowcard((-240,-640,260),(0,0,34),260,340,1.5,(1,.95,.86));light('AREA','rim',16,(1,.86,.66),(150,110,120),size=26,size_y=170,look=(0,0,30))
# an olive branch between the sun and the wall: only its shadow is seen
lf=mat('leaf',(.02,.03,.01),1);random.seed(4);sd=(Vector((-600,-520,620))-Vector((0,60,20))).normalized();side=sd.cross(Vector((0,0,1))).normalized();up=side.cross(sd)
def quad(c,a,b_,L,W_):
    V=[c-a*L,c-a*L*.45+b_*W_,c+a*L*.3+b_*W_*.9,c+a*L,c+a*L*.3-b_*W_*.9,c-a*L*.45-b_*W_];o=obj('leaf',[tuple(v*M) for v in V],[(0,1,2,3,4,5)],lf,False);o.visible_camera=False;o.visible_glossy=False
base=Vector((A(-190,-120),160,A(150,150)))+sd*420
for b_i in range(A(7,6)):
    st=base+side*random.uniform(-190,190)+up*random.uniform(20,150);dr=(side*random.uniform(-1,-.3)+up*random.uniform(-.9,-.2)).normalized();n=dr.cross(sd).normalized()
    quad(st+dr*85,dr,n,95,1.3)
    for i in range(13):
        c=st+dr*(i*13.5);sg=1 if i%2 else -1;a=(dr*.62+n*sg*random.uniform(.5,.95)).normalized();quad(c+a*17,a,a.cross(sd).normalized(),random.uniform(14,21),random.uniform(2.6,3.9))
c=cam((6,-330,72),(0,0,36),A(74,70),2.0,(0,-16,40),sx=A(-.27,0),sy=A(.02,.0))
R0=c.rotation_euler.copy();P0=c.location.copy()
from bpy_extras.object_utils import world_to_camera_view as wcv
co=[v.co for v in sc.data.vertices];X=[v.x for v in co];Y_=[v.y for v in co];Zs=max(v.z for v in co);cs=[(min(X),max(Y_)),(max(X),max(Y_)),(max(X),min(Y_)),(min(X),min(Y_))]
sm=lambda t:(lambda t:t*t*(3-2*t))(min(1,max(0,t)))
for i in only:
    u=i/(N-1);yaw=62-96*(1-(1-u)**1.5) if False else 58-92*sm(u*.92+.04)
    p.rotation_euler=(math.radians(80),0,math.radians(yaw));c.location=P0+Vector((A(10,6)*(u-.5)*2,A(40,34)*u,-8*u))*M
    bpy.context.view_layer.update();q=[wcv(s,s.camera,sc.matrix_world@Vector((x,y,Zs))) for x,y in cs]
    json.dump({'c':[[k.x,1-k.y] for k in q]},open(OUT(S+f'{O}/{F}-{i:03d}.json',S),'w'));render(S+f'{O}/{F}-{i:03d}.png');print('DAY',i,flush=True)
