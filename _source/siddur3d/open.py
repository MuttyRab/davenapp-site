# The siddur comes off its place, lies down on the lit table and opens. python open.py <spp> <scale> <threads> <desk|port> <folder> <frames>
#   frames: o0..o31 the way from the shelf film's picture 10 to the open book; t1..t11 one leaf going over; c1..c18 the way on to the shelf film's picture 40
# For every picture: <name>.exr  the scene in linear light with bare paper; <name>-uv.npz  for every point (3 x 3 in a pixel): which page lies there and where on it. Any page is put in later by page.py.
import sys,os,json,math
H_=os.path.dirname(os.path.abspath(__file__));spp,scale,th,F,O,want=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],os.path.abspath(sys.argv[5]),sys.argv[6].split(',')
os.makedirs(O,exist_ok=True);O_=O;src=open(H_+'/../gpu-library/library.py').read();me=H_+'/../gpu-library/library.py'
sys.argv=['library.py',str(spp),str(scale),str(th),'111','10','x',F];__file__=me;exec(compile(src[:src.index('for i in only:')],me,'exec'));O=O_
import numpy as np
from mathutils import Quaternion
s=bpy.context.scene;T,H,Dp=50,236,162;TB=3.2
def drop(e):
    for k in list(e.children):drop(k)
    bpy.data.objects.remove(e)
drop(a)
# ---- the book in three parts that hang together: the back board with the later pages, the spine, the front board with the earlier ones. Its own frame is the standing book's: x across, y from the spine to the open edge, z up
lea=L['green'];paper=mat('paper',hexl('#efe5cf'),.86);noise_bump(paper,55,.10,.0012,hexl('#e9dcc2'),2.2,6)
def edge_mat():                                                                              # the cut edge: leaf upon leaf
    m=mat('leaves',hexl('#dcc9a0'),.75);t=m.node_tree;b=t.nodes['Principled BSDF'];uv=t.nodes.new('ShaderNodeUVMap');sep=t.nodes.new('ShaderNodeSeparateXYZ');t.links.new(uv.outputs['UV'],sep.inputs[0])
    n=t.nodes.new('ShaderNodeTexNoise');n.noise_dimensions='2D';n.inputs['Scale'].default_value=1;n.inputs['Detail'].default_value=3;c=t.nodes.new('ShaderNodeCombineXYZ');k=t.nodes.new('ShaderNodeMath');k.operation='MULTIPLY';k.inputs[1].default_value=150;q=t.nodes.new('ShaderNodeMath');q.operation='MULTIPLY';q.inputs[1].default_value=1.6
    t.links.new(sep.outputs[1],k.inputs[0]);t.links.new(sep.outputs[0],q.inputs[0]);t.links.new(q.outputs[0],c.inputs[0]);t.links.new(k.outputs[0],c.inputs[1]);t.links.new(c.outputs[0],n.inputs['Vector'])
    r=t.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.32;r.color_ramp.elements[0].color=(*hexl('#a98c58'),1);r.color_ramp.elements[1].position=.62;r.color_ramp.elements[1].color=(*hexl('#ecdfc2'),1);t.links.new(n.outputs['Fac'],r.inputs[0]);t.links.new(r.outputs[0],b.inputs['Base Color'])
    u=t.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=.35;u.inputs['Distance'].default_value=.002;t.links.new(n.outputs['Fac'],u.inputs['Height']);t.links.new(u.outputs[0],b.inputs['Normal']);return m
leaves=edge_mat();E=bpy.data.objects.new('sid',None);bpy.context.collection.objects.link(E)
b_=T*.17;sp=[arcband(T,b_,0,H,0,lea,3.2,name='spine')];zs=[H*.13,H*.30,H*.47,H*.64,H*.86]
for z in zs:
    sp.append(arcband(T,b_,z-2.1,z+2.1,2.0,lea));sp+=[arcband(T,b_,z+e-.45,z+e+.45,.18,G,1) for e in(-5.2,5.2)]
