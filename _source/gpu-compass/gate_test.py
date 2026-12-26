#!/usr/bin/env python3
# gate_test.py: what the gate lets through, on the bundle's own references with a spot of the kind the first two cards made
import os,sys,shutil,tempfile,subprocess,numpy as np
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__));bad=0
def case(name,spoil,want,frm):
    global bad
    d=tempfile.mkdtemp();b=d+'/b';shutil.copytree(H+'/ref',b)
    for f in spoil:
        a=np.asarray(Image.open(f'{b}/{f}.png').convert('RGB')).copy();a[480:500,290:320]=np.clip(a[480:500,290:320].astype(int)+(40 if a[480:500,290:320].mean()<128 else -40),0,255);Image.fromarray(a).save(f'{b}/{f}.png')
    p=subprocess.run([sys.executable,H+'/gate.py',H+'/ref',b,d+'/from.txt'],capture_output=True,text=True);g=open(d+'/from.txt').read().strip() if os.path.exists(d+'/from.txt') else ''
    ok=p.returncode==want and g==frm;bad+=not ok;print('ok  ' if ok else 'BAD ',name,'|',p.stdout.strip().splitlines()[-1],'|',g);shutil.rmtree(d)
case('all the same',[],0,'desk=0,port=0 194')
case('the opening refused, as on 24 December',['desk-000','port-000'],0,'desk=8,port=12 174')
case('two of the opening refused',['desk-000','desk-008','port-000','port-012'],0,'desk=20,port=28 146')
case('only two references left on one side',['port-028'],0,'desk=0 97')
case('a refusal in the middle of both',['desk-060','port-028'],1,'')
case('the last picture refused',['desk-096','port-096'],1,'')
sys.exit(bool(bad))
