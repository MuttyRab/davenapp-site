# the daylight watch: every fourth picture first, then those between. Goes on where it stopped.
cd /tmp/claude-0/s/286183541315/scratchpad; mkdir -p dayw
o=$(python3 -c "print(','.join(str(i) for s,k in ((0,4),(2,4),(1,2)) for i in range(s,61,k)))")
for f in port desk; do nice -n 15 bl/bin/python -B b3d/dayw.py 32 100 4 61 $o dayw $f; done
[ $(ls dayw/*.png | grep -vc part) = 122 ] && echo ALL
