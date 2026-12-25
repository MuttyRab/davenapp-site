#!/bin/bash
# rehearse.sh <python with Blender>: the whole worker on this computer, with small rough pictures and a store of its own: a run that is killed and goes on, a card that is refused, a store that says no. Nothing leaves this machine.
set -u; H=$(cd "$(dirname "$0")" && pwd); PY=$1; T=$(mktemp -d); bad=0; ok(){ if eval "$2"; then echo "ok   $1"; else echo "BAD  $1"; bad=1; fi; }
mkdir -p $T/r/_source; cp -r $H $H/../gpu-days $H/../gpu-transfer $T/r/_source/; ( cd $T/r; git init -q .; git config uploadpack.allowFilter true; git config uploadpack.allowAnySHA1InWant true; git -c user.name=t -c user.email=t@t add -A; git -c user.name=t -c user.email=t@t -c commit.gpgsign=false commit -qm t ); C=$(git -C $T/r rev-parse HEAD)
cat > $T/store.py <<'P'
import http.server,random,sys
D={};no=[0]
class S(http.server.BaseHTTPRequestHandler):
    protocol_version='HTTP/1.1'
    def log_message(s,*a):pass
    def out(s,c,b=b''):s.send_response(c);s.send_header('Content-Length',str(len(b)));s.end_headers();s.wfile.write(b)
    def do_PUT(s):
        b=s.rfile.read(int(s.headers['Content-Length']))
        if no[0]:return s.out(429,b'no')
        k='/%x'%random.getrandbits(60);D[k]=b;s.out(200,f'http://127.0.0.1:{sys.argv[1]}{k}\n'.encode())
    def do_GET(s):
        if s.path in('/shut','/open'):no[0]=s.path=='/shut';return s.out(200)
        s.out(200,D[s.path])
http.server.ThreadingHTTPServer(('127.0.0.1',int(sys.argv[1])),S).serve_forever()
P
PORT=$((20000+RANDOM%20000)); python3 $T/store.py $PORT & V=$!; trap 'kill $V; rm -rf $T' EXIT; sleep 1
export TEST=1 TINY=1 DEVICE=CPU PY COMMIT=$C SRC=$T/r STORES=http://127.0.0.1:$PORT no_proxy=127.0.0.1 NO_PROXY=127.0.0.1 PAUSE=.1 POLL=1 EACH=3 PER_MINUTE=999 PER_HOUR=999 LIMIT=20
$PY -B $H/run.py --device CPU --bench --test --out $T/ref > $T/ref.log 2>&1; ok "small references" "[ \$(ls $T/ref/*.png | wc -l) = 4 ]"; export REFS=$T/ref
W=$T/a; WORK=$W bash $H/worker.sh > $T/a1.log 2>&1 & K=$!; for i in $(seq 120); do ls $W/out/full/*-*.sum >/dev/null 2>&1 && break; sleep .5; done; kill -9 $K; pkill -9 -f $W/src/_source; sleep 1; ok "killed after the gate pictures" "[ -d $W/out/full ] && ! grep -q FINISHED $T/a1.log"
WORK=$W bash $H/worker.sh > $T/a2.log 2>&1; ok "started again and finished" "grep -q 'FINISHED: all 9' $T/a2.log"; ok "the same run number" "[ \"\$(grep -o 'RUN .*' $T/a1.log)\" = \"\$(grep -o 'RUN .*' $T/a2.log)\" ]"
I=$(grep '^FINAL INDEX' $T/a2.log | cut -d' ' -f3); N=$(cd $W/out/full && ls *.sum | sed 's/.sum//' | tr '\n' ' '); STORES=$STORES NAMES="$N" bash $H/get.sh $I $T/got > $T/get.log 2>&1; ok "fetched, unpacked, proved" "grep -q 'NOT NEEDED ANY MORE' $T/get.log"
ok "the PNGs hold the same pixels" "$PY -c \"import glob,numpy as np,os;from PIL import Image;L=glob.glob('$W/out/png/*-*.png');assert len(L)==9 and all((np.asarray(Image.open(f))==np.asarray(Image.open('$T/got/png/'+os.path.basename(f)))).all() for f in L)\""
rm $(ls $T/got/full/port-*.webp | tail -1); NAMES="$N" $PY -B $H/check.py $T/got $T/got/png2 > $T/miss.log; ok "one missing: keep the disk" "grep -q 'KEEP THE DISK' $T/miss.log"
mkdir $T/ref2; cp $T/ref/*.png $T/ref2/; $PY -c "from PIL import Image;f='$T/ref2/desk-024.png';Image.open(f).point(lambda v:min(255,v+6)).save(f)"; REFS=$T/ref2 WORK=$T/b bash $H/worker.sh > $T/b.log 2>&1; ok "a card that differs is refused, stopped, and renders nothing more" "grep -q 'gate refused' $T/b.log && [ \$(ls $T/b/out/png/*.png | wc -l) = 4 ] && grep -q INDEX $T/b.log"
( while ! grep -q 'rendering the rest' $T/c.log 2>/dev/null; do sleep .2; done; curl -s http://127.0.0.1:$PORT/shut >/dev/null ) & CUT=4 WORK=$T/c bash $H/worker.sh > $T/c.log 2>&1; ok "the store says no: stopped, everything on the disk" "grep -q 'STOPPING' $T/c.log && ! grep -q FINISHED $T/c.log"
curl -s http://127.0.0.1:$PORT/open >/dev/null; WORK=$T/c bash $H/worker.sh > $T/c2.log 2>&1; ok "the store is back: the rest goes out" "grep -q 'FINISHED: all 9' $T/c2.log"
( cd $T/r; sed -i 's/(1,.95,.86),(1,3))/(1,.95,.86))/' _source/gpu-watch/film.py; git -c user.name=t -c user.email=t@t -c commit.gpgsign=false commit -qam u ); COMMIT=$(git -C $T/r rev-parse HEAD) WORK=$T/d bash $H/worker.sh > $T/d.log 2>&1; ok "another scene is refused before a single picture" "grep -q \"the scene is not the processor's\" $T/d.log && ! ls $T/d/out/png/*.png >/dev/null 2>&1"
ok "no line that could delete a machine" "! grep -v '^#' $H/worker.sh | grep -q 'destroy\|DELETE\|rm -r'"
[ $bad = 0 ] && echo "ALL PASSED" || { mkdir -p ${LOGS:=$PWD/reh-logs}; cp $T/*.log $LOGS; echo logs in $LOGS; }; exit $bad
