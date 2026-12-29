# the same shelf for a phone held upright: one volume at a time, large and in the middle, and the iPhone only with the last benefit.
# the library acts: the siddur and Tehillim first, then each volume steps out of the row as it is named, and the phone comes last
import sys,json,os;sys.path.insert(0,'/tmp/claude-0/s/286183541315/scratchpad/b3d')
from seforim import *
spp,scale,th,N,only,O=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),[int(a) for a in sys.argv[5].split(',')],sys.argv[6]
s=reset(spp=spp,w=880,h=1400,threads=th);s.render.resolution_percentage=scale;s.view_settings.look='AgX - Medium High Contrast'
w=mat('wall',hexl('#6a5236'),.9);noise_bump(w,14,.35,.02,hexl('#4a3822'),1.1,12)
l=mat('ledge',hexl('#2a1d12'),.24);noise_bump(l,40,.06,.002,hexl('#3a2919'),2.4,12)
bpy.ops.mesh.primitive_plane_add(size=80,location=(0,290*M,0),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(w)
box('ledge',-3500,3500,-420,295,-90,0,l,3)
G,P=gilt(),pages()
L={'green':leather('green','#0c3320','#082217'),'wine':leather('wine','#450e14','#300a0e'),'navy':leather('navy','#182a4e','#101d38'),'tan':leather('tan','#6d3b17','#522a0f'),'black':leather('black','#1a1510','#100d0a'),'olive':leather('olive','#3d3c1e','#2d2c17')}
a=book('סידור',50,236,162,L['green'],G,P,'סידור');b=book('תהלים',38,204,140,L['wine'],G,P,'תהלים')
a.rotation_euler=(0,0,math.radians(58));a.location=(110*M,10*M,0);b.rotation_euler=(0,0,math.radians(50));b.location=(-48*M,70*M,0)
X0=410;B=[('מחזור',56,228,'wine'),('סליחות',42,214,'black'),('קינות',34,206,'navy'),('הגדה',36,222,'tan'),('מגילות',40,200,'green'),('דף יומי',58,240,'olive')];x=X0;R=[]
for i,(t,T,h,c) in enumerate(B):
    q=book(t,T,h,158,L[c],G,P);y=136 if i%2 else 130;q.location=((x+T/2)*M,y*M,0);R.append([q,x+T/2,y]);x+=T+1.6
R[5][1]+=2
PX,PY=630,-325
lean=math.radians(9);p,sc=iphone(S+'cap3/shalom.png',.30);p.rotation_euler=(math.pi/2-lean,0,math.radians(-9));PZ=74.8*math.cos(lean)+4*math.sin(lean)+.2
world((.75,.62,.48),.17)
g,su=gobo(-50,29,(70,90,140),440,430,(1,3),900);su.data.energy=13;su.data.color=(1,.76,.48);g0=g.location.copy()
rim=light('AREA','rim',60,(1,.70,.38),(420,120,330),size=160,look=(60,0,120));soft=light('AREA','soft',46,(1,.82,.6),(-60,-620,260),size=320,look=(0,0,110));r0,s0=rim.location.copy(),soft.location.copy()
edge=light('AREA','edge',10,(1,.80,.55),(PX+150,PY-20,150),size=14,size_y=220,look=(PX,PY,75))
# the reading light: it goes to whichever volume is speaking
key=light('AREA','key',1,(1,.80,.52),(0,-420,420),size=60,look=(0,40,120))
c=cam((20,-980,170),(0,0,112),47,sx=0,sy=.03);R0=c.rotation_euler.copy()
c.data.dof.use_dof=True
def smooth(keys):                                                                         # a curve through the keys that never overshoots
    X=[k[0] for k in keys];Y=[k[1] for k in keys];n=len(X);d=[(Y[i+1]-Y[i])/(X[i+1]-X[i]) for i in range(n-1)];m=[0]*n
    for i in range(1,n-1):m[i]=0 if d[i-1]*d[i]<=0 else 2*d[i-1]*d[i]/(d[i-1]+d[i])
    def f(u):
        if u<=X[0]:return Y[0]
        if u>=X[-1]:return Y[-1]
        i=max(k for k in range(n-1) if X[k]<=u);h=X[i+1]-X[i];t=(u-X[i])/h;return (2*t**3-3*t*t+1)*Y[i]+(t**3-2*t*t+t)*h*m[i]+(-2*t**3+3*t*t)*Y[i+1]+(t**3-t*t)*h*m[i+1]
    return f
cx=smooth([(0,42),(.16,52),(.30,440),(.37,446),(.41,484),(.45,488),(.49,530),(.53,538),(.60,566),(.64,572),(.70,610),(.76,618),(.90,600),(1,600)]);cy=smooth([(0,-800),(.16,-740),(.30,-660),(.76,-640),(.90,-700),(1,-680)]);cz=smooth([(0,150),(.16,142),(.30,134),(.76,130),(.90,122),(1,120)])
sx=lambda u:0;tilt=smooth([(0,0),(.3,-.6),(.76,-.6),(.9,0),(1,0)])
trav=smooth([(0,0),(.16,10),(.30,340),(.76,440),(1,445)])
out=[[(.27,0),(.335,130),(.375,130),(.43,0)],[(.365,0),(.42,130),(.455,130),(.51,0)],[(.445,0),(.50,130),(.54,130),(.60,0)],[(.53,0),(.59,120),(.625,120),(.685,0)],[(.61,0),(.665,150),(.70,150),(.755,0)],[(.69,0),(.75,150),(.80,150),(.87,30),(.95,10)]];out=[smooth(k) for k in out]
kx=smooth([(0,60),(.16,70),(.30,440),(.375,445),(.42,490),(.455,492),(.50,528),(.54,532),(.59,566),(.625,568),(.665,606),(.70,610),(.75,660),(.80,660),(.92,600),(1,580)]);ke=smooth([(0,26),(.14,34),(.20,12),(.30,80),(.80,80),(.90,24),(1,24)])
inn=smooth([(.79,1),(.93,0)]);foc=smooth([(0,20),(.16,0),(.29,60),(.34,0),(.80,-10),(.92,-315),(1,-315)]);stop=smooth([(0,1.4),(.80,1.6),(.93,2.8),(1,2.8)])
for i in only:
    if os.path.exists(S+f'{O}/{i:03d}.json') and os.path.exists(S+f'{O}/{i:03d}.png'):continue
    u=i/(N-1);c.location=(cx(u)*M,cy(u)*M,cz(u)*M);c.rotation_euler=(R0.x+math.radians(tilt(u)),R0.y,0);c.data.shift_x=sx(u);c.data.dof.focus_distance=(foc(u)-cy(u))*M;c.data.dof.aperture_fstop=stop(u)
    d=Vector((trav(u)*M,0,0));g.location=g0+d;rim.location=r0+d;soft.location=s0+d
    for k,(q,bx,by) in enumerate(R):f=out[k](u);q.location=((bx+(1.5*f/150 if k==5 else 0))*M,(by-f)*M,0)
    a.location.y=(10-26*smooth([(0,0),(.2,1),(.34,1)])(u))*M
    e=inn(u);p.location=((PX+150*e)*M,(PY-260*e)*M,PZ*M);edge.data.energy=10*(1-e)
    key.location=((kx(u)-150)*M,-420*M,430*M);v=Vector((kx(u)*M,20*M,120*M))-key.location;key.rotation_euler=v.to_track_quat('-Z','Y').to_euler();key.data.energy=ke(u)
    json.dump({'c':corners(sc),'f':smooth([(.80,0),(.93,1)])(u)},open(S+f'{O}/{i:03d}.json','w'));render(S+f'{O}/{i:03d}.png');print('TRACK',i,flush=True)
