# how even the camera moves through a set of frames, from the phone's corners in each frame's json: joins.py <dir> <fmt> <count>
import sys,json,numpy as np
d,f,n=sys.argv[1],sys.argv[2],int(sys.argv[3]);c=np.array([json.load(open(f'{d}/{f}-{i:03d}.json'))['c'] for i in range(n)])
v=np.roll(c,-1,0)-c;a=np.abs(np.roll(v,-1,0)-v).max((1,2));w=np.argsort(-a)[:6];print(f,'largest change of pace (of the picture):',[(int(i),round(float(a[i]),5)) for i in w],'median',round(float(np.median(a)),5),'fastest step',round(float(np.abs(v).max()),5))
