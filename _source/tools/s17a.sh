# what does not depend on time, side by side; then what does, one by one
cd /tmp/claude-0/s/286183541315/scratchpad; exec 2>&1
r(){ n=$1;shift; "$@" > v/tmp/g11/$n.log 2>&1; echo "$n $(date -u +%T)"; }
(r use node tools/use.cjs; r land node tools/land.cjs; r a11y node tools/a11y.cjs; r print node tools/print.cjs; r form node tools/form.cjs; r tap node tools/tap.cjs) &
(r qa node tools/qa.cjs; r t2 node tools/through.cjs '320,427,16 390,844,24 1280,800,16 480,640,32' zmanim-guide.html; r nav node tools/nav.cjs) &
(r t1 node tools/through.cjs '320,427,16 320,427,24 390,844,16 1280,800,16 844,390,16 1100,560,16'; r t3 node tools/through.cjs '320,427,32 1024,768,24 1920,1080,16 673,841,16 344,882,20 768,1024,16') &
(FONTS=16,20 r m16 node tools/clear.cjs; FONTS=24,32 r c24 node tools/clear.cjs) & wait; echo PARTA
