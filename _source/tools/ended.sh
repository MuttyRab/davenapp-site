#!/bin/bash
# ended.sh: may this version ship? Both rounds of tests of the version in the tree must have written their last line (a time), after the last change to the page, and nothing of theirs may still run. A wait that gives up is not an end.
S=/tmp/claude-0/s/286183541315/scratchpad; R=/home/user/davenapp-site; V=$(grep -o "const V = '[0-9]*'" $R/scroll.js | grep -o '[0-9]*'); bad=0
for k in all re; do f=$S/v/tmp/$k$V.out; if [ ! -f $f ]; then echo "NOT SHIPPED: no $f"; bad=1; continue; fi
 tail -1 $f | grep -qE '^[0-9]{2}:[0-9]{2}:[0-9]{2}$' || { echo "NOT SHIPPED: $k$V has not ended: $(tail -1 $f | cut -c1-80)"; bad=1; }
 for x in index.html film.js scroll.js styles.css film.css scenes.css; do [ $R/$x -nt $f ] && { echo "NOT SHIPPED: $x is newer than $k$V"; bad=1; }; done; done
g=$S/v/tmp/ig$V.out; if [ "$(grep -c "IPHONE GATE CLEAN" $g 2>/dev/null)" != 4 ]; then echo "NOT SHIPPED: the iPhone gate is not clean ($g)"; bad=1; fi
for x in index.html film.js scroll.js still.js film.css; do [ -f $g ] && [ $R/$x -nt $g ] && { echo "NOT SHIPPED: $x is newer than the iPhone gate"; bad=1; }; done
if grep -q "'lean' in root.dataset" $R/scroll.js; then m=$S/v/tmp/mv$V.out; [ "$(grep -c "IPHONE MOTION CLEAN" $m 2>/dev/null)" = 4 ] || { echo "NOT SHIPPED: the moving page is not clean on all four iPhones ($m)"; bad=1; }; for x in index.html film.js scroll.js still.js film.css; do [ -f $m ] && [ $R/$x -nt $m ] && { echo "NOT SHIPPED: $x is newer than $m"; bad=1; }; done; fi
t=$S/v/tmp/tn$V.out; [ "$(grep -c "IPHONE TURN CLEAN" $t 2>/dev/null)" = 4 ] || { echo "NOT SHIPPED: a phone that is turned does not keep its place ($t)"; bad=1; }; for x in index.html film.js scroll.js still.js film.css; do [ -f $t ] && [ $R/$x -nt $t ] && { echo "NOT SHIPPED: $x is newer than $t"; bad=1; }; done
l=$S/v/tmp/ly$V.out; grep -q "IPHONE LAYERS CLEAN" $l 2>/dev/null || { echo "NOT SHIPPED: the iPhone page keeps too many layers ($l)"; bad=1; }; for x in index.html film.js scroll.js film.css; do [ -f $l ] && [ $R/$x -nt $l ] && { echo "NOT SHIPPED: $x is newer than $l"; bad=1; }; done
c=$S/v/tmp/sm$V.out; grep -q "SEAMS CLEAN" $c 2>/dev/null || { echo "NOT SHIPPED: the seams are not clean ($c)"; bad=1; }; for x in index.html film.js scroll.js film.css; do [ -f $c ] && [ $R/$x -nt $c ] && { echo "NOT SHIPPED: $x is newer than $c"; bad=1; }; done
d=$S/v/tmp/tt$V.out; [ "$(grep -c "TURNS CLEAN" $d 2>/dev/null)" = 3 ] || { echo "NOT SHIPPED: turning again and again loses the place ($d)"; bad=1; }; [ -f $d ] && [ $R/scroll.js -nt $d ] && { echo "NOT SHIPPED: scroll.js is newer than $d"; bad=1; }
e=$S/v/tmp/en$V.out; [ "$(grep -c "IPHONE END CLEAN" $e 2>/dev/null)" = 2 ] || { echo "NOT SHIPPED: the last scene is not the same from above and from below ($e)"; bad=1; }; [ -f $e ] && [ $R/film.js -nt $e ] && { echo "NOT SHIPPED: film.js is newer than $e"; bad=1; }
for k in all re mv tn ig; do if grep -qE "is not (a function|defined|iterable)|Cannot read|Cannot access|undefined is not|null is not|Can.t find variable" $S/v/tmp/$k$V.out 2>/dev/null; then echo "NOT SHIPPED: a script error stands in $k$V.out"; bad=1; fi; done
if pgrep -f "v/tmp/(all|re)$V.sh|tools/(gate|gate2|between|through|loadall|tomet|tap|use|form)\.cjs|feel/back.cjs" >/dev/null; then echo "NOT SHIPPED: tests still running"; bad=1; fi
[ $bad = 0 ] && echo "both rounds of $V have ended"; exit $bad
