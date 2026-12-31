# all subpages, first screens at a width: pages.sh <w> <h> <out>
cd /tmp/claude-0/s/286183541315/scratchpad
for p in siddur-for-iphone siddur-for-apple-watch zmanim-guide daily-tehillim chanukah-davening siddur-he faq support contact share privacy 404; do node tools/see.cjs $p.html $1 $2 v/$3-$p "0,$2" | grep -v "404\|CON\|^\[\|^  \|^\]" ; done
