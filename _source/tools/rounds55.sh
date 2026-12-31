# v155: the iPhone gate, the moving page on all four iPhones, then both whole rounds, one after the other. Nothing else may run meanwhile. ONLY=ios stops after the iPhones
cd /tmp/claude-0/s/286183541315/scratchpad; export NODE_PATH=/opt/node22/lib/node_modules
bash v/tmp/ig.sh 8854 > v/tmp/ig155.out 2>&1; grep "FAULT\|GATE" v/tmp/ig155.out
for k in se i14 i17 max; do node tools/iosmove.cjs 8854 $k; done > v/tmp/mv155.out 2>&1; grep "FAULT\|MOTION" v/tmp/mv155.out
for f in "se ?motion=1" "i17 ?motion=0"; do node tools/ios-turn.cjs 8854 $f & done > v/tmp/tn155.out 2>&1; wait; for f in "i14 ?motion=1" "max ?motion=1"; do node tools/ios-turn.cjs 8854 $f & done >> v/tmp/tn155.out 2>&1; wait; grep "FAULT\|TURN" v/tmp/tn155.out
for f in "se ?motion=1 .97" "i17 ?motion=0 .6" "i14 ?motion=1 .3" "se ?motion=0 .45" "i17 ?motion=0 .3" "max ?motion=0 .8"; do node tools/ios-turns.cjs 8854 14 $f & done > v/tmp/tt155.out 2>&1; wait; grep 'BAD\|TURNS' v/tmp/tt155.out # six at once: the fault needs a busy processor
for f in i17 se; do node tools/ios-answers.cjs 8854 $f & done > v/tmp/an155.out 2>&1; wait; grep ANSWERS v/tmp/an155.out
for k in i14 max; do node tools/ios-end.cjs $k & done > v/tmp/en155.out 2>&1; wait; grep END v/tmp/en155.out
node tools/ios-layers.cjs 8854 "?motion=1" > v/tmp/ly155.out 2>&1; cat v/tmp/ly155.out
node tools/seams.cjs http://127.0.0.1:8854/ > v/tmp/sm155.out 2>&1; cat v/tmp/sm155.out
node tools/heropic.cjs > v/tmp/hp155.out 2>&1; tail -4 v/tmp/hp155.out
[ -n "$ONLY" ] && exit
bash v/tmp/all155.sh > v/tmp/all155.out 2>&1; echo "round 1 exit $? $(date -u +%T)"
bash v/tmp/re155.sh > v/tmp/re155.out 2>&1; echo "round 2 exit $? $(date -u +%T)"
