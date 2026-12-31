from kit import *
def box(name,x0,x1,y0,y1,z0,z1,m,bev=1.2):
    bpy.ops.mesh.primitive_cube_add(size=1,location=((x0+x1)/2*M,(y0+y1)/2*M,(z0+z1)/2*M));o=bpy.context.object;o.scale=((x1-x0)*M,(y1-y0)*M,(z1-z0)*M);bpy.ops.object.transform_apply(location=False,scale=True);o.data.materials.append(m);o.name=name
    b=o.modifiers.new('b','BEVEL');b.width=bev*M;b.segments=5;bpy.ops.object.shade_smooth_by_angle(angle=math.radians(40));return o
def stone(kind):
    if kind=='ivory':
        w=mat('wall',hexl('#d8cbb0'),.92);noise_bump(w,14,.35,.02,hexl('#c3b08c'),1.1,12)
        l=mat('ledge',hexl('#e3d8c1'),.42);noise_bump(l,30,.12,.004,hexl('#cdbc9b'),2.2,12)
    else:
        w=mat('wall',hexl('#2a2c25'),.88);noise_bump(w,12,.4,.02,hexl('#1c1e19'),1.0,12)
        l=mat('ledge',hexl('#17181500'[:7]),.22);noise_bump(l,40,.05,.002,hexl('#26271f'),2.6,12)
    return w,l
# the bars only ever run one way: crossed, their shadow makes a sign that has no place in this room
# and where something stands upright in the light (a candle, a letter) there are no bars at all, or its own shadow crosses them
def gobo(az,el,target,W=230,H=330,bars=(1,3),dist=900,arch=True):
    # window between the sun and the target; blocks everything except its panes
    m=mat('gobo',(0,0,0),1);t=16
    d=Vector((math.sin(math.radians(az))*math.cos(math.radians(el)),-math.cos(math.radians(az))*math.cos(math.radians(el)),math.sin(math.radians(el))))
    P=[]
    n=40;a=W/2
    out=[(-a,-H/2)]+[(a,-H/2)]+[(a*math.cos(math.pi*i/n),H/2-a+a*math.sin(math.pi*i/n)) for i in range(n+1)] if arch else [(-a,-H/2),(a,-H/2),(a,H/2),(-a,H/2)]
    bm=bmesh.new();B=3000
    o=[bm.verts.new((x*M,y*M,0)) for x,y in out];q=[bm.verts.new((x*M,y*M,0)) for x,y in((-B,-B),(B,-B),(B,B),(-B,B))]
    es=[bm.edges.new((o[i],o[(i+1)%len(o)])) for i in range(len(o))]+[bm.edges.new((q[i],q[(i+1)%4])) for i in range(4)]
    bmesh.ops.triangle_fill(bm,use_beauty=True,edges=es)
    # drop any triangles inside the opening
    import mathutils
    def inside(p):
        x,y=p.x/M,p.y/M
        if abs(x)>a or y<-H/2:return False
        return y<H/2-a or (x*x+(y-(H/2-a))**2)<a*a if arch else abs(y)<H/2
    kill=[f for f in bm.faces if inside(f.calc_center_median())];bmesh.ops.delete(bm,geom=kill,context='FACES_ONLY')
    def bar(x0,x1,y0,y1):
        v=[bm.verts.new((x*M,y*M,.001)) for x,y in((x0,y0),(x1,y0),(x1,y1),(x0,y1))];bm.faces.new(v)
    c,r=bars
    for i in range(1,c):x=-a+W*i/c;bar(x-t/2,x+t/2,-H/2,H/2)
    for i in range(1,r):y=-H/2+H*i/r;bar(-a,a,y-t/2,y+t/2)
    me=bpy.data.meshes.new('gobo');bm.to_mesh(me);ob=bpy.data.objects.new('gobo',me);bpy.context.collection.objects.link(ob);me.materials.append(m)
    ob.location=Vector([v*M for v in target])+d*dist*M;ob.rotation_euler=d.to_track_quat('Z','Y').to_euler();ob.visible_camera=False;ob.visible_diffuse=False;ob.visible_glossy=False
    s=light('SUN','sun',1,rot=(-d).to_track_quat('-Z','Y').to_euler(),angle=math.radians(.9));return ob,s
def scene(kind,phone=(95,0),yaw=-14,sticks=((-10,62,.92),(212,70,.92)),screen=None,wall=130):
    w,l=stone(kind)
    bpy.ops.mesh.primitive_plane_add(size=60,location=(0,wall*M,0),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(w)
    box('ledge',-2000,2000,-150,wall+5,-90,0,l,3)
    sil=mat('silver',(.93,.90,.84),.13,1.0);wax=mat('wax',(.93,.88,.76),.45,0,Subsurface_Weight=.6,Subsurface_Radius=(1.0,.55,.3),Subsurface_Scale=.05)
    tops=[]
    for x,y,h in sticks:
        o,z=candlestick(sil,wax,h,72);o.location=(x*M,y*M,0);tops.append((x,y,z))
    p,sc=iphone(screen)
    lean=math.radians(8);p.rotation_euler=(math.pi/2-lean,0,math.radians(yaw));p.location=(phone[0]*M,phone[1]*M,(74.8*math.cos(lean)+4*math.sin(lean)+.2)*M)
    # a small stone rest behind the phone
    return p,sc,tops
