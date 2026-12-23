import sys;sys.path.insert(0,'/tmp/claude-0/s/286183541315/scratchpad/b3d')
from seforim import *
what,fmt,spp,scale,th=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]);D=fmt=='desk'
W,H=((1920,900) if D else (1000,1000)) if what=='set' else ((1920,1080) if D else (1000,1100))
s=reset(spp=spp,w=W,h=H,threads=th);s.render.resolution_percentage=scale;s.view_settings.look='AgX - Medium High Contrast'
w=mat('wall',hexl('#4a3a28'),.9);noise_bump(w,14,.35,.02,hexl('#35281a'),1.1,12)
l=mat('ledge',hexl('#241a11'),.26);noise_bump(l,40,.06,.002,hexl('#33251a'),2.4,12)
bpy.ops.mesh.primitive_plane_add(size=60,location=(0,260*M,0),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(w)
box('ledge',-2500,2500,-300,265,-90,0,l,3)
G,P=gilt(),pages()
L={'green':leather('green','#0a2a1a','#071d12'),'wine':leather('wine','#3a0c11','#29080c'),'navy':leather('navy','#14223f','#0d182e'),'tan':leather('tan','#5e3315','#46240d'),'black':leather('black','#15110d','#0c0a08'),'olive':leather('olive','#34331a','#262512')}
if what=='set':
    B=[('מחזור',56,228,'wine'),('סליחות',42,214,'black'),('קינות',34,206,'navy'),('הגדה',36,222,'tan'),('מגילות',40,200,'green'),('דף יומי',58,240,'olive')]
    if len(sys.argv)>6:pass
    x=-sum(b[1] for b in B)/2-10
    for i,(t,T,h,c) in enumerate(B):
        b=book(t,T,h,158,L[c],G,P);b.location=((x+T/2)*M,(0 if i%2 else -7)*M,0);x+=T+1.6
        if i==len(B)-1:b.location.x+=.09;b.rotation_euler=(0,math.radians(-4.2),0);b.location.x+=.16
    world((.75,.62,.48),.24)
    g,su=gobo(-52,30,(-20,60,150),420,420,(2,3),900);su.data.energy=12;su.data.color=(1,.74,.46)
    light('AREA','rim',44,(1,.70,.38),(420,120,330),size=160,look=(60,0,120))
    light('AREA','soft',60,(1,.82,.6),(-120,-620,260),size=320,look=(0,0,110))
    if D:cam((-60,-950,190),(-10,0,122),61,sx=-.17)
    else:cam((-60,-950,190),(0,0,108),92)
else:
    a=book('סידור',50,236,162,L['green'],G,P,'סידור');b=book('תהלים',38,204,140,L['wine'],G,P,'תהלים')
    a.rotation_euler=(0,0,math.radians(58));a.location=(36*M,10*M,0)
    b.rotation_euler=(0,0,math.radians(50));b.location=(-136*M,66*M,0)
    p,sc=iphone(None);lean=math.radians(11);p.rotation_euler=(math.pi/2-lean,0,math.radians(-12));p.location=((100 if D else 78)*M,-176*M,(74.8*math.cos(lean)+4*math.sin(lean)+.2)*M)
    world((.75,.62,.48),.24)
    g,su=gobo(-48,27,(-30,80,150),420,420,(2,3),900);su.data.energy=12;su.data.color=(1,.74,.46)
    light('AREA','rim',40,(1,.70,.38),(420,120,330),size=160,look=(60,0,120))
    light('AREA','soft',40,(1,.82,.6),(-60,-620,260),size=320,look=(0,0,110))
    if D:cam((20,-980,170),(0,0,112),52,sx=-.235)
    else:cam((20,-980,170),(-42,0,104),73)
    json.dump({'c':corners(sc)},open(S+f'exr/free-{fmt}.json','w'))
render(S+f'look/{what}-{fmt}.png')
