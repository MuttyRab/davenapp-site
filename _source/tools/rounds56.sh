# v156: the iPhone gate, the moving page on all four iPhones, then both whole rounds, one after the other. Nothing else may run meanwhile. ONLY=ios stops after the iPhones
cd /tmp/claude-0/s/286183541315/scratchpad; export NODE_PATH=/opt/node22/lib/node_modules
for q in 8853 8854; do curl -s -o /dev/null -m 2 localhost:$q/ || { echo "NO SERVER on $q: start it outside this script; a bare wait would wait for it for ever"; exit 1; }; done; T() { echo "-- $(date -u +%T) $1"; }
for i in 0 2; do timeout 900 node tools/android.cjs http://127.0.0.1:8854/ $i & timeout 900 node tools/android.cjs http://127.0.0.1:8854/ $((i+1)) & wait; done > v/tmp/ad156.out 2>&1; cat v/tmp/ad156.out
T "stage done"
timeout 1500 bash v/tmp/ig.sh 8854 > v/tmp/ig156.out 2>&1; grep "FAULT\|GATE" v/tmp/ig156.out
T "stage done"
for k in se i14 i17 max; do timeout 900 node tools/iosmove.cjs 8854 $k; done > v/tmp/mv156.out 2>&1; grep "FAULT\|MOTION" v/tmp/mv156.out
T "stage done"
for f in "se ?motion=1" "i17 ?motion=0"; do timeout 900 node tools/ios-turn-54.cjs 8854 $f & done > v/tmp/tn156.out 2>&1; wait; for f in "i14 ?motion=1" "max ?motion=1"; do timeout 900 node tools/ios-turn-54.cjs 8854 $f & done >> v/tmp/tn156.out 2>&1; wait; grep "FAULT\|TURN" v/tmp/tn156.out
T "stage done"
for i in 1 2 3; do timeout 900 node tools/ios-turns-54.cjs 8854 14 & done > v/tmp/tt156.out 2>&1; wait; grep 'BAD\|TURNS' v/tmp/tt156.out # three at once: the fault needs a busy processor
T "stage done"
timeout 900 node tools/ios-layers-54.cjs 8854 "?motion=1" > v/tmp/ly156.out 2>&1; cat v/tmp/ly156.out
T "stage done"
timeout 900 node tools/seams.cjs http://127.0.0.1:8854/ > v/tmp/sm156.out 2>&1; cat v/tmp/sm156.out
T "stage done"
timeout 900 node tools/heropic.cjs > v/tmp/hp156.out 2>&1; tail -4 v/tmp/hp156.out
T "stage done"
[ -n "$ONLY" ] && exit
timeout 3000 bash v/tmp/all156.sh > v/tmp/all156.out 2>&1; echo "round 1 exit $? $(date -u +%T)"
timeout 3000 bash v/tmp/re156.sh > v/tmp/re156.out 2>&1; echo "round 2 exit $? $(date -u +%T)"
