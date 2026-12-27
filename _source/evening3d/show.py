# the picture of alone.py through the scene's own view transform: python show.py <folder/name> <out.png>
import sys,os,json;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../siddur3d')
from page import *
j=json.load(open(sys.argv[1]+'.json'));j['view']=['AgX',j['look'],0,1];view(read(sys.argv[1]+'.exr'),j,sys.argv[2])
