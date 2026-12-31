# one lit candle on nothing, for counting with
import sys;sys.path.insert(0,'/tmp/claude-0/s/286183541315/scratchpad/b3d')
from room import *
s=reset(spp=int(sys.argv[1]),w=600,h=1000,threads=int(sys.argv[2]));s.view_settings.view_transform='Raw'
wax=mat('wax',(.93,.88,.76),.45,0,Subsurface_Weight=.6,Subsurface_Radius=(1.0,.55,.3),Subsurface_Scale=.05);L=62
lathe('c',[(4.4,0),(4.3,L*.5),(4.1,L-1),(3.4,L),(1.5,L-1),(.01,L-1.4)],wax,48,60)
o=lathe('w',[(.01,0),(.5,0),(.45,5),(.01,5.4)],mat('wick',(.02,.015,.01),.9),8);o.location.z=(L-1.6)*M
f=flamemesh(L+1.2,21,3.7,9);light('POINT','c',.7,(1,1,1),(0,0,L+12),size=4);light('AREA','r',5,(1,1,1),(-150,-60,60),size=20,size_y=200,look=(0,0,40));light('AREA','r2',3,(1,1,1),(150,-60,60),size=20,size_y=200,look=(0,0,40));world((0,0,0),0)
c=cam((0,-600,44),(0,0,40.5),200);render(S+'exr/candle.exr',True)
