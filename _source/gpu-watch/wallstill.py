# One honed slab of the Watch's stone in the same afternoon, olive leaves between it and the sun: the ground the prices stand on. No device, no writing in it. Kept as a lossless picture beside the packed one.
# usage: wallstill.py <spp> <scale%> <threads> <desk|port> <out.png>
import sys,os,math;H=os.path.dirname(os.path.abspath(__file__));spp,scale,th,form,out=sys.argv[1:6]
P=H+'/film.py';sys.argv=[P,spp,scale,th,'61','60','wall',form];exec(compile(open(P).read().split("\nPRINT=os.environ")[0].replace('__file__',repr(P)),P,'exec'))
for o in [p]+list(p.children_recursive):o.hide_render=True
for o in list(s.objects):
    if o.name.startswith(('ashlar','core','sill')):o.hide_render=True
sl=surf('slab',.32,.8*M,.6,1.5)
def face(a,b):
    x=(a-.5)*900;z_=-140+b*720;u=x/620+.31;v=z_/620+.22;return np.stack([x,WY-bil(wall,u,v)*.10,z_],-1),np.stack([u,1-v],-1)
grid('slab',900,720,face,sl)
s.render.resolution_x,s.render.resolution_y=(2000,1300) if D else (1000,2400)
c.location=Vector((A(-60,-40),-520,A(170,205)))*M;c.rotation_euler=(math.radians(90),0,0);c.data.shift_x=c.data.shift_y=0;c.data.lens=A(58,62);c.data.dof.use_dof=False
az=math.radians(-47);el=math.radians(38);d_=Vector((math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)));sun.rotation_euler=d_.to_track_quat('Z','Y').to_euler();sun.data.energy=4.4;sun.data.angle=math.radians(1.5);wb.default_value=.30;sk.data.energy=52
# LEAF=0 renders the same slab without the branch: the page mixes the two, so that the shade can be fainter where words stand (put it together with wallmix.py)
for o in s.objects:
    if o.name.startswith('leaf'):
        o.location.x+=A(300,210)*M;o.location.z+=A(70,150)*M;o.hide_render=os.environ.get('LEAF')=='0'
bpy.context.view_layer.update();render(out);print('done',out)
