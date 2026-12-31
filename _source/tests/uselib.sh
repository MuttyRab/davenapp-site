# uselib.sh <desk folder> <port folder> <step> [draft] : the shelf film into w21, film, movement and stills
cd /tmp/claude-0/s/286183541315/scratchpad; export ROLLS=$PWD/rollib/ OMP_NUM_THREADS=1 J=${J:-2}
bl/bin/python tools/library.py "$@" && for f in desk port; do bl/bin/python tools/flow.py shelf-$f & done; wait; bl/bin/python tools/flowpack.py shelf-desk shelf-port && cp rollib/shelf-*.flow ${SITE:-w21}/assets/roll/; echo USED; ls -la ${SITE:-w21}/assets/roll/shelf-*
