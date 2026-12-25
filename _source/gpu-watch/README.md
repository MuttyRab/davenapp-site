# The watch by daylight: 59 pictures for one rented card

The film of the Apple Watch section: a gold watch on a sunlit sill, turning as the page is scrolled. 61 wide pictures (1600x900) and 61 for phones (1080x1000), Cycles, 32 samples, denoised, the very scene of `../b3d/dayw.py`.

**Who makes what.** The processor makes all 61 for phones and the two wide references (24, 48). The card makes the 59 wide ones left, in the opposite order to the processor's (`frames.txt`). Before anything is started, `ls` the finished ones: if none is missing, there is nothing to rent.

| | |
|---|---|
| Machine | one RTX 3090 (or 4090), Docker, `ubuntu:24.04` or a CUDA image on it, driver 550 or newer, 40 GB of disk, 100 Mbit/s or more both ways, reliability 98% or more |
| Start | the whole of `start.sh` as the on-start script. No key, token or password goes in |
| Gate | four full-size pictures against the processor's own in `ref/` (`gate.py`: PSNR, SSIM, the worst patch, colour). One refused: they are sent, nothing more is made, the machine stops. Nothing can overrule it |
| Out | lossless masters, proved pixel by pixel, parts of 8 MB, each with its SHA-256, read back and compared; one `FINAL INDEX` link, 72 hours |
| End | it **stops** itself: finished, refused, broken, or after 40 minutes. It never deletes a disk. Started again, it goes on where it was |
| Fetch | `bash get.sh <FINAL INDEX link> <folder>`; only **THE DISK IS NOT NEEDED ANY MORE** means that the machine may be deleted, by its owner |
| Merge | `merge.py <folder>/png <the processor's folder>`: only what is missing goes in; a picture made by both must pass the same gate |

`rehearse.sh <python with Blender>` tries all of it on one computer with small pictures.

Everything in `stone/` is made here (the stone) or is a picture of the app's own watch screen that is on the public site.
