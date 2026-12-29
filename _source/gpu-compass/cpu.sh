# the compass on this processor, in the worker's own order, so nothing stands still while the card is being arranged. Stops itself when the file cmp/stop appears
S=/tmp/claude-0/s/286183541315/scratchpad; cd /home/user/davenapp-site/_source/gpu-compass; mkdir -p $S/cmp/png
# the opening first: it is what a card may be refused, and the two gate pictures it would join on to
for x in port:12 desk:8 port:0 desk:0 desk:96 port:96; do [ -e $S/cmp/stop ] && exit; nice -n 10 $S/bl/bin/python scene.py ${x%:*} 160 100 ${TH:-3} $S/cmp/png ${x#*:} 2>&1 | grep PIC; done
for k in $(seq 0 4 28) $(seq 2 4 26) $(seq 1 2 27) $(seq 32 4 96) $(seq 30 4 94) $(seq 29 2 95); do for f in port desk; do [ -e $S/cmp/stop ] && exit; [ $f = desk ] && [ $k -gt 20 ] && [ $k -le 28 ] && [ -z "$ALL" ] && continue; nice -n 10 $S/bl/bin/python scene.py $f 160 100 ${TH:-3} $S/cmp/png $k 2>&1 | grep PIC; done; done
for k in $(seq 21 28); do [ -e $S/cmp/stop ] && exit; nice -n 10 $S/bl/bin/python scene.py desk 160 100 ${TH:-3} $S/cmp/png $k 2>&1 | grep PIC; done
