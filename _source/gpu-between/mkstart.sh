#!/bin/bash
# mkstart.sh <commit>: writes launch.sh, which starts the worker of that commit and no other, and stops the machine within 30 minutes
cd "$(dirname "$0")"; sed -e "s/@COMMIT@/$1/" -e "s/@SHA@/$(git show $1:./worker.sh | sha256sum | cut -d' ' -f1)/" launch.in > launch.sh; bash -n launch.sh && cat launch.sh
