# Evening: a yahrzeit candle burns on the table, and the camera goes from its flame to the iPhone that leans on a sefer beside it. python evening.py <spp> <scale> <threads> <desk|port> <folder> <frames 0..15>
# Two renders of every picture, so that a new screen never needs the scene again: <form>-<n>.exr, the candle, the room and the reflections with the screen itself dark (scene-linear RGB, and Z), and <form>-<n>-throw.exr, only what an evenly lit white screen throws on wood, glass and gold.
# <form>-<n>.json: corners of the screen, camera, view. put.py lays any screen in.
import sys,os,json,math,time
H_=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H_+'/../gpu-days/b3d')
from seforim import *
import OpenEXR
spp,scale,th,F,O,want=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],os.path.abspath(sys.argv[5]),[int(v) for v in sys.argv[6].split(',')];D=F=='desk';A=lambda d,p:d if D else p;N=16;os.makedirs(O,exist_ok=True)
s=reset(spp=spp,w=A(1600,1080),h=A(900,1000),threads=th);s.render.resolution_percentage=scale;s.view_settings.look='AgX - Medium High Contrast';s.cycles.sample_clamp_indirect=4;s.cycles.transmission_bounces=10;s.cycles.max_bounces=12
w=mat('wall',hexl('#7d6245'),.92);noise_bump(w,14,.35,.02,hexl('#5d472f'),1.1,12);l=mat('ledge',hexl('#7a5230'),.30);noise_bump(l,40,.06,.002,hexl('#5c3b20'),2.4,12)
bpy.ops.mesh.primitive_plane_add(size=80,location=(0,520*M,0),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(w);box('ledge',-3500,3500,-900,525,-90,0,l,3)
G,P=gilt(),pages();wine=leather('wine','#450e14','#300a0e')
# ---- the candle: wax in a glass, as it is lit for a yahrzeit; it has burnt a little, so the wax lies below the rim
CX,CY=A((-12,16),(-50,18));gl=mat('tumbler',(1,1,1),.015,0,Transmission_Weight=1.0,IOR=1.47);wax=mat('wax',(.93,.88,.76),.42,0,Subsurface_Weight=.7,Subsurface_Radius=(1.0,.5,.25),Subsurface_Scale=.09)
tum=lathe('glass',[(.01,0),(26,0),(27.5,1.2),(28.2,4),(31,78),(30.6,79.2),(29.6,78.6),(27.2,7.5),(25.6,6),(.01,6)],gl,96,40);W=46
cw=lathe('wax',[(.01,6.3),(25.2,6.3),(26.7,8),(28.35,W),(26,W-.5),(15,W-2.2),(.01,W-2.6)],wax,96,50);wi=lathe('wick',[(.01,0),(.55,0),(.5,6),(.01,6.5)],mat('wick',(.02,.015,.01),.9),10);wi.location.z=(W-3)*M
fl=flamemesh(W+2.0,24,4.0,34);pt=light('POINT','flame',1.5,(1,.56,.22),(0,0,W+15),size=5)
pt.visible_camera=pt.visible_glossy=pt.visible_transmission=False;tum.visible_shadow=False                                                                      # no caustics are reckoned: without this the glass would keep the flame's light from the table
pool=light('POINT','pool',1.1,(1,.60,.27),(0,0,118),size=9);pool.visible_camera=pool.visible_glossy=pool.visible_transmission=False;can=parent([tum,cw,wi,fl,pt,pool],'candle');can.location=(CX*M,CY*M,0)
# ---- the sefer it leans on, and the phone
b=book('תהלים',46,214,150,wine,G,P,'תהלים');b.rotation_euler=(0,0,math.radians(A(62,66)));PX,PY=A((66,-8),(48,-4));b.location=((PX+A(52,46))*M,(PY+78)*M,0)
lean=math.radians(13);ph,sc=iphone(None,1);ph.rotation_euler=(math.pi/2-lean,0,math.radians(A(-10,-7)));ph.location=(PX*M,PY*M,(74.8*math.cos(lean)+4*math.sin(lean)+.2)*M)
sm=sc.data.materials[0].node_tree.nodes['Principled BSDF'];sm.inputs['Emission Color'].default_value=(0,0,0,1);sm.inputs['Emission Strength'].default_value=0
# what the screen throws: a lamp of its size just before the glass, seen by nothing directly
lp=light('AREA','throw',.22,(1,1,1),(0,0,4.4),size=SW,size_y=SH);lp.parent=ph;lp.rotation_euler=(math.pi,0,0);lp.visible_camera=False;lp.visible_glossy=False
# ---- the room: a little warm light from a lamp behind the visitor, and the blue of the evening from the window at the left
world((.34,.40,.60),.07);la=light('AREA','lamp',150,(1,.70,.40),(420,-620,620),size=260,size_y=260,look=(20,0,60));bl=light('AREA','dusk',105,(.42,.56,1),(-720,-60,420),size=300,size_y=420,look=(0,0,40));ed=light('AREA','edge',12,(1,.74,.46),(330,260,330),size=60,size_y=260,look=(PX,PY,90))
v=bpy.context.view_layer;v.use_pass_z=True
soft=lambda t:(lambda x:x*x*x*(x*(6*x-15)+10))(max(0,min(1,t)))
E0,T0=A((-56,-300,108),(-60,-250,118)),A((-44,14,62),(-46,10,60));E1,T1=A((-44,-575,130),(-2,-372,116)),A((-24,0,71),(2,0,76));c=cam(E0,T0,A(58,58),2.4,(CX,CY,W))
def pose(i):
    t=i/(N-1);k=soft(t);e=[a+(b_-a)*k for a,b_ in zip(E0,E1)];g=[a+(b_-a)*k for a,b_ in zip(T0,T1)];e[0]+=A(-26,-20)*math.sin(math.pi*k)
    c.location=[x*M for x in e];c.rotation_euler=Vector([a-b_ for a,b_ in zip(g,e)]).to_track_quat('-Z','Y').to_euler();c.data.lens=A(58,60)+A(8,2)*k
    q=[a+(b_-a)*soft((t-.25)/.55) for a,b_ in zip((CX,CY,W+8),(PX,PY,80))];c.data.dof.focus_distance=(Vector(q)-Vector(e)).length*M;c.data.dof.aperture_fstop=2.4+2.4*k
    # the flame moves as flames do, a little and never twice alike
    fl.rotation_euler=(.05*math.sin(i*1.9),.07*math.sin(i*1.3+.6),0);fl.scale=(1,1,1+.06*math.sin(i*2.4));pt.data.energy=1.5*(1+.05*math.sin(i*2.1+.4))
im=s.render.image_settings;im.media_type='MULTI_LAYER_IMAGE' if hasattr(im,'media_type') else im.media_type;im.file_format='OPEN_EXR_MULTILAYER';im.color_depth='16';im.exr_codec='ZIP'
for i in want:
    dst=f'{O}/{F}-{i:02d}'
    if os.path.exists(dst+'.json'):continue
    pose(i);t0=time.time();lamps=[o for o in bpy.data.objects if o.type=='LIGHT' and o is not lp];bg=s.world.node_tree.nodes['Background'].inputs[1];keep=bg.default_value
    for part in('','-throw'):
        for o in lamps:o.hide_render=part!=''
        fl.hide_render=part!='';lp.hide_render=part=='';bg.default_value=0 if part else keep;s.cycles.samples=max(16,spp//2) if part else spp
        s.render.filepath=dst+'.raw.exr';bpy.ops.render.render(write_still=True);ch={}
        for q in OpenEXR.File(dst+'.raw.exr',separate_channels=True).parts:ch.update({k:x.pixels for k,x in q.channels.items()})
        z={k:np.ascontiguousarray(ch['ViewLayer.Combined.'+k]).astype(np.float16) for k in 'RGB'}
        if not part:z['Z']=np.minimum(ch['ViewLayer.Depth.Z'],6e4).astype(np.float32)
        OpenEXR.File({'compression':OpenEXR.ZIP_COMPRESSION,'type':OpenEXR.scanlineimage},z).write(dst+part+'.part.exr');os.replace(dst+part+'.part.exr',dst+part+'.exr');os.remove(dst+'.raw.exr')
    bg.default_value=keep
    json.dump({'c':corners(sc),'camera':[list(r) for r in c.matrix_world],'lens':c.data.lens,'spp':spp,'look':s.view_settings.look},open(dst+'.json','w'));print('EVE',F,i,round(time.time()-t0),'s',flush=True)
