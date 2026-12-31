# usewatch.sh desk|port : one format of the daylight watch into w21, film, movement and still
cd /tmp/claude-0/s/286183541315/scratchpad; export ROLLS=$PWD/rollday/ OMP_NUM_THREADS=1 ONLY=$1 PYTHONDONTWRITEBYTECODE=1
bl/bin/python tools/dayfilm.py && bl/bin/python tools/flow.py watch-$1 && bl/bin/python tools/flowpack.py watch-$1 && ls rollday/*.flow && cp rollday/watch-*.flow w21/assets/roll/ && echo USED && ls -la w21/assets/roll/watch-* w21/assets/film/watch-rest*
