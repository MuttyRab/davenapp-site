# one Friday in one room. usage: day.py <desk|port> <pass> <spp> <scale%> ; pass = fill | candles | s<index>/<count>[,..]
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from room import *
fmt,passes,spp,scale=sys.argv[1],sys.argv[2].split(','),int(sys.argv[3]),int(sys.argv[4]);th=int(sys.argv[5]) if len(sys.argv)>5 else 4
D=fmt=='desk'
W,H=(1600,900) if D else (900,1350)
s=reset(spp=spp,w=W,h=H,threads=th);s.render.resolution_percentage=scale
s.view_settings.view_transform='Raw'
if D:
    ph=(64,-52);sticks=((-20,62,.80),(150,72,.80));yaw=-13
    p,sc,tops=scene('ivory',ph,yaw,sticks);c=cam((30,-700,122),(30,0,90),62,sx=-.092,sy=.012)
    tgt=lambda u:(74+44*u,40,92);gw,gh=(lambda u:205-45*u),290
else:
    ph=(0,-52);sticks=((-50,66,.80),(52,76,.80));yaw=-9
    p,sc,tops=scene('ivory',ph,yaw,sticks);c=cam((0,-760,120),(0,0,100),98,sy=.028)
    tgt=lambda u:(0+16*u,40,84);gw,gh=(lambda u:170),240
# the screen itself is drawn by the browser; here it is dark glass, so reflections stay real
json.dump({'c':corners(sc),'tops':[]},open(OUT(S+f'exr/{fmt}.json',S),'w'))
from bpy_extras.object_utils import world_to_camera_view as w2c
fl=[]
for x,y,z in tops:
    v=w2c(s,s.camera,Vector((x*M,y*M,(z+14)*M)));fl.append([v.x,1-v.y])
json.dump({'c':corners(sc),'flames':fl},open(OUT(S+f'exr/{fmt}.json',S),'w'))
F2=[]
for x,y,z in tops:
    a,b=w2c(s,s.camera,Vector((x*M,y*M,(z+1)*M))),w2c(s,s.camera,Vector((x*M,y*M,(z+26)*M)));F2.append([round(a.x,5),round(1-a.y,5),round(b.y-a.y,5)])
json.dump({'f':F2},open(OUT(S+f'exr/fl-{fmt}.json',S),'w'))
if passes==['none']:sys.exit()
import time
for q in passes:
    ex=[];t0=time.time()
    if q=='fill':
        world((1,1,1),1)
        # the room's own light comes mostly from the window side and from above
        ex.append(light('AREA','sky',22,(1,1,1),(-420,-520,420),size=320,look=(60,0,80)))
        bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value=.16
    elif q in('candles','glow'):
        world((0,0,0),0)
        for x,y,z in tops:
            f=flamemesh(z+1.5,23,4.0,9);f.location.x=x*M;f.location.y=y*M;f.visible_camera=q=='candles';ex.append(f)
            ex.append(light('POINT','c',1.0,(1,1,1),(x,y,z+13),size=4.5))
    else:
        i,n=map(int,q[1:].split('/'));u=i/(n-1);world((0,0,0),0)
        az=-58+106*u;el=15+20*math.sin(math.pi*min(1,u*1.02))-9*u
        g,su=gobo(az,el,tgt(u),gw(u),gh,(1,1));su.data.energy=10;ex+=[g,su]
    render(S+f'exr/{fmt}-{q.replace("/","of")}.exr',True)
    print('DONE',q,round(time.time()-t0,1),flush=True)
    for o in ex:bpy.data.objects.remove(o,do_unlink=True)
