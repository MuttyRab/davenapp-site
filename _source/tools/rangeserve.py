# a plain preview that answers byte ranges as GitHub Pages does (Safari plays no video without them): rangeserve.py <port> <folder>
import http.server,sys,os,re,functools
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
    def send_head(self):
        r=re.match(r'bytes=(\d+)-(\d*)$',self.headers.get('Range') or '');p=self.translate_path(self.path)
        if not r or not os.path.isfile(p):return super().send_head()
        n=os.path.getsize(p);a=int(r[1]);b=min(int(r[2] or n-1),n-1);f=open(p,'rb');f.seek(a);self.send_response(206);self.send_header('Content-Type',self.guess_type(p));self.send_header('Accept-Ranges','bytes');self.send_header('Content-Range',f'bytes {a}-{b}/{n}');self.send_header('Content-Length',str(b-a+1));self.end_headers()
        import io;d=f.read(b-a+1);f.close();return io.BytesIO(d)
class S(http.server.ThreadingHTTPServer):daemon_threads=True
S(('127.0.0.1',int(sys.argv[1])),functools.partial(H,directory=sys.argv[2])).serve_forever()
