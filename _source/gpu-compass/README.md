# The Prayer Compass: the rendered scene

One shot, twice: `desk` 1920x1080 and `port` 1080x1620, 145 pictures each, 290 in all, Cycles, 160 samples, OptiX, denoised.

| pictures | what happens |
|---|---|
| 000-040 | macro over the glass: the turned ring, the ridged hand, the light that runs on the ring; the Wall is far to the left |
| 040-087 | the visitor turns, the paving goes round the phone, the camera rises and the Wall comes in |
| 070-108 | within ten degrees, as in the app: the light comes to rest in its cup and the gold sets out from it over the glass |
| 108-144 | the camera goes back in; the hand stands straight at the brightest stone |

- `tex.py` makes the stone (heights, colours); nothing is a photograph. `scene.py` holds geometry, light and camera. `ink.png`, `gold.png`: the app's own lettering, drawn by `words.cjs` from the geometry, type and wording of the app's compass, compared with a real capture.
- The order is every fourth picture first: a run cut short is still a whole film.
- `run.py --bench` makes the four pictures in `ref/`; `gate.py` compares them. `pack.py` makes AVIF masters at the width the site draws (1600, 880; 4:4:4, 41.5 dB or better), about 45 MB in all; the full-size PNGs stay on the disk.
- `worker.sh` runs all of it on a rented card without a login, and sends as it goes. `get.sh <INDEX link> <folder>` fetches and checks.

**If the store refuses:** the machine stops itself and keeps `/root/compass/out`. The account's owner copies `out/full` (small masters) or `out/png` with Vast's own Cloud Copy to a private bucket, or with `vastai copy <id>:/root/compass/out/full ./full` to their own computer. Starting the machine again also goes on where it was.
