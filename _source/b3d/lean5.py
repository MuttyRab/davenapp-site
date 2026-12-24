# the iPhone guide's still life with the morning going over it. lean5.py <desk|port> <samples> <scale> <threads> <every nth> : one picture of the room without sun, and one of the sun alone for each step
import sys,os,json;sys.path.insert(0,'/tmp/claude-0/s/286183541315/scratchpad/b3d')
from things import *
fmt,spp,scale,th,step=sys.argv[1],*map(int,sys.argv[2:6]);D=fmt=='desk';N=49
s=reset(spp=spp,w=1600 if D else 880,h=900 if D else 1100,threads=th);s.render.resolution_percentage=scale;s.view_settings.view_transform='Raw';s.cycles.sample_clamp_indirect=4
def room(wall='#a98f69',wall2='#8f7650',led='#6f5638',led2='#55402a',wy=150,rough=.34):
    w=mat('wall',hexl(wall),.92);noise_bump(w,14,.35,.02,hexl(wall2),1.1,12)
    l=mat('ledge',hexl(led),rough);noise_bump(l,34,.10,.003,hexl(led2),2.2,12)
    bpy.ops.mesh.primitive_plane_add(size=80,location=(0,wy*M,0),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(w)
    box('ledge',-3000,3000,-420,wy+5,-90,0,l,3)
def sun(az,el,t,w,h,e,col,bars=(1,3)):
    g,su=gobo(az,el,t,w,h,bars,800);su.data.energy=e;su.data.color=col
def stand(x,y,yaw=-13,lean=8):
    p,sc=iphone(None);a=math.radians(lean);p.rotation_euler=(math.pi/2-a,0,math.radians(yaw));p.location=(x*M,y*M,(74.8*math.cos(a)+4*math.sin(a)+.2)*M);return sc
def lie(x,y,yaw,z=5.8,**k):
    p,sc=iphone(None);p.rotation_euler=(0,0,math.radians(yaw));p.location=(x*M,y*M,z*M);return sc
room('#b9a27c','#9f8761','#775d3e','#5c462d');G,Pg=gilt(),pages()
X=0
for i,(t,T,h,d,cc,yw) in enumerate((('מחזור',46,230,160,'#3a0c11',4),('תהלים',36,214,150,'#14223f',-5),('סידור',44,224,156,'#0a2a1a',2))):
    b=book(t,T,h,d,leather('L'+str(i),cc),G,Pg);z=sum((46,36,44)[:i]);b.rotation_euler=(0,math.radians(90),0);b.location=(0,0,0);e=bpy.data.objects.new('e',None);bpy.context.collection.objects.link(e);b.parent=e;e.location=(-112*M,30*M,(z+(46,36,44)[i]/2+i*1.2)*M);e.rotation_euler=(0,0,math.radians(yw))
a=math.radians(20);p,SC=iphone(None);p.rotation_euler=(math.pi/2-a,0,math.radians(-10));p.location=((16 if D else 14)*M,-56*M,(74.8*math.cos(a)+4*math.sin(a)+.2)*M)
c=cam((20,-640,120),(0,0,80),66,sx=-.235,sy=-.005) if D else cam((8,-680,130),(-14,0,84),82,sy=.10)

O=S+'lean/';os.makedirs(O,exist_ok=True);bpy.context.view_layer.update();json.dump(dict(c=corners(SC)),open(O+fmt+'.json','w'))
keep=set(bpy.data.objects)
def go(out,f):
    if os.path.exists(out):return
    f();render(out+'.part.exr',True)
    for o in set(bpy.data.objects)-keep:bpy.data.objects.remove(o,do_unlink=True)
    os.rename(out+'.part.exr',out);print('done',out.split('/')[-1],flush=True)
def fill():world((.80,.86,1),.22);light('AREA','soft',8,(1,.9,.75),(200,-500,300),size=260,look=(0,0,70))
def ray(u):
    world((0,0,0),0);sun(-76+38*u,17+19*u,(10,120,96),300,330,9,(1,1,1))
go(O+fmt+'-fill.exr',fill)
for i in sorted(range(0,N,step)):go(O+f'{fmt}-{i:02d}.exr',lambda:ray(i/(N-1)))
