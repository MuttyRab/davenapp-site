#!/usr/bin/env python3
"""Pictures from a rented machine to here, in small checked parts. Only the standard library and curl.

  xfer.py probe <state folder>                          there and back with one part of the real size; refuses the machine if that is slow or broken
  xfer.py send  <folder> <state folder> < names         sends what has not been sent (names relative to the folder), one part after another, and prints an INDEX link
  xfer.py get   <INDEX link or file> <folder>           fetches what is not here yet, checks every part and every file; may be run as often as wanted

A part is at most PART bytes and stands alone: one that is lost costs a few pictures, never the batch. What has arrived is written to <state>/sent.jsonl
at once, so a machine that was stopped and started goes on where it was. Codes: 0 done, 3 cut off (what is finished stays on the disk), 1 wrong use."""
import sys,os,json,time,tempfile,hashlib,subprocess,random,collections
E=os.environ.get;PART=int(E('PART','5000000'));STORES=E('STORES','https://qurl.sh').split();CUT=int(E('CUT','600'));TRIES=int(E('TRIES','6'));MINUTE=int(E('PER_MINUTE','8'));PAUSE=float(E('PAUSE','5'));SLOW=float(E('SLOWEST','60'))
def say(*a):print('[xfer]',*a,flush=True)
sha=lambda b:hashlib.sha256(b).hexdigest()
class Off(Exception):pass
HOUR=int(E('PER_HOUR','45'));KEEP=E('KEEP','24h');asked=collections.deque();book=[None]
def ledger(state):                                                                           # every upload of the last hour, also those of an earlier run on this machine
    os.makedirs(state,exist_ok=True);book[0]=state+'/uploads.json';asked.clear()
    try:asked.extend(json.load(open(book[0])))
    except FileNotFoundError:pass
    except ValueError:say('the list of uploads cannot be read, counting from now')
def note(p,s):                                                                                 # whole or not at all: a machine can be stopped in the middle of a word
    with open(p+'.part','w') as f:f.write(s);f.flush();os.fsync(f.fileno())
    os.replace(p+'.part',p)
def turn():                                                                                  # the store takes 10 uploads a minute and 50 an hour from one address (its own documentation): stay under both instead of being refused
    while True:
        now=time.time()
        while asked and asked[0]<now-3600:asked.popleft()
        m=[t for t in asked if t>now-60];wait=max(m[0]+61-now if len(m)>=MINUTE else 0,asked[0]+3601-now if len(asked)>=HOUR else 0)
        if wait<=0:break
        wait>61 and say(f'{len(asked)} uploads in the last hour: waiting {wait/60:.0f} min for the store');time.sleep(wait)
    asked.append(now);book[0] and note(book[0],json.dumps(list(asked)))
def curl(*a,limit=240):
    '-T' in a and turn()                                                                                   # HTTP/1.1: the long HTTP/2 upload is what broke. A transfer that stands still for 40 s is given up
    r=subprocess.run(['curl','-sS','--http1.1','--connect-timeout','20','--speed-limit','15000','--speed-time','40','-m',str(limit),'-w','\n%{http_code}',*a],capture_output=True)
    body,_,code=r.stdout.rpartition(b'\n');return body,int(code or 0),(r.stderr.decode(errors='replace').strip() or f'HTTP {code.decode()}')
def put(blob,store,hold=KEEP,times='6'):
    with tempfile.TemporaryDirectory() as d:                                                 # from a file, so that the length is known; the store wants a name in the address
        f=d+'/part.bin';open(f,'wb').write(blob);b,c,e=curl('-T',f,'-H','X-TTL: '+hold,'-H','X-Downloads: '+times,'-H','X-Format: url','-H','Expect:',store+'/part.bin')
    if 400<=c<500 and c not in(408,425,429):raise Off(f'{store} refuses this way of sending: HTTP {c}')
    u=b.decode(errors='replace').strip()
    return (u,'') if c in(200,201) and u.startswith(store+'/') and ' ' not in u else (None,e)
def there_and_back(blob,what,check=True):
    """The link, once the store has given back the very same bytes. A short pause that grows, then the next store; Off when nothing has worked for CUT seconds."""
    t0=time.time();k=0
    while True:
        for store in STORES:
            for _ in range(TRIES):
                u,e=put(blob,store)
                if u:
                    if not check:return u
                    for _ in range(3):
                        b,c,e=curl(u)
                        if c==200 and sha(b)==sha(blob):return u
                        time.sleep(PAUSE)
                    e='did not come back the same: '+e
                k+=1;say(what,'attempt',k,'failed:',e[:140])
                if time.time()-t0>CUT:raise Off(f'{what}: nothing got through for {CUT/60:.0f} minutes ({e[:140]})')
                time.sleep(min(90,PAUSE*2**min(k,4))*random.uniform(.8,1.2))
def jl(p):return [json.loads(l) for l in open(p)] if os.path.exists(p) else []
def mend(p):                                                                                 # our own list, after a stop in the middle of its last line: those files are sent again
    if os.path.exists(p):b=open(p,'rb').read();n=b.rfind(b'\n')+1;n<len(b) and os.truncate(p,n)
