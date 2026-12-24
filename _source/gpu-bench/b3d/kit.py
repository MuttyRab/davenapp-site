import bpy,bmesh,math,sys,json,os
from mathutils import Vector,Matrix
import numpy as np
S=os.path.join(os.environ.get('DAVEN_ROOT') or os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'')
from device import OUT,use,timed
M=0.01 # 1 unit = 10 cm; mm*M
def reset(eng='CYCLES',spp=64,w=960,h=540,threads=4):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene;s.render.engine=eng;c=s.cycles;c.device='CPU';c.samples=spp;c.use_adaptive_sampling=True;c.adaptive_threshold=.02
    c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=8;c.diffuse_bounces=4;c.glossy_bounces=4;c.transmission_bounces=6;c.sample_clamp_indirect=6;c.caustics_reflective=False;c.caustics_refractive=False
    s.render.resolution_x=w;s.render.resolution_y=h;s.render.threads_mode='FIXED';s.render.threads=threads;s.render.use_persistent_data=True
    s.view_settings.view_transform='AgX'
    try:s.view_settings.look='AgX - Medium High Contrast'
    except Exception as e:pass
    use(s)
    w_=bpy.data.worlds.new('w');s.world=w_;w_.use_nodes=True
    return s
def world(col,st):
    b=bpy.context.scene.world.node_tree.nodes['Background'];b.inputs[0].default_value=(*col,1);b.inputs[1].default_value=st
def mat(name,col=(.8,.8,.8),rough=.5,metal=0,**k):
    m=bpy.data.materials.new(name);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    for a,v in k.items():
        n=a.replace('_',' ')
        b.inputs[n].default_value=(*v,1) if isinstance(v,tuple) and len(v)==3 and b.inputs[n].type=='RGBA' else v
    return m
def hexl(h):
    h=h.lstrip('#');f=lambda c:(c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4)
    return tuple(f(int(h[i:i+2],16)/255) for i in(0,2,4))
def rr(w,h,r,n=24,e=2.35):
    # continuous-corner rounded rectangle outline, counter-clockwise
    p=[]
    for cx,cy,a0 in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for i in range(n+1):
            a=math.radians(a0+90*i/n);c,s=math.cos(a),math.sin(a)
            p.append((cx+r*math.copysign(abs(c)**(2/e),c),cy+r*math.copysign(abs(s)**(2/e),s)))
    return p
def obj(name,verts,faces,m=None,smooth=True,ang=35):
    me=bpy.data.meshes.new(name);me.from_pydata(verts,[],faces);me.validate();o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o)
    if m:me.materials.append(m)
    if smooth:
        for f in me.polygons:f.use_smooth=True
        me.set_sharp_from_angle(angle=math.radians(ang)) if hasattr(me,'set_sharp_from_angle') else None
    return o
def slab(name,w,h,d,r,edge,m,steps=6,n=24,flat=None):
    # rounded slab centred on the origin, facing +z, with quarter-round edges
    rings=[]
    for sgn in(-1,1):
        seq=range(steps+1) if sgn<0 else range(steps,-1,-1)
        for i in seq:
            a=math.pi/2*i/steps;ins=edge*(1-math.sin(a));z=sgn*(d/2-edge*(1-math.cos(a)))
            rings.append([(x,y,z) for x,y in rr(w-2*ins,h-2*ins,max(r-ins,.01),n)])
    V=[];F=[];k=len(rings[0])
    for q in rings:V+=q
    for a in range(len(rings)-1):
        for i in range(k):
            j=(i+1)%k;F.append((a*k+i,a*k+j,(a+1)*k+j,(a+1)*k+i))
    F.append(tuple(reversed(range(k))));F.append(tuple(range((len(rings)-1)*k,len(rings)*k)))
    V=[(x*M,y*M,z*M) for x,y,z in V];return obj(name,V,F,m)
