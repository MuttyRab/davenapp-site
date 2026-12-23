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
ST=['day-tue','day-chan','day-purim','day-av','day-teshuva','day-hoshana','lean','kos','lie','stack','teh','nun','faq','support','contact','share','privacy','404']
J+=[(f'glow-{n}',f'{a}.py {f} glow {x}',f'exr/{"hi-" if a=="dayhi" else ""}{f}-glow.exr','') for n,a,f,x in(('desk','day','desk','32 100 4'),('port','day','port','32 100 4'),('hi-desk','dayhi','desk','20 150 4'),('hi-port','dayhi','port','20 133 4'))]
J+=[(f'glow-menorah-{f}',f'menorah.py {f} 32 100 4 glow',f'exr/menorah-{f}-glow.exr','') for f in('desk','port')]
J+=[(f'st-{n}-{f}',f'still.py {n} {f} 26 70 4',f'look/st-{n}-{f}.png','stills') for n in ST for f in('desk','port')]
J+=[(f'watchB-{f}',f'watch.py {f} 40 100 4',f'look/watch-{f}.png','art') for f in('desk','port')]+[(f'watch2B-{f}',f'watch2.py {f} 32 70 4',f'look/watch2-{f}.png','covers') for f in('desk','port')]
J+=[(f'sky2-{k}',f'sky2.py 26 70 4 {k}',f'look/sky2-{k}.png','sky') for k in('day','late','shkiah','dusk','night','dawn','netz','morning')]
J+=[(f'num2-{a}',f'num2.py 22 100 4 {",".join(map(str,range(a,a+5)))}',f'num2/{a+4}.png','num') for a in range(1,30,5)]
J+=[(f'slateB-{w}',f'slate.py {w} desk 36 100 4',f'stone/d-{w}-desk.png','slate') for w in('ash','sef','blank')]+[('panelC','panel.py 128 100 4','look/panel.png','board')]
# second pass: everything that went out at 70% again at full size, into the same files
J+=[(f'hq-{n}-{f}',f'still.py {n} {f} 26 100 4',f'look/st-{n}-{f}.png','stills') for n in ST if not n.startswith('day-') for f in('desk','port')]+[(f'hq-sky-{k}',f'sky2.py 26 100 4 {k}',f'look/sky2-{k}.png','sky') for k in('day','late','shkiah','dusk','night','dawn','netz','morning')]+[(f'hq-watch2-{f}',f'watch2.py {f} 32 100 4',f'look/watch2-{f}.png','covers') for f in('desk','port')]
FIRST=['slateB','panelC','watchB','st-day','sky2','num2-1','st-lean','watch2B','st-lie','st-nun','st-stack','st-teh','st-kos','st-support','st-faq','st-contact','st-share','st-404','st-privacy','num2','hq-sky','hq-']
J.sort(key=lambda j:next((i for i,p in enumerate(FIRST) if j[0].startswith(p)),99))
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
