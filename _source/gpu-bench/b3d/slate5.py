import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from room import *
# both wordings stamped into one long piece of leather. The pictures differ only in where the light is; the camera's travel is made from them.
# usage: slate5.py <desk|port> <spp> <scale%> <threads> <numbers of 64,>
fmt,spp,scale,th=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);only=[int(a) for a in sys.argv[5].split(',')]
D=fmt=='desk';s=reset(spp=spp,w=1440 if D else 800,h=615 if D else 1000,threads=th);s.render.resolution_percentage=scale
s.view_settings.look='AgX - Medium High Contrast'
img=S+f'stone/both-{fmt}.png'
st=mat('stone',hexl('#d9cbae'),.86);t=st.node_tree;b=t.nodes['Principled BSDF']
W,H=(192,82) if D else (100,125)
bpy.ops.mesh.primitive_grid_add(size=1,x_subdivisions=1400 if D else 900,y_subdivisions=600 if D else 1130);g=bpy.context.object;g.scale=(W*M*1.0,H*M,1);g.location.y=0;bpy.ops.object.transform_apply(scale=True,location=True);g.data.materials.append(st)
for f in g.data.polygons:f.use_smooth=True
im=bpy.data.images.load(img);im.colorspace_settings.name='Non-Color'
tx=bpy.data.textures.new('t','IMAGE');tx.image=im;tx.extension='EXTEND'
d=g.modifiers.new('d','DISPLACE');d.texture=tx;d.texture_coords='UV';d.strength=-2.1*M;d.mid_level=0
n1=bpy.data.textures.new('n','CLOUDS');n1.noise_scale=.16;n1.noise_depth=6
e=g.modifiers.new('n','DISPLACE');e.texture=n1;e.strength=.10*M;e.mid_level=.5
# gold leaf in the bottom of the cut
it=t.nodes.new('ShaderNodeTexImage');it.image=im;r=t.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.55;r.color_ramp.elements[1].position=.75;t.links.new(it.outputs[0],r.inputs[0])
co=t.nodes.new('ShaderNodeTexCoord');cn=t.nodes.new('ShaderNodeTexNoise');cn.inputs['Scale'].default_value=2.4;cn.inputs['Detail'].default_value=14;cn.inputs['Roughness'].default_value=.65;t.links.new(co.outputs['Object'],cn.inputs['Vector'])
cr=t.nodes.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.3;cr.color_ramp.elements[0].color=(*hexl('#04110b'),1);b.inputs['Specular IOR Level'].default_value=.3;cr.color_ramp.elements[1].position=.7;cr.color_ramp.elements[1].color=(*hexl('#0c2b1c'),1);t.links.new(cn.outputs[0],cr.inputs[0])
mx=t.nodes.new('ShaderNodeMix');mx.data_type='RGBA';t.links.new(r.outputs[0],mx.inputs['Factor']);t.links.new(cr.outputs[0],mx.inputs[6]);mx.inputs[7].default_value=(*hexl('#e8b75a'),1);t.links.new(mx.outputs[2],b.inputs['Base Color'])
t.links.new(r.outputs[0],b.inputs['Metallic'])
mr=t.nodes.new('ShaderNodeMapRange');mr.inputs['To Min'].default_value=.6;mr.inputs['To Max'].default_value=.3;t.links.new(r.outputs[0],mr.inputs['Value']);t.links.new(mr.outputs[0],b.inputs['Roughness'])
fn=t.nodes.new('ShaderNodeTexNoise');fn.inputs['Scale'].default_value=90;fn.inputs['Detail'].default_value=8;t.links.new(co.outputs['Object'],fn.inputs['Vector']);bu=t.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.28;bu.inputs['Distance'].default_value=.004;t.links.new(fn.outputs[0],bu.inputs['Height']);t.links.new(bu.outputs[0],b.inputs['Normal'])
world((1,.86,.66),.30)
light('AREA','fillcard',15 if D else 17,(1,.80,.50),(W*.10,H*1.0,190),size=190,look=(0,0,0))
key=light('AREA','key',24 if D else 15,(1,.80,.52),(0,64,42),size=26,look=(0,0,0));key.data.spread=math.radians(52 if D else 46);gl=light('AREA','gleam',30 if D else 22,(1,.88,.66),(0,50,150),size=46,look=(0,0,0))
c=cam((0,0,600),(0,0,0),58);c.rotation_euler=(0,0,0);c.data.sensor_fit='HORIZONTAL';c.data.lens=36*600/(W*.97);c.data.clip_end=1000
A,B=(17,-19) if D else (28,-29)
def at(i):
    # where the light looks: along the first wording from right to left, over to the second, along it, and round again
    L=lambda a,b,t:a+(b-a)*t;X=66 if D else 26
    if i<=9:return L(X,-X,i/9),A
    if i<=16:t=(i-9)/7;return L(-X,X,t),L(A,B,t*t*(3-2*t))
    if i<=25:return L(X,-X,(i-16)/9),B
    t=(i-25)/7;return L(-X,X,t),L(B,A,t*t*(3-2*t))
for i in only:
    x,y=at(i/2)
    for o,dy,z in((key,86 if D else 66,62),(gl,56,150)):
        o.location=Vector((x+W*.10,y+dy,z))*M;o.rotation_euler=Vector((-W*.10,-dy-6,-z)).to_track_quat('-Z','Y').to_euler()
    render(S+f'gold5/{fmt}-{i:02d}.png');print('GOLD',fmt,i,flush=True)
