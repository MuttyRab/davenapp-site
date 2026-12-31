# evfilm.sh <layers> <pictures> [draft]: screens on, film, movement between the pictures
S=/tmp/claude-0/s/286183541315/scratchpad; cd $S; export PYTHONDONTWRITEBYTECODE=1
for F in desk port; do bl/bin/python /home/user/davenapp-site/_source/evening3d/put.py $1 cap3/eve-yahrzeit.png $2 $F 2>&1 | grep "Error"; done
bl/bin/python tools/evening_roll.py $2 $3 2>&1 | grep KB; export ROLLS=$S/rollib/; bl/bin/python tools/flow.py evening-desk evening-port 2>&1 | tail -2; bl/bin/python tools/flowpack.py evening-desk evening-port 2>&1 | tail -2; cp rollib/evening-*.flow w30/assets/roll/
