# nd.sh <desk|port> <frames> : quick drafts of the way to the page
S=/tmp/claude-0/s/286183541315/scratchpad; cd $S; PYTHONDONTWRITEBYTECODE=1 nice -n 5 bl/bin/python /home/user/davenapp-site/_source/siddur3d/open.py 6 30 2 $1 sid3/nd $2 2>&1 | grep "^SID\|Error\|error"
