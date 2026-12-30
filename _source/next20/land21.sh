# land21.sh: the compass release from its scratch copy into the repo and the live generators. Only when the film is in (take.sh said TAKEN)
set -e; S=/tmp/claude-0/s/286183541315/scratchpad; R=/home/user/davenapp-site; cd $S
for f in desk port mini; do [ -s w21/assets/roll/compass-$f.roll ] && [ -s w21/assets/roll/compass-$f.flow ]; done; [ $(ls cmp/full/*.avif | wc -l) = 194 ]
[ "$(git -C $R branch --show-current)" = claude/tender-cannon-8tlfxx ]
sed -i "s/^V='107'/V='108'/" build20/lib.py; sed -i "s/const V = '107'/const V = '108'/" w21/scroll.js; (cd build20 && python3 home.py | tail -1 && python3 pages.py | tail -1)
mkdir -p v/tmp/build-v107; cp build/{lib,home,pages}.py v/tmp/build-v107/
for f in lib home pages; do sed "s#/tmp/claude-0/s/286183541315/scratchpad/w21/#$R/#g" build20/$f.py > build/$f.py; done
cp w21/{film.js,film.css,scroll.js} $R/; cp w21/assets/roll/compass-* $R/assets/roll/; cp w21/assets/film/compass-* $R/assets/film/; cp docs/{SCREENSHOTS,RESUME}.md $R/docs/
(cd build && python3 home.py | tail -1 && python3 pages.py | tail -1); sed -i 's/?c=r20/?c=r21/' v/tmp/files8.py
diff -rq w21 $R -x .git -x _source -x .github -x .claude -x docs && echo "the repo is the candidate"; grep -l "?v=107\|v=107" $R/*.html $R/*.js | head; git -C $R status --short | head -30