def face(name,w,h,r,z,m,n=24):
    p=rr(w,h,r,n);o=obj(name,[(x*M,y*M,z*M) for x,y in p],[tuple(range(len(p)))],m,False)
    uv=o.data.uv_layers.new()
    for l in o.data.loops:
        v=o.data.vertices[l.vertex_index].co;uv.data[l.index].uv=(v.x/M/w+.5,v.y/M/h+.5)
    return o
def tube(name,r,l,m,loc=(0,0,0),axis='Z',seg=48,bev=0):
    bpy.ops.mesh.primitive_cylinder_add(radius=r*M,depth=l*M,vertices=seg,location=[c*M for c in loc],rotation={'Z':(0,0,0),'X':(0,math.pi/2,0),'Y':(math.pi/2,0,0)}[axis]);o=bpy.context.object;o.name=name;o.data.materials.append(m)
    if bev:
        b=o.modifiers.new('b','BEVEL');b.width=bev*M;b.segments=4;b.limit_method='ANGLE'
    bpy.ops.object.shade_smooth_by_angle(angle=math.radians(35));return o
def parent(kids,name):
    e=bpy.data.objects.new(name,None);bpy.context.collection.objects.link(e)
    for k in kids:k.parent=e
    return e
def screenmat(path,strength=1.0):
    m=bpy.data.materials.new('screen');m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(0,0,0,1);b.inputs['Roughness'].default_value=.06;b.inputs['Specular IOR Level'].default_value=.35
    if path:
        i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(path);i.interpolation='Cubic';t.links.new(i.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=strength
    return m
SW,SH=66.6,144.8
def iphone(screen=None,strength=1.0,ti='#b9a88c'):
    # 6.3-inch iPhone, 71.5 x 149.6 x 8.25 mm
    fr=mat('titanium',hexl(ti),.27,1.0);band=mat('antenna',tuple(c*.62 for c in hexl(ti)),.5,.2);gl=mat('bezel',(.002,.002,.002),.05,0,Specular_IOR_Level=.5)
    back=mat('backglass',tuple(c*.72 for c in hexl(ti)),.38,.35,Coat_Weight=.15);dark=mat('dark',(.004,.004,.005),.12);lens=mat('lens',(.003,.004,.008),.02,0,Coat_Weight=1.0);ring=mat('ring',hexl(ti),.18,1.0)
    k=[slab('frame',71.5,149.6,7.6,12.4,1.5,fr,8,32)]
    k.append(slab('glass',69.4,147.5,1.0,11.4,.45,gl,5,32));k[-1].location.z=3.62*M
    k.append(slab('back',69.4,147.5,1.0,11.4,.45,back,5,32));k[-1].location.z=-3.62*M
    sc=face('screen',SW,SH,9.9,4.135,screenmat(screen,strength),32);k.append(sc)
    k.append(slab('isl',20.6,6.0,.02,2.99,.004,mat('island',(0,0,0),.1),2,16));k[-1].location=(0,(SH/2-5.2)*M,4.15*M)
    for x in(-1,1):
        for y in(-1,1):
            o=slab('ant',.12,1.3,4.6,.05,.02,band,2,3);o.location=(x*35.76*M,y*56*M,0);k.append(o)
    for x,y,l in((-1,44,6.5),(-1,30.5,10.5),(-1,17,10.5),(1,26,17.5),(1,-23,17)):
        o=slab('btn',1.0,l,3.0,.48,.25,fr,4,8);o.location=(x*35.95*M,y*M,0)
        o.scale=(1,1,1);k.append(o)
    p=slab('plateau',39,40.5,1.9,11.8,.7,back,5,24);p.location=(14.2*M,52.6*M,-4.7*M);k.append(p)
    for x,y in((22.8,61.8),(22.8,43.4),(5.6,52.6)):
        k.append(tube('ring',8.0,2.0,ring,(x,y,-5.9),bev=.4));k.append(tube('lens',6.9,2.2,lens,(x,y,-5.98),bev=.25));k.append(tube('iris',3.0,2.3,dark,(x,y,-6.0),bev=.1))
    k.append(tube('flash',3.0,1.0,mat('fl',(.8,.76,.62),.4),(5.6,66.2,-5.3)))
    return parent(k,'iphone'),sc
def lathe(name,prof,m,seg=96,ang=40):
    V=[];F=[]
    for r,z in prof:
        for i in range(seg):
            a=2*math.pi*i/seg;V.append((r*M*math.cos(a),r*M*math.sin(a),z*M))
    for j in range(len(prof)-1):
        for i in range(seg):
            k=(i+1)%seg;F.append((j*seg+i,j*seg+k,(j+1)*seg+k,(j+1)*seg+i))
    return obj(name,V,F,m,True,ang)
def smooth_prof(pts,n=8):
    # Catmull-Rom through points
    P=[Vector((*p,0)) for p in pts];o=[]
    for i in range(len(P)-1):
        a,b,c,d=P[max(i-1,0)],P[i],P[i+1],P[min(i+2,len(P)-1)]
        for t in range(n):
            t/=n;q=.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3);o.append((max(q.x,.01),q.y))
    o.append((pts[-1][0],pts[-1][1]));return o
