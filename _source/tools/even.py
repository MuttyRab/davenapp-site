# is a film smooth? how much changes from each picture to the next; a jump or a held picture stands out. even.py <file> [out.png cols frames...]
import sys,subprocess,numpy as np
from PIL import Image
f=sys.argv[1];w,h=[int(v) for v in subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','csv=p=0',f]).decode().strip().strip(',').split(',')]
a=np.frombuffer(subprocess.check_output(['ffmpeg','-loglevel','error','-i',f,'-vf','scale=480:-2','-f','rawvideo','-pix_fmt','gray','-']),np.uint8);H=round(480*h/w/2)*2;a=a.reshape(-1,H,480).astype(np.float32)
d=np.abs(np.diff(a,axis=0)).mean((1,2));print(f.split('/')[-1],w,h,len(a),'pictures; change mean %.2f max %.2f'%(d.mean(),d.max()));j=[(i+1,round(float(d[i]),2),round(float(np.median(d[max(0,i-4):i+5])),2)) for i in range(len(d)) if d[i]>2.2*np.median(d[max(0,i-4):i+5])+.35];print('  jumps:',j or 'none');print('  first to last (a loop closes when small): %.2f'%np.abs(a[0]-a[-1]).mean())
