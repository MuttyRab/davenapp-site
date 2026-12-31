#!/usr/bin/env python3
"""getparts.py <INDEX link or file> <folder>: fetch a tar that was cut into parts, check every part and the whole, then unpack it.
The index is text: any line with a SHA-256 and an https link is a part (in the order of their names); the line with a SHA-256 and no link is the whole tar.
Parts already here with the right sum are not fetched again. Nothing is unpacked unless the whole sum is right."""
import sys,re,os,hashlib,subprocess,tarfile,json,urllib.parse
src,out=sys.argv[1:3];P=os.path.join(out,'parts');os.makedirs(P,exist_ok=True)
def curl(u,to):return subprocess.run(['curl','-fsSL','--proto','=https','--proto-redir','=https','--retry','4','--retry-delay','10','--connect-timeout','20','-m','900','-o',to,'--',u]).returncode==0
ix=os.path.join(out,'INDEX')
if src.startswith('https://'):
    if not curl(src,ix+'.new'):sys.exit('the index could not be fetched')
    os.replace(ix+'.new',ix)
elif os.path.abspath(src)!=os.path.abspath(ix):open(ix,'wb').write(open(src,'rb').read())
parts=[];whole=[]
for l in open(ix,errors='replace'):
    h=re.search(r'\b[0-9a-fA-F]{64}\b',l)
    if not h:continue
    u=re.search(r'https://[^\s"\'<>,]+',l);rest=l.replace(h[0],' ').replace(u[0] if u else '\0',' ')
    names=[w for w in re.findall(r'[A-Za-z0-9][\w.-]*',rest) if not w.isdigit()];n=os.path.basename(names[-1]) if names else (os.path.basename(urllib.parse.urlparse(u[0]).path) if u else 'whole')
    size=[int(w) for w in re.findall(r'(?<![\w.])\d{4,}(?![\w.])',rest)]
    (parts if u else whole).append(dict(sha=h[0].lower(),name=n,url=u and u[0],size=size[0] if size else None))
key=lambda p:[int(x) if x.isdigit() else x for x in re.split(r'(\d+)',p['name'])]
parts.sort(key=key)
if len({p['name'] for p in parts})!=len(parts):sys.exit('two parts share a name; not guessing their order')
print(len(parts),'parts;',len(whole),'whole sum;','hosts',sorted({urllib.parse.urlparse(p['url']).hostname for p in parts}))
if not parts:sys.exit('no parts in the index')
def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        while b:=f.read(1<<20):h.update(b)
    return h.hexdigest()
bad=0
for p in parts:
    f=os.path.join(P,p['name'])
    if os.path.exists(f) and sha(f)==p['sha']:continue
    if not curl(p['url'],f+'.tmp'):print('NOT FETCHED',p['name']);bad+=1;continue
    if sha(f+'.tmp')!=p['sha'] or p['size'] not in(None,os.path.getsize(f+'.tmp')):print('DIFFERS',p['name'],os.path.getsize(f+'.tmp'));bad+=1;os.remove(f+'.tmp');continue
    os.replace(f+'.tmp',f);print('ok',p['name'],flush=True)
if bad:sys.exit(f'{bad} of {len(parts)} parts missing or wrong; run again to fetch only those')
if len(whole)!=1:sys.exit('all parts are right, but the index must give exactly one sum for the whole tar')
class Join:
    def __init__(s):s.i=0;s.f=None
    def read(s,n=-1):
        o=b''
        while n<0 or len(o)<n:
            if s.f is None:
                if s.i==len(parts):break
                s.f=open(os.path.join(P,parts[s.i]['name']),'rb');s.i+=1
            b=s.f.read(1<<20 if n<0 else n-len(o))
            if not b:s.f.close();s.f=None;continue
            o+=b
        return o
h=hashlib.sha256();j=Join()
while b:=j.read(1<<20):h.update(b)
if h.hexdigest()!=whole[0]['sha']:sys.exit('THE WHOLE TAR DIFFERS: '+h.hexdigest())
print('whole tar right')
to=os.path.join(out,'unpacked');os.makedirs(to,exist_ok=True)
with tarfile.open(fileobj=Join(),mode='r|*') as t:t.extractall(to,filter='data')
print('unpacked to',to)
