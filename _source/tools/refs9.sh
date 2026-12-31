# full-quality processor pictures of the new camera moves, made with the bundle itself: references, then two of them again with another seed
S=/tmp/claude-0/s/286183541315/scratchpad; B=$S/gpu/r9; cd $B; P=$S/bl/bin/python
export DAVEN_OUT=$B/ref DAVEN_LOG=$B/ref/frames.jsonl
$P b3d/kedcam.py desk s 40 100 4 57; $P b3d/kedcam.py port a 40 100 4 30
$P b3d/sillcam.py desk 48 100 4 49; $P b3d/sillcam.py port 48 100 4 91
$P b3d/fricam.py desk 64 100 4 113; $P b3d/fricam.py port 64 100 4 30
export DAVEN_OUT=$B/floor DAVEN_LOG=$B/floor/frames.jsonl DAVEN_SEED=7
$P b3d/kedcam.py port a 40 100 4 30; $P b3d/sillcam.py port 48 100 4 91; $P b3d/fricam.py port 64 100 4 30
echo REFSDONE