for z in(4,7.2,H-7.2,H-4):sp.append(arcband(T,b_,z-.4,z+.4,.18,G,1))
t_,w_=text('סידור',T*.40,G,(T,b_))
if w_>T*.8:bpy.data.objects.remove(t_);t_,w_=text('סידור',T*.40*T*.8/w_,G,(T,b_))
t_.location.z=(zs[3]+zs[4])/2*M;sp.append(t_)
for i0,i1 in((0,1),(1,2),(2,3)):
    z=(zs[i0]+zs[i1])/2;r=T*.085;V=[(0,0,r),(r*.62,0,0),(0,0,-r),(-r*.62,0,0)];V=[(x*M,(-b_*(1-(x/(T/2))**2)-.35)*M,(zz+z)*M) for x,_,zz in V]+[(0,(-b_-.75)*M,z*M)];sp.append(obj('loz',V,[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],G,False))
SP=parent(sp,'spine');SP.parent=E
back=box('back',T/2-TB,T/2,-.5,Dp,0,H,lea,1.1);back.parent=E
fr=[box('front',-T/2,-T/2+TB,-.5,Dp,0,H,lea,1.1)];gx=lambda y0,y1,z0,z1:fr.append(box('g',-T/2-.35,-T/2+.2,y0,y1,z0,z1,G,.15))
for ins,w0 in((9,1.3),(12.5,.6)):gx(ins,Dp-ins,ins,ins+w0);gx(ins,Dp-ins,H-ins-w0,H-ins);gx(ins,ins+w0,ins,H-ins);gx(Dp-ins-w0,Dp-ins,ins,H-ins)
t_,w_=text('סידור',Dp*.27,G,None,.6)
if w_>Dp*.62:bpy.data.objects.remove(t_);t_,w_=text('סידור',Dp*.27*Dp*.62/w_,G,None,.6)
t_.rotation_euler=(0,0,-math.pi/2);t_.location=(-T/2*M,Dp/2*M,H*.60*M);fr.append(t_);FB=parent(fr,'frontboard');FB.parent=E
# a ribbon of its own, as a siddur has it: out of the foot of the gutter, over the edge
# ---- pages. In the plane across the book: X to the right as it lies, Z up; the back board under the left half
Z0,Z1=4,H-5
def frame(psi):
    c,n=(math.cos(psi),math.sin(psi)),(-math.sin(psi),math.cos(psi));C=(T/2*c[0],T/2*c[1]);return c,n,C
def top(psi,f=1,n=46):                                                                       # the line a leaf takes from the spine to the open edge; f: how high it lies in its half
    c,nn,C=frame(psi);op=1-math.sin(psi);A=(C[0]*f+nn[0]*2.2*(f),C[1]*f+nn[1]*2.2*f+TB*(1-f)*(1-op*.6));zt=TB+(T/2-TB)*f;px=-10-6*op;d=math.hypot(A[0]-px,A[1]-zt);k1,k2=d*(.34+.34*op*f),d*.42
    B1=(A[0]+nn[0]*k1,A[1]+nn[1]*k1);B2=(px+k2,zt);xe=-(Dp-5)+op*15*f;P=[];m=n//2
    for i in range(m+1):
        u=i/m;q=[(1-u)**3,3*u*(1-u)**2,3*u*u*(1-u),u**3];P.append((q[0]*A[0]+q[1]*B1[0]+q[2]*B2[0]+q[3]*px,q[0]*A[1]+q[1]*B1[1]+q[2]*B2[1]+q[3]*zt))
    for i in range(1,n-m+1):
        u=i/(n-m);P.append((px+(xe-px)*u,zt-op*f*(4.6*u*u+1.0*math.sin(math.pi*u))))
    return P
def loc(X,Z):return (T/2-Z,-X)                                                               # that plane in the book's own frame
def length(P):
    o=[0]
    for p,q in zip(P,P[1:]):o.append(o[-1]+math.hypot(q[0]-p[0],q[1]-p[1]))
    return [v/o[-1] for v in o]
def mesh(name,V,Fc,UV,m,idx=None):
    me=bpy.data.meshes.new(name);me.from_pydata([(x*M,y*M,z*M) for x,y,z in V],[],Fc);o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o);me.materials.append(m);uv=me.uv_layers.new(name='UVMap')
    for l in me.loops:uv.data[l.index].uv=UV[l.vertex_index]
    for p in me.polygons:p.use_smooth=True
    o.parent=E;return o
def flip(psi,V):                                                                             # the other half: the same, mirrored over the middle of the spine
    c,n,C=frame(psi);o=[]
    for x,y,z in V:
        X,Z=-y-C[0],(T/2-x)-C[1];d=X*n[0]+Z*n[1];o.append((*loc(C[0]+2*d*n[0]-X,C[1]+2*d*n[1]-Z),z))
    return o
