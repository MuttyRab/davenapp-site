# land.sh <old> <new> : the candidate w43 with its generators build43 into the repo and the live generators
set -e; O=$1; N=$2; S=/tmp/claude-0/s/286183541315/scratchpad; R=/home/user/davenapp-site; cd $S
[ "$(git -C $R branch --show-current)" = claude/tender-cannon-8tlfxx ]
sed -i "s/^V='$O'/V='$N'/" build43/lib.py; sed -i "s/const V = '$O'/const V = '$N'/" w43/scroll.js; (cd build43 && python3 home.py | tail -1 && python3 pages.py | tail -1)
mkdir -p v/tmp/build-v$O; cp build/{lib,home,pages}.py v/tmp/build-v$O/
for f in lib home pages; do sed "s#/tmp/claude-0/s/286183541315/scratchpad/w43/#$R/#g" build43/$f.py > build/$f.py; done
cp w43/*.{js,css} $R/; cp w43/assets/roll/* $R/assets/roll/; cp w43/assets/room/* $R/assets/room/; cp -u w43/assets/film/* $R/assets/film/; cp w43/assets/app/* $R/assets/app/; cp -u w43/assets/art/* $R/assets/art/;  cp w43/assets/*.avif $R/assets/ 2>/dev/null || true; cp -u w43/assets/*.webp $R/assets/ 2>/dev/null || true; cp -ru w43/assets/num/* $R/assets/num/; cp -ru w43/assets/screens/* $R/assets/screens/; cp docs/{SCREENSHOTS,RESUME}.md $R/docs/
(cd build && python3 home.py | tail -1 && python3 pages.py | tail -1)
diff -rq w43 $R -x .git -x _source -x .github -x .claude -x docs && echo "the repo is the candidate"; grep -l "v=$O" $R/*.html $R/*.js | head; git -C $R status --short | head -40
rm -rf v/tmp/fz; mkdir -p v/tmp/fz; cp $R/*.html $R/*.js $R/*.css v/tmp/fz/
