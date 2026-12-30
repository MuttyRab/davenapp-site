# v153: the iPhone gate, the moving page on all four iPhones, then both whole rounds, one after the other. Nothing else may run meanwhile. ONLY=ios stops after the iPhones
cd /tmp/claude-0/s/286183541315/scratchpad; export NODE_PATH=/opt/node22/lib/node_modules
bash v/tmp/ig.sh 8853 > v/tmp/ig153.out 2>&1; grep "FAULT\|GATE" v/tmp/ig153.out
(node tools/iosmove.cjs 8853 se; node tools/iosmove.cjs 8853 i14) > v/tmp/mva.out 2>&1 & (node tools/iosmove.cjs 8853 i17; node tools/iosmove.cjs 8853 max) > v/tmp/mvb.out 2>&1 & wait; cat v/tmp/mva.out v/tmp/mvb.out > v/tmp/mv153.out; grep "FAULT\|MOTION" v/tmp/mv153.out
for f in "se ?motion=1" "i17 ?motion=0"; do node tools/ios-turn.cjs 8853 $f & done > v/tmp/tn153.out 2>&1; wait; for f in "i14 ?motion=1" "max ?motion=1"; do node tools/ios-turn.cjs 8853 $f & done >> v/tmp/tn153.out 2>&1; wait; grep "FAULT\|TURN" v/tmp/tn153.out
[ -n "$ONLY" ] && exit
bash v/tmp/all153.sh > v/tmp/all153.out 2>&1; echo "round 1 exit $? $(date -u +%T)"
bash v/tmp/re153.sh > v/tmp/re153.out 2>&1; echo "round 2 exit $? $(date -u +%T)"