ROW=26
def sheet(P,name,m,idx,mirror=None,lift=0):                                                  # one page: u from its left edge to its right as it is read, v from the foot to the head
    n=len(P);u=length(P);V=[];UV=[];Fc=[]
    for r in range(ROW+1):
        z=Z0+(Z1-Z0)*r/ROW
        for i,(X,Z) in enumerate(P):V.append((*loc(X,Z+lift),z));UV.append(((u[i] if idx in(2,4) else 1-u[i]),r/ROW))
    for r in range(ROW):
        for i in range(n-1):q=r*n+i;Fc.append((q,q+1,q+n+1,q+n))
    if mirror is not None:V=flip(mirror,V)
    o=mesh(name,V,Fc,UV,m);o['page']=idx;return o
def block(psi,right):
    NF=14;R=[top(psi,f/NF) for f in range(NF+1)];n=len(R[0]);V=[];UV=[];Fc=[]
    for z in(Z0,Z1):                                                                         # foot and head: every leaf's own line
        o=len(V)
        for f,P in enumerate(R):
            for i,(X,Z) in enumerate(P):V.append((*loc(X,Z),z));UV.append((i/n*3+(7 if z>9 else 0),f/NF))
        for f in range(NF):
            for i in range(n-1):q=o+f*n+i;Fc.append((q,q+1,q+n+1,q+n))
    o=len(V)
    for f,P in enumerate(R):                                                                 # the open edge
        for r in range(ROW+1):V.append((*loc(*P[-1]),Z0+(Z1-Z0)*r/ROW));UV.append((r/ROW*4+20,f/NF))
    for f in range(NF):
        for r in range(ROW):q=o+f*(ROW+1)+r;Fc.append((q,q+1,q+ROW+2,q+ROW+1))
    return mesh('block',flip(psi,V) if right else V,Fc,UV,leaves)
def ease(x):x=max(0,min(1,x));return x*x*(3-2*x)
def soft(x):x=max(0,min(1,x));return x*x*x*(x*(6*x-15)+10)
now=[]
def bookat(psi,leaf=None):
    global now
    for o in now:bpy.data.objects.remove(o)
    al=math.pi/2-psi;SP.rotation_euler=(0,0,al);SP.location=((T/2-T/2*math.sin(psi))*M,(-T/2*math.cos(psi))*M,0);SP.scale=(1,1-.86*soft(1-math.sin(psi)),1)
    B=Vector((T/2-T*math.sin(psi),-T*math.cos(psi),0));R=Matrix.Rotation(2*al,4,'Z');FB.matrix_local=Matrix.Translation(B*M)@R@Matrix.Translation(Vector((T/2,0,0))*M)
    P=top(psi);now=[block(psi,False),block(psi,True)]
    if psi<math.pi/2-.004:now+=[sheet(P,'left',paper,1),sheet(P,'right',paper,2,psi)]
    if leaf is not None and 0<leaf<1:                                                        # one leaf on its way from the left half to the right: the open edge is lifted first and laid down first
        n=len(P);L_=[math.hypot(P[i+1][0]-P[i][0],P[i+1][1]-P[i][1]) for i in range(n-1)];c,nn,C=frame(psi);Q=[(2*C[0]-x,z) for x,z in P]
        a0=[math.atan2(P[i+1][1]-P[i][1],P[i+1][0]-P[i][0])%(2*math.pi) for i in range(n-1)];a1=[math.atan2(Q[i+1][1]-Q[i][1],Q[i+1][0]-Q[i][0]) for i in range(n-1)];W=[P[0]]
        for i in range(n-1):
            f=i/(n-2);q=soft((leaf*1.42-.42*(1-f**1.4)*1)/1.0);lag=soft((leaf*1.42-.42*(1-f))/1.0);an=a0[i]+(a1[i]-a0[i])*lag;W.append((W[-1][0]+L_[i]*math.cos(an),W[-1][1]+L_[i]*math.sin(an)))
        k=.35*math.sin(math.pi*leaf);now+=[sheet([(x,z+.25+k) for x,z in W],'leaf',paper,3)]
