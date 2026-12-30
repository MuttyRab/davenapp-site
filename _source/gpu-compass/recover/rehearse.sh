#!/bin/bash
# rehearse.sh: recover.sh from end to end on this computer, with 194 made-up files under the real names and a store of its own. FULL=1: as large as the real ones (1.5 GB of temporary files)
set -u; H=$(cd "$(dirname "$0")" && pwd); export TEST=1 no_proxy=127.0.0.1 NO_PROXY=127.0.0.1 PYTHONDONTWRITEBYTECODE=1; T=$(mktemp -d) || exit 1; bad=0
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
        k='/%x'%random.getrandbits(60);D[k]=b;s.out(200,f'http://127.0.0.1:8951{k}\n'.encode())
    def do_GET(s):
        if s.path in D:return s.out(200,D[s.path])
        f=sys.argv[2]+s.path;s.out(200,open(f,'rb').read()) if os.path.isfile(f) else s.out(404,b'')
http.server.ThreadingHTTPServer(('127.0.0.1',8951),S).serve_forever()
P
python3 $T/st.py $T/down "$H/../.." & V=$!; sleep 1; export STORES=http://127.0.0.1:8951 SRC=http://127.0.0.1:8951 PAUSE=0.2 PER_MINUTE=999 PER_HOUR=999 POLL=1 SETTLE=2 QUIET=6
mkdir "$T/good"; python3 - "$T/good" "$H/ALL.sha256" ${FULL:-0} <<'P'
import sys,random
g,a,f=sys.argv[1:];random.seed(5)
for l in open(a):open(g+'/'+l.split()[1],'wb').write(random.randbytes(2550000 if f=='1' else random.randrange(9000,30000)))
P
(cd $T/good && sha256sum *) > $T/all; cp $T/all $T/before; grep -vFf $H/HAVE.txt $T/all > $T/send; export ALL_FILE=$T/all SEND_FILE=$T/send; [ "${FULL:-0}" = 1 ] || export PART=400000
echo x > $T/good/desk-000.part.png; mkdir $T/four; for n in $(cat $H/HAVE.txt); do cp $T/good/$n $T/four/; done
go(){ IN=$T/$1/in WORK=$T/$1/w bash $H/recover.sh > $T/$1.log 2>&1; }          # each case has its own two folders
put(){ mkdir -p $T/$1/in/png${2:-}; cp $T/good/* $T/$1/in/png${2:-}/; }
( mkdir -p $T/a/in/png; go a & W=$!; for f in $T/good/*; do cp $f $T/a/in/png/.x; mv $T/a/in/png/.x $T/a/in/png/$(basename $f); sleep .04; done; wait $W ) 2>/dev/null
J=; if [ "${FULL:-0}" != 1 ]; then
( put b /png; go b ) 2>/dev/null & J="$!"
( put c; rm $T/c/in/png/desk-050.png $T/c/in/png/port-095.png; go c ) 2>/dev/null & J="$J $!"
( put d; printf z | dd of=$T/d/in/png/port-033.png bs=1 seek=4000 conv=notrunc 2>/dev/null; go d ) 2>/dev/null & J="$J $!"
( put e; truncate -s 5000 $T/e/in/png/desk-011.png; go e ) 2>/dev/null & J="$J $!"
( mkdir -p $T/f/in/png; PATIENCE=0 go f ) 2>/dev/null & J="$J $!"
( mkdir -p $T/g/in/png; LIMIT=0 go g ) 2>/dev/null & J="$J $!"
( put h; (IN=$T/h/in WORK=$T/h/w exec bash $H/recover.sh > $T/h1.log 2>&1) & Q=$!; for i in $(seq 400); do grep -q "part 3 of" $T/h1.log 2>/dev/null && break; sleep .05; done; kill -9 $Q; for q in $(pgrep -f gpu-transfer/xfer.py); do [ "$(readlink /proc/$q/cwd)" = $T/h/w ] && kill -9 $q; done; go h ) 2>/dev/null & J="$J $!"
wait $J
for k in b h; do ok "$k: finished with a link" "grep -q 'FINAL INDEX http' $T/$k.log && grep -q 'GATE PASSED: all 194' $T/$k.log"; done
ok "b: found although the folder lies in itself" "grep -q 'png/png' $T/b/w/out/folder.txt"
ok "h: killed on the way, it sent only the rest" "grep -Eq '[1-9][0-9]* files are there already' $T/h.log"
ok "c: two missing, both named, nothing sent" "grep -q 'MISSING 2 desk-050.png port-095.png' $T/c.log && [ ! -e $T/c/w/state/sent.jsonl ]"
ok "d: one other byte in one file, named, nothing sent" "grep -q 'OTHER BYTES 1 port-033.png' $T/d.log && [ ! -e $T/d/w/state/sent.jsonl ]"
ok "e: a cut-off picture, named, nothing sent" "grep -q 'OTHER BYTES 1 desk-011.png' $T/e.log && [ ! -e $T/e/w/state/sent.jsonl ]"
ok "f: nothing copied, says so and stops" "grep -q 'nothing was copied' $T/f.log"
ok "g: the time limit holds" "grep -q 'time limit' $T/g.log"
put i; touch $T/down; CUT=2 TRIES=2 go i 2>/dev/null; ok "i: the store says no: stops" "grep -q 'store cannot be reached' $T/i.log"; rm $T/down
bash $H/get.sh "$(sed -n 's/.*FINAL INDEX //p' $T/b.log)" $T/short > $T/short.log 2>&1; ok "without the four that are here already: KEEP THE DISK" "grep -q 'KEEP THE DISK' $T/short.log && ! grep -q 'NOT NEEDED' $T/short.log"
fi
ok "a: finished with a link" "grep -q 'FINAL INDEX http' $T/a.log"
bash $H/get.sh "$(sed -n 's/.*FINAL INDEX //p' $T/a.log)" $T/got $T/four > $T/get.log 2>&1; ok "fetched, 194 the same byte for byte" "grep -q 'THE DISK IS NOT NEEDED ANY MORE' $T/get.log && (cd $T/got && sha256sum -c --status $T/before)"
N=$(python3 -c 'import sys,json;print(sum(len(json.loads(l)["whole"]) for l in open(sys.argv[1])))' $T/a/w/state/sent.jsonl); ok "only the 190 were sent" "[ $N = 190 ]"
P=$(wc -l < $T/a/w/state/sent.jsonl); L=$(grep -c ^INDEX $T/a.log); ok "$P parts, $L lists and the first trial stay under the 45 an hour the store is asked at most" "[ $((P+L+1)) -le 45 ]"
for k in a ${J:+b h}; do ok "$k: source untouched" "(cd $(cat $T/$k/w/out/folder.txt) && sha256sum -c --status $T/before)"; done
ok "no line that could delete a machine or a source file" "! grep -vE '^ *#|^#' $H/recover.sh | grep -nE 'destroy|DELETE|rm -[a-z]*r|rm .*IN'"
kill $V; [ -n "${LOGS:-}" ] && { mkdir -p $LOGS; cp $T/*.log $LOGS/; }; [ $bad = 0 ] && echo "ALL PASSED, everything lies in $T" || { echo "NOT ALL PASSED, everything lies in $T"; exit 1; }
