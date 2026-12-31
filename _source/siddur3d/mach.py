# The machzor lies open at Kol Nidrei beside the siddur; the camera goes along the table to it, it closes, stands up and goes back towards its place: the very picture 40 of the shelf film, which goes on from there.
#   python mach.py <spp> <scale> <threads> <desk|port> <folder> <frames>
#   frames: a<q> the way of the camera from the open siddur (q 0 to 100) to the open machzor; b<v> the machzor from open (0) to its place (100). Same files as open.py; pages 5 and 6 are the left and the right page of the machzor.
import os,sys
H0=os.path.dirname(os.path.abspath(__file__));A0=sys.argv[:];src0=open(H0+'/open.py').read();sys.argv=A0[:6]+['o0'];__file__=H0+'/open.py'
CUT_=src0.index("im=s.render.image_settings");exec(compile(src0[:CUT_],__file__,'exec'));want=A0[6].split(',')
tame(99);pose(1);sid_now=now;now=[]                                                           # the siddur stays as it lies
# ---- the machzor: the same making, with its own size, leather and name, in the place of the one that stands on the shelf
part=src0[src0.index("leaves=edge_mat();E="):src0.index("# ---- pages. In the plane")]
old=R[0];drop(old[0]);T,H,Dp=56,228,158;lea=L['wine'];part=part.replace("'סידור'","'מחזור'").replace("'sid'","'mach'")
exec(compile(part,__file__,'exec'));Z0,Z1=4,H-5
X2,Y2=A((440,-150),(538,-150));DX=X2-X1;BX,BY=old[1],old[2];yend=BY-out[0](UE)
mid=lambda q_:q_@Vector((0,Dp/2,H/2));qs=Quaternion((1,0,0,0));qm=(Matrix.Rotation(math.radians(3),3,'Z')@up).to_quaternion()
if qs.dot(qm)<0:qm.negate()
LIE=Vector((X2-Dp/2-T/2,Y2,T/2));yf=min(yend-40,-70);FRONT=Vector((BX,yf,0))+mid(qs);END=Vector((BX,yend,0))+mid(qs);L2=L1+Vector((DX,0,0))
def set_light(k,where):                                                                      # k 0: over the open machzor, 1: as the shelf film has it at picture 40
    d0=Vector(((trav(U)+DX)*M,0,0));d1=Vector((trav(UE)*M,0,0));dd=d0.lerp(d1,k);g.location=g0+dd+Vector(GO)*M*(1-k);rim.location=r0+dd;soft_.location=s0+dd;rim.data.energy=rim0*k;su.data.energy=sun0*(.8+.2*k)
    x=(kx(U)+DX)*(1-k)+kx(UE)*k;key.location=((x-150)*M,-420*M,430*M);key.rotation_euler=(Vector((x*M,0,120*M))-key.location).to_track_quat('-Z','Y').to_euler();key.data.energy=key0[0]*.75+(ke(UE)-key0[0]*.75)*k
def shelf(k):
    for i,(q_,bx,by) in enumerate(R):
        if i:q_.location=(bx*M,(by-out[i](UE))*M,0)
    e=1-k;p.location=((PX+A(230,190)*e)*M,(PY-A(120,60)*e)*M,PZ*M);edge.data.energy=10*(1-e)
def machat(v):
    w=soft(v/.52);m=soft((v-.26)/.5);sl=soft((v-.62)/.38);E.rotation_mode='QUATERNION';q=qm.slerp(qs,m);E.rotation_quaternion=q
    pos=LIE.lerp(FRONT,m)+(END-FRONT)*sl+Vector((0,-26,30))*math.sin(math.pi*m);E.location=(pos-mid(q))*M;bookat(math.pi/2*w)
    for o in now:
        if 'page' in o:o['page']+=4
def focus(point,f):c.data.dof.focus_distance=(point-c.location).length;c.data.dof.aperture_fstop=f
def along(q):                                                                                # from the one open book to the other
    machat(0);shelf(0);k=ease(q);c.location=(L1.lerp(L2,k)+Vector((0,A(-50,-30),A(46,40)))*math.sin(math.pi*k))*M;c.rotation_mode='QUATERNION';c.rotation_quaternion=C1;c.data.shift_x,c.data.shift_y=D1
    set_light(0,0);d0=Vector((trav(U)*M,0,0));d1=Vector(((trav(U)+DX)*M,0,0));dd=d0.lerp(d1,k);g.location=g0+dd+Vector(GO)*M;rim.location=r0+dd;soft_.location=s0+dd;x=kx(U)+DX*k;key.location=((x-150)*M,-420*M,430*M)
    key.rotation_euler=(Vector((x*M,0,120*M))-key.location).to_track_quat('-Z','Y').to_euler();focus(Vector(((X1+DX*k)*M,-146*M,8*M)),D1f)
def back(v):
    machat(v);k=soft((v-.10)/.88);shelf(soft((v-.42)/.58));set_light(k,0);c.rotation_mode='QUATERNION';c.location=(L2.lerp(E0,k)-Vector((A(92,58)*soft((v-.06)/.36)*(1-soft((v-.46)/.34)),0,0)))*M;c.rotation_quaternion=C1.slerp(CE,k);c.data.shift_x=D1[0]+(sx(UE)-D1[0])*k;c.data.shift_y=D1[1]+(sy(UE)-D1[1])*k
    f1=(L1-Vector(look)).length;c.data.dof.focus_distance=(f1+(foc(UE)-cy(UE)-f1)*k)*M;c.data.dof.aperture_fstop=D1f+(stop(UE)-D1f)*k
pose_=pose
def draw(n):
    x=float(n[1:])/100
    if n[0]=='a':along(x)
    else:back(x)
loop=src0[CUT_:];loop=loop.replace("    tame(k if n[0]=='o' else 99)\n",'').replace("    if n[0]=='o':pose(k/(NO-1))\n","    draw(n);k/=100\n").replace("    elif n[0]=='c':onward(k/NC)\n",'').replace("    else:pose(1,k/NT if k else None)\n",'')
loop=loop.replace("**({'c':corners(sc),'f':smooth([(0,0),(1,1)])(1) if k>=NC else ease((k/NC-.55)/.45)} if n[0]=='c' else {})","**({'c':corners(sc),'f':ease((k-.5)/.45)} if n[0]=='b' else {})")
assert loop.count('draw(n)')==1 and loop.count("n[0]=='b'")==1
if os.environ.get('FAST'):uvpass=lambda n:None;s.cycles.use_denoising=True
exec(compile(loop,__file__,'exec'))
