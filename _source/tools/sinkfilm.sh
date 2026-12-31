# sinkfilm.sh <pictures> [desk port]: film and movement
S=/tmp/claude-0/s/286183541315/scratchpad; cd $S; export PYTHONDONTWRITEBYTECODE=1; D=$1; shift; F="${*:-desk port}"
nice bl/bin/python tools/sink_roll.py $D $F 2>&1 | grep "KB\|Error"; export ROLLS=$S/rollib/; N=$(for f in $F; do echo sink-$f; done); nice bl/bin/python tools/flow.py $N 2>&1 | tail -2; nice bl/bin/python tools/flowpack.py $N 2>&1 | tail -2
for f in rollib/sink-*.flow; do cp $f w35/assets/roll/$(basename $f).new && mv w35/assets/roll/$(basename $f).new w35/assets/roll/$(basename $f); done
