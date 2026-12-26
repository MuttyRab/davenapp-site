# which processor renders, where the pictures go, and how long each took. Nothing here touches samples, bounces, noise threshold, seed or colour.
# DAVEN_DEVICE=CPU|OPTIX|CUDA   DAVEN_OUT=<folder>   DAVEN_LOG=<file, one json line a frame>   DAVEN_THREADS=<n>   DAVEN_SEED=<n>   DAVEN_OIDN=CPU|GPU
import os,json,time,contextlib
import bpy
E=os.environ.get
def OUT(path,S):
    o=E('DAVEN_OUT');p=os.path.join(o,os.path.relpath(path,S)) if o else path
    os.makedirs(os.path.dirname(p),exist_ok=True);return p
def use(s):
    k=E('DAVEN_DEVICE','CPU').upper();c=s.cycles
    if E('DAVEN_THREADS'):s.render.threads=int(E('DAVEN_THREADS'))
    if E('DAVEN_SEED'):c.seed=int(E('DAVEN_SEED'))
    if k=='CPU':c.device='CPU';return
    p=bpy.context.preferences.addons['cycles'].preferences;p.compute_device_type=k;p.get_devices();n=0
    for d in p.devices:d.use=d.type==k;n+=d.use                      # the card alone: a slow processor beside it holds it back
    if not n:raise SystemExit(f'no {k} device found; not falling back to the processor')
    c.device='GPU'
    if hasattr(c,'denoising_use_gpu'):c.denoising_use_gpu=E('DAVEN_OIDN','GPU').upper()=='GPU'   # the same OpenImageDenoise model either way
@contextlib.contextmanager
def timed(path):
    t=time.time();yield;d=time.time()-t
    if E('DAVEN_LOG'):open(E('DAVEN_LOG'),'a').write(json.dumps({'frame':os.path.basename(os.path.dirname(path))+'/'+os.path.basename(path),'s':round(d,3),'end':round(time.time(),3)})+'\n')
