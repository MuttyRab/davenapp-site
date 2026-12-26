# THE MOMENTS BETWEEN the pictures of ../gpu-library/library.py (N=221: twice as many; the odd ones are new), with the screen kept apart, so that it can be changed later (../RENDERING.md).
# the shelf with the iPhone standing beside it: each Premium volume steps forward while the phone shows its page. python library.py <spp> <scale> <threads> <N> <frames> <folder> <desk|port>
# the library acts: the siddur and Tehillim first, then each volume steps out of the row as it is named, and the phone comes last
import sys,json,os;H=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H,H+'/../gpu-days/b3d']
from seforim import *
spp,scale,th,N,only,O=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),[int(a) for a in sys.argv[5].split(',')],sys.argv[6];F=sys.argv[7];D=F=='desk';A=lambda d,p:d if D else p
s=reset(spp=spp,w=A(1600,1080),h=A(900,1000),threads=th);s.render.resolution_percentage=scale;s.view_settings.look='AgX - Medium High Contrast'
w=mat('wall',hexl('#6a5236'),.9);noise_bump(w,14,.35,.02,hexl('#4a3822'),1.1,12)
l=mat('ledge',hexl('#2a1d12'),.24);noise_bump(l,40,.06,.002,hexl('#3a2919'),2.4,12)
bpy.ops.mesh.primitive_plane_add(size=80,location=(0,290*M,0),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(w)
box('ledge',-3500,3500,-420,295,-90,0,l,3)
G,P=gilt(),pages()
L={'green':leather('green','#0c3320','#082217'),'wine':leather('wine','#450e14','#300a0e'),'navy':leather('navy','#182a4e','#101d38'),'tan':leather('tan','#6d3b17','#522a0f'),'black':leather('black','#1a1510','#100d0a'),'olive':leather('olive','#3d3c1e','#2d2c17')}
a=book('סידור',50,236,162,L['green'],G,P,'סידור');b=book('תהלים',38,204,140,L['wine'],G,P,'תהלים')
a.rotation_euler=(0,0,math.radians(58));a.location=(110*M,10*M,0);b.rotation_euler=(0,0,math.radians(50));b.location=(-48*M,70*M,0)
X0=410;B=[('מחזור',56,228,'wine'),('סליחות',42,214,'black'),('קינות',34,206,'navy'),('דף יומי',58,240,'olive'),('פרק שירה',36,222,'tan')];x=X0;R=[]
for i,(t,T,h,c) in enumerate(B):
    q=book(t,T,h,158,L[c],G,P);y=136 if i%2 else 130;q.location=((x+T/2)*M,y*M,0);R.append([q,x+T/2,y]);x+=T+1.6
PX,PY=A((612,-200),(598,-96))
lean=math.radians(9);p,sc=iphone(S+'screens/shalom.png',.30);p.rotation_euler=(math.pi/2-lean,0,math.radians(-9));PZ=74.8*math.cos(lean)+4*math.sin(lean)+.2
world((.75,.62,.48),.17)
g,su=gobo(-50,29,(70,90,140),440,430,(1,3),900);su.data.energy=13;su.data.color=(1,.76,.48);g0=g.location.copy()
rim=light('AREA','rim',60,(1,.70,.38),(420,120,330),size=160,look=(60,0,120));soft=light('AREA','soft',46,(1,.82,.6),(-60,-620,260),size=320,look=(0,0,110));r0,s0=rim.location.copy(),soft.location.copy()
edge=light('AREA','edge',10,(1,.80,.55),(PX+150,PY-20,150),size=14,size_y=220,look=(PX,PY,75))
# the reading light: it goes to whichever volume is speaking
key=light('AREA','key',1,(1,.80,.52),(0,-420,420),size=60,look=(0,40,120))
c=cam((20,-980,170),(0,0,112),47,sx=0,sy=0);R0=c.rotation_euler.copy()
c.data.dof.use_dof=True
def when(u):                                                                              # the times below were written for a longer opening: it is short now, and the volumes have its time
    K=[(0,0),(.13,.055),(.36,.30),(.80,.85),(1,1)]
    for (a,b),(c,d) in zip(K,K[1:]):
        if u<=c:return b+(d-b)*(u-a)/(c-a)
    return 1
def smooth(keys):                                                                         # a curve through the keys that never overshoots
    X=[when(k[0]) for k in keys];Y=[k[1] for k in keys];n=len(X);d=[(Y[i+1]-Y[i])/(X[i+1]-X[i]) for i in range(n-1)];m=[0]*n
    for i in range(1,n-1):m[i]=0 if d[i-1]*d[i]<=0 else 2*d[i-1]*d[i]/(d[i-1]+d[i])
    def f(u):
        if u<=X[0]:return Y[0]
        if u>=X[-1]:return Y[-1]
        i=max(k for k in range(n-1) if X[k]<=u);h=X[i+1]-X[i];t=(u-X[i])/h;return (2*t**3-3*t*t+1)*Y[i]+(t**3-2*t*t+t)*h*m[i]+(-2*t**3+3*t*t)*Y[i+1]+(t**3-t*t)*h*m[i+1]
    return f
# 0-.14 the siddur and Tehillim; .14-.36 along the table to the row, where the phone comes to stand; .36-.80 four volumes, one after the other; .80-1 in to the phone
if D:
    cx=smooth([(0,78),(.13,100),(.36,520),(.48,524),(.60,532),(.72,542),(.82,548),(1,572)]);cy=smooth([(0,-900),(.13,-815),(.24,-800),(.36,-785),(.80,-755),(1,-690)]);cz=smooth([(0,160),(.13,148),(.36,128),(.80,120),(1,104)])
    sx=smooth([(0,-.262),(.13,-.262),(.36,-.11),(.80,-.115),(1,-.17)]);tilt=smooth([(0,0),(.36,.4),(.80,.6),(1,.9)]);sy=lambda u:-.012
else:
    cx=smooth([(0,42),(.13,50),(.36,518),(.48,522),(.60,530),(.72,540),(.82,546),(1,566)]);cy=smooth([(0,-640),(.13,-600),(.24,-560),(.36,-432),(.80,-410),(1,-366)]);cz=smooth([(0,150),(.13,142),(.36,124),(.80,118),(1,100)])
    sx=lambda u:0;tilt=smooth([(0,0),(.36,-.4),(.80,-.2),(1,0)]);sy=lambda u:.0
trav=smooth([(0,0),(.12,10),(.34,350),(.80,400),(1,410)])
Z=A(120,62);T=[.40,.51,.62,.73];out=[smooth([(a-.055,0),(a,Z),(a+.05,Z),(a+.105,0)]) for a in T[:3]]+[smooth([(T[3]-.055,0),(T[3],Z),(T[3]+.055,Z),(T[3]+.13,Z*.25)])]+[lambda u:0]*2
CX=[R[k][1] for k in range(4)]
kx=smooth([(0,60),(.13,70),(.33,440)]+[q for k in range(4) for q in((T[k],CX[k]),(T[k]+.05,CX[k]+1))]+[(.90,610),(1,612)]);ke=smooth([(0,26),(.12,34),(.18,12),(.34,A(74,60)),(.80,A(74,60)),(.92,28),(1,28)])
inn=smooth([(.17,1),(.345,0)]);foc=smooth([(0,20),(.13,0),(.24,-20),(.35,PY+10),(1,PY)]);stop=smooth([(0,1.4),(.13,1.4),(.35,A(3.6,4.5)),(.80,A(3.6,4.5)),(1,2.8)])
from layers import setup;look,layers=setup(s,sc,OUT,S);s.cycles.seed=int(os.environ.get('SEED',s.cycles.seed))
for i in only:
    has=lambda k:os.path.exists(OUT(S+f'{O}/{F}-{i:03d}.{k}',S));PIC=os.environ.get('PIC')                 # PIC=1: the pictures first, their layers in a second round
    if has('json') and has('png') and (PIC or has('exr')):continue
    u=i/(N-1);c.location=(cx(u)*M,cy(u)*M,cz(u)*M);c.rotation_euler=(R0.x+math.radians(tilt(u)),R0.y,0);c.data.shift_x=sx(u);c.data.shift_y=sy(u);c.data.dof.focus_distance=(foc(u)-cy(u))*M;c.data.dof.aperture_fstop=stop(u)
    d=Vector((trav(u)*M,0,0));g.location=g0+d;rim.location=r0+d;soft.location=s0+d
    for k,(q,bx,by) in enumerate(R):f=out[k](u);q.location=((bx+0)*M,(by-f)*M,0)
    a.location.y=(10-26*smooth([(0,0),(.2,1),(.34,1)])(u))*M
    e=inn(u);p.location=((PX+A(230,190)*e)*M,(PY-A(120,60)*e)*M,PZ*M);edge.data.energy=10*(1-e)
    key.location=((kx(u)-150)*M,-420*M,430*M);v=Vector((kx(u)*M,0,120*M))-key.location;key.rotation_euler=v.to_track_quat('-Z','Y').to_euler();key.data.energy=ke(u)
    NOW=f'{O}/{F}-{i:03d}';bpy.context.view_layer.update();c0,c1,c2,c3=[sc.matrix_world@Vector((x*SW/2*M,y*SH/2*M,4.135*M)) for x,y in((-1,1),(1,1),(1,-1),(-1,-1))]
    j={'c':corners(sc),'f':smooth([(.24,0),(.36,1)])(u),'u':u,'of':N,'screen':[list(q) for q in(c0,c1,c2,c3)],'camera':[list(r) for r in c.matrix_world],'lens':c.data.lens,'sensor':c.data.sensor_width,'shift':[c.data.shift_x,c.data.shift_y],'focus':c.data.dof.focus_distance,'fstop':c.data.dof.aperture_fstop,'size':[s.render.resolution_x*scale//100,s.render.resolution_y*scale//100],'spp':spp,'seed':s.cycles.seed,'blender':bpy.app.version_string,'view':[s.view_settings.view_transform,s.view_settings.look,s.view_settings.exposure,s.view_settings.gamma],'dither':s.render.dither_intensity,'strength':.30,'art':'shalom.png'}
    if os.environ.get('TRUTH'):                                                              # only to test swap.py: the glass and what lies around it, clean without a denoiser, with the page named in ART
        s.cycles.use_denoising=False;s.cycles.adaptive_threshold=.004;s.cycles.samples=int(os.environ['TRUTH']);s.render.use_border=True;q=corners(sc);xs,ys=[a for a,_ in q],[b for _,b in q];s.render.border_min_x,s.render.border_max_x,s.render.border_min_y,s.render.border_max_y=max(0,min(xs)-.05),min(1,max(xs)+.05),max(0,1-max(ys)-.2),min(1,1-min(ys)+.04)
        if os.environ.get('ART'):sc.data.materials[0].node_tree.nodes['Image Texture'].image=bpy.data.images.load(os.environ['ART'])
        look(False);render(S+NOW+'.png');continue
    if os.environ.get('SEED') and os.environ.get('ART'):sc.data.materials[0].node_tree.nodes['Image Texture'].image=bpy.data.images.load(os.environ['ART'])
    if not has('png') or os.environ.get('SEED'):look(False);render(S+NOW+'.part.png');os.replace(OUT(S+NOW+'.part.png',S),OUT(S+NOW+'.png',S))
    if os.environ.get('SEED'):continue                                                       # only another roll of the dice, to know how far two ordinary renders lie apart
    if not PIC:layers(S+NOW,j)
    json.dump(j,open(OUT(S+NOW+'.json.part',S),'w'));os.replace(OUT(S+NOW+'.json.part',S),OUT(S+NOW+'.json',S));print('TRACK',i,flush=True)
