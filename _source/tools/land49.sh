# land.sh <old> <new> : the candidate w49 with its generators build49 into the repo and the live generators
set -e; O=$1; N=$2; S=/tmp/claude-0/s/286183541315/scratchpad; R=/home/user/davenapp-site; cd $S
[ "$(git -C $R branch --show-current)" = claude/tender-cannon-8tlfxx ]
sed -i "s/^V='$O'/V='$N'/" build49/lib.py; sed -i "s/const V = '$O'/const V = '$N'/" w49/scroll.js; (cd build49 && python3 home.py | tail -1 && python3 pages.py | tail -1)
mkdir -p v/tmp/build-v$O; cp build/{lib,home,pages}.py v/tmp/build-v$O/
for f in lib home pages; do sed "s#/tmp/claude-0/s/286183541315/scratchpad/w49/#$R/#g" build49/$f.py > build/$f.py; done
cp w49/*.{js,css} $R/; cp w49/assets/roll/* $R/assets/roll/; cp w49/assets/room/* $R/assets/room/; cp -u w49/assets/film/* $R/assets/film/; cp w49/assets/app/* $R/assets/app/; cp -u w49/assets/art/* $R/assets/art/;  cp w49/assets/*.avif $R/assets/ 2>/dev/null || true; cp -u w49/assets/*.webp $R/assets/ 2>/dev/null || true; cp -ru w49/assets/num/* $R/assets/num/; cp -ru w49/assets/screens/* $R/assets/screens/; cp docs/{SCREENSHOTS,RESUME}.md $R/docs/
(cd build && python3 home.py | tail -1 && python3 pages.py | tail -1)
diff -rq w49 $R -x .git -x _source -x .github -x .claude -x docs && echo "the repo is the candidate"; grep -l "v=$O" $R/*.html $R/*.js | head; git -C $R status --short | head -40
rm -rf v/tmp/fz; mkdir -p v/tmp/fz; cp $R/*.html $R/*.js $R/*.css v/tmp/fz/
