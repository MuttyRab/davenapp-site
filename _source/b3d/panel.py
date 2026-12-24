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
world((.8,.66,.5),.5)
light('AREA','key',420,(1,.78,.5),(-420,360,260),size=150,look=(0,0,0))
light('AREA','top',170,(1,.86,.66),(0,520,300),size=600,size_y=80,look=(0,0,0))
light('AREA','far',50,(1,.6,.3),(420,-300,200),size=200,look=(0,0,0))
c=cam((0,0,1500),(0,0,0),180);c.data.type='ORTHO';c.data.ortho_scale=300*M;c.rotation_euler=(0,0,0)
render(S+'look/panel.png')
