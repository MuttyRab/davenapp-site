# Release 17: the rest of the Premium shelf

One film of 133 pictures for wide screens (1200x675, 40 samples): each volume steps out of the row as it is named. The processor makes the 34 whose number is a multiple of four; `frames.txt` lists the other 99, which are made here. Nothing is made twice.

`worker.sh` runs unattended on a rented Ubuntu machine and needs no login, key or answer. It proves its way out first, installs Blender 5.3.1, and makes the four pictures in `ref/` at full quality. Each must be the processor's own picture (PSNR at least 46 dB, SSIM at least .997, no change of light, texture or shape: `gate.py`). If all pass it goes on by itself; if not it sends them, waits 15 minutes for a person, and ends. Archives are at most 72 MB, each with its SHA-256 and read back from the store; a manifest gives the sum of every file. It destroys its own instance when it is done, and after 90 minutes whatever happens.

**24 December 2026:** this batch was rendered on the card but could not be sent; the processor made the pictures instead. `worker.sh` now sends through `../gpu-transfer` (read its README before renting again). The commit the first runs used is `1d3036cb46adc4ac9401d11bc941224e0104563a`.

`get.sh <INDEX link> <folder>` fetches, checks and unpacks, and names any picture that is missing.
