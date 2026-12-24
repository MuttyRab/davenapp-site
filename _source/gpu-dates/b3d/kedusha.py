# Kedusha in two wordings: gold pressed into green leather, and the phone lying on it. The light goes from one wording to the other,
# the camera comes up from the leather, looks, and goes down again. One loop of 360 pictures at 30 a second.
# usage: kedusha.py <desk|port> <spp> <scale%> <threads> <frames,>
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from room import *
import json
fmt,spp,scale,th=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);only=[int(a) for a in sys.argv[5].split(',')]
D=fmt=='desk';N=360;s=reset(spp=spp,w=1600 if D else 880,h=900 if D else 1320,threads=th);s.render.resolution_percentage=scale
s.view_settings.look='AgX - Medium High Contrast';s.cycles.max_bounces=5;s.cycles.diffuse_bounces=2;s.cycles.glossy_bounces=3
W,H=(420,262) if D else (230,330)
# --- leather
im=bpy.data.images.load(S+f'stone/kedusha-{fmt}.png');im.colorspace_settings.name='Non-Color'
st=mat('leather',(.05,.1,.07),.6);t=st.node_tree;b=t.nodes['Principled BSDF'];nn=t.nodes.new;ln=t.links.new
nx,ny=(2100,1310) if D else (1380,1980)
bpy.ops.mesh.primitive_grid_add(size=1,x_subdivisions=nx,y_subdivisions=ny);g=bpy.context.object;g.scale=(W*M,H*M,1);bpy.ops.object.transform_apply(scale=True);g.data.materials.append(st)
g.data.polygons.foreach_set('use_smooth',[True]*len(g.data.polygons))
tx=bpy.data.textures.new('t','IMAGE');tx.image=im;tx.extension='EXTEND'
d=g.modifiers.new('d','DISPLACE');d.texture=tx;d.texture_coords='UV';d.strength=-1.5*M;d.mid_level=0
n1=bpy.data.textures.new('n','CLOUDS');n1.noise_scale=.16;n1.noise_depth=6;e=g.modifiers.new('n','DISPLACE');e.texture=n1;e.strength=.10*M;e.mid_level=.5
it=nn('ShaderNodeTexImage');it.image=im;r=nn('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.50;r.color_ramp.elements[1].position=.72;ln(it.outputs[0],r.inputs[0])
co=nn('ShaderNodeTexCoord');cn=nn('ShaderNodeTexNoise');cn.inputs['Scale'].default_value=2.4;cn.inputs['Detail'].default_value=14;cn.inputs['Roughness'].default_value=.65;ln(co.outputs['Object'],cn.inputs['Vector'])
cr=nn('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.3;cr.color_ramp.elements[0].color=(*hexl('#04110b'),1);cr.color_ramp.elements[1].position=.7;cr.color_ramp.elements[1].color=(*hexl('#0f3020'),1);ln(cn.outputs[0],cr.inputs[0])
mx=nn('ShaderNodeMix');mx.data_type='RGBA';ln(r.outputs[0],mx.inputs['Factor']);ln(cr.outputs[0],mx.inputs[6]);mx.inputs[7].default_value=(*hexl('#e8b75a'),1);ln(mx.outputs[2],b.inputs['Base Color']);ln(r.outputs[0],b.inputs['Metallic']);b.inputs['Specular IOR Level'].default_value=.3
mr=nn('ShaderNodeMapRange');mr.inputs['To Min'].default_value=.64;mr.inputs['To Max'].default_value=.32;ln(r.outputs[0],mr.inputs['Value']);ln(mr.outputs[0],b.inputs['Roughness'])
# the grain: small cells, as in goatskin, and a finer noise over them
vo=nn('ShaderNodeTexVoronoi');vo.feature='SMOOTH_F1';vo.inputs['Scale'].default_value=62;vo.inputs['Smoothness'].default_value=.6;ln(co.outputs['Object'],vo.inputs['Vector']);b1=nn('ShaderNodeBump');b1.inputs['Strength'].default_value=.34;b1.inputs['Distance'].default_value=.006;b1.invert=True;ln(vo.outputs[0],b1.inputs['Height'])
fn=nn('ShaderNodeTexNoise');fn.inputs['Scale'].default_value=120;fn.inputs['Detail'].default_value=8;ln(co.outputs['Object'],fn.inputs['Vector']);b2=nn('ShaderNodeBump');b2.inputs['Strength'].default_value=.22;b2.inputs['Distance'].default_value=.003;ln(fn.outputs[0],b2.inputs['Height']);ln(b1.outputs[0],b2.inputs['Normal']);ln(b2.outputs[0],b.inputs['Normal'])
# the same leather goes on past the edge of the picture
a_,b_,R_=W/2-.4,H/2-.4,3000;V=[(x*M,y*M,.02*M) for x,y in((-a_,-b_),(a_,-b_),(a_,b_),(-a_,b_),(-R_,-R_),(R_,-R_),(R_,R_),(-R_,R_))]
o=obj('round',V,[(4,5,1,0),(5,6,2,1),(6,7,3,2),(7,4,0,3)],st)      # it has no picture of its own, so it stays plain leather
# --- the phone, its page lit
p,sc=iphone(None);PX,PY=(108,0) if D else (0,-1);p.location=(PX*M,PY*M,7.2*M);p.rotation_euler=(math.radians(-1.1),0,math.radians(-3 if D else 0))
sm=sc.data.materials[0];q=sm.node_tree.nodes
for n in list(q):
    if n.type!='OUTPUT_MATERIAL':q.remove(n)
em=q.new('ShaderNodeEmission');em.inputs[0].default_value=(*hexl('#f7f1e6'),1);em.inputs[1].default_value=.55;sm.node_tree.links.new(em.outputs[0],next(n for n in q if n.type=='OUTPUT_MATERIAL').inputs[0])
# --- light
world((1,.86,.66),.10)
fill=light('AREA','fill',54 if D else 46,(1,.80,.52),(W*.12,H*1.0,260),size=220,look=(0,0,0))
key=light('AREA','key',78 if D else 54,(1,.80,.52),(0,64,42),size=24,look=(0,0,0));key.data.spread=math.radians(58)
gl=light('AREA','gleam',30 if D else 22,(1,.88,.66),(0,50,150),size=60,look=(0,0,0));gl.data.spread=math.radians(80)
light('AREA','rim',5 if D else 4,(1,.86,.66),(PX+150,-30,70),size=16,size_y=200,look=(PX+30,0,6))
# --- the loop
c=cam((0,0,600),(0,0,0),50);c.data.sensor_fit='HORIZONTAL';c.data.dof.use_dof=True;c.data.dof.aperture_blades=9
E=lambda t:(lambda t:t*t*t*(t*(6*t-15)+10))(min(1,max(0,t)));L=lambda a,b,t:a+(b-a)*t
def rise(f):  # 0 low over the leather, 1 looking down on all of it
    t=f/N;return E(t/.34) if t<.5 else 1-E((t-.70)/.30)
def where(f): # where the light looks
    t=(f/N)%1;X=62 if D else 40;ya,yb=(38,-34) if D else (92,-104);ox=-57 if D else 0
    a=E((t-.40)/.17)-E((t-.80)/.20);sw=math.sin(2*math.pi*(t-.08));return ox-X*(.5 if D else .4)*sw,L(ya,yb,a),a
def pose(f):
    z=rise(f%N);u=2*math.pi*f/N
    if D:tgt=Vector((2,L(8,-1,z),0));el,az,wd=L(33,80,z),L(-25,0,z)+2.2*math.sin(u),L(384,366,z)   # no letter comes nearer the edge than 4 in 100
    else:tgt=Vector((L(12,0,z),L(2,-1,z),0));el,az,wd=L(48,82,z),L(-15,0,z)+1.8*math.sin(u),L(244,174,z)
    el,az=math.radians(el+1.2*math.sin(u+1)),math.radians(az);dist=wd*c.data.lens/36
    c.location=(tgt+dist*Vector((math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el))))*M
    look=(tgt*M-c.location);c.rotation_euler=look.to_track_quat('-Z','Y').to_euler()
    x,y,a=where(f);ya=43 if D else 100;near=Vector((-57 if D else 0,ya if D else -20,0));fo=near.lerp(Vector((PX,PY,11)),E(z*1.25));fw=look.normalized()
    c.data.dof.focus_distance=max(.1,(fo*M-c.location).dot(fw));c.data.dof.aperture_fstop=L(1.4,5.6,z)
    for o,dy,h in((key,84 if D else 74,62),(gl,40,170)):
        o.location=Vector((x+34,y+dy,h))*M;o.rotation_euler=Vector((-34,-dy-4,-h)).to_track_quat('-Z','Y').to_euler()
s.render.use_motion_blur=True;s.render.motion_blur_shutter=.5
if __name__=='__main__':
    for f in only:
        for k in(-1,0,1):
            pose(f+k)
            for o,q_ in((c,('location','rotation_euler')),(key,('location','rotation_euler')),(gl,('location','rotation_euler')),(c.data.dof,('focus_distance','aperture_fstop'))):
                for w_ in q_:o.keyframe_insert(w_,frame=k+2)
        s.frame_set(2);bpy.context.view_layer.update()
        json.dump({'c':corners(sc),'z':rise(f),'a':where(f)[2]},open((os.environ.get('DAVEN_OUT') and os.path.join(os.environ['DAVEN_OUT'],f'kedusha/{fmt}-{f:03d}.json')) or S+f'kedusha/{fmt}-{f:03d}.json','w'))
        render(S+f'kedusha/{fmt}-{f:03d}.png');print('KED',fmt,f,flush=True)
