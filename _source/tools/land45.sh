# land.sh <old> <new> : the candidate w45 with its generators build45 into the repo and the live generators
set -e; O=$1; N=$2; S=/tmp/claude-0/s/286183541315/scratchpad; R=/home/user/davenapp-site; cd $S
[ "$(git -C $R branch --show-current)" = claude/tender-cannon-8tlfxx ]
sed -i "s/^V='$O'/V='$N'/" build45/lib.py; sed -i "s/const V = '$O'/const V = '$N'/" w45/scroll.js; (cd build45 && python3 home.py | tail -1 && python3 pages.py | tail -1)
mkdir -p v/tmp/build-v$O; cp build/{lib,home,pages}.py v/tmp/build-v$O/
for f in lib home pages; do sed "s#/tmp/claude-0/s/286183541315/scratchpad/w45/#$R/#g" build45/$f.py > build/$f.py; done
cp w45/*.{js,css} $R/; cp w45/assets/roll/* $R/assets/roll/; cp w45/assets/room/* $R/assets/room/; cp -u w45/assets/film/* $R/assets/film/; cp w45/assets/app/* $R/assets/app/; cp -u w45/assets/art/* $R/assets/art/;  cp w45/assets/*.avif $R/assets/ 2>/dev/null || true; cp -u w45/assets/*.webp $R/assets/ 2>/dev/null || true; cp -ru w45/assets/num/* $R/assets/num/; cp -ru w45/assets/screens/* $R/assets/screens/; cp docs/{SCREENSHOTS,RESUME}.md $R/docs/
(cd build && python3 home.py | tail -1 && python3 pages.py | tail -1)
diff -rq w45 $R -x .git -x _source -x .github -x .claude -x docs && echo "the repo is the candidate"; grep -l "v=$O" $R/*.html $R/*.js | head; git -C $R status --short | head -40
rm -rf v/tmp/fz; mkdir -p v/tmp/fz; cp $R/*.html $R/*.js $R/*.css v/tmp/fz/
