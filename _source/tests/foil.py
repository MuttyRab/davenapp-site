# The gold of the letters from very near: what the camera goes into between Kedusha and the window
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from room import *
s=reset(spp=int(sys.argv[1]),w=1100,h=1100,threads=4);s.view_settings.look='AgX - Medium High Contrast'
m=mat('foil',(.86,.56,.20),.4,1.0);t=m.node_tree;b=t.nodes['Principled BSDF'];nn=t.nodes.new;ln=t.links.new
co=nn('ShaderNodeTexCoord');w=nn('ShaderNodeTexNoise');w.inputs['Scale'].default_value=.55;w.inputs['Detail'].default_value=3;ln(co.outputs['Object'],w.inputs['Vector'])
ad=nn('ShaderNodeMix');ad.data_type='VECTOR';ad.inputs['Factor'].default_value=.22;ln(co.outputs['Object'],ad.inputs[4]);ln(w.outputs[1],ad.inputs[5])
v=nn('ShaderNodeTexVoronoi');v.feature='SMOOTH_F1';v.inputs['Scale'].default_value=1.9;v.inputs['Smoothness'].default_value=1.0;ln(ad.outputs[1],v.inputs['Vector'])
b1=nn('ShaderNodeBump');b1.inputs['Strength'].default_value=.42;b1.inputs['Distance'].default_value=.28;ln(v.outputs[0],b1.inputs['Height'])
n=nn('ShaderNodeTexNoise');n.inputs['Scale'].default_value=5;n.inputs['Detail'].default_value=9;ln(co.outputs['Object'],n.inputs['Vector']);b2=nn('ShaderNodeBump');b2.inputs['Strength'].default_value=.10;b2.inputs['Distance'].default_value=.05;ln(n.outputs[0],b2.inputs['Height']);ln(b1.outputs[0],b2.inputs['Normal']);ln(b2.outputs[0],b.inputs['Normal'])
o=obj('sheet',[(-8,-8,0),(8,-8,0),(8,8,0),(-8,8,0)],[(0,1,2,3)],m)
world((1,.74,.42),.3)
def lamp(name,e,c,at,size):
    d=bpy.data.lights.new(name,'AREA');d.energy=e;d.color=c;d.size=size;q=bpy.data.objects.new(name,d);s.collection.objects.link(q);q.location=at;q.rotation_euler=(Vector((0,0,0))-Vector(at)).to_track_quat('-Z','Y').to_euler()
lamp('key',800,(1,.80,.48),(-2,5,8),8);lamp('side',160,(1,.70,.36),(8,-2,5),7)
c=bpy.data.objects.new('c',bpy.data.cameras.new('c'));s.collection.objects.link(c);c.location=(0,-2.2,9);c.rotation_euler=(Vector((0,0,0))-c.location).to_track_quat('-Z','Y').to_euler();c.data.lens=36;s.camera=c
s.render.filepath=S+'foil.png';bpy.ops.render.render(write_still=True)
