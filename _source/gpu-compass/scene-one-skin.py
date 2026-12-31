# The Prayer Compass, made as an object. python scene.py <desk|port> <samples> <percent> <threads> <out folder> <picture,picture,...> ; N pictures in all, 0 is the first
import sys,os,time;H=os.path.dirname(os.path.abspath(__file__))+'/';sys.path[:0]=[H,H+'../b3d']
from kit import *
import kit
fmt,spp,pct,th,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5];N=int(os.environ.get('N','97'));want=sys.argv[6].split(',')
D=fmt=='desk';s=reset(spp=spp,w=1920 if D else 1080,h=1080 if D else 1620,threads=th);s.render.resolution_percentage=pct;s.cycles.adaptive_threshold=.012;s.cycles.max_bounces=10
if os.environ.get('GPU'):
    pr=bpy.context.preferences.addons['cycles'].preferences;pr.compute_device_type='OPTIX';pr.get_devices()
    for d in pr.devices:d.use=d.type=='OPTIX'
    s.cycles.device='GPU'
PT=66.6/393 # millimetres to a point of the app
UP=426*PT-397*PT # the middle of the dial stands above the middle of the phone
Z=4.15;ST=-20. # top of the glass, top of the stone
def img(n,data=False):
    i=bpy.data.images.load(H+n)
    if data:i.colorspace_settings.name='Non-Color'
    return i
def link(t,a,b):t.links.new(a,b)
def node(t,k,**v):
    n=t.nodes.new('ShaderNode'+k)
    for a,b in v.items():setattr(n,a,b)
    return n
