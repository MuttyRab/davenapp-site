# when every picture of the held phone is there: the moments anew (only those with the phone), then the shelf's film into w52
S=/tmp/claude-0/s/286183541315/scratchpad; cd $S; export PYTHONDONTWRITEBYTECODE=1
flock handp/full/lock true; n=$(ls handp/full/*.json | wc -l); echo "pictures $n"; [ $n -ge 114 ] || { echo "NOT ALL THERE"; exit 1; }
[ -d sid3/fin6 ] || { cp -al sid3/fin5 sid3/fin6; for j in $S/sid3/fin6/*.json; do cp -p $j $j.t && mv $j.t $j; done; } # json files of their own: they are written in place
for f in desk port; do NEARS=$S/sid3/near CALM=$S/sid3/calm PART=$S/handp/full nice bl/bin/python /home/user/davenapp-site/_source/siddur3d/film.py sid3/full sid3/tex3 sid3/fin6 $f > v/tmp/fin6-$f.log 2>&1 & done; wait; tail -n 2 v/tmp/fin6-*.log
nice bash v/tmp/sidfilm52.sh sid3/fin6
ls -la w52/assets/roll/shelf-*
date -u +"%FT%TZ THEN52 DONE"
