cd /tmp/claude-0/s/286183541315/scratchpad; export DAVEN_OUT=$PWD
bl/bin/python -B b3d/tome.py 64 0,1,2,3 2>&1 | grep -a "TOME\|rror:"
for f in desk port; do k=0; for n in 40 55 70 85; do
MODE=spine MISS=$k bl/bin/python -B b3d/libplate.py 64 100 4 111 $n tome $f 2>&1 | grep -a "PLATE\|rror:"
MODE=plate MISS=$k bl/bin/python -B b3d/libplate.py 64 100 4 111 $n tome $f 2>&1 | grep -a "PLATE\|rror:"
k=$((k+1)); done; done; echo ALL
