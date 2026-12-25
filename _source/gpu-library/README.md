# The Premium library: 222 pictures for one rented card

The film for the Premium section: seven volumes on a shelf, each steps forward as the page is scrolled, and its real page out of the app comes up on the phone beside it. 111 wide pictures (1600x900) and 111 for phones (1080x1000), Cycles, 64 samples, denoised. The site has small drafts of it that must not be published; everything else on the page is built and waits for these.

**Why a card:** see "On the processor" below. **Why all 222:** the scroll shows every one of them; fewer would step.

| | |
|---|---|
| Machine | one RTX 3090 (or 4090), Docker, `ubuntu:24.04` or a CUDA image on it, driver 550 or newer, 40 GB of disk, 100 Mbit/s or more both ways, reliability 98% or more |
| Gate | four full-size pictures against the processor's own in `ref/` (`gate.py`: PSNR, SSIM, the worst patch, colour). One refused: they are sent, nothing more is made, the machine stops. Nothing can overrule it |
| Out | lossless masters, proved pixel by pixel, parts of 8 MB, each with its SHA-256, read back and compared; one `FINAL INDEX` link, 72 hours |
| End | it **stops** itself: finished, refused, broken, or after 60 minutes. It never deletes a disk. Started again, it goes on where it was |
| Fetch | `bash get.sh <FINAL INDEX link> <folder>`; only **THE DISK IS NOT NEEDED ANY MORE** means that the machine may be deleted, by its owner |

`rehearse.sh <python with Blender>` tries all of it on one computer with small pictures: a kill half way, a refused card, a store that says no and comes back.