# ---- the phone, with the app's own lettering in the glass
ph,sc=iphone(None,1.0,'#8d8272');ph.location=(0,-UP*M,0)
bpy.data.objects.remove(bpy.data.objects['isl']) if 'isl' in bpy.data.objects else None
g=bpy.data.materials.new('glassface');g.use_nodes=True;t=g.node_tree;t.nodes.clear();O=node(t,'OutputMaterial')
uv=node(t,'TexCoord');ink=node(t,'TexImage');ink.image=img('ink.png');gol=node(t,'TexImage');gol.image=img('gold.png');[link(t,uv.outputs['UV'],i.inputs[0]) or setattr(i,'interpolation','Cubic') for i in(ink,gol)]
wave=node(t,'Value',label='wave');wave.name='wave'
geo=node(t,'NewGeometry');ln=node(t,'VectorMath',operation='DISTANCE');link(t,geo.outputs['Position'],ln.inputs[0]);ln.inputs[1].default_value=(0,127.5*PT*M,Z*M)
rg=node(t,'MapRange',interpolation_type='SMOOTHERSTEP');link(t,ln.outputs['Value'],rg.inputs['Value']);ad=node(t,'Math',operation='SUBTRACT');link(t,wave.outputs[0],ad.inputs[0]);ad.inputs[1].default_value=22*M;link(t,ad.outputs[0],rg.inputs['From Min']);link(t,wave.outputs[0],rg.inputs['From Max']);rg.inputs['To Min'].default_value=1;rg.inputs['To Max'].default_value=0
dk=node(t,'BsdfPrincipled');dk.inputs['Base Color'].default_value=(.004,.0045,.004,1);dk.inputs['Roughness'].default_value=.09;dk.inputs['Specular IOR Level'].default_value=.4;dk.inputs['Coat Weight'].default_value=.4;dk.inputs['Coat Roughness'].default_value=.02
mu=node(t,'Math',operation='MULTIPLY');link(t,ink.outputs['Alpha'],mu.inputs[0]);mu.inputs[1].default_value=1.15;link(t,ink.outputs['Color'],dk.inputs['Emission Color']);
# "to your left" goes out as the arrow comes into line, as the app changes its words within ten degrees
px=node(t,'SeparateXYZ');link(t,geo.outputs['Position'],px.inputs[0]);lo=node(t,'MapRange');lo.inputs['From Min'].default_value=-200*PT*M;lo.inputs['From Max'].default_value=-210*PT*M;link(t,px.outputs[1],lo.inputs['Value']);hi=node(t,'MapRange');hi.inputs['From Min'].default_value=-345*PT*M;hi.inputs['From Max'].default_value=-335*PT*M;link(t,px.outputs[1],hi.inputs['Value'])
band=node(t,'Math',operation='MULTIPLY');link(t,lo.outputs[0],band.inputs[0]);link(t,hi.outputs[0],band.inputs[1]);left=node(t,'Value');say=node(t,'Math',operation='MULTIPLY_ADD');link(t,band.outputs[0],say.inputs[0]);link(t,left.outputs[0],say.inputs[1]);say.inputs[2].default_value=1;lit=node(t,'Math',operation='MULTIPLY');link(t,mu.outputs[0],lit.inputs[0]);link(t,say.outputs[0],lit.inputs[1]);link(t,lit.outputs[0],dk.inputs['Emission Strength'])
gd=node(t,'BsdfPrincipled');mx=node(t,'Mix',data_type='RGBA');link(t,gol.outputs['Alpha'],mx.inputs['Factor']);
sp=node(t,'SeparateXYZ');link(t,uv.outputs['UV'],sp.inputs[0]);sl=node(t,'Math',operation='MULTIPLY_ADD');link(t,sp.outputs[0],sl.inputs[0]);sl.inputs[1].default_value=-.35;iy=node(t,'Math',operation='MULTIPLY_ADD');link(t,sp.outputs[1],iy.inputs[0]);iy.inputs[1].default_value=.75;iy.inputs[2].default_value=.27;link(t,iy.outputs[0],sl.inputs[2])
gm=node(t,'Mix',data_type='RGBA');link(t,sl.outputs[0],gm.inputs['Factor']);gm.inputs[6].default_value=(*hexl('#a8701f'),1);gm.inputs[7].default_value=(*hexl('#f0cb90'),1);link(t,gm.outputs[2],mx.inputs[6])
bn=node(t,'TexNoise');bn.inputs['Scale'].default_value=1;bn.inputs['Detail'].default_value=4;bm_=node(t,'Mapping');bm_.inputs['Scale'].default_value=(900,14,1);link(t,uv.outputs['UV'],bm_.inputs[0]);link(t,bm_.outputs[0],bn.inputs['Vector']);bg=node(t,'MapRange');bg.inputs['To Min'].default_value=.20;bg.inputs['To Max'].default_value=.40;link(t,bn.outputs[0],bg.inputs['Value']);link(t,bg.outputs[0],gd.inputs['Roughness']);bb_=node(t,'Bump');bb_.inputs['Strength'].default_value=.10;bb_.inputs['Distance'].default_value=.0004;link(t,bn.outputs[0],bb_.inputs['Height']);link(t,bb_.outputs[0],gd.inputs['Normal'])
link(t,gol.outputs['Color'],mx.inputs[7]);link(t,mx.outputs[2],gd.inputs['Base Color'])
inv=node(t,'Math',operation='SUBTRACT');inv.inputs[0].default_value=.92;link(t,gol.outputs['Alpha'],inv.inputs[1]);link(t,inv.outputs[0],gd.inputs['Metallic']);gd.inputs['Roughness'].default_value=.42;gd.inputs['Coat Weight'].default_value=.12;gd.inputs['Coat Roughness'].default_value=.03
link(t,gm.outputs[2],gd.inputs['Emission Color']);ge=node(t,'Math',operation='MULTIPLY');gi=node(t,'Math',operation='SUBTRACT');gi.inputs[0].default_value=1;link(t,gol.outputs['Alpha'],gi.inputs[1]);link(t,gi.outputs[0],ge.inputs[0]);ge.inputs[1].default_value=.19;link(t,ge.outputs[0],gd.inputs['Emission Strength'])
ms=node(t,'MixShader');link(t,rg.outputs[0],ms.inputs[0]);link(t,dk.outputs[0],ms.inputs[1]);link(t,gd.outputs[0],ms.inputs[2]);link(t,ms.outputs[0],O.inputs[0]);sc.data.materials[0]=g
# ---- the dial: a turned ring, a cup at the top of it, a hand with a ridge, and the light that runs on the ring
brz=mat('bronze',hexl('#c79a58'),.2,1.0);noise_bump(brz,300,.03,.0006)
R=127.5*PT;rw=3.4*PT
def turned(name,r,prof,m,seg=256):
    return lathe(name,[(r+a,b) for a,b in prof],m,seg,30)
