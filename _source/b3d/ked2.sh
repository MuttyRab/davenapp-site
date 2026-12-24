# the full set for the Kedusha film; skips what is there. Light positions 0-17 cross the cover, 100-104 are the steady light.
cd /tmp/claude-0/s/286183541315/scratchpad; unset OUTN; export KEY=.42 FI=.6 GL=.8 EL=70 AZ=0
for r in 1 2; do for f in port desk; do for c in a s; do L=
 for i in 100 102 104 101 103 0 3 6 9 12 15 17 1 2 4 5 7 8 10 11 13 14 16; do [ -s ked2/$f-$c-$(printf %03d $i).png ] || L=$L,$i; done
 [ -z "$L" ] && continue
 if [ $f = desk ]; then export WD=312 TX=-4 TY=-10 PX=100 PY=-22;P=32; else export WD=152 TX=0 TY=-2 PY=-64;P=36; fi
 bl/bin/python b3d/ked2.py $f $c $P 100 4 ${L#,} 2>&1 | grep -a "KED2 "
done;done;done;echo KEDDONE
