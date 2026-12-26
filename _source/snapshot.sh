#!/bin/bash
# Copy the working source into the repo's _source folder, commit and push the redesign branch. Never main.
# snapshot.sh "commit message"
set -e
S=/tmp/claude-0/s/286183541315/scratchpad; R=/home/user/davenapp-site; D=$R/_source
cd $R; [ "$(git branch --show-current)" = claude/tender-cannon-8tlfxx ] || { echo wrong branch; exit 1; }
mkdir -p $D/{build,b3d,tools,corners,masters,screens,state,shots}
cp $S/build/{home,lib,pages}.py $D/build/
cp $S/b3d/*.py $D/b3d/; cp $S/b3d/*.sh $D/b3d/; cp $S/tools/*.{py,cjs,sh} $D/tools/; rm -f $D/tools/img2.py; cp -r $S/badge $D/; cp $S/render.py $S/snapshot.sh $S/restore.sh $D/; cp $S/frank500.ttf $D/
cp $S/exr/*.json $D/corners/; rm -f $D/state/*; cp $S/state/*.done $D/state/ 2>/dev/null || true
rm -rf $D/gpu-bench; cp -r $S/gpu/daven-render-bench $D/gpu-bench; rm -rf $D/gpu-bench/win; mkdir -p $D/gpu-scroll; (cd $S/gpu/r9; cp -r b3d ref floor skies stone screens *.py *.sh *.md *.txt *.ttf $D/gpu-scroll/; find $D/gpu-scroll -name __pycache__ -prune -exec rm -r {} +); [ -e $D/gpu-scroll/signal ] || echo > $D/gpu-scroll/signal; cp $S/gpu/rehearse.sh $S/gpu/draft9.sh $S/gpu/mk9.py $S/gpu/skies9.py $S/gpu/refs9.sh $D/tools/; cp $S/gpu/mkbundle.py $D/tools/mkbundle.py; cp $S/docs/*.md $D/; mkdir -p $D/stone-masks; cp $S/stone/{ash,sef}-desk.png $S/stone/{ash,sef}-port2.png $S/stone/both-*.png $D/stone-masks/
$S/bl/bin/python - <<'P'
# finished renders as near-lossless masters; app captures as they are, only smaller files
import os,glob
from PIL import Image
S='/tmp/claude-0/s/286183541315/scratchpad/';D='/home/user/davenapp-site/_source/'
def put(src,dst,q):
    if os.path.exists(src) and (not os.path.exists(dst) or os.path.getmtime(src)>os.path.getmtime(dst)):
        try:im=Image.open(src);im.load()
        except OSError:print('still being written, left out:',src);return
        im.save(dst,quality=q,method=4)
for n in('set-desk','set-port','free-desk','free-port','desk-desk','desk-port','panel','watch2-desk','watch2-port','wall-desk','wall-port'):
    if os.path.exists(S+f'state/{n}.done') or n.startswith('w'):put(S+f'look/{n}.png',D+f'masters/{n}.webp',96)
for p in glob.glob(S+'look/st-*.png')+glob.glob(S+'look/sky2-*.png')+glob.glob(S+'look/watch-*.png'):
    n=os.path.basename(p)[:-4]
    j=n.replace('watch-','watchB-') if n.startswith('watch-') else n
    if os.path.exists(S+f'state/{j}.done'):put(p,D+f'masters/{n}.webp',94)
for p in glob.glob(S+'num2/*.png'):put(p,D+f'masters/num2-{os.path.basename(p)[:-4]}.webp',92)
for p in glob.glob(S+'num3/*.png'):put(p,D+f'masters/num3-{os.path.basename(p)[:-4]}.webp',92)
for k in('track6','track3','turn3','gold','turn4','track4','days5','gold5','dawn'):                                       # film frames, so a render queue can be picked up where it stopped
    if k=='gold' and not os.path.exists(S+'state/gold3.done'):continue
    for p in glob.glob(S+k+'/*.png'):put(p,D+f'masters/{k}-{os.path.basename(p)[:-4]}.webp',92)
    for p in glob.glob(S+k+'/*.json'):open(D+f'corners/{k}-{os.path.basename(p)}','w').write(open(p).read())
for w in('ash','sef'):
    for f in('desk','port'):
        if os.path.exists(S+f'state/slate-{w}-{f}.done'):put(S+f'stone/d-{w}-{f}.png',D+f'masters/slate-{w}-{f}.webp',96)
for p in [q for q in glob.glob(S+'cap3/*.png') if not q.endswith(('pesach.png','omer.png'))]:put(p,D+'screens/'+os.path.basename(p)[:-4]+'.webp',95)
P
cp $S/keep/*.{png,jpg} $D/shots/ 2>/dev/null || true
if grep -rnIE "eyJ[A-Za-z0-9_-]{30}|ghp_|AKIA[0-9A-Z]{12}|PRIVATE KEY|service_role|sk_live" $D --exclude=snapshot.sh; then echo "possible secret, stopped"; exit 1; fi
du -sh $D; git add -A; git commit -q -m "$1

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01EB682auMiySuEccx62NkkY"
for i in 1 2 3 4; do git push -q --force-with-lease -u origin claude/tender-cannon-8tlfxx && break; sleep $((i*4)); done
echo "local $(git rev-parse HEAD)"; echo "remote $(git ls-remote origin claude/tender-cannon-8tlfxx | cut -f1)"
