#!/usr/bin/env python3
# The whole scene as numbers: every object, mesh, material, light, camera and render setting, and where everything stands in chosen pictures.
# A picture gate cannot see a small difference in something that is only reflected; this can. Runs before anything is rendered.
#   scene.py <a.json> <b.json>     says every difference, and fails on the first of them
import json,sys,hashlib
SKIP={'device','denoising_use_gpu','threads','rna_type','name','session_uid','users','tag'}                              # which processor, and nothing else
def simple(v):
    if isinstance(v,(bool,int,str)):return v
    if isinstance(v,float):return v
    try:return [float(x) for x in v]
    except TypeError:return None
def props(x):
    o={}
    for p in x.bl_rna.properties:
        if p.identifier in SKIP or p.type in('POINTER','COLLECTION'):continue
        v=simple(getattr(x,p.identifier))
        if v is not None and not (isinstance(v,str) and '/' in v):o[p.identifier]=v
    return o
def tree(t):
    return {'nodes':{n.name:{'kind':n.bl_idname,'in':{f'{i} {k.name}':simple(k.default_value) for i,k in enumerate(n.inputs) if hasattr(k,'default_value')},'set':{k:v for k,v in props(n).items() if not k.startswith(('location','width','height','select','dimensions','color','show_','use_custom','hide','bl_','warning'))},**({'image':hashlib.sha256(open(__import__('bpy').path.abspath(n.image.filepath),'rb').read()).hexdigest(),'space':n.image.colorspace_settings.name} if getattr(n,'image',None) else {})} for n in t.nodes},'links':sorted(f'{l.from_node.name}.{l.from_socket.name}>{l.to_node.name}.{l.to_socket.name}' for l in t.links)}
def still(s):
    import bpy,numpy as np
    from mathutils import Matrix
    o={'blender':bpy.app.version_string,'cycles':props(s.cycles),'layer':props(s.view_layers[0].cycles),'size':[s.render.resolution_x,s.render.resolution_y,s.render.filter_size if hasattr(s.render,'filter_size') else 0],'view':props(s.view_settings),'world':tree(s.world.node_tree),'materials':{m.name:tree(m.node_tree) for m in bpy.data.materials if m.use_nodes and m.users},'objects':{}}
    for b in s.objects:
        q={'type':b.type,'parent':b.parent.name if b.parent else '','seen':[b.hide_render,b.visible_camera,b.visible_diffuse,b.visible_glossy,b.visible_transmission,b.visible_shadow],'mods':[props(m) for m in b.modifiers]}
        if b.type=='MESH':
            d=b.data;v=np.empty(len(d.vertices)*3,'f4');d.vertices.foreach_get('co',v);v=v.reshape(-1,3).astype('f8');f=np.empty(len(d.polygons),bool);d.polygons.foreach_get('use_smooth',f);q['mesh']=[len(d.vertices),len(d.polygons),int(f.sum()),*v.min(0),*v.max(0),*v.mean(0),*v.std(0)];q['mats']=[m.name if m else '' for m in d.materials]
            if d.uv_layers.active:u=np.empty(len(d.loops)*2,'f4');d.uv_layers.active.data.foreach_get('uv',u);u=u.reshape(-1,2).astype('f8');q['uv']=[*u.mean(0),*u.std(0)]
        elif b.data is not None:q['data']=props(b.data);q['dof']=props(b.data.dof) if b.type=='CAMERA' else 0
        o['objects'][b.name]=q
    return o
def stands(s):
    return {'place':{b.name:[round(float(v),7) for r in b.matrix_world for v in r] for b in s.objects},'light':{b.name:b.data.energy for b in s.objects if b.type=='LIGHT'},'world':[simple(n.inputs[1].default_value) for n in s.world.node_tree.nodes if n.bl_idname=='ShaderNodeBackground']}
def differ(a,b,p=''):
    if isinstance(a,dict) and isinstance(b,dict):
        for k in sorted(set(a)|set(b)):
            if k not in a or k not in b:yield f'{p}/{k}: only in the {"second" if k not in a else "first"}'
            else:yield from differ(a[k],b[k],p+'/'+k)
    elif isinstance(a,list) and isinstance(b,list):
        if len(a)!=len(b):yield f'{p}: {len(a)} and {len(b)} long'
        else:
            for i,(x,y) in enumerate(zip(a,b)):yield from differ(x,y,f'{p}[{i}]')
    elif isinstance(a,(int,float)) and isinstance(b,(int,float)) and not isinstance(a,bool):
        if abs(a-b)>2e-5*max(1,abs(a),abs(b)):yield f'{p}: {a} and {b}'                       # the last digits may differ from one processor to the next
    elif a!=b:yield f'{p}: {str(a)[:80]} and {str(b)[:80]}'
if __name__=='__main__':
    a,b=(json.load(open(f)) for f in sys.argv[1:3]);d=list(differ(a,b));print('\n'.join(d[:40]));n=len(a['still']['objects']);print(f'SCENE NOT THE SAME: {len(d)} differences' if d else f'SCENE THE SAME: {n} objects, {len(a["still"]["materials"])} materials, {len(a["at"])} pictures');sys.exit(bool(d) or not n)
