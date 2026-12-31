# serves any released version straight from git: /<sha>/path. Nothing is written to the disk
import http.server,subprocess,mimetypes
R='/home/user/davenapp-site'
class H(http.server.BaseHTTPRequestHandler):
    def log_message(s,*a): pass
    def do_GET(s):
        sha,_,path=s.path.split('?')[0].lstrip('/').partition('/');path=path or 'index.html'
        if path.endswith('/'): path+='index.html'
        r=subprocess.run(['git','-C',R,'show',sha+':'+path],capture_output=True);ok=r.returncode==0;b=r.stdout if ok else b''
        t={'avif':'image/avif','js':'text/javascript','css':'text/css','woff2':'font/woff2','html':'text/html; charset=utf-8'}.get(path.rsplit('.',1)[-1],mimetypes.guess_type(path)[0] or 'application/octet-stream')
        try: s.send_response(200 if ok else 404);s.send_header('content-type',t);s.send_header('content-length',str(len(b)));s.send_header('cache-control','max-age=600');s.end_headers();s.wfile.write(b)
        except Exception: pass
http.server.ThreadingHTTPServer(('',8870),H).serve_forever()
