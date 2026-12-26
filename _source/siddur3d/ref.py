# one picture with the app's pages printed in the scene itself, as the measure for page.py: python ref.py <samples> 100 <threads> <desk|port> <out> <picture> ; REF=<textures>:<now>:<next> (names as in film.py)
import os,sys
H=os.path.dirname(os.path.abspath(__file__));me=H+'/open.py';src=open(me).read()
A="now=[]\ndef bookat("
assert src.count(A)==1
src=src.replace(A,'''TX,N0,N1=os.environ['REF'].split(':')
def printed(k):
    m=paper.copy();t=m.node_tree;b=t.nodes['Principled BSDF'];inp=b.inputs['Base Color'];src_=inp.links[0].from_socket if inp.links else None;uv=t.nodes.new('ShaderNodeUVMap')
    def im(name,flip):
        i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(f'{TX}/{name}.png');i.image.colorspace_settings.name='sRGB';i.extension='EXTEND';mp=t.nodes.new('ShaderNodeMapping')
        if flip:mp.inputs['Scale'].default_value=(-1,1,1);mp.inputs['Location'].default_value=(1,0,0)
        t.links.new(uv.outputs[0],mp.inputs[0]);t.links.new(mp.outputs[0],i.inputs[0]);return i.outputs[0]
    def mix(kind,f,x,y):
        n=t.nodes.new('ShaderNodeMix');n.data_type='RGBA';n.blend_type=kind;n.clamp_result=False;n.inputs[0].default_value=1
        if f is not None:t.links.new(f,n.inputs[0])
        if x is None:n.inputs[6].default_value=inp.default_value
        else:t.links.new(x,n.inputs[6])
        t.links.new(y,n.inputs[7]);return n.outputs[2]
    if k<3:ink=im({1:N1+'-l',2:N0+'-r'}[k],False)
    else:g=t.nodes.new('ShaderNodeNewGeometry');ink=mix('MIX',g.outputs['Backfacing'],im(N0+'-l',False),im(N1+'-r',True))
    t.links.new(mix('MULTIPLY',None,src_,ink),inp);return m
PR={k:printed(k) for k in(1,2,3)}
'''+A)
for a,k in(("'left',paper,1",1),("'right',paper,2",2),("'leaf',paper,3",3)):
    assert src.count(a)==1;src=src.replace(a,a.replace('paper',f'PR[{k}]'))
__file__=me;sys.argv[0]=me;exec(compile(src,me,'exec'))