ring=turned('ring',R,[(-rw-.25,0),(-rw-.25,.7),(-rw,1.0),(-rw+.22,1.12),(-.18,.86),(.18,.86),(rw-.22,1.12),(rw,1.0),(rw+.25,.7),(rw+.25,0)],brz);ring.location.z=Z*M
cup=lathe('cup',[(2.35,0),(2.35,1.1),(2.12,1.42),(1.86,1.42),(1.7,1.2),(1.5,.55),(.9,.3),(.01,.25)],brz,96,30);cup.location=(0,R*M,Z*M)
def hand(name,inset,z0,z1,ridge,m,k=.89*PT):
    # the app's arrow, a round-ended stroke 32 wide: here a hand with a ridge along the middle of every limb
    r=16*k-inset;A=[(0,(100-38)*k),(0,(100-178)*k)],[(0,(100-38)*k),(-56*k,(100-94)*k)],[(0,(100-38)*k),(56*k,(100-94)*k)];obs=[]
    for a,b in A:
        a=Vector((*a,0));b=Vector((*b,0));u=(b-a).normalized();v=Vector((-u.y,u.x,0));n=20;P=[]
        for i in range(n+1):
            q=math.pi*i/n;P.append(b+(v*math.cos(q)+u*math.sin(q))*r)
        for i in range(n+1):
            q=math.pi*i/n;P.append(a+(-v*math.cos(q)-u*math.sin(q))*r)
        c=len(P);bev=.42;ctr=(a+b)/2
        def near(p):
            w=max(0,min((b-a).length,(p-a).dot(u)));return a+u*w
        L=[(1,z0),(1,z1),(1-bev/r*.55,z1+bev*.8)] ;V=[];side=bool(obs)
        def tuck(i):return .05*math.sin(math.pi*(i-n-1)/n) if side and i>n else 0   # nothing at the two tangents, most in the middle of the shared end
        for j,(f,z) in enumerate(L):V+=[tuple((near(p)+(p-near(p))*f*(1-tuck(i)))[:2])+(z+(.03*(1+len(obs)) if side and j==0 else 0)-tuck(i)*(j>0),) for i,p in enumerate(P)]
        V+=[tuple(near(p)[:2])+(z1+bev*.8+ridge,) for i,p in enumerate(P)];F=[]
        for j in range(3):
            for i in range(c):F.append((j*c+i,j*c+(i+1)%c,(j+1)*c+(i+1)%c,(j+1)*c+i))
        F.append(tuple(reversed(range(c))));o=obj(name,V,F,m,True,12);bm=__import__('bmesh').new();bm.from_mesh(o.data);__import__('bmesh').ops.remove_doubles(bm,verts=bm.verts,dist=1e-5);__import__('bmesh').ops.recalc_face_normals(bm,faces=bm.faces);print('limb closed:',all(e.is_manifold for e in bm.edges));bm.to_mesh(o.data);bm.free();obs.append(o)
    bpy.context.view_layer.objects.active=obs[0]
    for o in obs[1:]:
        q=obs[0].modifiers.new('u','BOOLEAN');q.operation='UNION';q.solver='MANIFOLD';q.object=o
    dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(obs[0].evaluated_get(dg));
    for o in obs[1:]:bpy.data.objects.remove(o)
    obs[0].modifiers.clear();obs[0].data=me
    me.transform(__import__('mathutils').Matrix.Scale(M,4))
    for f in me.polygons:f.use_smooth=True
    me.set_sharp_from_angle(angle=math.radians(14));return obs[0]
