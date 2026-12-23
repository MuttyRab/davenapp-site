# one winter day on the window sill: the phone with the app's zmanim, a siddur, and the city out of focus behind them.
# The camera travels past the phone while the day goes by: 109 pictures, one for each step of the reader's scrolling, three to every state of the sky.
# usage: sillcam.py <desk|port> <spp> <scale%> <threads> <frames 0-108,>
import os,sys,json;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from seforim import *
from times import T,LIT,KEY,EMS
fmt,spp,scale,th,which=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),[int(a) for a in sys.argv[5].split(',')];D=fmt=='desk'
W_,H_=(1600,900) if D else (880,1100)
OW,OH,DEP=1330,1680,430   # opening, depth of the wall
def arch(w,h,n=64):
    a=w/2;return [(-a,0)]+[(a,0)]+[(a*math.cos(math.pi*i/n),h-a+a*math.sin(math.pi*i/n)) for i in range(n+1)]
def ring(name,outer,inner,y0,y1,m,bev=0):
    # an extruded frame between two arches with the same number of points
    V=[];F=[];n=len(outer)
    for y in(y0,y1):
        for q in(outer,inner):V+=[(x*M,y*M,z*M) for x,z in q]
    for i in range(n):
        j=(i+1)%n;F+=[(i,j,n+j,n+i),(2*n+i,3*n+i,3*n+j,2*n+j),(n+i,n+j,3*n+j,3*n+i),(i,2*n+i,2*n+j,j)]
    o=obj(name,V,F,m,True,30)
    if bev:b=o.modifiers.new('b','BEVEL');b.width=bev*M;b.segments=3;b.limit_method='ANGLE';b.angle_limit=math.radians(50)
    return o
def room():
    w=mat('wall',hexl('#8f7350'),.92);noise_bump(w,10,.42,.022,hexl('#74593a'),1.0,12)
    r=mat('reveal',hexl('#c9ad82'),.85);noise_bump(r,10,.40,.018,hexl('#b0915f'),1.1,12)
    wd=mat('wood',hexl('#3a2413'),.34);noise_bump(wd,30,.18,.004,hexl('#24150a'),3,12)
    # the wall: a big sheet with the arch cut out, then the splayed reveal
    A=arch(OW+130,OH+65);n=len(A);B=6000;V=[(x*M,0,z*M) for x,z in A];bm=bmesh.new();o=[bm.verts.new(v) for v in V];q=[bm.verts.new((x*M,0,z*M)) for x,z in((-B,-B),(B,-B),(B,B),(-B,B))]
    es=[bm.edges.new((o[i],o[(i+1)%n])) for i in range(n)]+[bm.edges.new((q[i],q[(i+1)%4])) for i in range(4)];bmesh.ops.triangle_fill(bm,use_beauty=True,edges=es)
    a=(OW+130)/2;hh=OH+65
    def inside(p):
        x,z=p.x/M,p.z/M
        return abs(x)<a and z>0 and (z<hh-a or x*x+(z-(hh-a))**2<a*a)
    bmesh.ops.delete(bm,geom=[f for f in bm.faces if inside(f.calc_center_median())],context='FACES_ONLY');me=bpy.data.meshes.new('wall');bm.to_mesh(me);ob=bpy.data.objects.new('wall',me);bpy.context.collection.objects.link(ob);me.materials.append(w)
    I=arch(OW,OH);V=[];F=[];K=14
    for k in range(K+1):
        t=k/K;e=26*max(0,1-t*9)**2 if t<.12 else 0
        for (x0,z0),(x1,z1) in zip(A,I):V.append(((x0*(1-t)+x1*t+(math.copysign(e,x0)))*M,(DEP*t+0)*M,((z0*(1-t)+z1*t)+(e if z0>10 else 0))*M))
    for k in range(K):
        for i in range(n):
            if i==0:continue
            j=(i+1)%n;F.append((k*n+i,k*n+j,(k+1)*n+j,(k+1)*n+i))
    obj('reveal',V,F,r,True,60)
    # sill: one thick board, its nose past the wall
    box('sill',-(OW/2+150),OW/2+150,-95,DEP+30,-46,0,wd,7);box('apron',-(OW/2+110),OW/2+110,-30,4,-120,-46,wd,4)
    # the frame: arch and two rails; no upright, because crossed bars make a sign that has no place here
    ring('frame',arch(OW+6,OH+3),[(x*.0+(x-math.copysign(46,x)),max(z,46) if z<OH-OW/2 else (OH-OW/2)+(z-(OH-OW/2))*((OW/2-46)/(OW/2))) for x,z in [(x if z<OH-OW/2 else x*((OW/2-46)/(OW/2))+math.copysign(46,x) if abs(x)>1e-6 else 46.0,z) for x,z in arch(OW,OH)]],DEP-52,DEP+6,wd,3)
