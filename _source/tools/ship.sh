#!/bin/bash
# ship.sh <title> <body file> : checkpoint, pull request, merge, deploy, compare every live file. Uses gates already passed.
bash /tmp/claude-0/s/286183541315/scratchpad/v/tmp/ended.sh || exit 9
set -e; set -- "$1" "$(realpath "$2")"; [ -f "$2" ]; S=/tmp/claude-0/s/286183541315/scratchpad; cd /home/user/davenapp-site; R=repos/MuttyRab/davenapp-site
cp $S/docs/SCREENSHOTS.md $S/docs/RESUME.md docs/; bash $S/snapshot.sh "Checkpoint: $1" | tail -1; git fetch -q origin main; B=$(git rev-parse origin/main)
export GIT_INDEX_FILE=$S/tmp/idx; git read-tree HEAD; git rm -rq --cached _source; T=$(git write-tree); unset GIT_INDEX_FILE
C=$(git commit-tree $T -p HEAD -m "$1

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01EB682auMiySuEccx62NkkY")
[ $(git ls-tree -r --name-only $C | grep -c _source) = 0 ]; git diff --stat $B $C | tail -12; git push -q origin $C:refs/heads/claude/tender-cannon-8tlfxx
python3 - "$1" "$2" $B > $S/v/tmp/pr.json <<'P'
import sys,json;t,f,b=sys.argv[1:];x=open(f).read().strip()+f"\n\n## Rolling back\n\nRevert this merge to return to `{b}`.\n\n🤖 Generated with [Claude Code](https://claude.com/claude-code)\n\nhttps://claude.ai/code/session_01EB682auMiySuEccx62NkkY"
json.dump(dict(title=t,head='claude/tender-cannon-8tlfxx',base='main',body=x),sys.stdout)
P
N=$(gh api $R/pulls --input $S/v/tmp/pr.json --jq .number); echo "pull request $N"; sleep 4
python3 -c "import json,sys;json.dump(dict(merge_method='squash',sha=sys.argv[1],commit_title=sys.argv[2]+' (#'+sys.argv[3]+')',commit_message='Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01EB682auMiySuEccx62NkkY'),open('$S/v/tmp/merge.json','w'))" $C "$1" $N
gh api -X PUT $R/pulls/$N/merge --input $S/v/tmp/merge.json --jq .merged; git fetch -q origin main; J=$(git commit-tree 'HEAD^{tree}' -p origin/main -p $C -p HEAD -m "Sources after: $1

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01EB682auMiySuEccx62NkkY"); git update-ref refs/heads/claude/tender-cannon-8tlfxx $J; git reset -q; git push -q origin claude/tender-cannon-8tlfxx; M=$(git rev-parse origin/main) # joined with the last checkpoint: a push sends only what is new, never the 2 GB of sources again; echo "main $M  back to $B"
for i in $(seq 9); do sleep 7; W=$(gh api "$R/actions/runs?head_sha=$M" --jq '.workflow_runs[]|.status+" "+(.conclusion//"")'); echo "$W" | grep -q completed && break; done; echo "deploy: $W"
