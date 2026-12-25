# The Premium shelf film, as the card made it

222 lossless masters (111 at 1600x900, 111 at 1080x1000), rendered on 25 December 2026 from commit `commit.txt`, all four gate pictures passed (`gate.txt`). `sha256sum -c MANIFEST.sha256` in this folder must pass; each `.sum` holds the hash of the bare pixels, so `../gpu-library/check.py <this folder> <folder for PNGs>` proves and unpacks them. `tools/library.py` makes the film from the PNGs.