#    box('mull',-17,17,DEP-46,DEP,0,OH-20,wd,3)
    for z in(OH*.36,OH*.67):box('rail',-OW/2+20,OW/2-20,DEP-46,DEP,z-15,z+15,wd,3)
    # the rest of the room is dark behind us
    dk=mat('dark',(.02,.015,.01),1);bpy.ops.mesh.primitive_cube_add(size=1,location=(0,-45,0));c=bpy.context.object;c.scale=(120,89.9,120);c.data.materials.append(dk);c.visible_camera=False
    for f in list(c.data.polygons):pass
    bm=bmesh.new();bm.from_mesh(c.data);bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.normal.y>.5],context='FACES_ONLY');bm.to_mesh(c.data);bm.free()
LITN,HAZE,EMN=[],[],[]
def bmat(k,lit,haze,near):
    m=mat('b',(.2,.12,.08),.8);t=m.node_tree;N=t.nodes;Lk=t.links;b=N['Principled BSDF'];out=N['Material Output']
    def math_(op,a,c=None):
        q=N.new('ShaderNodeMath');q.operation=op
        for i,v in enumerate((a,c)):
            if v is None:continue
            if isinstance(v,(int,float)):q.inputs[i].default_value=v
            else:Lk.new(v,q.inputs[i])
        return q.outputs[0]
    at=N.new('ShaderNodeAttribute');at.attribute_name='tint';uv=N.new('ShaderNodeUVMap');s=N.new('ShaderNodeSeparateXYZ');Lk.new(uv.outputs[0],s.inputs[0])
    fx,fy=math_('FRACT',s.outputs[0]),math_('FRACT',s.outputs[1]);cx,cy=math_('FLOOR',s.outputs[0]),math_('FLOOR',s.outputs[1])
    inx=math_('MULTIPLY',math_('GREATER_THAN',fx,.31),math_('LESS_THAN',fx,.69));iny=math_('MULTIPLY',math_('GREATER_THAN',fy,.22),math_('LESS_THAN',fy,.74));w=math_('MULTIPLY',math_('MULTIPLY',inx,iny),at.outputs['Alpha'])
    cb=N.new('ShaderNodeCombineXYZ');Lk.new(cx,cb.inputs[0]);Lk.new(cy,cb.inputs[1]);wn=N.new('ShaderNodeTexWhiteNoise');wn.noise_dimensions='3D';Lk.new(cb.outputs[0],wn.inputs['Vector'])
    mx=N.new('ShaderNodeMix');mx.data_type='RGBA';Lk.new(w,mx.inputs[0]);Lk.new(at.outputs['Color'],mx.inputs[6]);mx.inputs[7].default_value=(.018,.022,.028,1);Lk.new(mx.outputs[2],b.inputs['Base Color'])
    Lk.new(math_('SUBTRACT',.85,math_('MULTIPLY',w,.75)),b.inputs['Roughness'])
    gt=math_('GREATER_THAN',wn.outputs['Value'],1-lit);on=math_('MULTIPLY',w,gt);cs=N.new('ShaderNodeSeparateColor');Lk.new(wn.outputs['Color'],cs.inputs[0]);b.inputs['Emission Color'].default_value=(1,.55,.22,1);Lk.new(math_('MULTIPLY',on,math_('ADD',.35,cs.outputs[1])),b.inputs['Emission Strength'])
    em=N.new('ShaderNodeEmission');em.inputs[0].default_value=(*haze,1);cd=N.new('ShaderNodeCameraData');f=math_('SUBTRACT',1,math_('EXPONENT',math_('MULTIPLY',cd.outputs['View Distance'],-1/26000)));sh=N.new('ShaderNodeMixShader');Lk.new(f,sh.inputs[0]);Lk.new(b.outputs[0],sh.inputs[1]);Lk.new(em.outputs[0],sh.inputs[2]);Lk.new(sh.outputs[0],out.inputs['Surface'])
    m['em']=1;m['lit']=0;LITN.append(gt.node);HAZE.append(em);return m,b,on
