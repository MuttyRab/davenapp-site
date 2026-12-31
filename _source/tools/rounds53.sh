# v153: the iPhone gate, the moving page on all four iPhones, then both whole rounds, one after the other. Nothing else may run meanwhile. ONLY=ios stops after the iPhones
cd /tmp/claude-0/s/286183541315/scratchpad; export NODE_PATH=/opt/node22/lib/node_modules
bash v/tmp/ig.sh 8853 > v/tmp/ig153.out 2>&1; grep "FAULT\|GATE" v/tmp/ig153.out
for k in se i14 i17 max; do node tools/iosmove.cjs 8853 $k; done > v/tmp/mv153.out 2>&1; grep "FAULT\|MOTION" v/tmp/mv153.out
for f in "se ?motion=1" "i17 ?motion=0"; do node tools/ios-turn.cjs 8853 $f & done > v/tmp/tn153.out 2>&1; wait; for f in "i14 ?motion=1" "max ?motion=1"; do node tools/ios-turn.cjs 8853 $f & done >> v/tmp/tn153.out 2>&1; wait; grep "FAULT\|TURN" v/tmp/tn153.out
node tools/ios-layers.cjs 8853 "?motion=1" > v/tmp/ly153.out 2>&1; cat v/tmp/ly153.out
node tools/heropic.cjs > v/tmp/hp153.out 2>&1; tail -4 v/tmp/hp153.out
[ -n "$ONLY" ] && exit
bash v/tmp/all153.sh > v/tmp/all153.out 2>&1; echo "round 1 exit $? $(date -u +%T)"
bash v/tmp/re153.sh > v/tmp/re153.out 2>&1; echo "round 2 exit $? $(date -u +%T)"
