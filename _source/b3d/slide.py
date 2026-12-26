# how far the shelf moves sideways between two pictures, as a share of the picture
import sys;src=open('/tmp/claude-0/s/286183541315/scratchpad/b3d/track3.py').read()
import math
import bpy
from mathutils import Vector,Euler,Matrix
M=.01;N=40
def P(u,p):
    e=u*u*(3-2*u);z=e**1.6;E0,E1=Vector((90,-980,170)),Vector((505,-690,108));C=Vector((E0.x+(E1.x-E0.x)*e,E0.y+(E1.y-E0.y)*z,0));rz=R*(1-z)+math.radians(5*math.sin(2*math.pi*u)*-.6);sx=-.237*(1-z)
    d=Vector((*p,0))-C;x=d.x*math.cos(rz)+d.y*math.sin(rz);y=-d.x*math.sin(rz)+d.y*math.cos(rz);return .5+x/y*47/36-sx
R=math.atan2(20,980)
o=[]
for i in range(N-1):
    a,b=i/(N-1),(i+1)/(N-1);m=(a+b)/2;x=min(((abs(P(m,q)-.62),q) for q in((110,10),(410,130),(460,130),(540,130),(640,130))))[1];x=(612,-250) if P(m,(612,-250))<.93 else x;o.append(round((P(a,x)-P(b,x))*1e4))
print(o)
