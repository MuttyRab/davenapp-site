# the site as GitHub Pages serves it: parts of a file on request, several answers at once
import http.server,os,re,sys
os.chdir(sys.argv[2] if len(sys.argv)>2 else '/home/user/davenapp-site')
class H(http.server.SimpleHTTPRequestHandler):
    protocol_version='HTTP/1.1'
    def log_message(self,*a):pass
    def do_GET(self):
        m=re.match(r'bytes=(\d+)-(\d*)$',self.headers.get('Range','') or '');p=self.translate_path(self.path)
        if not m or not os.path.isfile(p):
            try:return super().do_GET()
            except (BrokenPipeError,ConnectionResetError):self.close_connection=True;return
        n=os.path.getsize(p);a=int(m[1]);z=min(n-1,int(m[2] or n-1));self.send_response(206);self.send_header('Content-Type',self.guess_type(p));self.send_header('Content-Range',f'bytes {a}-{z}/{n}');self.send_header('Accept-Ranges','bytes');self.send_header('Content-Length',str(z-a+1));self.end_headers()
        try:
            with open(p,'rb') as f:
                f.seek(a);left=z-a+1
                while left:
                    b=f.read(min(65536,left));self.wfile.write(b);left-=len(b)
        except (BrokenPipeError,ConnectionResetError):self.close_connection=True
http.server.ThreadingHTTPServer(('127.0.0.1',int(sys.argv[1])),H).serve_forever()
