#!/bin/bash
# get.sh <INDEX link> <folder>: fetch every archive the worker listed that is not here yet, check its SHA-256, unpack it
set -u; mkdir -p "$2"; cd "$2"; curl -fsS --retry 5 "$1" -o INDEX || exit 1; bad=0
while read -r s n name u; do case "$u" in https://qurl.sh/*) ;; *) echo "not a link of the store: $u"; bad=1; continue;; esac; [[ "$name" =~ ^[a-z0-9-]+$ ]] || { bad=1; continue; }; [ -e "$name.ok" ] && continue
  curl -fsS --retry 5 --retry-delay 10 "$u" -o "$name.tar"; if echo "$s  $name.tar" | sha256sum -c --quiet; then tar --no-same-owner -xf "$name.tar" && touch "$name.ok" && rm "$name.tar" && echo "$name ok"; else echo "$name DIFFERS"; bad=1; fi; done < INDEX
echo "$(ls *.ok 2>/dev/null | wc -l) of $(wc -l < INDEX) archives here and checked"; exit $bad
