#!/bin/bash
# rehearse-recover.sh <python with numpy, opencv, pillow>: recover.sh from end to end on this computer, with four real full-size pictures and a store of its own
H=$(cd "$(dirname "$0")" && pwd); export PY=$1 TEST=1 no_proxy=127.0.0.1 NO_PROXY=127.0.0.1 PYTHONDONTWRITEBYTECODE=1; T=$(mktemp -d); bad=0
ok(){ if eval "$2"; then echo "ok   $1"; else echo "BAD  $1"; bad=1; fi; }
cat > $T/st.py <<'P'
import http.server,random,sys,os
D={};DOWN=sys.argv[1]
class S(http.server.BaseHTTPRequestHandler):
    protocol_version='HTTP/1.1'
    def log_message(s,*a):pass
    def out(s,c,b):s.send_response(c);s.send_header('Content-Length',str(len(b)));s.end_headers();s.wfile.write(b)
    def do_PUT(s):
        b=s.rfile.read(int(s.headers['Content-Length']))
        if os.path.exists(DOWN):return s.out(429,b'no')
        k='/%x'%random.getrandbits(60);D[k]=b;s.out(200,f'http://127.0.0.1:8941{k}\n'.encode())
    def do_GET(s):
        if s.path in D:return s.out(200,D[s.path])
        f=sys.argv[2]+s.path;s.out(200,open(f,'rb').read()) if os.path.isfile(f) else s.out(404,b'')
http.server.ThreadingHTTPServer(('127.0.0.1',8941),S).serve_forever()
P
python3 $T/st.py $T/down "$H/.." & V=$!; sleep 1; export STORES=http://127.0.0.1:8941 SRC=http://127.0.0.1:8941 PAUSE=0.2 PER_MINUTE=999 PER_HOUR=999 POLL=1 SETTLE=2 QUIET=6
ls $H/ref4 | sed 's/\.png//' > $T/names; export NAMES_FILE=$T/names
mkdir $T/good; for n in $(cat $T/names); do cp $H/ref4/$n.png $T/good/; echo '{"c":[[0,0]],"fl":[],"v":1,"e":0,"z":0}' > $T/good/$n.json; done; cp $T/good/desk-225.png $T/good/port-001.png; (cd $T/good && sha256sum * > $T/before)
go(){ IN=$T/$1/in WORK=$T/$1/w bash $H/recover.sh > $T/$1.log 2>&1; }          # each case has its own two folders
all(){
J=; ( mkdir -p $T/a/in/dates; go a & W=$!; for f in $T/good/*; do sleep 1; cp $f $T/a/in/dates/.x; mv $T/a/in/dates/.x $T/a/in/dates/$(basename $f); done; wait $W ) & J="$J $!"
( mkdir -p $T/b/in/dates/dates; cp $T/good/* $T/b/in/dates/dates/; go b ) & J="$J $!"
( mkdir -p $T/c/in/dates; cp $T/good/* $T/c/in/dates/; rm $T/c/in/dates/desk-354.png $T/c/in/dates/desk-503.json; go c ) & J="$J $!"
( mkdir -p $T/d/in/dates; cp $T/good/* $T/d/in/dates/; head -c 700000 $T/good/desk-225.png > $T/d/in/dates/desk-225.png; go d ) & J="$J $!"
wait $J; J=
( mkdir -p $T/e/in/dates; cp $T/good/* $T/e/in/dates/; $PY -c "
from PIL import Image;import numpy as np
p='$T/e/in/dates/desk-354.png';a=np.asarray(Image.open(p)).copy();a[300:420,600:760,:3]=np.minimum(a[300:420,600:760,:3].astype(int)+9,255).astype('uint8');Image.fromarray(a).save(p)"; go e ) & J="$J $!"
( mkdir -p $T/f/in/dates; PATIENCE=0 go f ) & J="$J $!"
( mkdir -p $T/g/in/dates; LIMIT=0 go g ) & J="$J $!"
( mkdir -p $T/h/in/dates; cp $T/good/* $T/h/in/dates/; (IN=$T/h/in WORK=$T/h/w exec bash $H/recover.sh > $T/h1.log 2>&1) & Q=$!; for i in $(seq 90); do grep -q "packing" $T/h1.log 2>/dev/null && break; sleep .5; done; kill -9 $Q; pkill -9 -f "$T/h/w" ; go h ) & J="$J $!"
wait $J; J=
}
all 2>/dev/null
for k in a b h; do ok "$k: finished with a link" "grep -q 'FINAL INDEX http' $T/$k.log && grep -q 'GATE PASSED on all 4' $T/$k.log"; done
ok "b: found although the folder lies in itself" "grep -q 'dates/dates' $T/b/w/out/folder.txt"
I=$(sed -n 's/.*FINAL INDEX //p' $T/a.log); NAMES="$(cat $T/names)" bash $H/get.sh "$I" $T/got > $T/get.log 2>&1; ok "fetched and proved" "grep -q 'THE DISK IS NOT NEEDED ANY MORE' $T/get.log"
ok "the list of source bytes came too, and is right" "(cd $T/good && sha256sum -c --status $T/got/SOURCE.sha256) && [ \$(wc -l < $T/got/SOURCE.sha256) = 8 ]"
ok "every pixel is the source's" "$PY -c \"
import numpy as np;from PIL import Image
for n in open('$T/names').read().split():assert (np.asarray(Image.open('$T/good/'+n+'.png'))==np.asarray(Image.open('$T/got/png/'+n+'.png'))).all()\""
ok "c: two pairs broken, both named, nothing sent" "grep -q 'MISSING 2 desk-354 desk-503' $T/c.log && [ ! -e $T/c/w/state/sent.jsonl ]"
ok "d: a cut-off picture is named, nothing sent" "grep -q 'MISSING 1 desk-225' $T/d.log && [ ! -e $T/d/w/state/sent.jsonl ]"
ok "e: a patch 9 levels brighter is refused, nothing sent" "grep -q 'the gate refused' $T/e.log && [ ! -e $T/e/w/state/sent.jsonl ]"
ok "f: nothing copied, says so and stops" "grep -q 'nothing was copied' $T/f.log"
ok "g: the time limit holds" "grep -q 'time limit' $T/g.log"
mkdir -p $T/i/in/dates; cp $T/good/* $T/i/in/dates/; touch $T/down; CUT=2 TRIES=2 go i 2>/dev/null; ok "i: the store says no: stops" "grep -q 'store cannot be reached' $T/i.log"; rm $T/down
for k in a b h; do ok "$k: source untouched" "(cd \$(cat $T/$k/w/out/folder.txt) && sha256sum -c --status $T/before)"; done
ok "no line that could delete a machine or a source file" "! grep -vE '^ *#|^#' $H/recover.sh | grep -nE 'destroy|DELETE|rm -[a-z]*r|rm .*IN'"
kill $V; [ -n "${LOGS:-}" ] && { mkdir -p $LOGS; cp $T/*.log $LOGS/; }; rm -rf "$T"; [ $bad = 0 ] && echo "ALL PASSED" || { echo "NOT ALL PASSED"; exit 1; }
