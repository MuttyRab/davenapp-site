# land.sh <old> <new> : the candidate w48 with its generators build48 into the repo and the live generators
set -e; O=$1; N=$2; S=/tmp/claude-0/s/286183541315/scratchpad; R=/home/user/davenapp-site; cd $S
[ "$(git -C $R branch --show-current)" = claude/tender-cannon-8tlfxx ]
sed -i "s/^V='$O'/V='$N'/" build48/lib.py; sed -i "s/const V = '$O'/const V = '$N'/" w48/scroll.js; (cd build48 && python3 home.py | tail -1 && python3 pages.py | tail -1)
mkdir -p v/tmp/build-v$O; cp build/{lib,home,pages}.py v/tmp/build-v$O/
for f in lib home pages; do sed "s#/tmp/claude-0/s/286183541315/scratchpad/w48/#$R/#g" build48/$f.py > build/$f.py; done
cp w48/*.{js,css} $R/; cp w48/assets/roll/* $R/assets/roll/; cp w48/assets/room/* $R/assets/room/; cp -u w48/assets/film/* $R/assets/film/; cp w48/assets/app/* $R/assets/app/; cp -u w48/assets/art/* $R/assets/art/;  cp w48/assets/*.avif $R/assets/ 2>/dev/null || true; cp -u w48/assets/*.webp $R/assets/ 2>/dev/null || true; cp -ru w48/assets/num/* $R/assets/num/; cp -ru w48/assets/screens/* $R/assets/screens/; cp docs/{SCREENSHOTS,RESUME}.md $R/docs/
(cd build && python3 home.py | tail -1 && python3 pages.py | tail -1)
diff -rq w48 $R -x .git -x _source -x .github -x .claude -x docs && echo "the repo is the candidate"; grep -l "v=$O" $R/*.html $R/*.js | head; git -C $R status --short | head -40
rm -rf v/tmp/fz; mkdir -p v/tmp/fz; cp $R/*.html $R/*.js $R/*.css v/tmp/fz/