def candlestick(silver,wax,h=1.0,candle=95):
    base=[(0.01,0),(34,0),(35.5,1.2),(35.5,3.2),(33.5,4.6),(32,5),(31.2,6.4),(26,9),(17,13),(12.5,17),(11,19)]
    p=[(0.01,0),(34,0),(35.6,.9),(35.6,3),(34,4.4),(32.4,4.8),(31.6,6.2),(27.5,8.3),(20,11.8),(13.5,16.5),(10.3,21.5),(9.2,24),(13.2,26),(13.2,28.2),(9.2,30.2),(8,34),(9.5,44),(13.8,56),(15.2,63),(13.6,69.5),(8.6,76),(6.4,82),(6.2,88),(8,92),(11.4,94.2),(11.4,96),(8.2,98),(7.4,102),(9.4,109),(13.5,115.5),(17.8,119),(18.6,120.4),(18,121.6),(12.6,121.4),(11.6,119.6),(.01,119)]
    prof=[(r,z*h) for r,z in smooth_prof(p,7)]
    s=lathe('stick',prof,silver);top=119*h
    c=lathe('candle',[(9.6,top),(9.3,top+candle*.5),(9.0,top+candle-1.4),(8.4,top+candle-.2),(7,top+candle-.6),(3.5,top+candle-2.0),(.01,top+candle-2.3)],wax,64,60)
    w=lathe('wick',[(.01,top+candle-3),(.75,top+candle-3),(.7,top+candle+5),(.01,top+candle+5.6)],mat('wick',(.02,.015,.01),.9),12)
    return parent([s,c,w],'stick'),top+candle
def flamemesh(z,h=26,r=5.0,st=60):
    m=bpy.data.materials.new('flame');m.use_nodes=True;t=m.node_tree;t.nodes.clear();o=t.nodes.new('ShaderNodeOutputMaterial');e=t.nodes.new('ShaderNodeEmission');g=t.nodes.new('ShaderNodeTexCoord');s=t.nodes.new('ShaderNodeSeparateXYZ');r_=t.nodes.new('ShaderNodeValToRGB')
    t.links.new(g.outputs['Generated'],s.inputs[0]);t.links.new(s.outputs[2],r_.inputs[0]);cr=r_.color_ramp;cr.elements[0].color=(.12,.10,.30,1);cr.elements[0].position=.02;cr.elements[1].color=(1,.62,.22,1);cr.elements[1].position=.95
    q=cr.elements.new(.18);q.color=(.9,.34,.08,1);q=cr.elements.new(.45);q.color=(1,.72,.34,1)
    t.links.new(r_.outputs[0],e.inputs[0]);e.inputs[1].default_value=st;t.links.new(e.outputs[0],o.inputs[0])
    P=[(.01,0),(r*.55,h*.05),(r*.92,h*.17),(r,h*.28),(r*.86,h*.45),(r*.55,h*.66),(r*.26,h*.84),(.01,h)]
    f=lathe('flame',[(a,b) for a,b in smooth_prof(P,8)],m,32,180);f.location.z=z*M;f.visible_shadow=False;return f
