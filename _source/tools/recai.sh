cd /tmp/claude-0/s/286183541315/scratchpad; M=critic-ai/motion
SLOW=6 node tools/hand.cjs https://davenapp.com/ $M/desktop.mp4 1280 800 1 1 92 > $M/desktop.txt 2>&1; date -u +%T
SLOW=6 node tools/hand.cjs https://davenapp.com/ $M/phone.mp4 390 844 2 1 92 > $M/phone.txt 2>&1; date -u +%T
node tools/hand.cjs https://davenapp.com/ $M/small-phone.mp4 320 427 1.5 6 92 > $M/small-phone.txt 2>&1; date -u +%T; ls -la $M
