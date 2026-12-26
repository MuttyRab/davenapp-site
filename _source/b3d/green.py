# the green leather above the gold words, on a phone, with the light of the same window lying on it
import sys;sys.path.insert(0,'/tmp/claude-0/s/286183541315/scratchpad/b3d')
from room import *
spp,scale=int(sys.argv[1]),int(sys.argv[2])
s=reset(spp=spp,w=1100,h=900,threads=4);s.render.resolution_percentage=scale;s.view_settings.look='AgX - Medium High Contrast'
im=bpy.data.images.new('none',8,8);im.pixels=[0,0,0,1]*64
st=mat('leather',(.05,.1,.07),.6);t=st.node_tree;b=t.nodes['Principled BSDF'];nn=t.nodes.new;ln=t.links.new
it=nn('ShaderNodeTexImage');it.image=im;r=nn('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.50;r.color_ramp.elements[1].position=.72;ln(it.outputs[0],r.inputs[0])
co=nn('ShaderNodeTexCoord');cn=nn('ShaderNodeTexNoise');cn.inputs['Scale'].default_value=2.4;cn.inputs['Detail'].default_value=14;cn.inputs['Roughness'].default_value=.65;ln(co.outputs['Object'],cn.inputs['Vector'])
cr=nn('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.3;cr.color_ramp.elements[0].color=(*hexl('#07190f'),1);cr.color_ramp.elements[1].position=.7;cr.color_ramp.elements[1].color=(*hexl('#123c22'),1);ln(cn.outputs[0],cr.inputs[0])
mx=nn('ShaderNodeMix');mx.data_type='RGBA';ln(r.outputs[0],mx.inputs['Factor']);ln(cr.outputs[0],mx.inputs[6]);mx.inputs[7].default_value=(*hexl('#e8b75a'),1);ln(mx.outputs[2],b.inputs['Base Color']);ln(r.outputs[0],b.inputs['Metallic']);b.inputs['Specular IOR Level'].default_value=.3
mr=nn('ShaderNodeMapRange');mr.inputs['To Min'].default_value=.64;mr.inputs['To Max'].default_value=.32;ln(r.outputs[0],mr.inputs['Value']);ln(mr.outputs[0],b.inputs['Roughness'])
vo=nn('ShaderNodeTexVoronoi');vo.feature='SMOOTH_F1';vo.inputs['Scale'].default_value=62;vo.inputs['Smoothness'].default_value=.6;ln(co.outputs['Object'],vo.inputs['Vector']);b1=nn('ShaderNodeBump');b1.inputs['Strength'].default_value=.34;b1.inputs['Distance'].default_value=.006;b1.invert=True;ln(vo.outputs[0],b1.inputs['Height'])
fn=nn('ShaderNodeTexNoise');fn.inputs['Scale'].default_value=120;fn.inputs['Detail'].default_value=8;ln(co.outputs['Object'],fn.inputs['Vector']);b2=nn('ShaderNodeBump');b2.inputs['Strength'].default_value=.22;b2.inputs['Distance'].default_value=.003;ln(fn.outputs[0],b2.inputs['Height']);ln(b1.outputs[0],b2.inputs['Normal']);ln(b2.outputs[0],b.inputs['Normal'])
bpy.ops.mesh.primitive_plane_add(size=80,location=(0,0,0),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(st)
world((1,.86,.66),.05)
g,su=gobo(-52,30,(10,0,10),235,250,(1,2),900);su.data.energy=26;su.data.color=(1,.90,.62);su.data.angle=math.radians(1.6)
cam((0,-900,0),(0,0,0),60)
render(S+'lit/green.png')
