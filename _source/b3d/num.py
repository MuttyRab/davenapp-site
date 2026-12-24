# every day of the Hebrew month as solid gold letters
import sys;sys.path.insert(0,'/tmp/claude-0/s/286183541315/scratchpad/b3d')
from room import *
spp,scale,th=map(int,sys.argv[1:4]);days=[int(x) for x in sys.argv[4].split(',')]
U=['','א','ב','ג','ד','ה','ו','ז','ח','ט'];T=['','י','כ','ל']
def he(n):
    l='טו' if n==15 else 'טז' if n==16 else T[n//10]+U[n%10]
    return l+'׳' if len(l)==1 else l[0]+'״'+l[1]
s=reset(spp=spp,w=1000,h=800,threads=th);s.render.resolution_percentage=scale;s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA';s.view_settings.look='AgX - Medium High Contrast'
g=mat('gold',hexl('#e6b45c'),.30,1.0);noise_bump(g,26,.05,.004)
f=bpy.data.fonts.load(S+'frank500.ttf')
world((.75,.62,.46),.34)
light('AREA','key',90,(1,.86,.64),(-330,-260,330),size=120,look=(0,0,0))
light('AREA','strip',60,(1,.93,.80),(260,-300,120),size=30,size_y=420,look=(0,0,0))
light('AREA','top',50,(1,.80,.50),(0,-20,420),size=420,size_y=60,look=(0,0,0))
light('AREA','card',150,(1,.90,.70),(-560,-900,260),size=330,size_y=330,look=(0,0,0))
light('AREA','card2',40,(1,.70,.36),(120,-1250,-420),size=520,size_y=160,look=(0,0,0))
light('AREA','low',26,(1,.52,.20),(-200,-160,-260),size=200,look=(0,0,0))
c=cam((60,-1100,70),(0,0,0),62)
for n in days:
    d=bpy.data.curves.new('t','FONT');d.body=he(n)[::-1];d.font=f;d.size=3.2;d.extrude=.22;d.bevel_depth=.022;d.bevel_resolution=4;d.resolution_u=16;d.align_x='CENTER'
    o=bpy.data.objects.new('t',d);bpy.context.collection.objects.link(o);d.materials.append(g);o.rotation_euler=(math.pi/2,0,math.radians(-9));bpy.context.view_layer.update()
    bb=[o.matrix_world@Vector(b) for b in o.bound_box];z0,z1=min(b.z for b in bb),max(b.z for b in bb);x0,x1=min(b.x for b in bb),max(b.x for b in bb)
    k=min(3.6/(z1-z0) if n//10==3 or 'ל' in he(n) else 2.9/(z1-z0) ,5.0/(x1-x0));k=min(k,1.85);o.scale=(k,k,k);bpy.context.view_layer.update()
    bb=[o.matrix_world@Vector(b) for b in o.bound_box];o.location.z-=(min(b.z for b in bb)+max(b.z for b in bb))/2;o.location.x-=(min(b.x for b in bb)+max(b.x for b in bb))/2
    render(S+f'num/{n}.png');bpy.data.objects.remove(o,do_unlink=True);print('NUM',n,flush=True)
