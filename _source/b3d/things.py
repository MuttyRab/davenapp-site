# the objects in the room: gilt letters on museum mounts, a cup, a shofar, a megillah, willow, an envelope, a key, a mezuzah
import sys;sys.path.insert(0,'/tmp/claude-0/s/286183541315/scratchpad/b3d')
from seforim import *
from watch import sweep
def place(o,x=0,y=0,z=0,yaw=0,tilt=0,roll=0):
    o.location=(x*M,y*M,z*M);o.rotation_euler=(math.radians(tilt),math.radians(roll),math.radians(yaw));return o
def antique(col='#d09a3e',rough=.23):
    # brushed gilt: a fine vertical grain, a little wear
    m=mat('antique',hexl(col),rough,1.0);t=m.node_tree;b=t.nodes['Principled BSDF'];g=t.nodes.new('ShaderNodeTexCoord')
    mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(90,90,3);n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=2;n.inputs['Detail'].default_value=6;t.links.new(g.outputs['Object'],mp.inputs[0]);t.links.new(mp.outputs[0],n.inputs['Vector'])
    u=t.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=.10;u.inputs['Distance'].default_value=.004;t.links.new(n.outputs[0],u.inputs['Height']);t.links.new(u.outputs[0],b.inputs['Normal'])
    c=t.nodes.new('ShaderNodeTexNoise');c.inputs['Scale'].default_value=5;c.inputs['Detail'].default_value=9;c.inputs['Roughness'].default_value=.7;t.links.new(g.outputs['Object'],c.inputs['Vector'])
    r=t.nodes.new('ShaderNodeMapRange');r.inputs['From Min'].default_value=.3;r.inputs['From Max'].default_value=.72;r.inputs['To Min'].default_value=rough-.06;r.inputs['To Max'].default_value=rough+.20;t.links.new(c.outputs[0],r.inputs['Value']);t.links.new(r.outputs[0],b.inputs['Roughness']);return m
