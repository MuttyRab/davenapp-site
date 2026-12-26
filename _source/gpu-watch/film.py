# the watch by daylight: a pale sill, sun through olive leaves, and the watch turns from one side to the other as a wrist does. python film.py <spp> <scale> <threads> <N> <frames> <folder> <desk|port>
# the scene of _source/b3d/dayw.py word for word; only where things lie is another, and the panes of the window are said outright: the things.py beside it has another number of them by itself
import sys,json,os;H=os.path.dirname(os.path.abspath(__file__))+'/';sys.path[:0]=[H+'../gpu-days/b3d',H]
from watch import *
import random
spp,scale,th,N=[int(a) for a in sys.argv[1:5]];only=[int(a) for a in sys.argv[5].split(',')];O,F=sys.argv[6:8];D=F=='desk';A=lambda d,p:d if D else p
s=reset(spp=spp,w=A(1600,1080),h=A(900,1000),threads=th);s.render.resolution_percentage=scale;s.view_settings.look='AgX - Medium High Contrast'
# dressed Jerusalem stone, the compass's own: a wall in courses and one long sill
import numpy as np;T=H+'stone/';wall=np.load(T+'wall.npz')['wall'];rr=np.random.default_rng(5)
def surf(n,bump,dist,rough,k,back=None):
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;L=t.links.new;b=t.nodes['Principled BSDF'];u=t.nodes.new('ShaderNodeTexCoord');c=t.nodes.new('ShaderNodeTexImage');c.image=bpy.data.images.load(T+'wall-c.png',check_existing=True);L(u.outputs['UV'],c.inputs[0])
    g=t.nodes.new('ShaderNodeHueSaturation');g.inputs['Value'].default_value=k;g.inputs['Saturation'].default_value=.86;L(c.outputs[0],g.inputs['Color']);L(g.outputs[0],b.inputs['Base Color'])
    h=t.nodes.new('ShaderNodeTexImage');h.image=bpy.data.images.load(T+'wall-h.png',check_existing=True);h.image.colorspace_settings.name='Non-Color';L(u.outputs['UV'],h.inputs[0]);bu=t.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=bump;bu.inputs['Distance'].default_value=dist;L(h.outputs[0],bu.inputs['Height']);L(bu.outputs[0],b.inputs['Normal']);b.inputs['Roughness'].default_value=rough;b.inputs['Specular IOR Level'].default_value=.35;return m
def bil(A,u,v):
    n=A.shape[0];x=(u%1)*n;y=(v%1)*n;i=x.astype(int);j=y.astype(int);fx=x-i;fy=y-j;i1=(i+1)%n;j1=(j+1)%n;i%=n;j%=n;return A[j,i]*(1-fx)*(1-fy)+A[j,i1]*fx*(1-fy)+A[j1,i]*(1-fx)*fy+A[j1,i1]*fx*fy
def grid(name,nx,ny,fn,m):
    a,b=np.meshgrid(np.linspace(0,1,nx),np.linspace(0,1,ny));P,U=fn(a,b);me=bpy.data.meshes.new(name);n=nx*ny;i=np.arange(n).reshape(ny,nx);F=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4)
    me.vertices.add(n);me.vertices.foreach_set('co',(P.reshape(-1,3)*M).astype('f4').ravel());me.loops.add(len(F)*4);me.loops.foreach_set('vertex_index',F.ravel().astype('i4'));me.polygons.add(len(F));me.polygons.foreach_set('loop_start',np.arange(0,len(F)*4,4,dtype='i4'));me.polygons.foreach_set('loop_total',np.full(len(F),4,'i4'));me.update()
    l=me.uv_layers.new();l.data.foreach_set('uv',U.reshape(-1,2)[F.ravel()].astype('f4').ravel());me.polygons.foreach_set('use_smooth',np.ones(len(F),bool));o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o);me.materials.append(m);return o
sm3=lambda p_,q_,v:(lambda t:t*t*(3-2*t))(np.clip((v-p_)/(q_-p_),0,1))
wm=surf('stone',.8,2.2*M,.82,1.28);lm=surf('sillstone',.5,1.0*M,.55,1.32);WY=205.
z=-14.
for r,hh in enumerate((66,58,70,60,66,62,64)):
    x=-900-rr.uniform(0,150)
    while x<800:
        L=hh*rr.uniform(1.5,2.5);dr=hh*.10;ou,ov=rr.uniform(0,1,2);tone=rr.uniform(-1.6,1.6);boss=rr.uniform(3,5.5)
        def f(a,b,x=x,z=z,L=L,hh=hh):
            q=a*L;w_=b*hh;e=np.minimum(np.minimum(q,L-q),np.minimum(w_,hh-w_));u=(x+q)/250+ou;v=(z+w_)/250+ov;h=bil(wall,u,v)*1.0;d=sm3(.3,2.6,e)*6+sm3(dr,dr+4,e)*boss+h*(.35+.85*sm3(dr,dr+6,e))+tone;return np.stack([x+q,np.full_like(q,WY)-d,z+w_],-1),np.stack([u,1-v],-1)
        grid('ashlar',max(12,int(L/1.3)),max(12,int(hh/1.3)),f,wm);x+=L+1.0
    z+=hh+1.0
