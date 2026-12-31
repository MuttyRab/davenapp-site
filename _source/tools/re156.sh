cd /tmp/claude-0/s/286183541315/scratchpad
bash v/tmp/with.sh bash -c 'for k in 0 1 2; do node tools/gate.cjs http://localhost:8777/ $k & done; wait; node tools/through.cjs "320,427,16 320,427,24 360,592,20 390,844,16 375,667,16 344,882,20"'
for k in 0 1 2; do node tools/gate2.cjs http://127.0.0.1:8854/ $k & done; wait
node tools/between.cjs http://127.0.0.1:8854/index.html | tail -3
for a in "390 844 1 1" "1290 800 1" "1440 900 1"; do echo "back $a"; node feel/back.cjs http://127.0.0.1:8854/ $a | tail -n 3 | cut -c1-300; done
node tools/early.cjs http://127.0.0.1:8854/
node v/tmp/early3.cjs 8854 | cut -c1-110
echo "never two states at once, and no empty half:"; for a in "1280 800 1" "390 844 1"; do node v/tmp/mixed.cjs 8854 $a; done; node v/tmp/voidx.cjs 8854 390 844 1
echo "after a flick, words over a moving scene and wrong hours:"; for a in "1280 800 1" "390 844 1"; do node v/tmp/apart2.cjs 8854 $a; done
date -u +%T
