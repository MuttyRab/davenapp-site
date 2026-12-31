#!/bin/bash
cd /tmp/claude-0/s/286183541315/scratchpad
P=bl/bin/python
miss(){ python3 -c "
import os;print(','.join('$4'%i for i in range($2,$3) if not os.path.exists('$1'%i)))"; }
m=$(miss num3/%d.png 1 31 %d); [ -n "$m" ] && $P b3d/num3.py 48 100 4 $m; touch state/num3.done
for n in contact share lean teh privacy; do for f in desk port; do [ -f state/x-$n-$f.done ] || { $P b3d/still.py $n $f 26 100 4 && touch state/x-$n-$f.done; }; done; done
[ -f state/x-hero.done ] || { $P b3d/day.py desk s0/36 14 100 4; $P b3d/day.py port s0/36 14 100 4; $P b3d/dayhi.py desk s0/36 14 150 4; $P b3d/dayhi.py port s0/36 14 133 4; touch state/x-hero.done; }
for f in desk port; do m=$(miss sun/$f-%03d.exr 0 106 s%d/106); [ -n "$m" ] && $P b3d/sun4.py $f $m 12 80 4; done; touch state/x-sun.done
m=$(miss track4/%03d.png 0 118 %d); [ -n "$m" ] && $P b3d/track4.py 26 75 4 118 $m; touch state/x-track4.done
for f in desk port; do m=$(miss dawn/$f-%02d.png 1 8 %d); [ -n "$m" ] && $P b3d/dawn.py $f 40 100 4 $m; done; touch state/dawn.done
for f in desk port; do m=$(miss gold5/$f-%02d.png 0 64 %d); [ -n "$m" ] && $P b3d/slate5.py $f 24 100 4 $m; done; touch state/gold5.done
for i in $(seq 0 36); do n=$(printf %02d $i); for f in desk port; do [ -f state/xw/$f-$n ] || { mkdir -p state/xw; $P b3d/window.py $f 20 $([ $f = desk ] && echo 72 || echo 80) 4 $i && touch state/xw/$f-$n; }; done; done; touch state/x-win.done