edge=mat('edge',hexl('#dcae66'),.16,1.0)
iv=mat('ivory',hexl('#f7f1e4'),.2,0,Coat_Weight=1.0,Coat_Roughness=.03,Subsurface_Weight=.25,Subsurface_Scale=.012);ivb=iv.node_tree.nodes['Principled BSDF']
h1=hand('hand',0,1.5,2.7,.0,edge);h2=hand('inlay',.55,2.4,2.92,.62,iv)
arrow=parent([h1,h2],'arrow');arrow.location.z=Z*M
hub=lathe('hub',[(.01,1.6),(2.1,1.6),(2.1,0),(.01,0)],edge,64)
hub.location.z=Z*M
bm=bpy.data.materials.new('bead');bm.use_nodes=True;bb=bm.node_tree.nodes['Principled BSDF'];bb.inputs['Base Color'].default_value=(1,.72,.36,1);bb.inputs['Roughness'].default_value=.08;bb.inputs['Coat Weight'].default_value=1
bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32,radius=1.62*M);bead=bpy.context.object;bead.data.materials.append(bm);bpy.ops.object.shade_smooth()
bl=light('POINT','beadlight',.0,(1,.66,.30),(0,0,0),size=1.6)
# ---- the world, which turns round the phone
W=parent([],'world');SQ=1600.
def surf(n,cimg,himg,rimg,bump,dist,rough=.7):
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];u=node(t,'TexCoord');c=node(t,'TexImage');c.image=img(cimg);link(t,u.outputs['UV'],c.inputs[0]);link(t,c.outputs[0],b.inputs['Base Color'])
    h=node(t,'TexImage');h.image=img(himg,True);link(t,u.outputs['UV'],h.inputs[0]);bu=node(t,'Bump');bu.inputs['Strength'].default_value=bump;bu.inputs['Distance'].default_value=dist;link(t,h.outputs[0],bu.inputs['Height']);link(t,bu.outputs[0],b.inputs['Normal']);b.inputs['Roughness'].default_value=rough
    if rimg:r=node(t,'TexImage');r.image=img(rimg,True);link(t,u.outputs['UV'],r.inputs[0]);link(t,r.outputs[0],b.inputs['Roughness'])
    b.inputs['Specular IOR Level'].default_value=.4;return m
def grid(name,nx,ny,fn,m):
    a,b=np.meshgrid(np.linspace(0,1,nx),np.linspace(0,1,ny));P,U=fn(a,b);me=bpy.data.meshes.new(name);n=nx*ny;i=np.arange(n).reshape(ny,nx);F=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4)
    me.vertices.add(n);me.vertices.foreach_set('co',(P.reshape(-1,3)*M).astype('f4').ravel());me.loops.add(len(F)*4);me.loops.foreach_set('vertex_index',F.ravel().astype('i4'));me.polygons.add(len(F));me.polygons.foreach_set('loop_start',np.arange(0,len(F)*4,4,dtype='i4'));me.polygons.foreach_set('loop_total',np.full(len(F),4,'i4'));me.update()
    l=me.uv_layers.new();l.data.foreach_set('uv',U.reshape(-1,2)[F.ravel()].astype('f4').ravel());me.polygons.foreach_set('use_smooth',np.ones(len(F),bool));o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o);me.materials.append(m);o.parent=W;return o
def bil(A,u,v):
    n=A.shape[0];x=(u%1)*n;y=(v%1)*n;i=x.astype(int);j=y.astype(int);fx=(x-i)[...,None][...,0];fy=y-j;i1=(i+1)%n;j1=(j+1)%n;i%=n;j%=n;return A[j,i]*(1-fx)*(1-fy)+A[j,i1]*fx*(1-fy)+A[j1,i]*(1-fx)*fy+A[j1,i1]*fx*fy