up=Matrix(((0,-1,0),(0,0,1),(-1,0,0)))                                                        # lying: its x down, its y to the left, its z away from the reader
q0=Quaternion((0,0,1),math.radians(58));ql=(Matrix.Rotation(math.radians(-3.5),3,'Z')@up).to_quaternion()
if q0.dot(ql)<0:ql.negate()
X1,Y1=A((-14,-150),(100,-150));y_=lambda u:(10-26*smooth([(0,0),(.2,1),(.34,1)])(u))
U=10/110;L0=Vector((cx(U),cy(U),cz(U)));C0=c.rotation_euler.copy();C0=type(R0)((R0.x+math.radians(tilt(U)),R0.y,0)).to_quaternion();D0=(sx(U),sy(U),stop(U));P0=Vector((110,y_(U),0))
# the reader's place: over the open book, a little to its right, looking down at it
eye=A((X1,-720,640),(X1,-520,446));look=A((X1,-146,8),(X1,-158,8));L1=Vector(eye);C1=(Vector(look)-L1).to_track_quat('-Z','Y');D1=A((-.165,-.012),(0,.0))
d=Vector((trav(U)*M,0,0));g.location=g0+d;rim.location=r0+d;soft_=[o for o in bpy.data.objects if o.name.startswith('soft')][0];soft_.location=s0+d
key.data.energy=ke(U);key.location=((kx(U)-150)*M,-420*M,430*M);key.rotation_euler=(Vector((kx(U)*M,0,120*M))-key.location).to_track_quat('-Z','Y').to_euler();key0=(key.data.energy,key.location.copy(),key.rotation_euler.to_quaternion())
p.location=(3000*M,0,PZ*M);edge.data.energy=0
UE=40/110;E0=Vector((cx(UE),cy(UE),cz(UE)));CE=type(R0)((R0.x+math.radians(tilt(UE)),R0.y,0)).to_quaternion()
def onward(q):                                                                               # the siddur stays open where it lies; the camera goes up and over to the other seforim, to the very place of the shelf film's picture 40
    pose(1);k=soft(q);m=soft(min(1,q*1.12));lift=math.sin(math.pi*k);u=U+(UE-U)*k;c.location=(L1.lerp(E0,k)+Vector((0,-60,30))*lift)*M;c.rotation_quaternion=C1.slerp(CE,m)
    c.data.shift_x=D1[0]+(sx(UE)-D1[0])*k;c.data.shift_y=D1[1]+(sy(UE)-D1[1])*k;f1=(L1-Vector(look)).length;c.data.dof.focus_distance=(f1+(foc(UE)-cy(UE)-f1)*k)*M;c.data.dof.aperture_fstop=D1f+(stop(UE)-D1f)*k
    dd=Vector(((trav(U)+(trav(UE)-trav(U))*k)*M,0,0));g.location=g0+dd+Vector(GO)*M*(1-k);rim.location=r0+dd;soft_.location=s0+dd;rim.data.energy=rim0*k;su.data.energy=sun0*(.8+.2*k)
    for i,(q_,bx,by) in enumerate(R):q_.location=(bx*M,(by-out[i](UE)*soft((q-.45)/.55))*M,0)
    e=1-soft((q-.12)/.8);p.location=((PX+A(230,190)*e)*M,(PY-A(120,60)*e)*M,PZ*M);edge.data.energy=10*(1-e)
    x=kx(U)+(kx(UE)-kx(U))*k;key.location=((x-150)*M,-420*M,430*M);key.rotation_euler=(Vector((x*M,0,120*M))-key.location).to_track_quat('-Z','Y').to_euler();key.data.energy=key0[0]*.75+(ke(UE)-key0[0]*.75)*k
# while the cover tips back it throws the window straight at the reader and would go white: its leather then takes less of that light. At the shelf, and once it lies, it is as it was
def skins():
    r=[]
    for o in [E]+list(E.children_recursive):
        if o.type!='MESH':continue
        for m in o.data.materials:
            if m and m.use_nodes:
                for n in m.node_tree.nodes:
                    if n.type=='BSDF_PRINCIPLED' and n.inputs['Metallic'].default_value<.5 and not n.inputs['Metallic'].is_linked and n not in [x[0] for x in r]:r.append((n,n.inputs['Specular IOR Level'].default_value,n.inputs['Coat Weight'].default_value,m.name))
    return r
SK=None;TAME=float(os.environ.get('TAME','.12'))
def tame(k):
    global SK
    if SK is None:SK=skins()
    f=1-(1-TAME)*soft(k/3.2)*(1-soft((k-8.5)/3.5))
    for n,a,b,_ in SK:n.inputs['Specular IOR Level'].default_value=a*f;n.inputs['Coat Weight'].default_value=b*f
