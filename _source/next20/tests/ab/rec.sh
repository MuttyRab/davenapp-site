# the same three devices, the same route, one film at a time on a quiet computer; which site goes first is drawn by lot for each device
cd /tmp/claude-0/s/286183541315/scratchpad/ab; mkdir -p rec
p(){ [ $1 = x ] && echo 8131 || echo 8132; }
for d in "phone 390 844 2 1 3" "desktop 1280 800 1 1 3" "small 320 427 1.5 6 1"; do set -- $d
  for s in $(printf 'x\ny\n' | shuf); do SLOW=$6 node route.cjs http://127.0.0.1:$(p $s)/ rec/$s-$1.mp4 $2 $3 $4 $5 $((60+RANDOM%30)) > rec/$s-$1.log 2>&1; echo "$1 $s done $(date -u +%T)"; done
done; echo RECDONE
