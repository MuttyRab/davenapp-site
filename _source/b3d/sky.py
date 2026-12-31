# New York's horizon at six moments of the day: physical atmosphere over still water
import sys;sys.path.insert(0,'/tmp/claude-0/s/286183541315/scratchpad/b3d')
from room import *
E={'night':-14,'dawn':-5.2,'netz':.6,'day':24,'late':3.6,'shkiah':-.3,'dusk':-4.2}
spp,scale,th=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
for k in sys.argv[4].split(','):
    s=reset(spp=spp,w=2000,h=900,threads=th);s.render.resolution_percentage=scale;s.view_settings.look='AgX - High Contrast'
    t=s.world.node_tree;b=t.nodes['Background'];n=t.nodes.new('ShaderNodeTexSky');n.sky_type='MULTIPLE_SCATTERING';n.sun_elevation=math.radians(E[k]);n.sun_rotation=math.radians(14 if k in('late','shkiah','dusk') else -16);n.sun_disc=k in('netz','late','shkiah');n.sun_size=math.radians(.9);n.sun_intensity=.03;n.altitude=20
    for a,v in(('air_density',1.0),('aerosol_density',1.6),('dust_density',1.6),('ozone_density',1.4)):
        if hasattr(n,a):setattr(n,a,v)
    if k=='day':
        for a in('aerosol_density','dust_density'):
            if hasattr(n,a):setattr(n,a,.35)
        n.sun_elevation=math.radians(38);n.sun_rotation=math.radians(150)
    t.links.new(n.outputs[0],b.inputs[0]);b.inputs[1].default_value={'night':1.0,'dawn':2.4,'netz':.13,'day':.030,'late':.036,'shkiah':.20,'dusk':1.5}[k]
    if k=='night':
        t.links.remove(b.inputs[0].links[0]);g=t.nodes.new('ShaderNodeTexCoord');sp=t.nodes.new('ShaderNodeSeparateXYZ');r=t.nodes.new('ShaderNodeValToRGB');t.links.new(g.outputs['Generated'],sp.inputs[0]);t.links.new(sp.outputs[2],r.inputs[0]);r.color_ramp.elements[0].color=(.022,.030,.062,1);r.color_ramp.elements[1].color=(.0025,.004,.012,1);r.color_ramp.elements[1].position=.5;t.links.new(r.outputs[0],b.inputs[0])
    w=mat('sea',(.004,.010,.014),.12,0);w.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value=1.33
    tt=w.node_tree;g=tt.nodes.new('ShaderNodeTexCoord');mp=tt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.55,1.5,1);nn=tt.nodes.new('ShaderNodeTexNoise');nn.inputs['Scale'].default_value=1.1;nn.inputs['Detail'].default_value=12;nn.inputs['Roughness'].default_value=.62;bu=tt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.9;bu.inputs['Distance'].default_value=.30
    tt.links.new(g.outputs['Object'],mp.inputs[0]);tt.links.new(mp.outputs[0],nn.inputs['Vector']);tt.links.new(nn.outputs[0],bu.inputs['Height']);tt.links.new(bu.outputs[0],tt.nodes['Principled BSDF'].inputs['Normal'])
    bpy.ops.mesh.primitive_plane_add(size=6000);bpy.context.object.data.materials.append(w)
    c=cam((0,0,300),(0,1000,300),26);c.data.clip_end=1e5;c.data.shift_y=.115
    render(S+f'look/sky-{k}.png')