D1f=A(7,8);GO=eval(os.environ.get('GO','(%d,-165,0)'%A(-89,65)));rim0=rim.data.energy;sun0=su.data.energy
def pose(v,leaf=None):
    m=soft((v-.0)/.62);w=soft((v-.34)/.62);k=soft(v/.86);q=q0.slerp(ql,m);E.rotation_mode='QUATERNION';E.rotation_quaternion=q
    # where its middle goes: up a hand's breadth, forward, and down on the table
    mid=lambda q_:q_@Vector((0,Dp/2,H/2));m0=P0+mid(q0);m1=Vector((X1-Dp/2-T/2,Y1,T/2)) ;sh=w*(0)
    pos=m0.lerp(m1,m)+Vector((0,-20,34))*math.sin(math.pi*min(1,m))**1.0
    psi=math.pi/2*(1-w);pos.x=pos.x+0*sh
    E.location=(pos-mid(q))*M;bookat(psi,leaf)
    c.rotation_mode='QUATERNION';c.location=(L0.lerp(L1,k)-Vector((A(34,84)*soft(v/.42)*(1-w),0,0)))*M;c.rotation_quaternion=C0.slerp(C1,k);c.data.shift_x=D0[0]+(D1[0]-D0[0])*k;c.data.shift_y=D0[1]+(D1[1]-D0[1])*k
    bpy.context.view_layer.update();ctr=E.matrix_world@Vector((0,Dp/2*M,H/2*M));f0=(foc(U)-cy(U));f1=(ctr-c.location).length/M;c.data.dof.focus_distance=(f0+(f1-f0)*soft(v/.3))*M;c.data.dof.aperture_fstop=D0[2]+(A(7,8)-D0[2])*soft(v/.45)
    key.data.energy=key0[0]*(1-.25*k)
    g.location=g0+d+Vector(GO)*M*k                                                           # the window's light comes along, so that the open pages lie in it
    su.data.energy=sun0*(1-.2*k);rim.data.energy=rim0*(1-k)                                                               # its reflection would stand in the table beside the book
def uvpass(name):                                                                            # the same picture once more, nine points to a pixel, saying only which page is there and where on it
    s_=s.render.resolution_percentage;keep=[(o,[m for m in o.data.materials]) for o in bpy.data.objects if o.type=='MESH'];cy_=s.cycles;old=(cy_.samples,cy_.use_denoising,cy_.use_adaptive_sampling,cy_.max_bounces,s.world.node_tree.nodes['Background'].inputs[1].default_value,c.data.dof.use_dof,cy_.pixel_filter_type,cy_.filter_width)
    if 'uvm' not in bpy.data.materials:
        m=bpy.data.materials.new('uvm');m.use_nodes=True;t=m.node_tree;t.nodes.clear();o=t.nodes.new('ShaderNodeOutputMaterial');e=t.nodes.new('ShaderNodeEmission');uv=t.nodes.new('ShaderNodeUVMap');cc=t.nodes.new('ShaderNodeCombineColor');sep=t.nodes.new('ShaderNodeSeparateXYZ');at=t.nodes.new('ShaderNodeAttribute');at.attribute_type='OBJECT';at.attribute_name='page';ge=t.nodes.new('ShaderNodeNewGeometry');ad=t.nodes.new('ShaderNodeMath');ad.operation='MULTIPLY_ADD';ad.inputs[1].default_value=.25
        t.links.new(uv.outputs[0],sep.inputs[0]);t.links.new(sep.outputs[0],cc.inputs[0]);t.links.new(sep.outputs[1],cc.inputs[1]);t.links.new(ge.outputs['Backfacing'],ad.inputs[0]);t.links.new(at.outputs['Fac'],ad.inputs[2]);t.links.new(ad.outputs[0],cc.inputs[2]);t.links.new(cc.outputs[0],e.inputs[0]);t.links.new(e.outputs[0],o.inputs[0])
        z=bpy.data.materials.new('nil');z.use_nodes=True;t=z.node_tree;t.nodes.clear();o=t.nodes.new('ShaderNodeOutputMaterial');e=t.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(0,0,0,1);t.links.new(e.outputs[0],o.inputs[0])
    for o,_ in keep:
        for i in range(len(o.data.materials)):o.data.materials[i]=bpy.data.materials['uvm' if 'page' in o else 'nil']
    cy_.samples=1;cy_.use_denoising=False;cy_.use_adaptive_sampling=False;cy_.max_bounces=0;s.world.node_tree.nodes['Background'].inputs[1].default_value=0;c.data.dof.use_dof=False;cy_.pixel_filter_type='BOX';cy_.filter_width=.01;s.render.resolution_percentage=s_*3
    s.render.filepath=f'{O}/{name}-uv.exr';bpy.ops.render.render(write_still=True)
    s.render.resolution_percentage=s_;cy_.samples,cy_.use_denoising,cy_.use_adaptive_sampling,cy_.max_bounces,s.world.node_tree.nodes['Background'].inputs[1].default_value,c.data.dof.use_dof,cy_.pixel_filter_type,cy_.filter_width=old
    for o,m in keep:
        for i,x in enumerate(m):o.data.materials[i]=x
    import OpenEXR
    ch=OpenEXR.File(f'{O}/{name}-uv.exr',separate_channels=True).parts[0].channels;R_,G_,B_=[ch[k].pixels.astype(np.float32) for k in 'RGB'];np.savez_compressed(f'{O}/{name}-uv.part.npz',id=np.round(B_*4).astype(np.uint8),u=np.clip(R_*65535+.5,0,65535).astype(np.uint16),v=np.clip(G_*65535+.5,0,65535).astype(np.uint16));os.replace(f'{O}/{name}-uv.part.npz',f'{O}/{name}-uv.npz');os.remove(f'{O}/{name}-uv.exr')
