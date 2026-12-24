S=/tmp/claude-0/s/286183541315/scratchpad; B=/home/user/davenapp-site/_source/gpu-kedusha; P=$S/bl/bin/python
until grep -q REFSDONE /tmp/claude-0/-home-user-davenapp-site/46afe262-74e3-57ce-b750-f6b49f5ce746/tasks/bn09jh1un.output; do sleep 10; done
cp -n $B/ref/kedusha/* $S/kedusha/; cp -r $B $S/kbundle 2>/dev/null; rm -f $S/kbundle/b3d/__pycache__/*; cd $S/kbundle
L(){ python3 -c "import json;k=json.load(open('$S/v/tmp/kkeys.json'))['$1'];print(','.join(map(str,k[$2::2])))"; }
for q in "desk 0" "port 0" "port 1" "desk 1"; do set -- $q; f=$1; h=$2; nice -n 12 $P run.py --device CPU --out $S --only $f --frames $(L $f $h); echo "$f half $h done"; done; echo KEYSDONE
