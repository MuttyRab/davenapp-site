# Kedusha for a reader who scrolls: the camera rises over the gold letters and settles above them, and on the way a light crosses the cover.
# Both covers are photographed from the same places, so the second wording can stand exactly where the light has passed.
# usage: kedcam.py <desk|port> <a|s> <spp> <scale%> <threads> <frames 0-95,>     a is needed for 0-66, s for 36-95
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
p,sc=iphone(None);PX,PY=(100.,-22.) if D else (0,-66.);p.location=(PX*M,PY*M,7.2*M);p.rotation_euler=(math.radians(-1.1),0,math.radians(-4 if D else 0))
sm=sc.data.materials[0];q=sm.node_tree.nodes
for n in list(q):
    if n.type!='OUTPUT_MATERIAL':q.remove(n)
em=q.new('ShaderNodeEmission');em.inputs[0].default_value=(*hexl('#f7f1e6'),1);em.inputs[1].default_value=.55;sm.node_tree.links.new(em.outputs[0],next(n for n in q if n.type=='OUTPUT_MATERIAL').inputs[0])
# --- light: a steady warm pool on the words, and a narrow light that crosses the cover from right to left
KEY,GL,FI=.42,.8,.6
world((1,.86,.66),.10)
light('AREA','fill',FI*(54 if D else 40),(1,.80,.52),(W*.12,H*1.0,260),size=220,look=(0,0,0))
wx,wy=(-52,8) if D else (0,52)
key=light('AREA','key',KEY*(60 if D else 40),(1,.80,.52),(0,0,0),size=60);key.data.spread=math.radians(80)
gl=light('AREA','gleam',GL*(60 if D else 36),(1,.88,.66),(0,0,0),size=16,size_y=150);gl.data.spread=math.radians(70)
light('AREA','rim',5 if D else 4,(1,.86,.66),(PX+150,-30,70),size=16,size_y=200,look=(PX+30,0,6))
c=cam((0,0,600),(0,0,0),50);c.data.sensor_fit='HORIZONTAL';c.data.dof.use_dof=True;c.data.dof.aperture_fstop=5.6
NF=96;FROM,TO=40,62        # while the light crosses
sm=lambda u:u*u*(3-2*u)
def camera(u):
    # low and from the side first, then up to the place the page is read from
    e=.3*u+.7*sm(min(1,u/.62));P=((46,-13,338,3,-14),(70,0,312,-4,-10)) if D else ((46,-6,172,1,-6),(70,0,152,0,-2))
    el,az,wd,tx,ty=[a+(b-a)*e for a,b in zip(*P)];el,az=math.radians(el),math.radians(az);t=Vector((tx,ty,0));d=wd*50/36
    c.location=(t+d*Vector((math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el))))*M;c.rotation_euler=(t*M-c.location).to_track_quat('-Z','Y').to_euler();f=(t*M-c.location).normalized();c.data.dof.focus_distance=(Vector((wx,wy-20,4))*M-c.location).dot(f)
if __name__=='__main__':
    for n in only:
        u=n/(NF-1);camera(u);x=(n-FROM)/(TO-FROM);on=sm(min(1,max(0,min(x/.16,(1-x)/.16))));x=.72*x+.28*sm(min(1,max(0,x)));R=W*.5+30
        gl.data.energy=on*GL*(60 if D else 36);gl.location=Vector(((1-2*min(1,max(0,x)))*R,wy+34,84))*M;gl.rotation_euler=Vector((0,-40,-84)).to_track_quat('-Z','Y').to_euler()
        kx=wx+(34 if D else 26)*(1-2*u);key.location=Vector((kx+20,wy+84,112))*M;key.rotation_euler=Vector((-20,-88,-112)).to_track_quat('-Z','Y').to_euler();bpy.context.view_layer.update()
        json.dump({'c':corners(sc),'light':((1-2*x)*R)},open(OUT(S+f'ked2/{fmt}-{cov}-{n:03d}.json',S),'w'));render(S+f'ked2/{fmt}-{cov}-{n:03d}.png');print('KED',fmt,cov,n,flush=True)
