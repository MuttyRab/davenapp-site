# the phone goes dark in the next room, and the watch turns to you and lights
import sys;sys.path.insert(0,'/tmp/claude-0/s/286183541315/scratchpad/b3d')
from watch import *
spp,scale,th,N=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);only=[int(a) for a in sys.argv[5].split(',')]
s=reset(spp=spp,w=1600,h=900,threads=th);s.render.resolution_percentage=scale;s.view_settings.look='AgX - Medium High Contrast'
w=mat('wall',hexl('#6a5236'),.9);noise_bump(w,14,.35,.02,hexl('#4a3822'),1.1,12);l=mat('ledge',hexl('#1c140d'),.16);noise_bump(l,40,.05,.002,hexl('#2a1e13'),2.4,12)
wd=mat('trim',hexl('#2a190e'),.4);w2=mat('wall2',hexl('#a07c4c'),.92);noise_bump(w2,14,.3,.02,hexl('#80623a'),1.1,12)
box('ledge',-2000,2000,-400,192,-90,0,l,3)
Y=760;x0,x1=-218,-72
box('wl',-4000,x0,Y,Y+60,-900,1500,w,2);box('wr',x1,4000,Y,Y+60,-900,1500,w,2)
box('tl',x0-15,x0,Y-7,Y+64,-900,1500,wd,2);box('tr',x1,x1+15,Y-7,Y+64,-900,1500,wd,2)
box('far',-4000,4000,1900,1920,-900,1800,w2,1);box('side',-700,500,1250,1560,-200,-118,mat('table',hexl('#4a2e18'),.35),3)
ph,psc=iphone(S+'cap3/tue.png',1.0);ph.rotation_euler=(math.radians(82),0,math.radians(6));ph.location=(-262*M,1330*M,(-118+75)*M)
pm=[m for m in bpy.data.materials if m.use_nodes and any(n.type=='TEX_IMAGE' and 'tue' in n.image.filepath for n in m.node_tree.nodes)][0].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
light('AREA','lamp',330,(1,.80,.58),(-420,1330,420),size=160,look=(-300,1850,60));light('AREA','lamp2',80,(1,.82,.60),(-60,1100,300),size=100,look=(-200,1330,0))
p,sc=watch(S+'v/watch-siddur.png','#cfa35c','#1d1913');p.rotation_euler=(math.radians(80),0,math.radians(10));p.location=(0,0,33.6*M);ground(p)
wm=[m for m in bpy.data.materials if m.use_nodes and any(n.type=='TEX_IMAGE' and 'watch-siddur' in n.image.filepath for n in m.node_tree.nodes)][0].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
world((.80,.70,.55),.17)
wc=windowcard((-240,-640,260),(0,0,34),260,340,1.3,(1,.90,.74))
light('AREA','rim',26,(1,.74,.44),(150,110,120),size=26,size_y=170,look=(0,0,30));light('AREA','rimL',17,(1,.86,.66),(-118,60,205),size=22,size_y=160,look=(0,0,30))
st=light('AREA','strip',5.0,(1,.90,.74),(0,-240,90),size=9,size_y=200,look=(0,0,34))
g,su=gobo(-50,30,(60,120,40),190,230,dist=700);su.data.energy=9;su.data.color=(1,.76,.48);g0=g.location.copy()
g2,su2=gobo(-44,24,(110,Y,90),420,430,dist=900);su2.data.energy=13;su2.data.color=(1,.74,.44)
c=cam((6,-330,64),(0,0,34),74,1.5,(0,-16,40),sx=-.27,sy=.02)
sm=lambda a,b,u:(lambda t:t*t*(3-2*t))(min(1,max(0,(u-a)/(b-a))))
def ang(i):
    # the last light slows down as it reaches the glass, and crosses it in half a second
    a=-112
    for j in range(i):a+=2.494-1.42*sm(.60,.74,j/81)
    return a
DIM=[n for m in bpy.data.materials if m.use_nodes for n in m.node_tree.nodes if n.type=='EMISSION' and abs(n.inputs['Strength'].default_value-1.3)<1e-4][0].inputs['Strength']
from bpy_extras.object_utils import world_to_camera_view as wcv
import json
print('SC',sc.name,[tuple(round(x*1000,2) for x in v.co) for v in sc.data.vertices][:8],len(sc.data.vertices))
O=[]
for i in range(N):
    u=i/(N-1);e=1-(1-u)**2.2;p.rotation_euler=(math.radians(80),0,math.radians(74-56*e));bpy.context.view_layer.update()
    co=[v.co for v in sc.data.vertices];X=[c.x for c in co];Y_=[c.y for c in co];zs=[c.z for c in co];z=max(zs);cs=[(min(X),max(Y_)),(max(X),max(Y_)),(max(X),min(Y_)),(min(X),min(Y_))]
    q=[wcv(s,s.camera,sc.matrix_world@Vector((x,y,z))) for x,y in cs];O.append([round(v,5) for k in q for v in(k.x,1-k.y)])
json.dump(O,open(S+'exr/wglass.json','w'));print('OK',O[0],O[40],O[81])
