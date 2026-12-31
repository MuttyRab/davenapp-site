# v156: the iPhone gate, the moving page on all four iPhones, then both whole rounds, one after the other. Nothing else may run meanwhile. ONLY=ios stops after the iPhones
cd /tmp/claude-0/s/286183541315/scratchpad; export NODE_PATH=/opt/node22/lib/node_modules
curl -s -o /dev/null -m 2 localhost:8853/ || { python3 tools/serve.py 8853 >/dev/null 2>&1 & sleep 1; } # the hero check asks there
for i in 0 2; do node tools/android.cjs http://127.0.0.1:8854/ $i & node tools/android.cjs http://127.0.0.1:8854/ $((i+1)) & wait; done > v/tmp/ad156.out 2>&1; cat v/tmp/ad156.out
bash v/tmp/ig.sh 8854 > v/tmp/ig156.out 2>&1; grep "FAULT\|GATE" v/tmp/ig156.out
for k in se i14 i17 max; do node tools/iosmove.cjs 8854 $k; done > v/tmp/mv156.out 2>&1; grep "FAULT\|MOTION" v/tmp/mv156.out
for f in "se ?motion=1" "i17 ?motion=0"; do node tools/ios-turn-54.cjs 8854 $f & done > v/tmp/tn156.out 2>&1; wait; for f in "i14 ?motion=1" "max ?motion=1"; do node tools/ios-turn-54.cjs 8854 $f & done >> v/tmp/tn156.out 2>&1; wait; grep "FAULT\|TURN" v/tmp/tn156.out
for i in 1 2 3; do node tools/ios-turns-54.cjs 8854 14 & done > v/tmp/tt156.out 2>&1; wait; grep 'BAD\|TURNS' v/tmp/tt156.out # three at once: the fault needs a busy processor
node tools/ios-layers-54.cjs 8854 "?motion=1" > v/tmp/ly156.out 2>&1; cat v/tmp/ly156.out
node tools/seams.cjs http://127.0.0.1:8854/ > v/tmp/sm156.out 2>&1; cat v/tmp/sm156.out
node tools/heropic.cjs > v/tmp/hp156.out 2>&1; tail -4 v/tmp/hp156.out
[ -n "$ONLY" ] && exit
bash v/tmp/all156.sh > v/tmp/all156.out 2>&1; echo "round 1 exit $? $(date -u +%T)"
bash v/tmp/re156.sh > v/tmp/re156.out 2>&1; echo "round 2 exit $? $(date -u +%T)"