P=np.load(H+'pave.npy');pm=surf('pave','pave-c.png','pave-h.png','pave-r.png',1.0,20.8*M*.55)
OX,OY=.31,.42 # which flags lie under the phone
def flat(size,cx=0,cy=0):
    def f(a,b):
        x=(a-.5)*size+cx;y=(b-.5)*size+cy;u=x/SQ+OX;v=y/SQ+OY;z=bil(P,u,v)-9.5+ST;return np.stack([x,y,z],-1),np.stack([u,1-v],-1)
    return f
# image rows run downwards: v is turned for the picture, so the height is read the same way
grid('near',1100,1100,flat(1500),pm);far=grid('far',900,900,flat(7600),pm);far.location.z=-1.2*M
WD=900.;wall=np.load(H+'wall.npy');wm=surf('wallm','wall-c.png','wall-h.png',None,.9,5*M,.78);rr_=np.random.default_rng(11)
z=ST-34;cs=[132,120,128,118,112,78,74,70,64,60]
for r,hh in enumerate(cs):
    x=-2600-rr_.uniform(0,400);back=r*4. # every course stands a little further in than the one below it
    while x<2600:
        L=hh*rr_.uniform(1.3,3.4) if r<5 else hh*rr_.uniform(1.0,1.9);dr=hh*.085 if r<5 else hh*.04;ou,ov=rr_.uniform(0,1,2);tone=rr_.uniform(-3,3);boss=rr_.uniform(3.5,6) if r<5 else rr_.uniform(1.5,5)
        def f(a,b,x=x,z=z,L=L,hh=hh):
            q=a*L;w=b*hh;e=np.minimum(np.minimum(q,L-q),np.minimum(w,hh-w));sm=lambda p,q_,v:(lambda t:t*t*(3-2*t))(np.clip((v-p)/(q_-p),0,1))
            u=(x+q)/330+ou;v=(z+w)/330+ov;h=bil(wall,u,v)*1.1;d=sm(.5,3.5,e)*8+sm(dr,dr+4.5,e)*boss+h*(.4+.8*sm(dr,dr+6,e))+tone;return np.stack([x+q,np.full_like(q,WD+back)-d,z+w],-1),np.stack([u,1-v],-1)
        k=1.9 if r<5 else 2.2;grid('ashlar',max(12,int(L/k)),max(12,int(hh/k)),f,wm);x+=L+1.2
    z+=hh+1.2
bk=slab('core',6000,200,z-ST+200,2,1,mat('core',(.03,.022,.015),.95),2,3);bk.location=(0,(WD+130)*M,(z+ST-34)/2*M);bk.parent=W
# growing out of the cracks, as they do
gr=mat('leaf',(.045,.075,.025),.6,0,Subsurface_Weight=.1)
def tuft(x,z_,n,size):
    V=[];F=[]
    for i in range(n):
        a=rr_.uniform(-1.3,1.3);L=size*rr_.uniform(.4,1);p=np.array([x+rr_.normal(0,size*.1),WD-16.,z_]);d=np.array([math.sin(a)*.8,-rr_.uniform(.35,1),math.cos(a)*.7]);m_=5
        for k in range(m_*2):
            t_=(k+1)/(m_*2);c=p+d*L*t_+np.array([0,0,-size*.55*t_*t_]);o=rr_.normal(0,1,3);o/=np.linalg.norm(o);o2=np.cross(o,d);o2/=np.linalg.norm(o2)+1e-6;w=size*.075;b0=len(V);V+=[tuple((c+o*w*1.5)*M),tuple((c+o2*w*.7)*M),tuple((c-o*w*1.5)*M),tuple((c-o2*w*.7)*M)];F.append((b0,b0+1,b0+2,b0+3))
    o=obj('tuft',V,F,gr,False);o.parent=W
zz=ST-34;Zs=[]
for hh in cs:zz+=hh+1.2;Zs.append(zz)
for x,r,n,q in((-300,3,60,52),(250,4,70,66),(640,2,40,50),(-720,4,70,64),(70,6,34,36)):tuft(x,Zs[r],n,q)
# ---- light: the floods at the foot of the Wall, the night, and one soft card over the glass
floods=[];
for i,x in enumerate((0,-560,560,-1120,1120)):
    l=light('AREA','flood%d'%i,1,(1,.78,.50),(x,WD-120,ST+8),size=150,size_y=18,look=(x,WD,150));l.parent=W;floods.append(l)
