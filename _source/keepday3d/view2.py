# the two states with more light in the room and from the flame, in linear light. python view2.py <folder> <out stem> <room gain> <flame gain>; PAGE = the folder of siddur3d/page.py
import sys,os;sys.path.insert(0,os.environ['PAGE'])
from page import *
d,o=sys.argv[1:3];g,h=map(float,sys.argv[3:5]);a,b=read(d+'/room.exr')*g,read(d+'/flame.exr')*h;j={'view':['AgX','AgX - Medium High Contrast',0,1]}
view(a,j,o+'-room.png');view(a+b,j,o+'-lit.png')
