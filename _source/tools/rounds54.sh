# v154: the iPhone gate, the moving page on all four iPhones, then both whole rounds, one after the other. Nothing else may run meanwhile. ONLY=ios stops after the iPhones
cd /tmp/claude-0/s/286183541315/scratchpad; export NODE_PATH=/opt/node22/lib/node_modules
bash v/tmp/ig.sh 8854 > v/tmp/ig154.out 2>&1; grep "FAULT\|GATE" v/tmp/ig154.out
for k in se i14 i17 max; do node tools/iosmove.cjs 8854 $k; done > v/tmp/mv154.out 2>&1; grep "FAULT\|MOTION" v/tmp/mv154.out
for f in "se ?motion=1" "i17 ?motion=0"; do node tools/ios-turn.cjs 8854 $f & done > v/tmp/tn154.out 2>&1; wait; for f in "i14 ?motion=1" "max ?motion=1"; do node tools/ios-turn.cjs 8854 $f & done >> v/tmp/tn154.out 2>&1; wait; grep "FAULT\|TURN" v/tmp/tn154.out
for i in 1 2 3; do node tools/ios-turns.cjs 8854 14 & done > v/tmp/tt154.out 2>&1; wait; grep 'BAD\|TURNS' v/tmp/tt154.out # three at once: the fault needs a busy processor
node tools/ios-layers.cjs 8854 "?motion=1" > v/tmp/ly154.out 2>&1; cat v/tmp/ly154.out
node tools/seams.cjs http://127.0.0.1:8854/ > v/tmp/sm154.out 2>&1; cat v/tmp/sm154.out
node tools/heropic.cjs > v/tmp/hp154.out 2>&1; tail -4 v/tmp/hp154.out
[ -n "$ONLY" ] && exit
bash v/tmp/all154.sh > v/tmp/all154.out 2>&1; echo "round 1 exit $? $(date -u +%T)"
bash v/tmp/re154.sh > v/tmp/re154.out 2>&1; echo "round 2 exit $? $(date -u +%T)"