glow=light('AREA','from the wall',1,(1,.77,.49),(0,WD-70,330),size=1500,size_y=260,look=(0,0,0));glow.parent=W;glow.visible_camera=False;glow.visible_glossy=False
sm_=bpy.data.materials.new('sheen');sm_.use_nodes=True;t=sm_.node_tree;t.nodes.clear();o_=node(t,'OutputMaterial');em=node(t,'Emission');em.name='em';em.inputs[0].default_value=(1,.80,.52,1);tc=node(t,'TexCoord');gt=node(t,'TexGradient',gradient_type='QUADRATIC_SPHERE');mp=node(t,'Mapping');mp.inputs['Location'].default_value=(-1,-1,0);mp.inputs['Scale'].default_value=(2,2,1);link(t,tc.outputs['UV'],mp.inputs[0]);link(t,mp.outputs[0],gt.inputs[0]);ml=node(t,'Math',operation='MULTIPLY');ml.name='gain';link(t,gt.outputs['Factor'],ml.inputs[0]);link(t,ml.outputs[0],em.inputs[1]);link(t,em.outputs[0],o_.inputs[0])
bpy.ops.mesh.primitive_plane_add(size=1);sheen=bpy.context.object;sheen.scale=(1700*M,1150*M,1);sheen.location=(0,(WD-40)*M,470*M);sheen.rotation_euler=(math.radians(62),0,0);sheen.data.materials.append(sm_);sheen.parent=W;sheen.visible_camera=False;sheen.visible_diffuse=False;sheen.visible_shadow=False;sheen.visible_transmission=False
rake=light('AREA','rake',1,(1,.80,.55),(-900,900,420),size=120,look=(0,60,0));rake.parent=W;rake.visible_camera=False
moon=light('AREA','moon',1,(.60,.72,1.0),(-420,-300,900),size=420,look=(0,0,0));moon.visible_camera=False
card=light('AREA','card',1,(1,.90,.74),(150,40,420),size=60,look=(0,0,0));card.visible_camera=False
world((.030,.040,.070),.8)
# ---- how it goes
def ss(a,b,x):t=min(1,max(0,(x-a)/(b-a)));return t*t*(3-2*t)
def lerp(a,b,t):return a+(b-a)*t
c=cam((0,-300,300),(0,0,0),50,4,(0,0,0));cd=c.data
# keys: progress, azimuth, height above the glass in degrees, distance, lens, where it looks (mm, on the glass), where that stands in the picture
KEYS=(dict(desk=[(0,-11,20,122,52,(-6,3),(.80,.56)),(.28,-10,25,134,34,(-3,1),(.755,.56)),(.60,0,30.5,140,18.5,(0,-3),(.71,.70)),(1,0,22,90,20,(0,3),(.72,.695))],
 port=[(0,-32,18,120,52,(-8,4),(.50,.62)),(.28,-20,25,150,40,(-3,2),(.50,.65)),(.60,0,32,152,23,(0,-4),(.5,.665)),(1,0,22.5,106,24,(0,3),(.5,.70))]))[fmt]
def key(p):
    K=KEYS;i=max(j for j in range(len(K)-1) if K[j][0]<=p) if p>0 else 0
    def at(j,f):
        v=K[j]
        return np.array([v[1],v[2],math.log(v[3]),v[4],*v[5],*v[6]],float)
    def slope(j):
        if j==0 or j==len(K)-1:return np.zeros(8)
        return (at(j+1,0)-at(j-1,0))/(K[j+1][0]-K[j-1][0])*(.6 if j==len(K)-2 else 1)
    a,b=K[i][0],K[i+1][0];h=b-a;t=(p-a)/h;m0,m1=slope(i)*h,slope(i+1)*h;A,B=at(i,0),at(i+1,0)
    return (2*t**3-3*t*t+1)*A+(t**3-2*t*t+t)*m0+(-2*t**3+3*t*t)*B+(t**3-t*t)*m1
