#!/bin/bash
# ship56.sh: v156, only if its gate has ended clean
S=/tmp/claude-0/s/286183541315/scratchpad; bash $S/v/tmp/ended56.sh || exit 9
set -e; cd /home/user/davenapp-site; R=repos/MuttyRab/davenapp-site; git fetch -q origin main; B=$(git rev-parse origin/main); [ $B = b0658e1338bb622cfe23ccea94ca9bf9d49f3e13 ]
export GIT_INDEX_FILE=$S/tmp/idx56; git read-tree HEAD; git rm -rq --cached _source; git update-index --cacheinfo 100644,$(git rev-parse origin/main:docs/RESUME.md),docs/RESUME.md; T=$(git write-tree); unset GIT_INDEX_FILE
M="v156: every scene moves on Android again"; L="Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01EB682auMiySuEccx62NkkY"
C=$(git commit-tree $T -p HEAD -m "$M

$L"); [ $(git ls-tree -r --name-only $C | grep -c _source) = 0 ]; git diff --stat $B $C | tail -20; git push -q origin $C:refs/heads/claude/tender-cannon-8tlfxx
python3 - "$M" $B $S/v/tmp/body88.md > $S/tmp/pr56.json <<'P'
import sys,json;t,b,f=sys.argv[1:]
json.dump(dict(title=t,head='claude/tender-cannon-8tlfxx',base='main',body=open(f).read().strip()+f"\n\n## Rolling back\n\nRevert this merge to return to `{b}`.\n\n🤖 Generated with [Claude Code](https://claude.com/claude-code)\n\nhttps://claude.ai/code/session_01EB682auMiySuEccx62NkkY"),sys.stdout)
P
N=$(gh api $R/pulls --input $S/tmp/pr56.json --jq .number); echo "pull request $N"; sleep 4
gh api -X PUT $R/pulls/$N/merge -f merge_method=squash -f sha=$C -f commit_title="$M (#$N)" -f commit_message="$L" --jq .merged; git fetch -q origin main; echo "main now $(git rev-parse origin/main)"
J=$(git commit-tree 'HEAD^{tree}' -p origin/main -p $C -p HEAD -m "Sources after v156

$L"); git update-ref refs/heads/claude/tender-cannon-8tlfxx $J; git reset -q; git push -q origin claude/tender-cannon-8tlfxx
for i in $(seq 40); do sleep 6; curl -s "https://davenapp.com/scroll.js?c=$i$RANDOM" | grep -q "const V = '156'" && { echo "live after $((i*6)) s"; exit 0; }; done; echo "NOT LIVE YET"; exit 1
