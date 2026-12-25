# where the glass stands in every picture, in widths and heights: corners.py <desk|port> -> corners-<f>.json. Nothing is rendered
import sys,json,os;FM_=sys.argv[1];sys.argv=['scene.py',FM_,'1','10','1','/tmp/claude-0/s/286183541315/scratchpad/cmp/none','']
src=open('/tmp/claude-0/s/286183541315/scratchpad/cmp/scene.py').read();a=src.index("for w in want");__file__='/tmp/claude-0/s/286183541315/scratchpad/cmp/scene.py';src=src.replace("want=","want=[];_x=",1) if False else src
exec(compile(src[:a],__file__,'exec'),globals())
from bpy_extras.object_utils import world_to_camera_view as V
o=[]
for i in range(97):
    pose(when(i/96));bpy.context.view_layer.update();q=[]
    for x,y in((0,0),(393,0),(393,852),(0,852)):
        v=V(bpy.context.scene,c,Vector(((x-196.5)*PT*M,(397-y)*PT*M,Z*M)));q.append([round(v.x,5),round(1-v.y,5)])
    o.append(q)
json.dump(o,open(f'/tmp/claude-0/s/286183541315/scratchpad/cmp/corners-{FM_}.json','w'));print(FM_,o[0],o[-1])
