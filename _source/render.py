#!/usr/bin/env python3
"""Resumable render queue. Each job has a marker in state/. A finished job is never rendered again.
   python3 render.py          run what is left
   python3 render.py status   list done and left
   Remove state/<job>.done to force one job again."""
import os,subprocess,sys,time
S=os.path.dirname(os.path.abspath(__file__))+'/'
P=S+'bl/bin/python'
# name, script and arguments, output, asset modes to encode afterwards
J=[('set-desk','shelf.py set desk 72 100 4','look/set-desk.png','books'),
('free-desk','shelf.py free desk 72 100 4','look/free-desk.png','books'),
('panel','panel.py 128 100 4','look/panel.png','board'),
('free-port','shelf.py free port 72 100 4','look/free-port.png','books'),
('set-port','shelf.py set port 72 100 4','look/set-port.png','books'),
('desk-desk','flatd.py desk 64 100 4','look/desk-desk.png','books'),
('desk-port','flatd.py port 64 100 4','look/desk-port.png','books')]
J+=[(f'slate-{w}-{f}',f'slate.py {w} {f} 48 100 4',f'stone/d-{w}-{f}.png','slate') for w in('ash','sef') for f in('port','desk')]
J+=[('menorah-desk','menorah.py desk 24 100 4','exr/menorah-desk-candles.exr','art'),('menorah-port','menorah.py port 24 100 4','exr/menorah-port-candles.exr','art'),
('watch2-desk','watch2.py desk 32 100 4','look/watch2-desk.png','covers'),('watch2-port','watch2.py port 32 100 4','look/watch2-port.png','covers'),
('wall-desk','wall.py desk 24 100 4','look/wall-desk.png','covers'),('wall-port','wall.py port 24 100 4','look/wall-port.png','covers'),('candle','candle.py 48 4','exr/candle.exr','covers'),
('hi-desk','dayhi.py desk s0/36,candles,fill,s10/36,s25/36 14 150 4','exr/hi-desk-s25of36.exr','fine'),('hi-port','dayhi.py port s0/36,candles,fill,s10/36,s25/36 14 133 4','exr/hi-port-s25of36.exr','fine')]
done=lambda n:os.path.exists(S+f'state/{n}.done')
if sys.argv[1:]==['status']:
    for n,c,o,a in J:print('done' if done(n) else 'LEFT',n)
    sys.exit()
for n,c,o,a in J:
    if done(n):continue
    t=time.time();r=subprocess.run([P,S+'b3d/'+c.split()[0],*c.split()[1:]],stdout=open(S+f'state/{n}.log','w'),stderr=subprocess.STDOUT)
    if r.returncode==0 and os.path.exists(S+o) and os.path.getmtime(S+o)>=t:
        open(S+f'state/{n}.done','w').write(f'{int(time.time()-t)}s {c}\n');print('done',n,int(time.time()-t),'s',flush=True)
    else:print('FAILED',n,flush=True)
print('QUEUE EMPTY',flush=True)
