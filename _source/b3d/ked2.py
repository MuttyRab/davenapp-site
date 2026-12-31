# Kedusha in two wordings: gold pressed into green leather, and the phone lying on it. The light goes from one wording to the other,
# the camera comes up from the leather, looks, and goes down again. One loop of 360 pictures at 30 a second.
# usage: ked2.py <desk|port> <a|s> <spp> <scale%> <threads> <light positions,>
# (before release 9) usage: kedusha.py <desk|port> <spp> <scale%> <threads> <frames,>
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from room import *
import json
fmt,cov,spp,scale,th=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]);only=[int(a) for a in sys.argv[6].split(',')]
E=lambda k,d:type(d)(os.environ.get(k,d))
D=fmt=='desk';N=360;s=reset(spp=spp,w=1600 if D else 880,h=720 if D else 1100,threads=th);s.render.resolution_percentage=scale
s.view_settings.look='AgX - Medium High Contrast';s.cycles.max_bounces=5;s.cycles.diffuse_bounces=2;s.cycles.glossy_bounces=3
W,H=(420,250) if D else (220,260)
# --- leather
im=bpy.data.images.load(S+f'stone/ked2-{fmt}-{cov}.png');im.colorspace_settings.name='Non-Color'
st=mat('leather',(.05,.1,.07),.6);t=st.node_tree;b=t.nodes['Principled BSDF'];nn=t.nodes.new;ln=t.links.new
nx,ny=(2100,1250) if D else (1540,1820)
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
p,sc=iphone(None);PX,PY=(E('PX',98.),E('PY',-22.)) if D else (0,E('PY',-62.));p.location=(PX*M,PY*M,7.2*M);p.rotation_euler=(math.radians(-1.1),0,math.radians(-4 if D else 0))
sm=sc.data.materials[0];q=sm.node_tree.nodes
for n in list(q):
    if n.type!='OUTPUT_MATERIAL':q.remove(n)
em=q.new('ShaderNodeEmission');em.inputs[0].default_value=(*hexl('#f7f1e6'),1);em.inputs[1].default_value=.55;sm.node_tree.links.new(em.outputs[0],next(n for n in q if n.type=='OUTPUT_MATERIAL').inputs[0])
# --- light: a steady warm pool on the words, and a narrow light that crosses the cover from right to left
KEY,GL,FI=E('KEY',1.),E('GL',1.),E('FI',1.)
world((1,.86,.66),.10)
light('AREA','fill',FI*(54 if D else 40),(1,.80,.52),(W*.12,H*1.0,260),size=220,look=(0,0,0))
wx,wy=(-52,8) if D else (0,52)
key=light('AREA','key',KEY*(60 if D else 40),(1,.80,.52),(0,0,0),size=60);key.data.spread=math.radians(80)
gl=light('AREA','gleam',GL*(60 if D else 36),(1,.88,.66),(0,0,0),size=16,size_y=150);gl.data.spread=math.radians(70)
light('AREA','rim',5 if D else 4,(1,.86,.66),(PX+150,-30,70),size=16,size_y=200,look=(PX+30,0,6))
c=cam((0,0,600),(0,0,0),50);c.data.sensor_fit='HORIZONTAL';el=math.radians(E('EL',66.));az=math.radians(E('AZ',-5.) if D else 0.);wd=E('WD',300.) if D else E('WD',150.)
tgt=Vector((E('TX',4.),E('TY',-10.),0)) if D else Vector((0,E('TY',-2.),0));dist=wd*c.data.lens/36
c.location=(tgt+dist*Vector((math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el))))*M;c.rotation_euler=(tgt*M-c.location).to_track_quat('-Z','Y').to_euler()
fw=(tgt*M-c.location).normalized();c.data.dof.use_dof=True;c.data.dof.focus_distance=(Vector((wx,wy-20,4))*M-c.location).dot(fw);c.data.dof.aperture_fstop=5.6
NS=18   # places of the light in one crossing; 100+ are places of the steady light while the words are read
if __name__=='__main__':
    import json
    for n in only:
        u=n/(NS-1) if n<100 else 0;v=0 if n<100 else (n-100)/4;R=W*.5+30
        x=(1-2*u)*R;gl.data.energy=0 if n>=100 else GL*(60 if D else 36);gl.location=Vector((x,wy+34,84))*M;gl.rotation_euler=Vector((0,-40,-84)).to_track_quat('-Z','Y').to_euler()
        kx=wx+(34 if D else 26)*(1-2*v);key.location=Vector((kx+20,wy+84,112))*M;key.rotation_euler=Vector((-20,-88,-112)).to_track_quat('-Z','Y').to_euler()
        json.dump({'c':corners(sc)},open(S+f'ked2/{fmt}.json','w'))
        render(S+f"ked2/{E('OUTN','')}{fmt}-{cov}-{n:03d}.png");print('KED2',fmt,cov,n,flush=True)