def probe(state):
    ledger(state)
    b=os.urandom(PART);t=time.time();there_and_back(b,'probe');t=time.time()-t;say(f'{PART/1e6:.1f} MB there and back in {t:.1f} s')
    if t>SLOW:raise Off(f'too slow: more than {SLOW:.0f} s a part')
def send(folder,state):
    ledger(state);log=state+'/sent.jsonl';mend(log);done=jl(log);have={n for d in done for n in d['whole']};names=[n for n in sys.stdin.read().split() if n not in have]
    parts,cur,z=[],[],0                                                                      # [name, offset, length] by the part; a file larger than a part is cut
    for n in names:
        s=os.path.getsize(f'{folder}/{n}');o=0
        while True:
            if z and (z+min(s-o,PART)>PART):parts.append(cur);cur,z=[],0
            l=min(s-o,PART);cur.append([n,o,l]);z+=l;o+=l
            if o>=s:break
    if cur:parts.append(cur)
    say(f'{len(have)} files are there already; {len(names)} to send in {len(parts)} parts')
    k0=1+max([d['part'] for d in done],default=0);open_=[]
    for k,segs in enumerate(parts):
        blob=b''
        for n,o,l in segs:
            with open(f'{folder}/{n}','rb') as f:f.seek(o);blob+=f.read(l)
        files={};whole=[]
        for n,o,l in segs:
            if o+l>=os.path.getsize(f'{folder}/{n}'):files[n]=[os.path.getsize(f'{folder}/{n}'),sha(open(f'{folder}/{n}','rb').read())];whole.append(n)
        t=time.time();u=there_and_back(blob,f'part {k+1} of {len(parts)}');open_.append(dict(part=k0+k,sha=sha(blob),size=len(blob),url=u,segs=segs,files=files,whole=whole))
        if segs[-1][0] in whole:                                                             # only written down when no file is left half sent
            with open(log,'a') as f:f.write(''.join(json.dumps(d,separators=(',',':'))+'\n' for d in open_));f.flush();os.fsync(f.fileno())
            open_=[]
        say(f'part {k+1} of {len(parts)}: {len(blob)} bytes, read back and the same, {time.time()-t:.0f} s')
        if k+1==len(parts) or k==0 or k%8==7:
            i=there_and_back(open(log,'rb').read(),'index') if os.path.exists(log) else '';i and print(f'INDEX {i}   {sum(len(d["whole"]) for d in jl(log))} files so far',flush=True)
def get(index,folder):
    os.makedirs(folder,exist_ok=True);p=folder+'/index.jsonl';raw=open(index,'rb').read() if os.path.exists(index) else None
    for i in range(TRIES):
        if raw is not None:break
        b,c,e=curl(index);raw=b if c==200 else None;raw is None and (say('index:',e),time.sleep(PAUSE*2**i))
    if raw is None:raise Off('the index cannot be read')
    open(p,'wb').write(raw);I=jl(p);root=os.path.realpath(folder);bad=[];want={n:v for d in I for n,v in d['files'].items()}
    for n in {s[0] for d in I for s in d['segs']}:
        if n.startswith('/') or not os.path.realpath(f'{folder}/{n}').startswith(root+os.sep):raise Off('a name that leads out of the folder: '+n)
    if not all(any(d['url'].startswith(s+'/') for s in STORES) for d in I):raise Off('a link to another store')
    right=lambda n:n in want and os.path.exists(f'{folder}/{n}') and os.path.getsize(f'{folder}/{n}')==want[n][0] and sha(open(f'{folder}/{n}','rb').read())==want[n][1]
    for d in I:
        if all(right(s[0]) for s in d['segs']):continue
        for i in range(TRIES):
            b,c,e=curl(d['url'])
            if c==200 and sha(b)==d['sha']:break
            say('part',d['part'],e);time.sleep(min(60,PAUSE*2**i))
        else:bad.append(d['part']);continue
        q=0
        for n,o,l in d['segs']:
            f=f'{folder}/{n}';os.makedirs(os.path.dirname(f) or '.',exist_ok=True);fd=os.open(f,os.O_RDWR|os.O_CREAT,0o644);os.pwrite(fd,b[q:q+l],o);os.close(fd);q+=l
            if n in d['files']:os.truncate(f,d['files'][n][0])
    miss=[n for n in want if not right(n)];say(f'{len(want)-len(miss)} of {len(want)} files are here and the same as they left the machine',('missing parts',bad) if bad else '')
    if miss or bad:raise Off('run it again')
if __name__=='__main__':
    try:dict(probe=probe,send=send,get=get)[sys.argv[1]](*sys.argv[2:])
    except Off as e:say('CUT OFF:',e);sys.exit(3)
    except (KeyError,IndexError,TypeError):
        if len(sys.argv)<3 or sys.argv[1] not in('probe','send','get'):print(__doc__);sys.exit(1)
        raise
