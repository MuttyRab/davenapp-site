import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from room import *
def windowcard(*a,**k):
    from things import windowcard as w;return w(*a,**k)
def sweep(name,path,w0,w1,th,m,r=.9):
    P=[Vector((0,y,z)) for y,z in path];n=len(P);V=[];F=[];K=None
    for i,p in enumerate(P):
        t=(P[min(i+1,n-1)]-P[max(i-1,0)]).normalized();nn=Vector((0,-t.z,t.y));u=i/(n-1);w=w0+(w1-w0)*min(1,u*2.2)
        for x,y in rr(w,th,min(r,th/2-.01),5,2):V.append(tuple((p+Vector((x,0,0))+nn*y)*M))
        K=len(V)//(i+1)
    for i in range(n-1):
        for k in range(K):j=(k+1)%K;F.append((i*K+k,i*K+j,(i+1)*K+j,(i+1)*K+k))
    F.append(tuple(reversed(range(K))));F.append(tuple(range((n-1)*K,n*K)));return obj(name,V,F,m,True,40)
def strap(ring,w0,w1,th,m,r=.9):
    P=[Vector((0,y,z)) for y,z in ring];n=len(P);V=[];F=[];K=0
    for i,p in enumerate(P):
        t=(P[min(i+1,n-1)]-P[max(i-1,0)]).normalized();nn=Vector((0,-t.z,t.y));u=min(i,n-1-i)/(n-1)*2;w=w0+(w1-w0)*min(1,u*1.6)
        q=rr(w,th,min(r,th/2-.01),5,2);K=len(q)
        for x,y in q:V.append(tuple((p+Vector((x,0,0))+nn*y)*M))
    for i in range(n-1):
        for k in range(K):j=(k+1)%K;F.append((i*K+k,i*K+j,(i+1)*K+j,(i+1)*K+k))
    return obj('strap',V,F,m,True,40)
def ground(p):
    # rest the lowest point on the table
    bpy.context.view_layer.update();z=min((c.matrix_world@v.co).z for c in p.children if c.type=='MESH' for v in c.data.vertices);p.location.z-=z-.0005
def watch(screen=None,metal='#c9a468',band='#2b2a24'):
    me=mat('case',hexl(metal),.16,1.0);gl=mat('wglass',(.002,.002,.002),.03,0,Coat_Weight=1.0);bd=mat('band',hexl(band),.62,0,Sheen_Weight=.25);noise_bump(bd,160,.12,.002)
    k=[slab('case',38,45,9.6,12.2,3.6,me,10,32)]
    g=slab('dome',35.6,42.6,3.0,11.0,2.0,gl,8,32);g.location.z=4.0*M;k.append(g)
    sc=face('wscreen',30.85,37.7,7.2,5.56,screenmat(screen,1.0),24);k.append(sc)
    c=tube('crown',3.55,3.2,me,(20.1,8.6,.2),'X',64,.5);k.append(c)
    for i in range(40):
        a=2*math.pi*i/40;o=slab('kn',.28,2.3,.28,.05,.03,mat('kd',tuple(q*.35 for q in hexl(metal)),.35,1.0) if i==0 else bpy.data.materials['kd'],2,3);o.rotation_euler=(0,0,math.pi/2);o.location=(20.1*M,(8.6+3.55*math.cos(a))*M,(.2+3.55*math.sin(a))*M);k.append(o)
    b=slab('sb',1.1,10.5,2.6,.5,.35,me,4,8);b.location=(19.1*M,-8.2*M,.2*M);k.append(b)
    top=[(20.5,-.6),(24.5,-1.6),(28.4,-5.0),(30.8,-11),(31.6,-19),(30.6,-28),(27,-37),(20.5,-44.5),(11,-49),(0,-50.4)]
    half=smooth_prof(top,10);ring=[(y,z) for y,z in half]+[(-y,z) for y,z in half[-2::-1]]
    k.append(strap(ring,26,21,2.5,bd));k.append(strap(ring[8:-8],20.6,20.6,3.1,bd,.1) if False else k.pop())
    return parent(k,'watch'),sc
def wcorners(sc):
    from bpy_extras.object_utils import world_to_camera_view as w2c
    s=bpy.context.scene;bpy.context.view_layer.update();o=[]
    for x,y in((-1,1),(1,1),(1,-1),(-1,-1)):
        v=w2c(s,s.camera,sc.matrix_world@Vector((x*30.85/2*M,y*37.7/2*M,5.56*M)));o.append([v.x,1-v.y])
    return o
if __name__=='__main__':
    fmt,spp,scale,th=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);scr=sys.argv[5] if len(sys.argv)>5 else None
    D=fmt=='desk';s=reset(spp=spp,w=1920 if D else 1000,h=1080 if D else 1200,threads=th);s.render.resolution_percentage=scale
    w,l=stone('obs');bpy.ops.mesh.primitive_plane_add(size=60,location=(0,260*M,0),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(w)
    box('ledge',-2000,2000,-400,262,-90,0,l,3)
    p,sc=watch(scr);p.rotation_euler=(math.radians(82),0,math.radians(-24));X=44 if D else 0;p.location=(X*M,0,33.6*M);ground(p)
    world((.55,.62,.8),.10)
    light('AREA','key',26,(1,.84,.62),(X-170,-130,210),size=60,look=(X,0,34))
    light('AREA','rim',34,(1,.74,.44),(X+140,120,120),size=26,size_y=170,look=(X,0,30))
    light('AREA','rimL',16,(.80,.88,1),(X-130,90,130),size=20,size_y=150,look=(X,0,34))
    light('AREA','strip',1.6,(1,.93,.82),(X-75,-230,60),size=8,size_y=190,look=(X,0,34))
    windowcard((X+260,-620,300),(X,0,30),240,320,.9);light('AREA','top',10,(1,.90,.74),(X,-10,190),size=120,size_y=24,look=(X,10,34))
    g,su=gobo(-52,30,(X+50,200,95),190,250,dist=700);su.data.energy=9;su.data.color=(1,.70,.38)
    c=cam((X-10,-330,58),(X,0,33),88 if D else 82,sx=-.115 if D else 0,sy=-.004 if D else .10)
    json.dump({'c':wcorners(sc)},open(OUT(S+f'exr/watch-{fmt}.json',S),'w'));render(S+f'look/watch-{fmt}.png')