def city(k,lit,haze,ems):
    m,b,on=bmat(k,lit,haze,0);b.inputs['Emission Strength'].default_value=1;q=m.node_tree.nodes.new('ShaderNodeMath');q.operation='MULTIPLY';src=b.inputs['Emission Strength'].links[0].from_socket;m.node_tree.links.new(src,q.inputs[0]);q.inputs[1].default_value=ems;EMN.append(q);m.node_tree.links.new(q.outputs[0],b.inputs['Emission Strength'])
    rng=np.random.default_rng(23);V=[];F=[];U=[];C=[]
    brick=[(.20,.085,.055),(.24,.12,.075),(.30,.22,.15),(.16,.10,.08),(.34,.27,.20),(.22,.17,.14),(.13,.075,.055)]
    def quad(p,uv,c,win):
        n=len(V);V.extend(p);F.append((n,n+1,n+2,n+3));U.extend(uv);C.extend([(*c,win)]*4)
    def bx(x,y,w,d,z0,z1,c,win=1.,cw=30,ch=33):
        # metres*10; windows cw by ch
        x0,x1,y0,y1=x-w/2,x+w/2,y-d/2,y+d/2;o=float(rng.integers(0,900));nx,ny,nz=max(1,round(w/cw)),max(1,round(d/cw)),max(1,round((z1-z0)/ch))
        for (a,e,n_) in(((x0,y0),(x1,y0),nx),((x1,y0),(x1,y1),ny),((x1,y1),(x0,y1),nx),((x0,y1),(x0,y0),ny)):
            quad([(*a,z0),(*e,z0),(*e,z1),(*a,z1)],[(o,o),(o+n_,o),(o+n_,o+nz),(o,o+nz)],c,win);o+=37
        quad([(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)],[(0,0)]*4,tuple(v*.6 for v in c),0.)
    def tank(x,y,z,r=17,h=34):
        c=(.13,.075,.04);n=20
        for i in range(n):
            a,e=2*math.pi*i/n,2*math.pi*(i+1)/n;quad([(x+r*math.cos(a),y+r*math.sin(a),z+26),(x+r*math.cos(e),y+r*math.sin(e),z+26),(x+r*.96*math.cos(e),y+r*.96*math.sin(e),z+26+h),(x+r*.96*math.cos(a),y+r*.96*math.sin(a),z+26+h)],[(0,0)]*4,c,0.)
            quad([(x+r*1.08*math.cos(a),y+r*1.08*math.sin(a),z+25+h),(x+r*1.08*math.cos(e),y+r*1.08*math.sin(e),z+25+h),(x,y,z+44+h),(x,y,z+44+h)],[(0,0)]*4,(.09,.06,.04),0.)
        for sx in(-1,1):
            for sy in(-1,1):bx(x+sx*r*.7,y+sy*r*.7,2,2,z,z+27,(.05,.04,.035),0.)
        bx(x,y,r*1.9,r*1.9,z+23,z+26,(.05,.04,.035),0.)
    H0=-14 # roofs around our own height; the horizon is at eye level
    x=-640.
    while x<760:   # the block across the way
        w=rng.uniform(58,92);z=rng.uniform(-150,-92);c=brick[rng.integers(7)];y=560+rng.uniform(-8,8);bx(x+w/2,y,w-1,180,-420,z,c,1.,w/3,38)
        bx(x+w/2,y-91,w+3,7,z-9,z+3,tuple(v*.8 for v in c),0.);bx(x+w/2,y-88,w-2,5,z,z+9,c,0.)
        if rng.random()<.5:bx(x+rng.uniform(.3,.7)*w,y+20,26,30,z,z+26,tuple(v*.9 for v in c),0.)
        if rng.random()<.6:cx=x+rng.uniform(.15,.85)*w;bx(cx,y+rng.uniform(-50,40),9,12,z,z+rng.uniform(18,30),brick[0],0.)
        x+=w
    tank(-150,640,-112,15,30);tank(190,760,-96,15,30)
    for i in range(46):  # the avenues behind
        y=rng.uniform(950,2900);x=rng.uniform(-.62,.62)*y;w=rng.uniform(110,240);z=rng.uniform(-135,-62+.012*y);c=brick[rng.integers(7)];bx(x,y,w,rng.uniform(110,200),-420,z,c,1.,28,33)
        if rng.random()<.6:bx(x+rng.uniform(-20,20),y,w*.6,90,z,z+rng.uniform(20,60),c,1.,28,33);z+=30
        bx(x,y-2,w+6,120,z-8 if z>0 else z-6,z-2 if z>0 else z+1.5,tuple(v*.8 for v in c),0.)      # never level with the roof itself: two surfaces in one place are shown differently by every processor
        if rng.random()<.45:tank(x+rng.uniform(-.3,.3)*w,y-10,z+20,16,32)
    for i in range(150): # midtown, in the haze
        y=rng.uniform(11000,24000);a=rng.normal(.0,.24);x=a*y;h=rng.gamma(2.4,260)*math.exp(-((a-.02)/.28)**2)+150;h=min(h,1900);w=rng.uniform(220,480);c=[(.30,.26,.22),(.22,.22,.24),(.36,.32,.27),(.17,.18,.20)][rng.integers(4)];bx(x,y,w,w,-420,h*.72,c,1.,40,40);bx(x,y,w*.74,w*.74,h*.72,h*.92,c,1.,40,40);bx(x,y,w*.4,w*.4,h*.92,h,c,0.)
    x,y=1500,30000;c=(.36,.33,.29);bx(x,y,900,600,-400,900,c);bx(x,y,560,420,900,2500,c);bx(x,y,420,340,2500,3200,c);bx(x,y,160,160,3200,3810,c,0.);bx(x,y,34,34,3810,4430,c,0.)
    x,y=-2700,25000;bx(x,y,520,520,-400,2000,c);bx(x,y,330,330,2000,2600,c);bx(x,y,200,200,2600,2850,c,0.);bx(x,y,90,90,2850,3000,c,0.);bx(x,y,22,22,3000,3190,c,0.)
    me=bpy.data.meshes.new('city');me.from_pydata([(a,b_,c_+0) for a,b_,c_ in V],[],F);l=me.uv_layers.new();l.data.foreach_set('uv',np.array(U,dtype=np.float32).ravel());ca=me.color_attributes.new('tint','FLOAT_COLOR','CORNER');ca.data.foreach_set('color',np.array(C,dtype=np.float32).ravel())
    o=bpy.data.objects.new('city',me);bpy.context.collection.objects.link(o);me.materials.append(m)
    g=mat('street',(.04,.036,.033),.95);bpy.ops.mesh.primitive_plane_add(size=60000,location=(0,29800,-420));bpy.context.object.data.materials.append(g)

