# the two states, in linear light, through the same view as the evening. python view.py <folder> <out stem>; PAGE = the folder of siddur3d/page.py
import sys,os;sys.path.insert(0,os.environ['PAGE'])
from page import *
d,o=sys.argv[1:3];a,b=read(d+'/room.exr'),read(d+'/flame.exr');j={'view':['AgX','AgX - Medium High Contrast',0,1]}
view(a,j,o+'-room.png');view(a+b,j,o+'-lit.png')
