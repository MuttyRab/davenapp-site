S=/tmp/claude-0/s/286183541315/scratchpad; cd $S; PYTHONDONTWRITEBYTECODE=1 bl/bin/python /home/user/davenapp-site/_source/gpu-sink/run.py $S/bk 4 desk port
tail -1 $S/bk/run.log | grep -q "SINK DONE" ; pkill -CONT -f "between.py 64 100"