im=s.render.image_settings;im.file_format='OPEN_EXR';im.color_depth='16';im.exr_codec='ZIP';NO=32;NT=12;NC=18
# the reader bends over the right page, until its lines can be read (28 December 2026): q = 0 is the reader's place of o31, 1 the nearest. n0..n12 go there with the book lying open; r1..r11 come back from there while the first leaf goes over (r5 = t5 with the camera at 1 - 5/12)
NN=12;NEAR=eval(os.environ.get('NEAR','None')) or A(((X1+68,-128,25),(0,-262,352)),((X1+80,-122,25),(0,-168,250)));SH=A((-.165,-.012),(0,.0))
def near(q):
    e=q*q*(3-2*q)*.5+q*.5;a=Vector(eye)-Vector(look);b=Vector(NEAR[1]);to=Vector(look).lerp(Vector(NEAR[0]),e);r=a.length*(b.length/a.length)**e;at=to+a.normalized().lerp(b.normalized(),e).normalized()*r
    c.location=at*M;c.rotation_quaternion=(to-at).to_track_quat('-Z','Y');c.data.shift_x=D1[0]+(SH[0]-D1[0])*e;c.data.shift_y=D1[1]+(SH[1]-D1[1])*e
    bpy.context.view_layer.update();ctr=E.matrix_world@Vector((0,Dp/2*M,H/2*M));f0=(ctr-Vector(eye)*M).length;c.data.dof.focus_distance=f0+((to-at).length*M-f0)*soft(q/.5);c.data.dof.aperture_fstop=D1f+(16-D1f)*soft(q/.6)
import time
for n in want:
    dst=f'{O}/{F}-{n}';t0=time.time()
    if os.path.exists(dst+'.json'):continue
    k=float(n[1:])
    tame(k if n[0]=='o' else 99)
    if n[0]=='o':pose(k/(NO-1))
    elif n[0]=='c':onward(k/NC)
    elif n[0]=='n':pose(1);near(k/NN)
    elif n[0]=='r':pose(1,k/NT);near(1-k/NT)
    else:pose(1,k/NT if k else None)
    s.render.filepath=dst+'.part.exr';bpy.ops.render.render(write_still=True);t1=time.time();uvpass(f'{F}-{n}');os.replace(dst+'.part.exr',dst+'.exr')
    json.dump({'view':[s.view_settings.view_transform,s.view_settings.look,s.view_settings.exposure,s.view_settings.gamma],'camera':[list(r) for r in c.matrix_world],'lens':c.data.lens,'shift':[c.data.shift_x,c.data.shift_y],'spp':spp,**({'c':corners(sc),'f':smooth([(0,0),(1,1)])(1) if k>=NC else ease((k/NC-.55)/.45)} if n[0]=='c' else {}),'seconds':round(time.time()-t0)},open(dst+'.json','w'));print('SID',n,round(t1-t0),round(time.time()-t1),flush=True)
