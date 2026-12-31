import sys;sys.path.insert(0,'/tmp/claude-0/s/286183541315/scratchpad/b3d')
from room import *
which,fmt,spp,scale,th=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]);N=int(sys.argv[6]);only=[int(a) for a in sys.argv[7].split(',')]
D=fmt=='desk';s=reset(spp=spp,w=1920 if D else 1000,h=920 if D else 1940,threads=th);s.render.resolution_percentage=scale
s.view_settings.look='AgX - Medium High Contrast'
img=S+f'stone/{which}-{fmt}{"" if D else 2}.png'
st=mat('stone',hexl('#d9cbae'),.86);t=st.node_tree;b=t.nodes['Principled BSDF']
W,H=(192,92) if D else (100,164)
bpy.ops.mesh.primitive_grid_add(size=1,x_subdivisions=1400 if D else 900,y_subdivisions=670 if D else 1782);g=bpy.context.object;g.scale=(W*M*1.0,(H if D else 198)*M*1.0,1);g.location.y=0 if D else 17*M;bpy.ops.object.transform_apply(scale=True,location=True);g.data.materials.append(st)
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
light('AREA','fillcard',26,(1,.80,.50),(W*.10,H*1.0,190),size=190,look=(0,0,0))
key=light('AREA','key',24 if D else 20,(1,.80,.52),(0,H*.70,42),size=26,look=(0,0,0));key.data.spread=math.radians(52);gl=light('AREA','gleam',30,(1,.88,.66),(0,H*.55,150),size=46,look=(0,0,0))
c=cam((0,-1,330),(0,0,0),58);c.data.sensor_fit='HORIZONTAL';c.data.lens=36*330/(W*.97);c.data.shift_y+=0 if D else .15
LY=-H*.17 if D else 0
for i in only:
    u=i/(N-1);x=W*(.72-1.44*u)
    for o,y,z in((key,H*1.0,66),(gl,H*.62 if D else H*.7,150)):
        o.location=Vector((x+W*.10,y,z))*M;o.rotation_euler=Vector((-W*.10,LY-y,-z)).to_track_quat('-Z','Y').to_euler()
    render(S+f'gold4/{which}-{fmt}-{i:02d}.png');print('GOLD',which,fmt,i,flush=True)
