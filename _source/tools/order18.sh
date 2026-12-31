# once the timing tests are over: the phone's Premium film with the whole processor (two workers from both ends), the calendar waits where it stands; then the calendar, phone first
cd /tmp/claude-0/s/286183541315/scratchpad
while ! grep -q PARTB v/tmp/s17b.out; do sleep 3; done; sleep 2
pkill -STOP -f "^bl/bin/python dfix/b3d/dates2"
F=$(python3 -c "import os;print(','.join(str(i) for i in range(97,0,-2) if not os.path.exists(f'track6/{i:03d}.png')))")
nice -n 7 bl/bin/python b3d/track6.py 40 100 2 101 $F track6 2>&1 | grep "TRACK\|rror:"
while pgrep -f "^bl/bin/python b3d/track6" >/dev/null; do sleep 3; done
bash v/tmp/t6b.sh; for i in $(seq -f %03g 0 100); do [ -s track6/$i.png ] || echo "MISSING $i"; done
pkill -CONT -f "^bl/bin/python dfix/b3d/dates2"; echo "PREMIUM $(ls track6/*.png | wc -l) $(date -u +%T)"
