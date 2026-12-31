# builds the release 9 bundle: the scene kit as it is, only paths, the device and a timer changed
import os,re,shutil,sys
S='/tmp/claude-0/s/286183541315/scratchpad/';B=S+'gpu/r9/';G='/home/user/davenapp-site/_source/gpu-dates/'
HERE="import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))"
def once(s,a,b):assert s.count(a)==1,(a[:70],s.count(a));return s.replace(a,b)
for n in('kit','room','seforim','things','watch','times'):
    s=open(S+f'b3d/{n}.py').read()
    s=s.replace(f"import sys,json;sys.path.insert(0,'{S}b3d')",HERE+";import json").replace(f"import sys;sys.path.insert(0,'{S}b3d')",HERE)
    if n=='kit':
        s=once(s,f"S='{S}'","S=os.path.join(os.environ.get('DAVEN_ROOT') or os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'')\nfrom device import OUT,use,timed")
        s=once(s,"    w_=bpy.data.worlds.new('w')","    use(s)\n    w_=bpy.data.worlds.new('w')")
        s=once(s,"    s=bpy.context.scene;s.render.filepath=path\n","    path=OUT(path,S);s=bpy.context.scene;s.render.filepath=path\n")
        s=once(s,"    bpy.ops.render.render(write_still=True)","    with timed(path):bpy.ops.render.render(write_still=True)")
    assert S[:-1] not in s,n;open(B+f'b3d/{n}.py','w').write(s)
for f in('b3d/device.py','compare.py','setup.sh','frank500.ttf','frank-latin.ttf','OFL-FrankRuhlLibre.txt'):shutil.copy(G+f,B+f)
for f in('desk','port'):
    for c in'as':shutil.copy(S+f'stone/ked2-{f}-{c}.png',B+'stone/')
print('bundle ok')
