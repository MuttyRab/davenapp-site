import sys;sys.path.insert(0,'/tmp/claude-0/s/286183541315/scratchpad/b3d')
from room import *
v=sys.argv[1];s=reset(spp=40,w=1120,h=630,threads=4)
kind={'a':'ivory','b':'obs','c':'obs','d':'ivory'}[v];night=v in 'cd'
p,sc,tops=scene(kind,screen=S+('cap3/fri-gate.png' if night else 'cap3/fri-am.png'))
cam((10,-900,135),(10,0,112),62)
if night:
    world((.10,.16,.34),.10 if kind=='ivory' else .16)
    for x,y,z in tops:
        f=flamemesh(z+2);f.location.x=x*M;f.location.y=y*M;light('POINT','c',1.1,(1,.50,.19),(x,y,z+14),size=5)
else:
    world((.62,.74,1),.22 if kind=='ivory' else .35)
    g,su=gobo(-48,24,(60,60,120));su.data.energy=16 if kind=='ivory' else 34;su.data.color=(1,.80,.55)
render(S+f'look/alt-{v}.png')