box('core',-1600,1600,WY+3,WY+80,-60,700,mat('core',hexl('#4a3a24'),.95),1)
def fl(a,b):
    x=(a-.5)*1800;y=-330+b*545;u=x/420+.13;v=y/420+.4;return np.stack([x,y,bil(wall,u,v)*.22-.25],-1),np.stack([u,1-v],-1)
grid('sill',1100,340,fl,lm)
p,sc=watch(H+'stone/watch-siddur.png','#cfa35c','#3a2f24');p.location=(0,0,33.6*M);p.rotation_euler=(math.radians(80),0,math.radians(10));ground(p)
world((.62,.74,.95),.3);wb=bpy.context.scene.world.node_tree.nodes['Background'].inputs[1]
sun=light('SUN','sun',1,(1,.84,.60),(-600,-520,620),look=(0,60,20));sun.data.angle=math.radians(.75)
sk=light('AREA','sky',60,(.80,.88,1),(-420,-620,520),size=420,look=(0,0,60))
wc=windowcard((-240,-640,260),(0,0,34),260,340,1.5,(1,.95,.86),(1,3));light('AREA','rim',16,(1,.86,.66),(150,110,120),size=26,size_y=170,look=(0,0,30))
# an olive branch between the sun and the wall: only its shadow is seen
lf=mat('leaf',(.02,.03,.01),1);random.seed(4);H0=Vector((A(-60,-30),WY,A(120,150)));T0=Vector((-600,-560,560)).normalized();side=T0.cross(Vector((0,0,1))).normalized();up=side.cross(T0)
def quad(c,a,b_,L,W_):
    V=[c-a*L,c-a*L*.45+b_*W_,c+a*L*.3+b_*W_*.9,c+a*L,c+a*L*.3-b_*W_*.9,c-a*L*.45-b_*W_];o=obj('leaf',[tuple(v*M) for v in V],[(0,1,2,3,4,5)],lf,False);o.visible_camera=False;o.visible_glossy=False
base=H0+T0*330
for b_i in range(17):
    st=base+side*random.uniform(-380,300)+up*random.uniform(-10,190);dr=(side*random.uniform(-1,-.3)+up*random.uniform(-.9,-.2)).normalized();n=dr.cross(T0).normalized()
    quad(st+dr*85,dr,n,95,1.1)
    for i in range(14):
        c=st+dr*(i*12.5);sg=1 if i%2 else -1;a=(dr*.62+n*sg*random.uniform(.5,.95)).normalized();quad(c+a*17,a,a.cross(T0).normalized(),random.uniform(16,25),random.uniform(3.2,4.8))
c=cam((6,-330,66),(0,0,A(36,34)),A(80,98),2.0,(0,-16,40),sx=A(-.27,0),sy=A(.02,.0))
R0=c.rotation_euler.copy();P0=c.location.copy()
from bpy_extras.object_utils import world_to_camera_view as wcv
co=[v.co for v in sc.data.vertices];X=[v.x for v in co];Y_=[v.y for v in co];Zs=max(v.z for v in co);cs=[(min(X),max(Y_)),(max(X),max(Y_)),(max(X),min(Y_)),(min(X),min(Y_))]
sm=lambda t:(lambda t:t*t*(3-2*t))(min(1,max(0,t)))
PRINT=os.environ.get('DAVEN_SCENE');R={'at':{}}                                         # the scene as numbers instead of pictures: scene.py
for i in only:
    if not PRINT and os.path.exists(OUT(S+f'{O}/{F}-{i:03d}.png',S)):continue
    u=i/(N-1);yaw=62-96*(1-(1-u)**1.5) if False else 58-92*sm(u*.92+.04)
    p.rotation_euler=(math.radians(80),0,math.radians(yaw));c.location=P0+Vector((A(10,6)*(u-.5)*2,A(40,34)*u,-8*u))*M
    day=sm((u-.02)/.42);sun.data.energy=.2+5.0*day;wb.default_value=.10+.16*day;sk.data.energy=10+26*day;az=math.radians(-74+40*u);el=math.radians(25+17*u);d_=Vector((math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)));sun.rotation_euler=d_.to_track_quat('Z','Y').to_euler()
    bpy.context.view_layer.update();q=[wcv(s,s.camera,sc.matrix_world@Vector((x,y,Zs))) for x,y in cs]
    if PRINT:import scene;R.setdefault('still',scene.still(s));R['at'][str(i)]={**scene.stands(s),'glass':[[k.x,1-k.y] for k in q]};continue
    json.dump({'c':[[k.x,1-k.y] for k in q]},open(OUT(S+f'{O}/{F}-{i:03d}.json',S),'w'));render(S+f'{O}/{F}-{i:03d}.png');print('DAY',i,flush=True)
if PRINT:json.dump(R,open(PRINT,'w'))
