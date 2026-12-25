# The screen kept apart from its scene (../RENDERING.md). Two renders of one moment: the picture with the app's page on the glass, as always; and one with the glass dark, while a plain white
# screen that the camera does not see lights everything else, counted apart from all other light (Cycles light groups). Out of the second come, scene-linear, half float, lossless, in one .exr:
#   base      everything but the light of the screen: the dark glass with its glare and reflections                                         (denoised)
#   spill0-3  what a white screen throws on other things, in four bands from its top to its foot (BANDS), so a mirror of it can follow the page   (denoised)
#   gain      how much of the screen the eye gets: coverage, soft edges, whatever stands before it               (only its own part of the picture)
#   uv        the exact place on the screen, u right, v down, 32 bit, through the middle of the lens             (only its own part of the picture)
#   z, m0, m1 the distance, and the mask of every object (Cryptomatte, 32 bit; its names stand in the heading)
# picture = base + strength x gain x page(uv) + the sum over the bands of spill x (the page's mean light in that band)          (swap.py)
import bpy,bmesh,os,numpy as np,OpenEXR
from glass import crop,place,cover,BANDS
import cv2
def setup(s,screen,OUT,S):
    v=s.view_layers[0];m=screen.data.materials[0];n=m.node_tree.nodes;strong=n['Principled BSDF'].inputs['Emission Strength'];full=strong.default_value
    a=n.new('ShaderNodeOutputAOV');a.aov_name='gain';a.inputs['Value'].default_value=1;x=v.aovs.add();x.name='gain';x.type='VALUE'
    w=bpy.data.materials.new('white');w.use_nodes=True;q=w.node_tree;q.nodes.clear();e=q.nodes.new('ShaderNodeEmission');e.inputs['Strength'].default_value=full;q.links.new(e.outputs[0],q.nodes.new('ShaderNodeOutputMaterial').inputs['Surface'])
    ys=[p.co.y for p in screen.data.vertices];top,foot=max(ys),min(ys);bands=[]
    for i in range(4):
        o=screen.copy();o.data=screen.data.copy();o.name=f'light-{i}';s.collection.objects.link(o);o.data.materials.clear();o.data.materials.append(w);g=bmesh.new();g.from_mesh(o.data)
        for y,k in((top+(foot-top)*BANDS[i],1),(top+(foot-top)*BANDS[i+1],-1)):
            if foot+1e-6<y<top-1e-6:bmesh.ops.bisect_plane(g,geom=g.verts[:]+g.edges[:]+g.faces[:],plane_co=(0,y,0),plane_no=(0,k,0),clear_outer=True)
        for p in g.verts:p.co.z+=2e-5                                                        # two thousandths of a millimetre: before the glass, behind the island
        g.to_mesh(o.data);g.free();o.visible_camera=False;o.visible_shadow=False;bands.append(o)
    for k in['rest']+[f'b{i}' for i in range(4)]:v.lightgroups.add(name=k)
    for o in s.objects:
        if o.type in('MESH','LIGHT','CURVE','FONT'):o.lightgroup='rest'
    for i,o in enumerate(bands):o.lightgroup=f'b{i}';o.hide_render=True
    s.world.lightgroup='rest';t=bpy.data.node_groups.new('layers','CompositorNodeTree');r=t.nodes.new('CompositorNodeRLayers');R=lambda k:next(o for o in r.outputs if o.name==k);ready=[]
    def look(apart):
        strong.default_value=0 if apart else full
        for o in bands:o.hide_render=not apart
        v.use_pass_z=v.use_pass_cryptomatte_object=v.cycles.denoising_store_passes=apart;s.compositing_node_group=t if apart else None;s.render.use_compositing=apart
    def build():
        f=t.nodes.new('CompositorNodeOutputFile');f.format.media_type='MULTI_LAYER_IMAGE';f.format.file_format='OPEN_EXR_MULTILAYER';f.format.color_depth='16';f.format.exr_codec='ZIP';ready.append(f)
        def den(x):
            d=t.nodes.new('CompositorNodeDenoise');t.links.new(x,d.inputs['Image']);t.links.new(R('Denoising Normal'),d.inputs['Normal']);t.links.new(R('Denoising Albedo'),d.inputs['Albedo']);return d.outputs[0]
        for k,x,y in[('base',den(R('Combined_rest')),'RGBA')]+[(f'spill{i}',den(R(f'Combined_b{i}')),'RGBA') for i in range(4)]+[('gain',R('gain'),'FLOAT'),('m0',R('CryptoObject00'),'RGBA'),('m1',R('CryptoObject01'),'RGBA'),('z',R('Depth'),'FLOAT')]:
            f.file_output_items.new(y,k);t.links.new(x,f.inputs[k])
    def layers(path,j):
        look(True)
        if not ready:build()
        p=OUT(path+'.exr',S);d,k=os.path.split(p);ready[0].directory=d+'/';ready[0].file_name=k[:-4]+'.part';bpy.ops.render.render(write_still=False);look(False)
        g=[x for x in os.listdir(d) if x.startswith(k[:-4]+'.part')];assert len(g)==1,g
        D={c:q.pixels for f in OpenEXR.File(f'{d}/{g[0]}',separate_channels=True).parts for c,q in f.channels.items()};os.remove(f'{d}/{g[0]}')
        h,wd=D['z.V'].shape;x0,y0,x1,y1=crop(j,wd,h);G=D['gain.V'].astype(np.float32);assert G.sum()-G[y0:y1,x0:x1].sum()<=1e-3*max(1,G.sum()),'the screen reaches beyond its frame';U,V=place(j,wd,h);P=[]
        # if nothing stands before the screen, its edge is taken from the camera's own numbers, without a trace of noise; if something does, as it was rendered
        E=cover(j,wd,h);j['clear']=bool(np.abs(cv2.blur(G[y0:y1,x0:x1]-E,(9,9))).max()<.06)
        if j['clear']:G[y0:y1,x0:x1]=E
        def part(name,ch,at=(0,0)):
            a=next(iter(ch.values()));P.append(OpenEXR.Part({'compression':OpenEXR.ZIP_COMPRESSION,'type':OpenEXR.scanlineimage,'name':name,'dataWindow':(np.array(at,np.int32),np.array([at[0]+a.shape[1]-1,at[1]+a.shape[0]-1],np.int32)),'displayWindow':(np.array([0,0],np.int32),np.array([wd-1,h-1],np.int32))},{c:OpenEXR.Channel(np.ascontiguousarray(q)) for c,q in ch.items()},name))
        for k in['base']+[f'spill{i}' for i in range(4)]:part(k,{c:D[f'{k}.{c}'].astype(np.float16) for c in 'RGB'})
        c=np.s_[y0:y1,x0:x1];part('gain',{'Y':G[c].astype(np.float16)},(x0,y0));part('uv',{'U':U[c].astype(np.float32),'V':V[c].astype(np.float32)},(x0,y0));part('z',{'Z':np.minimum(D['z.V'],6e4).astype(np.float16)})
        for k in('m0','m1'):part(k,{q.upper():D[f'{k}.{q}'].astype(np.float32) for q in 'rgba'})
        OpenEXR.File(P).write(p+'.new');os.replace(p+'.new',p)
    look(False);return look,layers
