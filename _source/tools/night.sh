# all that is still to render, in order of shipping: the phone's Premium film (two workers from both ends), then the calendar, phone first. Safe to start again at any time: only what is missing is made
cd /tmp/claude-0/s/286183541315/scratchpad
need(){ python3 - $1 <<'P'
import os,sys;from PIL import Image
def ok(i):
    f=f'track6/{i:03d}.png'
    try:Image.open(f).load();return True
    except Exception:return False
print(','.join(str(i) for i in (range(101) if sys.argv[1]=='up' else range(100,-1,-1)) if not ok(i)))
P
}
for r in 1 2; do A=$(need up); [ -z "$A" ] && break
 for i in ${A//,/ }; do rm -f track6/$(printf %03d $i).json track6/$(printf %03d $i).png; done
 (nice -n 5 bl/bin/python b3d/track6.py 40 100 2 101 $A track6 2>&1 | grep --line-buffered "TRACK\|rror:") & nice -n 5 bl/bin/python b3d/track6.py 40 100 2 101 $(python3 -c "print(','.join('$A'.split(',')[::-1]))") track6 2>&1 | grep --line-buffered "TRACK\|rror:"; wait; done
echo "PREMIUM $(ls track6/*.png | wc -l) $(date -u +%T)"
