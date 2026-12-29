# builds the portable render-only bundle from the working scene scripts. Only paths, the device and a timer change.
# usage: mkbundle.py <folder to build>
import sys,os,re,shutil,hashlib,json,lzma
import numpy as np
S='/tmp/claude-0/s/286183541315/scratchpad/';B=os.path.abspath(sys.argv[1])+'/'
OLD="/tmp/claude-0/s/286183541315/scratchpad/"
if os.path.exists(B):shutil.rmtree(B)
for d in('b3d','win','stone','cap3','ref','skies'):os.makedirs(B+d)
HERE="import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))"
def once(s,a,b,n=1):
    assert s.count(a)==n,(a[:60],s.count(a));return s.replace(a,b)
for n in('kit','room','seforim','things','watch','times','track4','num3','day','dayhi','sun4','dawn','slate5','window'):
    s=open(S+f'b3d/{n}.py').read()
    s=s.replace(f"import sys,json;sys.path.insert(0,'{OLD}b3d')",HERE+";import json").replace(f"import sys;sys.path.insert(0,'{OLD}b3d')",HERE)
    if n=='kit':
        s=once(s,f"S='{OLD}'","S=os.path.join(os.environ.get('DAVEN_ROOT') or os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'')\nfrom device import OUT,use,timed")
        s=once(s,"    w_=bpy.data.worlds.new('w')","    use(s)\n    w_=bpy.data.worlds.new('w')")
        s=once(s,"    s=bpy.context.scene;s.render.filepath=path\n","    path=OUT(path,S);s=bpy.context.scene;s.render.filepath=path\n")
        s=once(s,"    bpy.ops.render.render(write_still=True)","    with timed(path):bpy.ops.render.render(write_still=True)")
    s=re.sub(r"open\(S\+(f'[^']*'),'w'\)",r"open(OUT(S+\1,S),'w')",s)
    if n in('sun4','num3'):   # DAVEN_RAILS=1 gives back the two window rails, only to match reference frames made before they were taken out
        s=once(s,'gw(u),gh,(1,1))' if n=='sun4' else '250,290,(1,1),800)','gw(u),gh,RAILS)' if n=='sun4' else '250,290,RAILS,800)')
        s=s.replace('from room import *' if n=='sun4' else 'from things import *',('from room import *' if n=='sun4' else 'from things import *')+"\nRAILS=(1,3) if os.environ.get('DAVEN_RAILS')=='1' else (1,1)",1)
    assert OLD[:-1] not in s,n
    open(B+f'b3d/{n}.py','w').write(s)
for f in('device.py',):shutil.copy(S+'gpu/src/'+f,B+'b3d/'+f)
for f in('bench.py','run.py','compare.py','setup.sh','unpack.py','README.md','remaining.json','cpu-baseline.json'):
    if os.path.exists(S+'gpu/src/'+f):shutil.copy(S+'gpu/src/'+f,B+f)
shutil.copy(S+'frank500.ttf',B);shutil.copy('/home/user/davenapp-site/assets/fonts/OFL-FrankRuhlLibre.txt',B)
shutil.copy(S+'cap3/shalom.png',B+'cap3/')
for f in('desk','port'):shutil.copy(S+f'stone/both-{f}.png',B+'stone/')
def sky(i,o):
    a=np.load(S+f'win/sky-{i:02d}.npy');b=a.view(np.uint16).transpose(2,0,1);d=np.diff(b,axis=2,prepend=np.zeros_like(b[:,:,:1])).astype(np.uint16)
    open(o,'wb').write(lzma.compress(np.concatenate([(d>>8).astype(np.uint8).ravel(),(d&255).astype(np.uint8).ravel()]).tobytes(),preset=2));return hashlib.sha256(a.tobytes()).hexdigest()
sums={}
for i in(json.loads(sys.argv[2]) if len(sys.argv)>2 else [1,18]):sums[f'{i:02d}']=sky(i,B+f'skies/sky-{i:02d}.xz')
json.dump(sums,open(B+'skies/sums.json','w'),indent=0)
REF=json.load(open(S+'gpu/src/refs.json'))
for name,src in REF.items():
    if os.path.exists(S+src):os.makedirs(os.path.dirname(B+'ref/'+name),exist_ok=True);shutil.copy(S+src,B+'ref/'+name)
    else:print('no reference yet:',src)
