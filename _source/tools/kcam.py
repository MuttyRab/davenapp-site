# the camera of every sixth of a frame, and where the phone lies: written once, for ibr.py
import sys,os,re
S=os.getcwd()+'/';src=open(S+'b3d/kedusha.py').read();fmt=sys.argv[1]
sys.argv=['x',fmt,'1','10','1','0'];sys.path.insert(0,S+'b3d')
src=src.replace("nx,ny=(2100,1310) if D else (1380,1980)","nx,ny=2,2").split("if __name__=='__main__':")[0].replace('__file__',repr(S+'b3d/kedusha.py'))
exec(src)
import numpy as np
R=[];s.render.use_motion_blur=False
for k in range(N*6):
    pose(k/6);R.append(np.array(c.matrix_basis if False else (c.rotation_euler.to_matrix().to_4x4())));R[-1][:3,3]=np.array(c.location)
bpy.context.view_layer.update()
np.savez(S+f'v/tmp/kcam-{fmt}.npz',cam=np.array(R),phone=np.array(sc.matrix_world),lens=c.data.lens,M=M,SW=SW,SH=SH,W=W,H=H,light=np.array([where(k/6) for k in range(N*6)]),rise=np.array([rise(k/6) for k in range(N*6)]))
for o in p.children_recursive if hasattr(p,'children_recursive') else []:print(o.name,[round(v/M,2) for v in o.dimensions],[round(v/M,2) for v in o.matrix_world.translation])
