#!/bin/bash
# the whole worker with tiny pictures and a stand-in store: rehearse.sh "<scenes that passed>"
S=/tmp/claude-0/s/286183541315/scratchpad; T=$S/gpu/reh/$(date +%s); mkdir -p $T/repo/_source/gpu-scroll $T/store $T/work; cd $S/gpu/r9; cp -r b3d ref skies stone screens *.py *.sh *.txt *.ttf $T/repo/_source/gpu-scroll/; rm -rf $T/repo/_source/gpu-scroll/b3d/__pycache__; echo > $T/repo/_source/gpu-scroll/signal
cd $T/repo; git init -q -b claude/tender-cannon-8tlfxx; git add -A; git -c user.name=t -c user.email=t@t commit -qm t; git config uploadpack.allowFilter true; git config uploadpack.allowAnySHA1InWant true
export STAND=$T/store PATH=$S/gpu/reh/bin:$PATH; TEST=1 TINY=1 ONLY="$1" SRC=file://$T/repo COMMIT=$(git rev-parse HEAD) WORK=$T/work DEVICE=CPU HOLD=7 bash $S/gpu/r9/worker.sh > $T/log.txt 2>&1; grep "daven" $T/log.txt | cut -c1-210; echo "$T"
I=$(grep -o 'https://qurl.sh/[0-9a-f]*/INDEX' $T/log.txt | tail -1); bash $S/gpu/r9/get.sh $I $T/got 2>&1 | tail -4 | cut -c1-300
