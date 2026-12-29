# The day you enter lights it: the yahrzeit candle of the evening scene (evening3d/evening.py: same glass, wax, table and room), close, alone. python keepday.py <spp> <scale> <threads> <folder>
# Light adds up, so it is rendered apart, scene-linear: room.exr, the candle not yet lit, and flame.exr, only what the flame gives. Lit = room + flame (put.py)
import sys,os,json,math,time
H_=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,'/tmp/claude-0/s/286183541315/scratchpad/gpu-days/b3d')
from seforim import *
import OpenEXR
spp,scale,th,F,O=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),'desk',os.path.abspath(sys.argv[4]);D=F=='desk';A=lambda d,p:d if D else p;N=16;os.makedirs(O,exist_ok=True)
s=reset(spp=spp,w=2000,h=900,threads=th);s.render.resolution_percentage=scale;s.view_settings.look='AgX - Medium High Contrast';s.cycles.sample_clamp_indirect=4;s.cycles.transmission_bounces=10;s.cycles.max_bounces=12
w=mat('wall',hexl('#7d6245'),.92);noise_bump(w,14,.35,.02,hexl('#5d472f'),1.1,12);l=mat('ledge',hexl('#7a5230'),.30);noise_bump(l,40,.06,.002,hexl('#5c3b20'),2.4,12)
bpy.ops.mesh.primitive_plane_add(size=80,location=(0,520*M,0),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(w);box('ledge',-3500,3500,-900,525,-90,0,l,3)
G,P=gilt(),pages();wine=leather('wine','#450e14','#300a0e')
CX,CY=0,0;gl=mat('tumbler',(1,1,1),.015,0,Transmission_Weight=1.0,IOR=1.47);wax=mat('wax',(.93,.88,.76),.42,0,Subsurface_Weight=.7,Subsurface_Radius=(1.0,.5,.25),Subsurface_Scale=.09)
tum=lathe('glass',[(.01,0),(26,0),(27.5,1.2),(28.2,4),(31,78),(30.6,79.2),(29.6,78.6),(27.2,7.5),(25.6,6),(.01,6)],gl,96,40);W=46
cw=lathe('wax',[(.01,6.3),(25.2,6.3),(26.7,8),(28.35,W),(26,W-.5),(15,W-2.2),(.01,W-2.6)],wax,96,50);wi=lathe('wick',[(.01,0),(.55,0),(.5,6),(.01,6.5)],mat('wick',(.02,.015,.01),.9),10);wi.location.z=(W-3)*M
fl=flamemesh(W+2.0,24,4.0,34);pt=light('POINT','flame',1.5,(1,.56,.22),(0,0,W+15),size=5)
pt.visible_camera=pt.visible_glossy=pt.visible_transmission=False;tum.visible_shadow=False                                                                      # no caustics are reckoned: without this the glass would keep the flame's light from the table
pool=light('POINT','pool',1.1,(1,.60,.27),(0,0,118),size=9);pool.visible_camera=pool.visible_glossy=pool.visible_transmission=False;can=parent([tum,cw,wi,fl,pt,pool],'candle');can.location=(CX*M,CY*M,0)
world((.34,.40,.60),.07);la=light('AREA','lamp',150,(1,.70,.40),(420,-620,620),size=260,size_y=260,look=(20,0,60));bl=light('AREA','dusk',105,(.42,.56,1),(-720,-60,420),size=300,size_y=420,look=(0,0,40))
pt.data.energy=2.4;pool.data.energy=5.5 # alone in its corner, its light is allowed further over the table
c=cam((0,-430,128),(0,0,46),54,3.2,(0,-6,W+4))
im=s.render.image_settings;im.media_type='MULTI_LAYER_IMAGE' if hasattr(im,'media_type') else im.media_type;im.file_format='OPEN_EXR_MULTILAYER';im.color_depth='16';im.exr_codec='ZIP';bg=s.world.node_tree.nodes['Background'].inputs[1];keep=bg.default_value
for part in ('room','flame'):
    dst=O+'/'+part
    if os.path.exists(dst+'.exr'):continue
    t0=time.time();on=part=='flame'
    for o in (la,bl):o.hide_render=on
    for o in (fl,pt,pool):o.hide_render=not on
    bg.default_value=0 if on else keep;s.render.filepath=dst+'.raw.exr';bpy.ops.render.render(write_still=True);ch={}
    for q in OpenEXR.File(dst+'.raw.exr',separate_channels=True).parts:ch.update({k:x.pixels for k,x in q.channels.items()})
    OpenEXR.File({'compression':OpenEXR.ZIP_COMPRESSION,'type':OpenEXR.scanlineimage},{k:np.ascontiguousarray(ch['ViewLayer.Combined.'+k]).astype(np.float16) for k in 'RGB'}).write(dst+'.part.exr');os.replace(dst+'.part.exr',dst+'.exr');os.remove(dst+'.raw.exr');print('KEEP',part,round(time.time()-t0),'s',flush=True)
