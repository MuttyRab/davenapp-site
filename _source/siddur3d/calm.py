# The cover's shine, evened out without rendering the scene again (28 December 2026). python calm.py <spp> <threads> <desk|port> <folder of the pictures> <out folder> <moments>
# While the cover tips back, tame() in open.py damped its shine in one go, and the shine that was left still rose and fell with the angle: pale, deep, pale, deep. The shine is light added to the rest, so
# only what changes is rendered: the direct light (one bounce, for the table) twice with the same samples, damped as it was and damped as it should be; the difference is added to the lossless picture.
# want_(k): how much shine a moment should show, from the shelf's own down to that of the lying book, never up again. have: what it shows (measured: red of the lit leather above its own red).
import sys,os,json
H_=os.path.dirname(os.path.abspath(__file__));spp,th,F,SRC,CALM_,WANT_=sys.argv[1],sys.argv[2],sys.argv[3],os.path.abspath(sys.argv[4]),os.path.abspath(sys.argv[5]),sys.argv[6].split(',')
sys.argv=['open.py',spp,'100',th,F,CALM_,'none'];__file__=H_+'/open.py';src__=open(__file__).read();exec(compile(src__[:src__.index('import time\nfor n in want:')],__file__,'exec'))
import OpenEXR,numpy as np,time
BASE=.0165;MEAS=json.load(open(CALM_+'/shine.json'))[F];ks=0
def want_(k,h0,h1):x=min(1,max(0,k/8.5));return h0+(h1-h0)*(x*x*(3-2*x))
h0=MEAS['1']-BASE;h0*=1.03;h1=min(MEAS['9'],MEAS['9.5'])-BASE
def damp(k):return 1-(1-TAME)*soft(k/3.2)*(1-soft((k-8.5)/3.5))
def put(f):
    global SK
    if SK is None:SK=skins()
    for n,a,b,_ in SK:n.inputs['Specular IOR Level'].default_value=a*f;n.inputs['Coat Weight'].default_value=b*f
def shot(p):
    s.render.filepath=p;bpy.ops.render.render(write_still=True);c=OpenEXR.File(p,separate_channels=True).parts[0].channels;return np.stack([c[k].pixels.astype(np.float32) for k in 'RGB'],-1)
cy_=s.cycles;cy_.use_denoising=False;cy_.use_adaptive_sampling=False;cy_.max_bounces=1;cy_.samples=int(spp);cy_.seed=7
for n in WANT_:
    k=float(n[1:]);dst=f'{CALM_}/{F}-{n}'
    if os.path.exists(dst+'.npz'):continue
    t0=time.time();f0=damp(k);have=MEAS[f'{k:g}']-BASE;f1=min(1.,f0*want_(k,h0,h1)/have);pose(k/(NO-1));put(f0);a=shot(dst+'-a.exr');put(f1);b=shot(dst+'-b.exr')
    np.savez_compressed(dst+'.part.npz',d=(b-a).astype(np.float16));os.replace(dst+'.part.npz',dst+'.npz');os.remove(dst+'-a.exr');os.remove(dst+'-b.exr');print('CALM',F,n,'damped %.3f -> %.3f'%(f0,f1),round(time.time()-t0),'s',flush=True)
