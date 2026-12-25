# the watch, close, turning into the window's light
import sys;sys.path.insert(0,'/tmp/claude-0/s/286183541315/scratchpad/b3d')
from watch import *
spp,scale,th,N=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);only=[int(a) for a in sys.argv[5].split(',')]
s=reset(spp=spp,w=1300,h=1200,threads=th);s.render.resolution_percentage=scale;s.view_settings.look='AgX - Medium High Contrast'
w=mat('wall',hexl('#4d3a25'),.9);noise_bump(w,14,.35,.02,hexl('#36281a'),1.1,12);l=mat('ledge',hexl('#1c140d'),.16);noise_bump(l,40,.05,.002,hexl('#2a1e13'),2.4,12)
bpy.ops.mesh.primitive_plane_add(size=60,location=(0,190*M,0),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(w);box('ledge',-2000,2000,-400,192,-90,0,l,3)
p,sc=watch(S+'v/watch-now.png','#cfa35c','#1d1913');p.rotation_euler=(math.radians(80),0,math.radians(10));p.location=(0,0,33.6*M);ground(p)
world((.80,.70,.55),.16)
windowcard((-240,-640,260),(0,0,34),260,340,1.3,(1,.90,.74))
light('AREA','rim',26,(1,.74,.44),(150,110,120),size=26,size_y=170,look=(0,0,30));light('AREA','rimL',14,(1,.86,.66),(-140,90,120),size=22,size_y=160,look=(0,0,30))
st=light('AREA','strip',5.0,(1,.90,.74),(0,-240,90),size=9,size_y=200,look=(0,0,34))
g,su=gobo(-50,30,(24,120,62),170,210,dist=700);su.data.energy=11;su.data.color=(1,.76,.48);g0=g.location.copy()
c=cam((6,-330,64),(0,0,34),116,sy=.01)
for i in only:
    u=i/(N-1);e=1-(1-u)**2.2
    p.rotation_euler=(math.radians(80),0,math.radians(74-56*e))
    a=math.radians(-150+240*u);st.location=Vector((math.sin(a)*230*M,-math.cos(a)*230*M,95*M));st.rotation_euler=(Vector((0,0,34*M))-st.location).to_track_quat('-Z','Y').to_euler()
    g.location=g0+Vector(((-60+60*e)*M,0,0));render(S+f'turn/{i:02d}.png');print('TURN',i,flush=True)