def pose(p):
    ang=-112*(1-ss(.0,.60,p)) # where the Wall is, from straight ahead: less than nothing is to the left
    g=ss(.485,.75,p);az,el,di,le,lx,ly,mx_,my=key(p);di=math.exp(di)
    a=math.radians(-ang);W.rotation_euler.z=a;arrow.rotation_euler.z=a;bead.location=(-math.sin(a)*R*M,math.cos(a)*R*M,(Z+1.75-.5*ss(.55,.6,p))*M);bl.location=(bead.location.x,bead.location.y,(Z+3.4)*M)
    wave.outputs[0].default_value=(g*190-.5)*M;left.outputs[0].default_value=-ss(.455,.505,p)
    q=ss(.50,.62,p);ivb.inputs['Base Color'].default_value=(*[lerp(x,y,q) for x,y in zip(hexl('#f7f1e4'),hexl('#120f0b'))],1);ivb.inputs['Subsurface Weight'].default_value=.25*(1-q);ivb.inputs['Emission Color'].default_value=(1,.86,.66,1);ivb.inputs['Emission Strength'].default_value=.17*(1-q)
    bb.inputs['Emission Color'].default_value=(1,lerp(.60,.86,q),lerp(.22,.66,q),1);bb.inputs['Emission Strength'].default_value=lerp(7,15,q);bl.data.energy=lerp(.016,.05,q)
    for i,l in enumerate(floods):l.data.energy=(lerp(26,175,g) if i==0 else lerp(20,40,g))
    glow.data.energy=lerp(150,300,g);rake.data.energy=lerp(210,300,g);ml.inputs[1].default_value=lerp(1.5,4.2,g);moon.data.energy=lerp(620,170,g);card.data.energy=lerp(5,8,g)
    e=math.radians(el);z_=math.radians(az);T=Vector((lx,ly,Z));C=T+Vector((math.sin(z_)*math.cos(e),-math.cos(z_)*math.cos(e),math.sin(e)))*di
    c.location=C*M;c.rotation_euler=(T-C).to_track_quat('-Z','Y').to_euler();cd.lens=le;cd.sensor_fit='HORIZONTAL' if D else 'VERTICAL';ar=1080/1920 if D else 1080/1620;sw=36.
    if D:cd.shift_x=-(mx_-.5);cd.shift_y=(my-.5)*ar
    else:cd.shift_x=-(mx_-.5)*ar;cd.shift_y=(my-.5)
    cd.dof.aperture_fstop=lerp(5.6,13,ss(.1,.6,p))*(1-.45*ss(.75,1,p));F=Vector((0,2,Z+2));cd.dof.focus_distance=(F-C).dot((T-C).normalized())*M
# where on the path each picture is taken: measured on small pictures (retime.py), so that equal scrolling changes the picture about equally and nothing stands still
WAY=[0,.1183,.2045,.2882,.3606,.4217,.4816,.5436,.6091,.6989,.794,.8837,1]
def when(u):
    n=len(WAY)-1;i=min(n-1,int(u*n));f=u*n-i;sl=lambda j:WAY[1]-WAY[0] if j==0 else WAY[n]-WAY[n-1] if j==n else 2/(1/(WAY[j]-WAY[j-1])+1/(WAY[j+1]-WAY[j]))
    return (2*f**3-3*f*f+1)*WAY[i]+(f**3-2*f*f+f)*sl(i)+(3*f*f-2*f**3)*WAY[i+1]+(f**3-f*f)*sl(i+1)
os.makedirs(out,exist_ok=True)
for w in want:
    f=f'{out}/{fmt}-{int(w):03d}.png'
    if os.path.exists(f):continue
    t0=time.time();pose(when(int(w)/(N-1)));render(f[:-4]+'.part.png');os.replace(f[:-4]+'.part.png',f);print('PIC',f,round(time.time()-t0,1),flush=True)
