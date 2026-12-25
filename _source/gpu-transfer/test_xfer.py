"""python3 test_xfer.py: sends made-up files through a store that misbehaves on purpose, stops half way, goes on, and compares every byte. Nothing leaves this machine."""
import http.server,threading,random,subprocess,os,sys,tempfile,time,signal
H=os.path.dirname(os.path.abspath(__file__));X=[sys.executable,'-B',H+'/xfer.py'];mode={'m':'bad'};D={};random.seed(7)
class S(http.server.BaseHTTPRequestHandler):
    protocol_version='HTTP/1.1'
    def log_message(s,*a):pass
    def out(s,c,b):s.send_response(c);s.send_header('Content-Length',str(len(b)));s.end_headers();s.wfile.write(b)
    def do_PUT(s):
        if s.headers.get('Transfer-Encoding')=='chunked':
            b=b''
            while True:
                n=int(s.rfile.readline().split(b';')[0],16);b+=s.rfile.read(n);s.rfile.readline()
                if not n:break
        else:b=s.rfile.read(int(s.headers['Content-Length']))
        r=random.random()
        if mode['m']=='dead' or r<.2:return s.out(500,b'no')
        if r<.3:s.close_connection=True;s.connection.close();return
        k='/%x'%random.getrandbits(60);D[k]=b[:-1]+b'?' if r<.36 else b;s.out(200,f'http://127.0.0.1:{P}{k}\n'.encode())
    def do_GET(s):
        b=D[s.path];r=random.random()
        if r<.12:return s.out(500,b'no')
        if r<.22:s.send_response(200);s.send_header('Content-Length',str(len(b)));s.end_headers();s.wfile.write(b[:len(b)//2]);s.close_connection=True;return
        s.out(200,b)
V=http.server.ThreadingHTTPServer(('127.0.0.1',0),S);P=V.server_port;threading.Thread(target=V.serve_forever,daemon=True).start()
T=tempfile.mkdtemp();src,st,got=T+'/src',T+'/state',T+'/got';os.makedirs(src+'/full');names=[]
for i in range(40):n=f'full/{i:03d}.png';open(f'{src}/{n}','wb').write(os.urandom(random.randint(20000,90000)));names.append(n)
open(src+'/full/large.bin','wb').write(os.urandom(700000));open(src+'/full/none.txt','wb').close();names+=['full/large.bin','full/none.txt']
env=dict(os.environ,STORES=f'http://127.0.0.1:{P}',PART='250000',PAUSE='.02',PER_MINUTE='9999',PER_HOUR='9999',CUT='20',NO_PROXY='127.0.0.1',no_proxy='127.0.0.1');I='\n'.join(names).encode()
def run(*a,inp=None,**e):r=subprocess.run(X+list(a),input=inp,capture_output=True,env=dict(env,**e));return r.returncode,r.stdout.decode()
assert run('probe',st)[0]==0
p=subprocess.Popen(X+['send',src,st],stdin=subprocess.PIPE,stdout=subprocess.PIPE,env=env);p.stdin.write(I);p.stdin.close()
while b'part 4 of' not in (l:=p.stdout.readline()):pass
p.send_signal(signal.SIGKILL);p.wait();print('killed after part 4')
c,o=run('send',src,st,inp=I);assert c==0,o;assert ' files are there already' in o and '] 0 files are there' not in o,o;print(o.splitlines()[0])
link=[l.split()[1] for l in o.splitlines() if l.startswith('INDEX')][-1]
for k in range(5):
    c,o=run('get',link,got)
    if c==0:break
assert c==0,o;assert all(open(f'{src}/{n}','rb').read()==open(f'{got}/{n}','rb').read() for n in names);print('every byte the same after',k+1,'runs of get')
open(got+'/full/005.png','r+b').write(b'xx');os.remove(got+'/full/large.bin')
for k in range(5):
    if run('get',link,got)[0]==0:break
assert open(got+'/full/005.png','rb').read()==open(src+'/full/005.png','rb').read() and os.path.getsize(got+'/full/large.bin')==700000;print('a damaged and a missing file were put right')
mode['m']='dead';t=time.time();open(src+'/late','wb').write(b'x'*9);c,o=run('send',src,st,inp=b'late',CUT='3');assert c==3 and 'CUT OFF' in o and time.time()-t<15,(c,o);print('a dead store: cut off in %.0f s, code 3'%(time.time()-t))
import json;open(T+'/evil','w').write(json.dumps(dict(part=1,sha='',size=1,url=env['STORES']+'/a',segs=[['../../x',0,1]],files={},whole=[])));assert run('get',T+'/evil',got)[0]==3;print('a name that leads out of the folder is refused');
h=T+'/hour';os.makedirs(h);json.dump([time.time()-3596]*3,open(h+'/uploads.json','w'));mode['m']='good';t=time.time();c,o=run('probe',h,PER_HOUR='3',CUT='60');assert c==0 and 3<time.time()-t<40,(c,o,time.time()-t);assert len(json.load(open(h+'/uploads.json')))>=1;print('three uploads of an earlier run fill the hour: it waited %.0f s and went on'%(time.time()-t))
print('ALL PASSED')
