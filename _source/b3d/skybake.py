# clear skies, straight from the atmosphere model, as equirectangular pictures
import sys;sys.path.insert(0,'/tmp/claude-0/s/286183541315/scratchpad/b3d')
from kit import *
from times import T
for i in ([int(a) for a in sys.argv[1].split(',')] if len(sys.argv)>1 else range(len(T))):
    el,az=T[i][1],T[i][2]
    s=reset(spp=1,w=1440,h=720,threads=4);s.cycles.use_denoising=False;s.cycles.use_adaptive_sampling=False
    t=s.world.node_tree;b=t.nodes['Background'];n=t.nodes.new('ShaderNodeTexSky');n.sky_type='MULTIPLE_SCATTERING';n.sun_elevation=math.radians(max(el,-17));n.sun_rotation=math.radians(az);n.sun_disc=False;n.altitude=30
    for a,v in(('air_density',1.0),('aerosol_density',1.2),('ozone_density',1.4)):
        if hasattr(n,a):setattr(n,a,v)
    t.links.new(n.outputs[0],b.inputs[0]);b.inputs[1].default_value=1
    c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o);s.camera=o;c.type='PANO';c.panorama_type='EQUIRECTANGULAR';o.rotation_euler=(math.pi/2,0,0)
    s.render.image_settings.file_format='OPEN_EXR';s.render.image_settings.color_depth='32';s.render.filepath=S+f'win/clear-{i:02d}.exr';bpy.ops.render.render(write_still=True)
    im=bpy.data.images.load(S+f'win/clear-{i:02d}.exr');a=np.array(im.pixels[:],dtype=np.float32).reshape(720,1440,4)[...,:3];np.save(S+f'win/clear-{i:02d}.npy',a);print(i,el,a[362:380].mean((0,1)),a[500].mean(0),flush=True)
