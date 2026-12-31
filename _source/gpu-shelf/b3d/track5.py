# the library acts: the siddur and Tehillim first, then each volume steps out of the row as it is named, and the phone comes last
# usage: track5.py <spp> <scale%> <threads> 133 <frames,> track5. The same scene as _source/b3d/track5.py: only paths and the output folder differ
import sys,json,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from seforim import *
spp,scale,th,N,only,O=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),[int(a) for a in sys.argv[5].split(',')],sys.argv[6]
s=reset(spp=spp,w=1600,h=900,threads=th);s.render.resolution_percentage=scale;s.view_settings.look='AgX - Medium High Contrast'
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
PX,PY=612,-250
lean=math.radians(9);p,sc=iphone(S+'screens/shalom.png',.30);p.rotation_euler=(math.pi/2-lean,0,math.radians(-9));PZ=74.8*math.cos(lean)+4*math.sin(lean)+.2
world((.75,.62,.48),.17)
g,su=gobo(-50,29,(70,90,140),440,430,(1,3),900);su.data.energy=13;su.data.color=(1,.76,.48);g0=g.location.copy()
rim=light('AREA','rim',60,(1,.70,.38),(420,120,330),size=160,look=(60,0,120));soft=light('AREA','soft',46,(1,.82,.6),(-60,-620,260),size=320,look=(0,0,110));r0,s0=rim.location.copy(),soft.location.copy()
edge=light('AREA','edge',10,(1,.80,.55),(PX+150,PY-20,150),size=14,size_y=220,look=(PX,PY,75))
# the reading light: it goes to whichever volume is speaking
key=light('AREA','key',1,(1,.80,.52),(0,-420,420),size=60,look=(0,40,120))
c=cam((20,-980,170),(0,0,112),47,sx=-.237,sy=-.012);R0=c.rotation_euler.copy()
c.data.dof.use_dof=True
def smooth(keys):                                                                         # a curve through the keys that never overshoots
    X=[k[0] for k in keys];Y=[k[1] for k in keys];n=len(X);d=[(Y[i+1]-Y[i])/(X[i+1]-X[i]) for i in range(n-1)];m=[0]*n
    for i in range(1,n-1):m[i]=0 if d[i-1]*d[i]<=0 else 2*d[i-1]*d[i]/(d[i-1]+d[i])
    def f(u):
        if u<=X[0]:return Y[0]
        if u>=X[-1]:return Y[-1]
        i=max(k for k in range(n-1) if X[k]<=u);h=X[i+1]-X[i];t=(u-X[i])/h;return (2*t**3-3*t*t+1)*Y[i]+(t**3-2*t*t+t)*h*m[i]+(-2*t**3+3*t*t)*Y[i+1]+(t**3-t*t)*h*m[i+1]
    return f
cx=smooth([(0,78),(.20,108),(.38,482),(.74,528),(.90,546),(1,552)]);cy=smooth([(0,-900),(.20,-800),(.29,-830),(.40,-760),(.74,-720),(.90,-745),(1,-728)]);cz=smooth([(0,160),(.20,146),(.40,132),(.74,126),(.90,116),(1,114)])
sx=smooth([(0,-.262),(.20,-.262),(.40,-.125),(.74,-.125),(.90,-.10),(1,-.10)]);tilt=smooth([(0,0),(.4,.4),(.9,.9),(1,.9)])
trav=smooth([(0,0),(.18,20),(.38,350),(.74,400),(.92,420),(1,425)])
out=[[(.385,0),(.44,62),(.49,62),(.555,0)],[(.37,0),(.43,108),(.485,108),(.55,0)],[(.355,0),(.42,152),(.48,152),(.545,0)],[(.515,0),(.57,92),(.615,92),(.675,0)],[(.50,0),(.56,140),(.61,140),(.67,0)],[(.62,0),(.68,150),(.725,150),(.80,60),(.9,30)]];out=[smooth(k) for k in out]
kx=smooth([(0,90),(.20,110),(.37,455),(.48,470),(.56,560),(.62,575),(.68,665),(.74,660),(.86,600),(1,560)]);ke=smooth([(0,26),(.18,34),(.27,10),(.40,80),(.74,80),(.88,20),(1,20)])
inn=smooth([(.70,1),(.86,0)]);foc=smooth([(0,20),(.2,0),(.38,100),(.44,0),(.50,20),(.56,10),(.62,20),(.68,0),(.74,0),(.86,-240),(1,-240)]);stop=smooth([(0,1.1),(.74,1.2),(.88,2.4),(1,2.4)])
for i in only:
    u=i/(N-1);c.location=(cx(u)*M,cy(u)*M,cz(u)*M);c.rotation_euler=(R0.x+math.radians(tilt(u)),R0.y,0);c.data.shift_x=sx(u);c.data.dof.focus_distance=(foc(u)-cy(u))*M;c.data.dof.aperture_fstop=stop(u)
    d=Vector((trav(u)*M,0,0));g.location=g0+d;rim.location=r0+d;soft.location=s0+d
    for k,(q,bx,by) in enumerate(R):f=out[k](u);q.location=((bx+(1.5*f/150 if k==5 else 0))*M,(by-f)*M,0)
    a.location.y=(10-26*smooth([(0,0),(.2,1),(.34,1)])(u))*M
    e=inn(u);p.location=((PX+150*e)*M,(PY-260*e)*M,PZ*M);edge.data.energy=10*(1-e)
    key.location=((kx(u)-150)*M,-420*M,430*M);v=Vector((kx(u)*M,20*M,120*M))-key.location;key.rotation_euler=v.to_track_quat('-Z','Y').to_euler();key.data.energy=ke(u)
    json.dump({'c':corners(sc),'f':smooth([(.74,0),(.87,1)])(u)},open(OUT(S+f'{O}/{i:03d}.json',S),'w'));render(S+f'{O}/{i:03d}.png');print('TRACK',i,flush=True)
