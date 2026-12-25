#!/bin/bash
cd /tmp/claude-0/s/286183541315/scratchpad
miss(){ python3 -c "
import os;print(','.join('%d'%i for i in range($2,$3) if not os.path.exists('$1-%02d.png'%i)))"; }
m=$(python3 -c "import os;print(','.join(str(i) for i in range(1,31) if not os.path.exists('num3/%d.png'%i)))"); [ -n "$m" ] && bl/bin/python b3d/num3.py 48 100 4 $m; touch state/num3.done
for f in desk port; do m=$(miss dawn/$f 1 8); [ -n "$m" ] && bl/bin/python b3d/dawn.py $f 40 100 4 $m; done; touch state/dawn.done
for f in desk port; do m=$(miss gold5/$f 0 64); [ -n "$m" ] && bl/bin/python b3d/slate5.py $f 24 100 4 $m; done; touch state/gold5.done
