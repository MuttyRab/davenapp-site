#!/usr/bin/env python3
# renders whole scenes at the site's settings; skips frames that exist, so it can be stopped and started.
# run.py --device OPTIX [--out out] [scene ...]      scenes: shelf shelfhi num hero sundesk sunport dawn golddesk goldport window
import os,sys,time,subprocess,argparse
H=os.path.dirname(os.path.abspath(__file__));P=sys.executable
r=lambda a,b:list(range(a,b))
J={ # scene: [(script, words before the frame list, words after it, frames, how a frame is written on the command line, its file)]
 'shelf':[('track4',['26','75','{t}','118'],[],r(0,118),'{}','track4/{:03d}.png')],
 'shelfhi':[('track4',['40','125','{t}','118'],['track4hi'],[0,117],'{}','track4hi/{:03d}.png')],
 'num':[('num3',['48','100','{t}'],[],r(1,31),'{}','num3/{}.png')],
 'hero':[('day',['desk'],['14','100','{t}'],[0],'s0/36','exr/desk-s0of36.exr'),('day',['port'],['14','100','{t}'],[0],'s0/36','exr/port-s0of36.exr'),('dayhi',['desk'],['14','150','{t}'],[0],'s0/36','exr/hi-desk-s0of36.exr'),('dayhi',['port'],['14','133','{t}'],[0],'s0/36','exr/hi-port-s0of36.exr')],
 'sundesk':[('sun4',['desk'],['12','80','{t}'],r(0,106),'s{}/106','sun/desk-{:03d}.exr')],'sunport':[('sun4',['port'],['12','80','{t}'],r(0,106),'s{}/106','sun/port-{:03d}.exr')],
 'dawn':[('dawn',['desk','40','100','{t}'],[],r(1,8),'{}','dawn/desk-{:02d}.png'),('dawn',['port','40','100','{t}'],[],r(1,8),'{}','dawn/port-{:02d}.png')],
 'golddesk':[('slate5',['desk','24','100','{t}'],[],r(0,64),'{}','gold5/desk-{:02d}.png')],'goldport':[('slate5',['port','24','100','{t}'],[],r(0,64),'{}','gold5/port-{:02d}.png')],
 'window':[('window',['desk','20','72','{t}'],[],r(0,37),'{}','win/desk-{:02d}.png'),('window',['port','20','80','{t}'],[],r(0,37),'{}','win/port-{:02d}.png')]}
def go(scene,out,env,threads,only=None,part=None):
    # one process a script, so the scene is built once; gives back the seconds the whole process took
    T=0;R=[]
    for k,(script,a,b,fr,fmt,file) in enumerate(J[scene]):
        if part is not None and k!=part:continue
        todo=[i for i in(only or fr) if not os.path.exists(os.path.join(out,file.format(i)))]
        if not todo:continue
        f=lambda q:[x.replace('{t}',str(threads)) for x in q]
        t=time.time();subprocess.run([P,f'{H}/b3d/{script}.py',*f(a),','.join(fmt.format(i) for i in todo),*f(b)],check=True,env=env,stdout=subprocess.DEVNULL);d=time.time()-t;T+=d;R.append((script,len(todo),round(d,2)))
    return T,R
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--device',default='OPTIX');p.add_argument('--out',default=H+'/out');p.add_argument('scenes',nargs='*');q=p.parse_args()
    th=os.cpu_count() or 4;env={**os.environ,'DAVEN_DEVICE':q.device,'DAVEN_OUT':os.path.abspath(q.out),'DAVEN_LOG':os.path.abspath(q.out)+'/frames.jsonl','DAVEN_THREADS':str(th)};os.makedirs(q.out,exist_ok=True);t0=time.time()
    for s in q.scenes or list(J):T,R=go(s,os.path.abspath(q.out),env,th);print(f'{s}: {T:.1f} s',R,flush=True)
    print(f'all: {(time.time()-t0)/60:.1f} min')
