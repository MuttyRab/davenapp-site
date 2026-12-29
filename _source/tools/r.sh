#!/bin/bash
# r.sh <out> <pages> <sizes>
cd /tmp/claude-0/s/286183541315/scratchpad; node tools/shots.cjs /home/user/davenapp-site "$1" "$2" "$3" ${4:-full}