NF=109
if D:PX,RZ,BX,BY,BR,FS=390.,-12.,-122.,150.,62.,.7;LAMP,FRONT=2.,6.
else:PX,RZ,BX,BY,BR,FS=330.,-9.,-88.,120.,24.,1.05;LAMP,FRONT=2.,9.
sm=lambda u:u*u*(3-2*u)
def camera(u):
    # from the window, past the siddur, to the phone. The lens keeps level and does not turn, so near things pass far ones as they do for the eye.
    e=.35*u+.65*sm(u)
    P=((-170,-860,190,54,.300,-.088),(30,-520,110,61,.205,-.092)) if D else ((70,-640,185,70,.0,-.10),(-34,-420,120,93,-.035,-.15))
    return [a+(b-a)*e for a,b in zip(*P)]
KEYS=None
def at(v,q):i=min(int(q),35);t=q-i;return v[i]+(v[i+1]-v[i])*t
def sky(i):
    p=S+f'win/sky-{i:02d}.npy'
    if os.path.exists(p):return np.load(p).astype(np.float32)
    import lzma,hashlib
    r=lzma.decompress(open(S+f'skies/sky-{i:02d}.xz','rb').read());n=len(r)//2;b=np.frombuffer(r,np.uint8);d=(b[:n].astype(np.uint16)<<8|b[n:]).reshape(3,2520,5040)
    a=np.cumsum(d,axis=2,dtype=np.uint16).transpose(1,2,0).copy();assert hashlib.sha256(a.tobytes()).hexdigest()==json.load(open(S+'skies/sums.json'))[f'{i:02d}'],i
    return a.view(np.float16).astype(np.float32)
