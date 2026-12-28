# the full set, resumable: skips pictures that are already there
cd /tmp/claude-0/s/286183541315/scratchpad; unset OUTN
for i in $(seq -w 0 36 | sort -t: -k1 | awk '{print ($1%4)*100+$1, $1}' | sort -n | cut -d' ' -f2); do
 [ -s sill/port-$i.png ] || LAMP=2 FRONT=9 LENS=93 SX=-.035 SY=-.15 PX=330 CX=-34 BX=-88 BY=120 BR=24 FS=1.05 nice -n 5 bl/bin/python b3d/sill.py port 44 100 4 $((10#$i)) 2>&1 | grep -a SILL
 [ -s sill/desk-$i.png ] || LAMP=2 FRONT=6 LENS=61 SX=.205 SY=-.092 PX=390 BX=-122 BY=150 BR=62 CZ=110 FS=.7 nice -n 5 bl/bin/python b3d/sill.py desk 40 100 4 $((10#$i)) 2>&1 | grep -a SILL
 date +%T
done; echo SILLDONE
