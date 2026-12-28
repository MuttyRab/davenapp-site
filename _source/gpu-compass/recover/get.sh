#!/bin/bash
# get.sh <FINAL INDEX link> <folder> [folder with the four that are here already]: fetches the originals and holds every one of the 194 to the card's own SHA-256
D=$(cd "$(dirname "$0")" && pwd); ALL=${ALL_FILE:-$D/ALL.sha256}; python3 -I -B "$D/../../gpu-transfer/xfer.py" get "$1" "$2" || { echo "KEEP THE DISK"; exit 1; }
[ -z "${3:-}" ] || for n in $(cat "${HAVE_FILE:-$D/HAVE.txt}"); do [ -f "$2/$n" ] || cp "$3/$n" "$2/"; done
if ( cd "$2" && sha256sum -c --quiet "$ALL" ); then echo "$(wc -l < "$ALL") originals are here, byte for byte as the card made them"; echo "THE DISK IS NOT NEEDED ANY MORE"; else echo "KEEP THE DISK"; exit 1; fi