def cam(loc,look,lens=70,fstop=None,focus=None,sx=0,sy=0):
    c=bpy.data.cameras.new('c');o=bpy.data.objects.new('cam',c);bpy.context.collection.objects.link(o);o.location=[v*M for v in loc]
    d=Vector([(a-b) for a,b in zip(look,loc)]);o.rotation_euler=d.to_track_quat('-Z','Y').to_euler();c.lens=lens;c.sensor_width=36;c.shift_x=sx;c.shift_y=sy;c.clip_end=1000;c.clip_start=.001
    if fstop:
        c.dof.use_dof=True;c.dof.aperture_fstop=fstop;c.dof.focus_distance=(Vector(focus)-Vector(loc)).length*M
    bpy.context.scene.camera=o;return o
def light(kind,name,energy,col=(1,1,1),loc=None,rot=None,size=1,size_y=None,angle=.01,look=None):
    l=bpy.data.lights.new(name,kind);l.energy=energy;l.color=col;o=bpy.data.objects.new(name,l);bpy.context.collection.objects.link(o)
    if kind=='AREA':
        l.size=size*M;l.shape='RECTANGLE' if size_y else 'SQUARE'
        if size_y:l.size_y=size_y*M
    if kind=='SUN':l.angle=angle
    if kind=='POINT':l.shadow_soft_size=size*M
    if loc:o.location=[v*M for v in loc]
    if look is not None:o.rotation_euler=Vector([a-b for a,b in zip(look,loc)]).to_track_quat('-Z','Y').to_euler()
    if rot:o.rotation_euler=rot
    return o
def corners(sc):
    # screen corners in normalised image coords: tl,tr,br,bl
    from bpy_extras.object_utils import world_to_camera_view as w2c
    s=bpy.context.scene;bpy.context.view_layer.update();out=[]
    for x,y in((-1,1),(1,1),(1,-1),(-1,-1)):
        v=w2c(s,s.camera,sc.matrix_world@Vector((x*SW/2*M,y*SH/2*M,4.135*M)));out.append([v.x,1-v.y])
    return out
def noise_bump(m,scale=60,strength=.15,dist=.002,col2=None,cscale=3,detail=8):
    t=m.node_tree;b=t.nodes['Principled BSDF'];g=t.nodes.new('ShaderNodeTexCoord');n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=detail;t.links.new(g.outputs['Object'],n.inputs['Vector'])
    u=t.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=strength;u.inputs['Distance'].default_value=dist;t.links.new(n.outputs[0],u.inputs['Height']);t.links.new(u.outputs[0],b.inputs['Normal'])
    if col2:
        c=t.nodes.new('ShaderNodeTexNoise');c.inputs['Scale'].default_value=cscale;c.inputs['Detail'].default_value=10;c.inputs['Roughness'].default_value=.62;t.links.new(g.outputs['Object'],c.inputs['Vector'])
        r=t.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.32;r.color_ramp.elements[1].position=.7;a=tuple(b.inputs['Base Color'].default_value);r.color_ramp.elements[0].color=a;r.color_ramp.elements[1].color=(*col2,1);t.links.new(c.outputs[0],r.inputs[0]);t.links.new(r.outputs[0],b.inputs['Base Color'])
    return m
def render(path,exr=False):
    path=OUT(path,S);s=bpy.context.scene;s.render.filepath=path
    if exr:s.render.image_settings.file_format='OPEN_EXR';s.render.image_settings.color_depth='16'
    else:s.render.image_settings.file_format='PNG'
    with timed(path):bpy.ops.render.render(write_still=True)
