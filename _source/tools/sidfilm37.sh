# sidfilm.sh <moments> [draft]: the shelf's film with the open siddur in it, and the movement between the pictures (SOME=1: with the moments there are)
S=/tmp/claude-0/s/286183541315/scratchpad; cd $S; export PYTHONDONTWRITEBYTECODE=1
for f in w37/assets/film/shelf-* w37/assets/roll/shelf-*; do [ $(stat -c %h $f) = 1 ] || { cp $f v/tmp/brk && mv v/tmp/brk $f; }; done
NEW=$S/bw/lib SID=$S/$1 SITE=w37 nice bl/bin/python tools/library4.py libfull/desk libfull/port 1 $2 2>&1 | tail -4
export ROLLS=$S/rollib/; nice bl/bin/python tools/flow.py shelf-desk shelf-port 2>&1 | tail -2; nice bl/bin/python tools/flowpack.py shelf-desk shelf-port 2>&1 | tail -2; cp rollib/shelf-*.flow w37/assets/roll/
SITE=w37 nice bl/bin/python feel/glasspack.py shelf 2>&1 | cut -c1-200
