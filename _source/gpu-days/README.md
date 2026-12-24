# Release 18: Purim, Tisha B'Av and the upright Premium shelf

`frames.txt` lists 394 pictures, each at the processor's own full quality:

- `dates/port-*` and `dates/desk-*`, 172 each: the long table with a gilt megillah case for Purim and one low candle for Tisha B'Av (880x1100 and 1600x1000, 64 samples). Only the pictures the film uses.
- `track6/*`, 50: the odd pictures of the Premium shelf held upright (880x1400, 40 samples). The processor makes the even ones.

`worker.sh` runs unattended on a rented Ubuntu machine with one NVIDIA card. It needs no login, key or answer:

1. sends one 5 MB part out and back (`../gpu-transfer`); if that fails, nothing else is paid for
2. installs Blender 5.3.1 and makes the four pictures in `ref/` at full quality: each must be the processor's own picture (`gate.py`: PSNR at least 46 dB, SSIM at least .997, no change of light, texture or shape)
3. if they pass, renders the rest and sends what is finished every 20 pictures, each part read back and compared
4. ends itself: destroyed when everything has left, only stopped (disk kept) when something has not. 60 minutes at most (`LIMIT`)

`get.sh <INDEX link> <folder>` fetches and checks everything sent so far; the last INDEX link in the log lists it all. **Do not start a stopped machine of this job again:** the installer fails the second time and this worker then deletes the machine. See `../gpu-holiday/README.md`.
