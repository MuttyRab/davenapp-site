# a leather board with a gilt frame, seen square on; cut into nine for CSS borders. And the plaster of the room as a tile.
import sys;sys.path.insert(0,'/tmp/claude-0/s/286183541315/scratchpad/b3d')
from seforim import *
spp,scale,th=map(int,sys.argv[1:4]);W,H=1200,900
s=reset(spp=spp,w=W,h=H,threads=th);s.render.resolution_percentage=scale;s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA';s.view_settings.look='AgX - Medium High Contrast'
G=gilt();L=leather('l','#2a1b10','#1d120a')
w,h=296,221
o=slab('b',w,h,9,7,3.2,L,8,12)
def fr(ins,t,z=4.62):
    x,y=w/2-ins,h/2-ins
    for a in((-x,x,y-t,y),(-x,x,-y,-y+t),(-x,-x+t,-y,y),(x-t,x,-y,y)):box('g',a[0],a[1],a[2],a[3],4.3,z,G,.16)
fr(10,.62);fr(12.4,.28)
# a small tooled flower inside each corner
for sx in(-1,1):
    for sy in(-1,1):
        cx,cy=sx*(w/2-19.5),sy*(h/2-19.5)
        for a in range(4):
            q=math.radians(45+90*a);V=[(0,0,4.95)]+[(r*math.cos(q+t),r*math.sin(q+t),4.4) for r,t in((1.1,-.55),(3.6,-.20),(4.7,0),(3.6,.20),(1.1,.55))]
            o_=obj('petal',[((cx+x)*M,(cy+y)*M,z*M) for x,y,z in V],[(0,i,i+1) for i in range(1,5)]+[(0,5,1)],G,False)
        lo=lathe('dot',[(.01,5.1),(.6,5.0),(.95,4.5)][::-1],G,20,80);lo.location=(cx*M,cy*M,0)
        for ex,ey in((-sx*7.4,0),(0,-sy*7.4)):
            d=lathe('dot',[(.01,5.0),(.45,4.9),(.7,4.5)][::-1],G,16,80);d.location=((cx+ex)*M,(cy+ey)*M,0)
world((.8,.66,.5),.5)
light('AREA','key',420,(1,.78,.5),(-420,360,260),size=150,look=(0,0,0))
light('AREA','top',170,(1,.86,.66),(0,520,300),size=600,size_y=80,look=(0,0,0))
light('AREA','far',50,(1,.6,.3),(420,-300,200),size=200,look=(0,0,0))
c=cam((0,0,1500),(0,0,0),180);c.data.type='ORTHO';c.data.ortho_scale=300*M;c.rotation_euler=(0,0,0)
render(S+'look/panel.png')
