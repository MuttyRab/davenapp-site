# The candle of evening.py by itself, for the yahrzeit tool: no phone, the Tehillim lying behind it, and dark room to the right of the flame for the answer. python alone.py <spp> <scale> <threads> <desk|port> <folder>
# No screen is in it, so there is no screen to swap: the scene-linear picture (RGB, Z) and the camera are kept.
import sys,os;H0=os.path.dirname(os.path.abspath(__file__));a=sys.argv[1:];sys.argv=['evening']+a[:5]+['0'];src=open(H0+'/evening.py').read().split("im=s.render.image_settings")[0].replace("os.path.abspath(__file__)","H0+'/x'");exec(src)
s.render.resolution_x,s.render.resolution_y=A((2000,1000),(1080,900))
for o in[ph]+list(ph.children_recursive)+[lp]:o.hide_render=True
b.rotation_euler=(0,0,math.radians(A(74,78)));b.location=(A(42,-95)*M,128*M,0)
eye,aim=A((-12,-380,118),(8,-330,112)),A((-9,0,66),(12,0,62))
c.location=[v*M for v in eye];c.rotation_euler=Vector([p-q for p,q in zip(aim,eye)]).to_track_quat('-Z','Y').to_euler();c.data.lens=A(37,54);c.data.dof.focus_distance=(Vector((CX,CY,W+8))-Vector(eye)).length*M;c.data.dof.aperture_fstop=3.2
fl.rotation_euler=(.02,.03,0);im=s.render.image_settings;im.media_type='MULTI_LAYER_IMAGE' if hasattr(im,'media_type') else im.media_type;im.file_format='OPEN_EXR_MULTILAYER';im.color_depth='16';im.exr_codec='ZIP';dst=f'{O}/alone-{F}';t0=time.time()
s.render.filepath=dst+'.raw.exr';bpy.ops.render.render(write_still=True);ch={}
for q in OpenEXR.File(dst+'.raw.exr',separate_channels=True).parts:ch.update({k:x.pixels for k,x in q.channels.items()})
z={k:np.ascontiguousarray(ch['ViewLayer.Combined.'+k]).astype(np.float16) for k in 'RGB'};z['Z']=np.minimum(ch['ViewLayer.Depth.Z'],6e4).astype(np.float32)
OpenEXR.File({'compression':OpenEXR.ZIP_COMPRESSION,'type':OpenEXR.scanlineimage},z).write(dst+'.exr');os.remove(dst+'.raw.exr');json.dump({'camera':[list(r) for r in c.matrix_world],'lens':c.data.lens,'spp':spp,'look':s.view_settings.look},open(dst+'.json','w'));print('ALONE',F,round(time.time()-t0),'s',flush=True)
