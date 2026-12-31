# the films of kit BA, one after the other, nothing else running: recba.sh
cd /tmp/claude-0/s/286183541315/scratchpad; export NODE_PATH=/opt/node22/lib/node_modules; M=critic-ba/motion; B=http://localhost:8853/
SLOW=6 node tools/hand.cjs $B $M/laptop.mp4 1280 800 1 1 92 > $M/laptop.txt 2>&1; date -u +%T
SLOW=6 node tools/hand.cjs $B $M/android.mp4 390 780 2 1 92 > $M/android.txt 2>&1; date -u +%T
node tools/hand.cjs $B $M/small-phone.mp4 320 427 1.5 6 92 > $M/small-phone.txt 2>&1; date -u +%T; ls -la $M
