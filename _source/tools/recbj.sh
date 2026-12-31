# the iPhone's films of kit BA (made picture by picture, so load does not matter): three parts at a time
cd /tmp/claude-0/s/286183541315/scratchpad; export NODE_PATH=/opt/node22/lib/node_modules; M=/tmp/claude-0/s/286183541315/scratchpad/critic-bb/motion
one() { for k in 0 1 2; do ENGINE=$4 node tools/ios-film.cjs 8853 $M/$1.mp4 i17 "$2" $k 3 & done; wait; printf "file '%s'\n" $M/$1.mp4.0.ts $M/$1.mp4.1.ts $M/$1.mp4.2.ts > $M/$1.lst; ffmpeg -y -loglevel error -f concat -safe 0 -i $M/$1.lst -c copy $M/$1.mp4 && for k in 0 1 2; do unlink $M/$1.mp4.$k.ts; done; unlink $M/$1.lst; date -u +%T; }
one iphone-moving '?motion=1' x webkit; one iphone-glass '?motion=1' x chromium; one iphone-still '' x webkit; ls -la $M
