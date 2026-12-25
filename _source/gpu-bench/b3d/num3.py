# every day of the Hebrew month as gilt letters fixed to the wall of the same room, in the window's light
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from things import *
RAILS=(1,3) if os.environ.get('DAVEN_RAILS')=='1' else (1,1)
spp,scale,th=map(int,sys.argv[1:4]);days=[int(x) for x in sys.argv[4].split(',')]
s=reset(spp=spp,w=1000,h=800,threads=th);s.render.resolution_percentage=scale;s.view_settings.look='AgX - Medium High Contrast'
w=mat('wall',hexl('#54422d'),.92);noise_bump(w,14,.35,.02,hexl('#413221'),1.1,12);l=mat('ledge',hexl('#33261a'),.30);noise_bump(l,34,.08,.003,hexl('#281d13'),2.2,12)
import things;_he=things.he
things.he=lambda n:(lambda q:q[0]+'\u00a0'+q[1] if len(q)==2 else q[0])([c for c in _he(n) if c not in '״"׳\''])
bpy.ops.mesh.primitive_plane_add(size=80,location=(0,130*M,0),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(w)
g=antique();g.node_tree.nodes['Principled BSDF'];world((.95,.82,.66),.22);gb,su=gobo(-46,30,(0,130,66),250,290,RAILS,800);su.data.energy=17;su.data.color=(1,.78,.50)
windowcard((-420,-560,300),(0,0,60),420,560,4.5,(1,.90,.70));light('AREA','rim',9,(1,.80,.54),(260,-60,170),size=16,size_y=240,look=(0,100,60));light('AREA','soft',9,(1,.84,.62),(-60,-560,300),size=200,look=(0,120,60))
c=cam((44,-640,74),(0,120,66),92)
for n in days:
    q=letters(n,116,g,13,196);e=next(o for o in q.children if g.name in [m.name for m in o.data.materials]);e.parent=None;e.location=(0,0,0)
    for o in list(q.children)+[q]:bpy.data.objects.remove(o,do_unlink=True)
    xs=sorted(v.co.x/M for v in e.data.vertices);zs=[v.co.z/M for v in e.data.vertices];top=max(zs);kids=[]
    gap=max(((b-a,a,b) for a,b in zip(xs,xs[1:])),default=(0,0,0))
    if len(things.he(n))>1:
        # the two strokes between the letters: slim, straight, level with the tops
        mid=(gap[1]+gap[2])/2;t=[v.co.z/M for v in e.data.vertices if v.co.x/M>gap[1]+1];lv=min(top,max(t),max(v.co.z/M for v in e.data.vertices if v.co.x/M<gap[2]-1))
        for sx in(-1,1):
            V=[((sx*5.2+a)*M,y*M,z*M) for y in(-5,5) for a,z in((-1.6,0),(4.2,0),(-1.4,-24),(-4.4,-24))]
            k=obj('mark',V,[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],g);b=k.modifiers.new('b','BEVEL');b.width=1.2*M;b.segments=4;k.location=(mid*M,0,(lv-4)*M);k.parent=e;kids.append(k)
    e.location=(0,(130-8.5)*M,(66-(max(zs)+min(zs))/2)*M)
    render(S+f'num3/{n}.png')
    for o in kids+[e]:bpy.data.objects.remove(o,do_unlink=True)
    print('NUM',n,flush=True)
