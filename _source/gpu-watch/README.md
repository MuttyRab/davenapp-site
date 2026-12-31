# The watch by daylight: the wide pictures that are missing, for one rented card

The film of the Apple Watch section: a gold watch on a sunlit sill, turning as the page is scrolled. 61 wide pictures (1600x900) and 61 for phones (1080x1000), Cycles, 32 samples, denoised, the very scene of `../b3d/dayw.py`.

**Who makes what.** The processor makes **all** pictures that are missing; nothing is kept back for a card. No card was started with the corrected worker, and the film does not wait for one. `frames.txt` is only what a card would have made had it been started at 11:14 UTC on 25 December 2026. For the next film: write a new `film.py` and `ref/`, read the processor's scene out into `ref/scene-*.json`, list the missing pictures, pin, `rehearse.sh`; `scene.py`, `gate.py`, `worker.sh`, `launch.sh`, `check.py` and `merge.py` stay as they are.

| | |
|---|---|
| Machine | one RTX 3090 (or 4090), Docker, `ubuntu:24.04` or a CUDA image on it, driver 550 or newer, 40 GB of disk, 100 Mbit/s or more both ways, reliability 98% or more |
| Start | the whole of `start.sh` as the on-start script. No key, token or password goes in |
| Scene | before any picture, the whole scene is built and compared number by number (every object, mesh, material, light, camera, render setting, and where all of it stands in four pictures) with `ref/scene-*.json`, which was read out of the processor's own script. One number different and nothing is rendered (`scene.py`) |
| Gate | four full-size pictures against the processor's own in `ref/` (`gate.py`: PSNR, SSIM, the worst patch, colour). One refused: they are sent, nothing more is made, the machine stops. Nothing can overrule it |
| Out | lossless masters, proved pixel by pixel, parts of 8 MB, each with its SHA-256, read back and compared; one `FINAL INDEX` link, 72 hours |
| End | it **stops** itself: finished, refused, broken, or after 40 minutes. It never deletes a disk. Started again, it goes on where it was |
| Fetch | `bash get.sh <FINAL INDEX link> <folder>`; only **THE DISK IS NOT NEEDED ANY MORE** means that the machine may be deleted, by its owner |
| Merge | `merge.py <folder>/png <the processor's folder>`: only what is missing goes in; a picture made by both must pass the same gate |

`rehearse.sh <python with Blender>` tries all of it on one computer with small pictures.

Everything in `stone/` is made here (the stone) or is a picture of the app's own watch screen that is on the public site.

**Do not use the pin `22f72b41`.** Its `film.py` left the number of panes in the window to `gpu-days/b3d/things.py`, which has 2 by 3 (as the older films need), while the processor's copy had 1 by 3. So the gold and the glass would have reflected another window. The gate would have let it through: 56.47 dB, SSIM .99936, worst patch 3.88. Now the panes are said in `film.py`, and pictures 8 (phone) and 48 (wide) made on a processor from this folder are the originals to the last pixel: 0 of 1,080,000 and 0 of 1,440,000 differ. The limits of the gate are as they were.

What may still differ from a processor to a card: the last digits of the arithmetic, and with them which pixels the adaptive sampling (threshold .02) goes on with, and the denoiser running on the card (the same model). That is what the picture gate is for.
