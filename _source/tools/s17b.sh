# what depends on time, one by one, with the renders at rest
cd /tmp/claude-0/s/286183541315/scratchpad; exec 2>&1
r(){ n=$1;shift; "$@" > v/tmp/g11/$n.log 2>&1; echo "$n $(date -u +%T)"; }
pkill -STOP -f "bl/bin/python (b3d/track6|dfix/b3d/dates2)"; trap 'pkill -CONT -f "bl/bin/python (b3d/track6|dfix/b3d/dates2)"' EXIT
r lit node tools/lit.cjs
r half node tools/half.cjs
r pip node v/tmp/pip.cjs
r left node v/tmp/left.cjs
r jump node v/tmp/jump.cjs
r st390 node tools/stall.cjs /home/user/davenapp-site 390 844 2 4 3000
r st320 node tools/stall.cjs /home/user/davenapp-site 320 427 1.5 6 1600
bash v/tmp/loc.sh > v/tmp/g11/loc.log 2>&1; echo "loc $(date -u +%T)"
echo PARTB
