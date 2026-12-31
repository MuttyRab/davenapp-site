# the outside of each Premium volume, flat on: its spine, and its front board with the place for the page. tome.py <spp> <k,>
import sys,os;sys.path.insert(0,'/home/user/davenapp-site/_source/gpu-days/b3d')
from seforim import *
ROOT=S
spp=int(sys.argv[1]);B=[('מחזור',56,228,'wine'),('סליחות',42,214,'black'),('קינות',34,206,'navy'),('דף יומי',58,240,'olive'),('פרק שירה',36,222,'tan')]
C={'wine':('#450e14','#300a0e'),'navy':('#182a4e','#101d38'),'tan':('#6d3b17','#522a0f'),'black':('#1a1510','#100d0a'),'olive':('#3d3c1e','#2d2c17')}
for k in [int(a) for a in sys.argv[2].split(',')]:
    t,T,h,c_=B[k];D_=round(h*.56)
    for face in('spine','board'):
        w=T if face=='spine' else D_;s=reset(spp=spp,w=round(1100*w/h/2)*2,h=1100,threads=int(os.environ.get('TH','4')));s.view_settings.look='AgX - Medium High Contrast';s.render.film_transparent=True
        import seforim;seforim.FONT=None;G,P=gilt(),pages();q=book(t,T,h,D_,leather(c_,*C[c_]),G,P,t if face=='board' else None)
        if face=='board':
            x=-T/2;ch=[]
            for ins,w_ in((4.2,.7),):
                for y0,y1,z0,z1 in((ins,D_-ins,ins,ins+w_),(ins,D_-ins,h-ins-w_,h-ins),(ins,ins+w_,ins,h-ins),(D_-ins-w_,D_-ins,ins,h-ins)):
                    o=box('g',x-.35,x+.2,y0,y1,z0,z1,G,.15);o.parent=q
            q.rotation_euler=(0,0,math.pi/2);q.location=(D_/2*M,0,0)
        world((.75,.62,.48),.8)
        light('AREA','key',150,(1,.80,.52),(-150,-420,430),size=150,look=(0,0,h*.55));light('AREA','rim',70,(1,.70,.38),(260,-160,330),size=160,look=(0,0,120));light('AREA','soft',110,(1,.82,.6),(-60,-620,200),size=320,look=(0,0,110))
        c=cam((0,-900,h/2),(0,0,h/2),50);c.data.type='ORTHO';c.data.ortho_scale=h*M;c.data.sensor_fit='VERTICAL'
        bpy.context.view_layer.update();s.render.filepath='/tmp/claude-0/s/286183541315/scratchpad/'+f'tome/{k}-{face}.png';bpy.ops.render.render(write_still=True);print('TOME',k,face,flush=True)
