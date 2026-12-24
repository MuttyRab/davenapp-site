# The Prayer Compass: the rendered scene

One shot, twice: `desk` 1920x1080 and `port` 1080x1620, 97 pictures each, 194 in all, Cycles, 160 samples, OptiX, denoised.

| pictures | what happens |
|---|---|
| 000-036 | macro over the glass: the turned ring, the ridged hand, the light that runs on the ring; the Wall is far to the left |
| 036-056 | the visitor turns, the paving goes round the phone, the camera rises and the Wall comes in |
| 054-074 | the arrow is in line: the light comes to rest in its cup and the gold sets out from it over the glass |
| 074-096 | the camera goes low behind the hand and in, and the lit Wall rises straight ahead of it |

`retime.py` measured how much the picture changes along the way; `WAY` in `scene.py` evens it out, so that no stretch of scrolling looks frozen.

- `tex.py` makes the stone (heights, colours); nothing is a photograph. `scene.py` holds geometry, light and camera. `ink.png`, `gold.png`: the app's own lettering, drawn by `words.cjs` from the geometry, type and wording of the app's compass, compared with a real capture.
- The order is every fourth picture first: a run cut short is still a whole film.
- `run.py --bench` makes the four pictures in `ref/`; `gate.py` compares them. `pack.py` makes AVIF masters at the width the site draws (1600, 880; 4:4:4, 41.5 dB or better), about 30 MB in all; the full-size PNGs stay on the disk.
- `worker.sh` runs all of it on a rented card without a login, and sends as it goes. `get.sh <INDEX link> <folder>` fetches and checks.

**If the store refuses:** the machine stops itself and keeps `/root/compass/out`. The account's owner copies `out/full` (small masters) or `out/png` with Vast's own Cloud Copy to a private bucket, or with `vastai copy <id>:/root/compass/out/full ./full` to their own computer. Starting the machine again also goes on where it was.