from functools import lru_cache
from times import EL,AZ
sky=lru_cache(3)(sky)
s=reset(spp=spp,w=W_,h=H_,threads=th);s.render.resolution_percentage=scale;s.view_settings.look='AgX - Medium High Contrast';s.cycles.max_bounces=10;s.cycles.diffuse_bounces=6
t=s.world.node_tree;b=t.nodes['Background'];e=t.nodes.new('ShaderNodeTexEnvironment');g=t.nodes.new('ShaderNodeTexCoord');mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(0,0,math.radians(-90));t.links.new(g.outputs['Generated'],mp.inputs[0]);t.links.new(mp.outputs[0],e.inputs[0]);t.links.new(e.outputs[0],b.inputs[0])
lp=t.nodes.new('ShaderNodeLightPath');ad=t.nodes.new('ShaderNodeMapRange');ad.inputs['To Min'].default_value=5.5;ad.inputs['To Max'].default_value=1;t.links.new(lp.outputs['Is Camera Ray'],ad.inputs['Value']);t.links.new(ad.outputs[0],b.inputs[1])
room();city('',LIT[0],(0,0,0),EMS[0])
sun=light('SUN','sun',0,(1,1,1),angle=math.radians(6))
lamp=light('AREA','lamp',1,(1,.62,.32),(PX-620,-900,560),size=260,look=(PX,60,60));lamp.visible_glossy=False
import seforim;seforim.FONT=None
G,P=gilt(),pages();bk=book('סידור',46,214,150,leather('green','#0d3a24','#08251a'),G,P,'סידור')
p,sc=iphone(None);t_=math.radians(8);p.rotation_euler=(math.pi/2-t_,0,math.radians(RZ));p.location=(PX*M,40*M,(74.8*math.cos(t_)+4*math.sin(t_)+.2)*M)
bpy.data.materials['bezel'].node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=.15
bk.rotation_euler=(0,0,math.radians(BR));bk.location=((PX+BX)*M,BY*M,0)
front=light('AREA','front',1,(1,.80,.56),(PX-420,-420,330),size=120,look=(PX-60,80,90));front.visible_glossy=False
light('AREA','rim',7,(1,.80,.56),(PX+190,120,190),size=16,size_y=240,look=(PX,40,75)).visible_glossy=True
c=cam((PX,-500,110),(PX,0,110),60);c.data.sensor_fit='HORIZONTAL';c.data.clip_end=2e5;c.data.clip_start=.1;c.data.dof.use_dof=True;c.data.dof.aperture_fstop=FS
for n in which:
    u=n/(NF-1);q=u*36;i=min(int(q),35);r=q-i;a=sky(i)*(1-r)+sky(i+1)*r if r>1e-6 else sky(i).copy();bh,bw=a.shape[:2];el=at(EL,q);az=at(AZ,q)
    vis=a[int(bh*.505):int(bh*.70),int(bw*.42):int(bw*.58)];med=float(np.percentile(vis.mean(-1),55));ex=at(KEY,q)/med
    sat=1+.30*min(1,max(0,(el-3)/12));mm=a.mean(-1,keepdims=True);a=np.maximum(mm+(a-mm)*sat,0);a=np.minimum(a*ex,60);old=e.image
    im=bpy.data.images.new(f'sky{n}',bw,bh,float_buffer=True,alpha=False);im.colorspace_settings.name='Linear Rec.709';im.pixels.foreach_set(np.concatenate([a,np.ones((bh,bw,1),np.float32)],-1).ravel());im.pack();e.image=im       # a new picture each time: Cycles keeps an old one it has already loaded
    if old:bpy.data.images.remove(old)
    haze=tuple(float(v) for v in a[int(bh*.505):int(bh*.525),int(bw*.40):int(bw*.60)].mean((0,1)));HAZE[0].inputs[0].default_value=(*haze,1);LITN[0].inputs[1].default_value=1-at(LIT,q);EMN[0].inputs[1].default_value=at(EMS,q)
    # the same low sun as in the still pictures; it comes and goes softly at the horizon
    ev,av=math.radians(max(el,2.2)*1.0+3.0),math.radians(az*1.55);d=Vector((math.sin(av)*math.cos(ev),math.cos(av)*math.cos(ev),math.sin(ev)));w=min(1,max(0,(el-1)/14));k=min(1,max(0,(el+1.5)/3.5));sun.data.energy=(2.2+7*w)*sm(k);sun.data.color=(1,.40+.46*w,.13+.58*w);sun.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler()
    f=1-min(1,max(0,(el+6)/14));lamp.data.energy=LAMP*(12+24*f);front.data.energy=FRONT*(26+10*f)
    CX,CY,CZ,L,SX,SY=camera(u);c.location=((PX+CX)*M,CY*M,CZ*M);c.rotation_euler=(math.pi/2,0,0);c.data.lens=L;c.data.shift_x=SX;c.data.shift_y=SY;c.data.dof.focus_distance=(34-CY)*M
    bpy.context.view_layer.update();o=OUT(S+f'sill/{fmt}-{n:03d}.json',S);json.dump(corners(sc),open(o,'w'));render(S+f'sill/{fmt}-{n:03d}.png');print('SILL',n,flush=True)
