#!/bin/bash
# mkstart.sh <commit>: writes start.sh, which starts the worker of that commit and no other
cd "$(dirname "$0")"; sed -e "s/@COMMIT@/$1/" -e "s/@SHA@/$(git show $1:./worker.sh | sha256sum | cut -d' ' -f1)/" start.in > start.sh; bash -n start.sh && cat start.sh
