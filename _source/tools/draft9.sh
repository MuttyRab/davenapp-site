# small, quick pictures of every new camera move, to build and test the page with until the full ones come
S=/tmp/claude-0/s/286183541315/scratchpad; cd $S/gpu/r9; P="nice -n 15 $S/bl/bin/python"; export DAVEN_OUT=$S/gpu/r9/draft/full; r(){ seq -s, $1 $2 $3; }
case $1 in
fri) $P b3d/fricam.py desk 10 40 2 $(r 0 4 120) & $P b3d/fricam.py port 10 40 2 $(r 0 4 120) & wait;;
ked) $P b3d/kedcam.py desk a 8 40 2 $(r 0 6 66) & $P b3d/kedcam.py port a 8 40 2 $(r 0 6 66) & wait; $P b3d/kedcam.py desk s 8 40 2 $(r 36 6 95),95 & $P b3d/kedcam.py port s 8 40 2 $(r 36 6 95),95 & wait;;
rest) $P b3d/sillcam.py desk 8 40 2 $(r 0 3 108) & $P b3d/sillcam.py port 8 40 2 $(r 0 3 108) & wait; $P b3d/shelfcam.py port 8 40 4 $(r 0 4 108);;
esac
