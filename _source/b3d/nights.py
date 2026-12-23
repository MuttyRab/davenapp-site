# the menorah on each of the eight nights: nights.py <desk|port> <samples> <scale> <threads> <frames a:b:step> . 8 frames a night: the new candle comes down into its cup from the right, then takes light from the shamash's side
# eight lights and a shamash on a silver bench, seen from one end so the row recedes. Two passes, graded with the closing scene.
import sys,os;sys.path.insert(0,'/tmp/claude-0/s/286183541315/scratchpad/b3d')
from room import *
fmt,spp,scale,th=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);D=fmt=='desk'
s=reset(spp=spp,w=1920 if D else 1000,h=1080 if D else 1250,threads=th);s.render.resolution_percentage=scale;s.view_settings.view_transform='Raw'
w,l=stone('ivory');bpy.ops.mesh.primitive_plane_add(size=60,location=(0,130*M,0),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(w)
box('ledge',-2000,2000,-300,132,-90,0,l,3)
sil=mat('silver',(.93,.90,.84),.13,1.0);wax=mat('wax',(.93,.88,.76),.45,0,Subsurface_Weight=.6,Subsurface_Radius=(1.0,.55,.3),Subsurface_Scale=.05)
R=bpy.data.objects.new('row',None);bpy.context.collection.objects.link(R);g=23;tops=[];CAN=[]
def put(o,x,z):
    o.parent=R;o.location=(x*M,0,z*M)
b=slab('base',9*g+4,34,5,16,2,sil,10,24);put(b,0,2.6)
b2=slab('step',9*g-10,24,5,11,2,sil,10,24);put(b2,0,7.4)
for i in range(9):
    sh=i==4;x=(i-4)*g;h=62 if sh else 36
    P=[(.01,0),(8.4,0),(8.6,1.6),(6.6,3.2),(4.0,5),(3.1,h*.22),(3.3,h*.28),(5.6,h*.34),(6.2,h*.40),(5.2,h*.47),(3.0,h*.55),(2.6,h*.68),(3.4,h*.76),(7.6,h-5),(8.8,h-1.6),(8.7,h),(6.6,h-.6),(5.6,h-5),(.01,h-6)]
    put(lathe('cup',smooth_prof(P,7),sil,56),x,9.8)
    z=9.8+h-6;L=40
    c1=lathe('c',[(4.5,0),(4.4,L*.5),(4.2,L-1),(3.4,L),(1.5,L-1),(.01,L-1.4)],wax,36,60);put(c1,x,z)
    c2=lathe('w',[(.01,0),(.5,0),(.45,5),(.01,5.4)],mat('wick',(.02,.015,.01),.9),8);put(c2,x,z+L-1.6);CAN.append((c1,c2,x,z,z+L-1.6))
    tops.append((x,z+L))
X=70 if D else -6;yaw=math.radians(-27 if D else -34);R.location=(X*M,-10*M,0);R.rotation_euler=(0,0,yaw)
c=cam((X+(-30 if D else -10),-560,104 if D else 112),(X,0,60 if D else 58),59 if D else 74,sx=-.155 if D else 0,sy=.035 if D else .10)
P=lambda x:((X+x*math.cos(yaw)),(-10+x*math.sin(yaw)))
from bpy_extras.object_utils import world_to_camera_view as w2c
bpy.context.view_layer.update();FL=[]
for x,z in tops:
    px,py=P(x);a=w2c(s,s.camera,Vector((px*M,py*M,(z+1)*M)));b=w2c(s,s.camera,Vector((px*M,py*M,(z+22)*M)));FL.append([round(a.x,5),round(1-a.y,5),round(b.y-a.y,5)])
O=S+'nights/';os.makedirs(O,exist_ok=True);json.dump({'f':FL},open(O+fmt+'.json','w'))
ORDER=[8,7,6,5,3,2,1,0]                                  # the first night stands at the right, each new one to its left
ez=lambda v:(lambda t:t*t*(3-2*t))(min(1,max(0,v)))
a0,a1,st=map(int,sys.argv[5].split(':'))
for q in range(a0,a1,st):
    n,k=divmod(q,8)                                       # night n (0-7), step k: 0-3 the candle comes down, 4 it stands, 5-7 its light grows
    down=1-ez((k+1)/4) if k<4 else 0;lit=ez((k-3.6)/2.6) if k>3 else 0
    for name in('fill','glow'):
        out=O+f'{fmt}-{q:02d}-{name}.exr'
        if os.path.exists(out):continue
        for i,(c1,c2,x,z,zw) in enumerate(CAN):
            r=ORDER.index(i) if i!=4 else -1;here=r<=n;lift=down*70 if r==n else 0
            for o,zz in((c1,z),(c2,zw)):o.hide_render=not here;o.location=(x*M,0,(zz+lift)*M)
        bpy.context.view_layer.update();ex=[]
        if name=='fill':
            world((1,1,1),.16);ex.append(light('AREA','sky',22,(1,1,1),(-420,-520,420),size=320,look=(X,0,80)))
        else:
            world((0,0,0),0)
            for i,(x,z) in enumerate(tops):
                r=ORDER.index(i) if i!=4 else -1;v=1 if r<n else lit if r==n else 0
                if v<=0:continue
                px,py=P(x);f=flamemesh(z+1.2,21*(.4+.6*v),3.7*(.5+.5*v),9);f.location.x=px*M;f.location.y=py*M;f.visible_camera=False;ex.append(f);ex.append(light('POINT','c',.34*v,(1,1,1),(px,py,z+12),size=4))
        render(out+'.part.exr',True)
        for o in ex:bpy.data.objects.remove(o,do_unlink=True)
        os.rename(out+'.part.exr',out);print('done',fmt,q,name,flush=True)
