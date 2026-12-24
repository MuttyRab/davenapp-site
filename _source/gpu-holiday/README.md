# The holiday film for wide screens

172 pictures, 1600x1000, 64 samples, the processor's own quality: the long table with a gilt megillah case for Purim and one low candle for Tisha B'Av. The scene is `../gpu-days/b3d/dates.py`, unchanged since a card passed its gate on 24 December 2026. The phone's 172 pictures are not in this job: they are finished elsewhere.

## First: the old disk may hold them already

The stopped machine **67755009** passed the gate at minute 32, had until minute 60, and needs about 20 minutes for its whole list. What it had not yet sent, it kept in `/root/days/out/full/dates`.

**Do not start 67755009.** Its installer fails when it runs a second time (`uv venv`: "already exists"), and that worker answers a failure by deleting its own machine, disk and all. It can be read while it is stopped:

1. `vastai execute 67755009 'ls /root/days/out/full/dates'` : a full set has 172 names `desk-*.png`
2. `vastai copy 67755009:/root/days/out/full/dates/ ./dates`
3. `bash rescue.sh ./dates` on the same computer (python3 with numpy, pillow, opencv-python-headless): compares with the references, packs without loss, sends, prints `FINAL INDEX <link>`

## Otherwise: a card

Ubuntu 22.04 or 24.04, one RTX 3090 (the kind that passed), 40 GB of disk. `COMMIT` is the pinned commit; the worker refuses any other.

    apt-get update -qq && apt-get install -y -qq curl && export COMMIT=<commit> LIMIT=60 && curl -fsSL https://raw.githubusercontent.com/MuttyRab/davenapp-site/$COMMIT/_source/gpu-holiday/worker.sh -o /root/worker.sh && bash /root/worker.sh

What it does, in order: one part there and back through the store; Blender 5.3.1; four full-quality pictures against `ref/`; if all pass, the other 169 (one of the four is only a reference); every 60 pictures the finished ones are sent; a manifest; it stops itself.

- **Gate** (`gate.py`): PSNR 46 dB, SSIM .997, light within .25, no patch off by more than 1 of 255, detail within 3 per cent. The same limits as before; the 3090 had 59.8 to 62.1 dB. A refusal sends the four pictures and stops the machine. Nothing overrules it.
- **Time**: 3.7 s a desktop picture on the 3090 with CUDA, so 11 minutes of rendering. Installing took 3 minutes on one host and about 30 on another. 15 to 45 minutes in all.
- **Lossless** (`pack.py`): every master is a lossless WebP, opened again and compared pixel by pixel before it is kept, with the SHA-256 of its raw pixels beside it. About 0.75 MB each instead of 1.7 MB, about 130 MB in all.
- **The store** takes 50 uploads an hour from one address; that, not a lack of room, is what cut the last film off (HTTP 429). This job needs about 30, and `xfer.py` now counts them across runs and waits instead of being refused.
- **The disk**: `worker.sh` has no command that deletes a machine. Finished, refused, broken or out of time, it only stops. Started again, it goes on where it was.

## Before any disk is deleted

`bash get.sh <FINAL INDEX link> <folder>` fetches everything, unpacks the 172 masters, and proves that each has the very pixels that left the card. Only when it prints **THE DISK IS NOT NEEDED ANY MORE** may the machine be deleted. The links last 72 hours.

`rehearse.sh <python with Blender>` tries all of this on one computer with small pictures: a kill half way, a refused card, a store that says no and comes back, a missing master.