U=['','א','ב','ג','ד','ה','ו','ז','ח','ט'];TT=['','י','כ','ל']
def he(n):
    l='טו' if n==15 else 'טז' if n==16 else TT[n//10]+U[n%10]
    return l+'׳' if len(l)==1 else l[0]+'״'+l[1]
def letters(n,H,m,depth=20,maxw=None):
    # solid letters H mm high; any part that hangs above the line is held by a thin rod from behind, as a museum would
    d=bpy.data.curves.new('t','FONT');d.body=he(n)[::-1];d.font=bpy.data.fonts.load(S+'frank500.ttf',check_existing=True);d.size=1;d.resolution_u=18;d.align_x='CENTER'
    o=bpy.data.objects.new('t',d);bpy.context.collection.objects.link(o);bpy.context.view_layer.update()
    ref=bpy.data.curves.new('r','FONT');ref.body='ה';ref.font=d.font;ref.size=1;r=bpy.data.objects.new('r',ref);bpy.context.collection.objects.link(r);bpy.context.view_layer.update();hh=max(v[1] for v in r.bound_box)-min(v[1] for v in r.bound_box);bpy.data.objects.remove(r)
    k=H/hh;w=o.bound_box[4][0]-o.bound_box[0][0]
    if maxw and w*k>maxw:k=maxw/w
    d.size=k*M;d.extrude=(depth/2-1.6)*M;d.bevel_depth=1.6*M;d.bevel_resolution=5;bpy.context.view_layer.update()
    me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(o)
    xs=[v.co.x for v in me.vertices];ys=[v.co.y for v in me.vertices];cx=(min(xs)+max(xs))/2;y0=min(ys)
    for v in me.vertices:v.co=(v.co.x-cx,-v.co.z,v.co.y-y0)
    me.materials.clear();me.materials.append(m);q=bpy.data.objects.new('letters',me);bpy.context.collection.objects.link(q)
    for f in me.polygons:f.use_smooth=True
    me.set_sharp_from_angle(angle=math.radians(38))
    bm=bmesh.new();bm.from_mesh(me);bm.verts.index_update();seen=set();isl=[];idx=[]
    for v in bm.verts:
        if v in seen:continue
        st=[v];seen.add(v);g=[];ix=[]
        while st:
            a=st.pop();g.append(a.co.copy());ix.append(a.index)
            for e in a.link_edges:
                b=e.other_vert(a)
                if b not in seen:seen.add(b);st.append(b)
        isl.append(g);idx.append(ix)
    if len(he(n))==3:
        # join the pieces of one letter (front, back, bevel) into one island
        J=[]
        for g,ix in sorted(zip(isl,idx),key=lambda t:min(c.x for c in t[0])):
            if J and min(c.x for c in g)<max(c.x for c in J[-1][0])-.2*M:J[-1][0].extend(g);J[-1][1].extend(ix)
            else:J.append((g,ix))
        isl=[a for a,_ in J];idx=[b for _,b in J];print('ISLANDS',len(isl))
    if len(he(n))==3 and len(isl)==4:
        # gershayim are a mark, not two more letters: small, and level with the tops
        od=sorted(range(4),key=lambda i:min(c.x for c in isl[i]));X=lambda i:(min(c.x for c in isl[i]),max(c.x for c in isl[i]));L0,a_,b_,R0=od;h_=.56;gap=5.5*M
        x_=X(L0)[1]+gap;mv={L0:0}
        def shift(i,sc,to):
            x0=X(i)[0];zt=max(c.z for c in isl[i])
            for c,j in zip(isl[i],idx[i]):
                c.x=to+(c.x-x0)*sc;c.z=zt-(zt-c.z)*sc;c.y*=(.82 if sc<1 else 1);me.vertices[j].co=c
        for i,sc in ((a_,h_),(b_,h_),(R0,1)):shift(i,sc,x_);x_=X(i)[1]+(gap*.55 if i==a_ else gap)
        xs=[c.x for g in isl for c in g];mid=(min(xs)+max(xs))/2
        for v in me.vertices:v.co.x-=mid
        for g in isl:
            for c in g:c.x-=mid
        me.update()
    bm.free();rod=mat('rod',hexl('#6b4e22'),.35,1.0);kids=[q];box_=[]
    for g in isl:
        x0,x1,z0,z1=min(c.x for c in g),max(c.x for c in g),min(c.z for c in g),max(c.z for c in g)
        for b in box_:
            if x0<b[1] and x1>b[0]:b[0]=min(b[0],x0);b[1]=max(b[1],x1);b[2]=min(b[2],z0);b[3]=max(b[3],z1);b[4]+=g;break
        else:box_.append([x0,x1,z0,z1,list(g)])
    for x0,x1,z0,z1,g in box_:
        if z0>3*M:
            zt=z0+(z1-z0)*.75;near=[c.x for c in g if c.z>zt];x=sum(near)/len(near)/M;top=zt/M
            kids.append(tube('rod',1.1,top,rod,(x,depth/2+1.0,top/2),seg=20));kids.append(tube('foot',5.5,1.6,rod,(x,depth/2+1.0,.8),seg=32,bev=.4))
    return parent(kids,'letters')
def windowcard(loc,look,w,h,st,col=(1,.86,.66),bars=(1,3)):
    # what the gold sees: the panes of the window itself
    m=bpy.data.materials.new('pane');m.use_nodes=True;t=m.node_tree;t.nodes.clear();o=t.nodes.new('ShaderNodeOutputMaterial');e=t.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(*col,1);e.inputs[1].default_value=st;t.links.new(e.outputs[0],o.inputs[0])
    c,r=bars;k=[];q=Vector([a-b for a,b in zip(look,loc)]).to_track_quat('-Z','Y').to_euler()
    for i in range(c):
        for j in range(r):
            x0=-w/2+w*i/c+w*.03;x1=-w/2+w*(i+1)/c-w*.03;y0=-h/2+h*j/r+h*.018;y1=-h/2+h*(j+1)/r-h*.018
            p=obj('pane',[(x0*M,y0*M,0),(x1*M,y0*M,0),(x1*M,y1*M,0),(x0*M,y1*M,0)],[(0,1,2,3)],m,False);p.visible_camera=False;p.visible_diffuse=False;p.visible_shadow=False;k.append(p)
    e=parent(k,'window');e.location=[v*M for v in loc];e.rotation_euler=q;return e
def silver():return mat('silver',(.93,.90,.84),.12,1.0)
def waxm():return mat('wax',(.93,.88,.76),.45,0,Subsurface_Weight=.6,Subsurface_Radius=(1.0,.55,.3),Subsurface_Scale=.05)
def cup(m,H=112):
    k=H/112;P=[(.01,0),(27,0),(28,1.2),(27.4,2.8),(22,5.5),(12,10),(6,15),(4.4,21),(6.6,25),(7.2,27),(5,30),(4.6,35),(9,40),(20,46),(28,56),(31.5,70),(33,90),(34.5,111),(33.9,112),(33,110),(31.2,90),(29.6,71),(26,58),(18,49),(.01,46)]
    return lathe('cup',[(a*k,b*k) for a,b in smooth_prof(P,7)],m,96,50)
def tapersweep(name,path,rad,m,n=28,flat=1.0,cap=False):
    P=[Vector(p) for p in path];V=[];F=[];up=Vector((0,0,1))
    for i,p in enumerate(P):
        t=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized();a=t.cross(up);a=a.normalized() if a.length>1e-4 else Vector((1,0,0));b=a.cross(t).normalized();r=rad[i]
        for j in range(n):
            q=2*math.pi*j/n;V.append(tuple((p+a*math.cos(q)*r+b*math.sin(q)*r*flat)*M))
    for i in range(len(P)-1):
        for j in range(n):k=(j+1)%n;F.append((i*n+j,i*n+k,(i+1)*n+k,(i+1)*n+j))
    if cap:F+=[tuple(reversed(range(n))),tuple(range((len(P)-1)*n,len(P)*n))]
    return obj(name,V,F,m,True,60)
def shofar():
    m=mat('horn',hexl('#4a3420'),.30,0,Coat_Weight=.35,Coat_Roughness=.2);noise_bump(m,22,.25,.004,hexl('#b08a55'),2.6,8)
    path=[];rad=[];N=70
    for i in range(N):
        u=i/(N-1);a=-.35+u*2.35;R=105-28*u;path.append((-R*math.cos(a)*1.25+20,R*math.sin(a)*.55,0));rad.append(5+17*u**1.7+(6*max(0,u-.85)/.15))
    inner=[r-2.2 for r in rad]
    for i in range(N):path[i]=(path[i][0],path[i][1],rad[i]*.86+.3)
    a=tapersweep('shofar',path,rad,m,36,.86);b=tapersweep('in',path[8:],[max(.5,r) for r in inner[8:]],mat('horni',hexl('#1c130b'),.7),36,.86);return parent([a,b],'shofar')
def parchment():
    m=mat('klaf',hexl('#d8c193'),.72);noise_bump(m,18,.16,.004,hexl('#c3a673'),1.6,9);return m
def megillah():
    pm=parchment();w=mat('walnut',hexl('#3a2010'),.32,0,Coat_Weight=.4);noise_bump(w,30,.12,.002,hexl('#5a3419'),3,8);k=[]
    # a rolled scroll on one wooden roller, its last turn lifting off
    H=118;V=[];F=[];n=0;T=5.6*2*math.pi
    for i in range(420):
        a=T*i/419;r=7+13*i/419+max(0,(i-385)/34)*7;V+=[(r*math.cos(a)*M,r*math.sin(a)*M,28*M),(r*math.cos(a)*M,r*math.sin(a)*M,(28+H)*M)]
        if i:F.append((2*i-2,2*i,2*i+1,2*i-1))
    s=obj('scroll',V,F,pm,True,60);so=s.modifiers.new('s','SOLIDIFY');so.thickness=.5*M;k.append(s)
    P=[(.01,0),(13,0),(14,1.5),(13,3.6),(7,5.5),(5,9),(6.8,13),(5.2,17),(4.6,20),(17,23),(18,25),(17.4,27),(4.6,28),(4.6,28+H),(12,28+H),(13,30+H),(12,32+H),(4.6,34+H),(5.4,40+H),(7.6,45+H),(6.4,51+H),(3,55+H),(.01,56+H)]
    k.append(lathe('roller',P,w,48,35));return parent(k,'megillah')
def willow(seed=3,stems=5):
    rng=np.random.default_rng(seed);g=mat('leaf',hexl('#47551f'),.5,0,Subsurface_Weight=.15,Subsurface_Radius=(.4,.6,.1),Subsurface_Scale=.02);b=mat('bark',hexl('#5b2a16'),.55);k=[]
    for s in range(stems):
        L=205+rng.uniform(-14,14);yaw=(s-(stems-1)/2)*5+rng.uniform(-2,2);path=[(L*u,18*math.sin(u*1.7)*(s-2)*.25,4+s*2.4+10*u*u) for u in np.linspace(0,1,26)];path=[(x*math.cos(math.radians(yaw))-y*math.sin(math.radians(yaw)),x*math.sin(math.radians(yaw))+y*math.cos(math.radians(yaw)),z) for x,y,z in path]
        k.append(tapersweep('stem',path,[1.7-1.1*i/25 for i in range(26)],b,10,1,True))
        for i in range(3,25):
            for sd in(-1,1):
                if rng.random()<.12:continue
                p=Vector(path[i]);l=rng.uniform(30,42)*(1-.35*i/25);w=l*.12;n=9;V=[];F=[]
                d=math.radians(yaw+sd*rng.uniform(18,34));lift=rng.uniform(.05,.42);tw=rng.uniform(-.6,.6)
                for q in range(n):
                    u=q/(n-1);c=w*math.sin(math.pi*min(1,u*1.02)**.8);y=l*u;zz=y*lift-u*u*l*.32
                    for e in(-1,0,1):V.append(((p.x+math.cos(d)*y-math.sin(d)*c*e)*M,(p.y+math.sin(d)*y+math.cos(d)*c*e)*M,max(.4,p.z+zz+(abs(e)*c*.3)+e*c*tw)*M))
                for q in range(n-1):
                    for e in(0,1):F.append((q*3+e,q*3+e+1,q*3+e+4,q*3+e+3))
                k.append(obj('leaf',V,F,g,True,80))
    return parent(k,'willow')
def envelope(seal,gold):
    p=mat('paper',hexl('#cdbb95'),.78);noise_bump(p,70,.25,.002,hexl('#bca67c'),2,8);W,H=172,118;k=[]
    k.append(slab('env',W,H,2.2,1.2,.5,p,3,4))
    def flap(pts,z,t=.7):
        o=obj('flap',[(x*M,y*M,z*M) for x,y in pts],[tuple(range(len(pts)))],p,False);s=o.modifiers.new('s','SOLIDIFY');s.thickness=t*M;s.offset=1;b=o.modifiers.new('b','BEVEL');b.width=.25*M;b.segments=3;return o
    k.append(flap([(-W/2,-H/2),(W/2,-H/2),(0,8)],1.15));k.append(flap([(-W/2+.6,H/2),(-5,-10),(5,-10),(W/2-.6,H/2)][::-1],2.0,.8))
    P=[(.01,0),(15,0),(16.6,1.2),(15.8,3),(12.6,3.6),(11.8,2.6),(.01,2.5)];w=lathe('wax',P,mat('sealwax',hexl(seal),.32,0,Subsurface_Weight=.2,Coat_Weight=.4),90,40)
    for v in w.data.vertices:
        a=math.atan2(v.co.y,v.co.x);r=(v.co.x**2+v.co.y**2)**.5/M
        if r>12.8:s=1+.07*math.sin(3*a+.6)+.045*math.sin(7*a+2);v.co.x*=s;v.co.y*=s
    w.location=(0,-7*M,2.8*M);k.append(w);d,_=text('ד',21,gold,None,.6);d.rotation_euler=(-math.pi/2,0,0);d.location=(0,-7*M,5.4*M);k.append(d);return parent(k,'env')
def key(m):
    k=[]
    bpy.ops.mesh.primitive_torus_add(major_radius=13*M,minor_radius=2.5*M,major_segments=64,minor_segments=20,location=(-13*M,0,2.6*M));o=bpy.context.object;o.scale=(1.05,.82,1);o.data.materials.append(m);bpy.ops.object.shade_smooth();k.append(o)
    k.append(tube('shaft',2.6,64,m,(32,0,2.6),'X',32,.6));k.append(tube('col',4.2,3,m,(3,0,3.2),'X',32,.8));k.append(tube('col',3.8,2.2,m,(9,0,3.0),'X',32,.6));k.append(tube('tip',3.2,2.4,m,(64,0,2.8),'X',32,.7))
    for x,w,l in((50,5,15),(57,3.4,11)):k.append(box('bit',x,x+w,-l,0,1.2,4.2,m,.5))
    return parent(k,'key')
def hammered():
    # silver worked by hand: shallow hammer marks, a little tarnish left in the low places
    m=mat('hammered',(.90,.86,.78),.24,1.0);t=m.node_tree;b=t.nodes['Principled BSDF'];g=t.nodes.new('ShaderNodeTexCoord')
    v=t.nodes.new('ShaderNodeTexVoronoi');v.feature='SMOOTH_F1';v.inputs['Scale'].default_value=22;v.inputs['Smoothness'].default_value=.55;t.links.new(g.outputs['Object'],v.inputs['Vector'])
    u=t.nodes.new('ShaderNodeBump');u.invert=True;u.inputs['Strength'].default_value=.55;u.inputs['Distance'].default_value=.012;t.links.new(v.outputs['Distance'],u.inputs['Height']);t.links.new(u.outputs[0],b.inputs['Normal'])
    n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=7;n.inputs['Detail'].default_value=6;t.links.new(g.outputs['Object'],n.inputs['Vector']);r=t.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.34;r.color_ramp.elements[1].position=.62;r.color_ramp.elements[0].color=(.46,.40,.31,1);r.color_ramp.elements[1].color=(.92,.88,.80,1);t.links.new(n.outputs[0],r.inputs[0]);t.links.new(r.outputs[0],b.inputs['Base Color']);return m
def mezuzah(m,gold):
    k=[slab('back',23,136,4,3,1.2,gold,6,16),slab('case',18,120,14,6,3,hammered(),8,24)]
    for z in(-50,50):
        for d,w,h in((0,20.6,15.4),(-5.2,19.6,14.8),(5.2,19.6,14.8)):k.append(slab('band',w,6 if d==0 else 2.2,h,2.4 if d==0 else 1.0,1.1 if d==0 else .6,gold,6,12));k[-1].location=(0,(z+d)*M,0)
    for e in(-1,1):
        f=lathe('finial',smooth_prof([(.01,0),(7.4,0),(7.6,1.4),(5.2,3.2),(3.2,5.2),(4.6,8),(4.4,10.6),(2.2,13),(1.3,15),(2.1,17),(1.6,18.8),(.01,19.6)],6),gold,48);f.rotation_euler=(-e*math.pi/2,0,0);f.location=(0,e*59.5*M,6*M);k.append(f)
    k.append(slab('plaque',15,25,1.2,5,.5,mat('niello',(.035,.030,.026),.34,.7),8,20));k[-1].location=(0,12*M,7.2*M)
    k.append(slab('rim',16.8,26.8,.8,5.8,.35,gold,8,20));k[-1].location=(0,12*M,7.0*M)
    t,_=text('ש',21,gold,None,1.3);t.rotation_euler=(-math.pi/2,0,0);t.location=(0,12*M,8.1*M);k.append(t);return parent(k,'mez')
def lightsrow(n,R,sil,wax,gap=23,sham=True,lit=None):
    # the low silver menorah; returns the tops of the lit candles in local x
    tops=[];put=lambda o,x,z:(setattr(o,'parent',R),setattr(o,'location',(x*M,0,z*M)))
    put(slab('base',9*gap+4,34,5,16,2,sil,10,24),0,2.6);put(slab('step',9*gap-10,24,5,11,2,sil,10,24),0,7.4)
    for i in range(9):
        sh=i==4;x=(i-4)*gap;h=62 if sh else 36
        P=[(.01,0),(8.4,0),(8.6,1.6),(6.6,3.2),(4.0,5),(3.1,h*.22),(3.3,h*.28),(5.6,h*.34),(6.2,h*.40),(5.2,h*.47),(3.0,h*.55),(2.6,h*.68),(3.4,h*.76),(7.6,h-5),(8.8,h-1.6),(8.7,h),(6.6,h-.6),(5.6,h-5),(.01,h-6)]
        put(lathe('cup',smooth_prof(P,7),sil,56),x,9.8)
        k=i if i<4 else i-1
        if not sh and lit is not None and k<8-lit:continue
        z=9.8+h-6;L=40;put(lathe('c',[(4.5,0),(4.4,L*.5),(4.2,L-1),(3.4,L),(1.5,L-1),(.01,L-1.4)],wax,36,60),x,z);put(lathe('w',[(.01,0),(.5,0),(.45,5),(.01,5.4)],mat('wick',(.02,.015,.01),.9),8),x,z+L-1.6);tops.append((x,z+L))
    return tops
def flat_book(name,lea,gold,pg,T=34,H=196,D=136):
    b=book(name,T,H,D,lea,gold,pg);return b
