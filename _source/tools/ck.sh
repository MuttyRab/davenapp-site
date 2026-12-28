# ck.sh "message" : candidate + finished passage layers into the source folder (hard links, no second copy on disk), then the checkpoint
S=/tmp/claude-0/s/286183541315/scratchpad; R=/home/user/davenapp-site/_source; cd $S
mkdir -p $R/next33 $R/build33; for f in w33/*.js w33/*.css w33/index.html; do cp $f $R/next33/; done; cp build33/*.py $R/build33/; cp w33/assets/app/add-kin.* w33/assets/app/add-yaa.* $R/next33/; cp docs/RESUME.md docs/REVIEW-LOG.md $R/; cp tools/set19.cjs tools/set20.cjs tools/set21.cjs tools/set26.cjs tools/set28.cjs tools/library3.py tools/library4.py tools/shelft.cjs tools/evening_roll.py $R/tools/; cp docs/SCREENSHOTS.md $R/; cp v/tmp/{land31.sh,all131.sh,re131.sh,words.cjs,stretch.cjs,jumpto.cjs,jump.cjs,sidfilm.sh,shalomhe.py,evfilm.sh,ended.sh,ship.sh,prem.cjs} $R/tools/
mkdir -p $R/tools; cp tools/dark.py feel/spn.cjs $R/tools/
mkdir -p $R/next34 $R/build34; for f in w34/*.js w34/*.css w34/index.html; do cp $f $R/next34/; done; cp build34/*.py $R/build34/; cp pas34/put.py $R/next34/put.py; cp tools/paper.py tools/set29.cjs tools/set30.cjs v/tmp/zcap.cjs v/tmp/fps9.cjs v/tmp/recai.sh v/tmp/kitai.sh $R/tools/; cp cap/yaa2-page.png cap/p-six.png $R/next34/
for d in siddur3d:sid3/full evening3d:eve/full; do m=$R/${d%%:*}/masters; mkdir -p $m; for j in ${d##*:}/*.json; do [ -f $j ] || continue; b=$(basename $j .json); [ $m/$b.json -ef $j ] || { cp -lf ${d##*:}/$b.exr $m/; for x in -uv.npz -throw.exr; do [ -f ${d##*:}/$b$x ] && cp -lf ${d##*:}/$b$x $m/; done; cp -lf $j $m/; }; done; done; mkdir -p $R/siddur3d/tex; cp -u sid3/tex/*.png $R/siddur3d/tex/
mkdir -p $R/next35 $R/build35 $R/gpu-sink/layers; for f in w35/*.js w35/*.css w35/index.html; do cp $f $R/next35/; done; cp build35/*.py $R/build35/; cp pas35/put.py $R/next35/put.py; cp tools/push.py tools/sink_roll.py v/tmp/{sinkfilm.sh,sinkrun.sh,sinkt.cjs,sinkm.cjs,passt.cjs,ck.sh} $R/tools/
[ -f bk/manifest.jsonl ] && { python3 -c "
import json
for l in open('bk/manifest.jsonl'):print(json.loads(l).get('name') or json.loads(l).get('frame'))" | while read b; do [ -f $R/gpu-sink/layers/$b.exr ] || { [ -f bk/sink/$b.exr ] && cp -l bk/sink/$b.exr bk/sink/$b.json $R/gpu-sink/layers/; }; done; cp bk/manifest.jsonl $R/gpu-sink/layers/; }
mkdir -p $R/gpu-passage/layers
for j in bp/passage/*.json; do b=$(basename $j .json); [ -f $R/gpu-passage/layers/$b.exr ] || { cp -l $j $R/gpu-passage/layers/ && cp -l bp/passage/$b.exr $R/gpu-passage/layers/; }; done; cp bp/manifest.jsonl $R/gpu-passage/layers/
cp v/tmp/swipes.cjs $R/tests/ 2>/dev/null
nice bl/bin/python $R/gpu-between/keep.py bw $R/gpu-between/masters | tail -1
bash snapshot.sh "$1"
