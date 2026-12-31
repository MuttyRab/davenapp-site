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
- `run.py --bench` makes the ten pictures in `ref/`, five along each film; `gate.py` compares them and says from which picture on the card may work. `pack.py` makes AVIF masters at the width the site draws (1600, 880; 4:4:4, 41.5 dB or better), about 30 MB in all; the full-size PNGs stay on the disk.
- `worker.sh` runs all of it on a rented card without a login, and sends as it goes. `get.sh <INDEX link> <folder>` fetches and checks.

**If the store refuses:** the machine stops itself and keeps `/root/compass/out`. The account's owner copies `out/full` (small masters) or `out/png` with Vast's own Cloud Copy to a private bucket, or with `vastai copy <id>:/root/compass/out/full ./full` to their own computer. Starting the machine again also goes on where it was.

**Where the card's pictures meet the processor's:** the first and the last picture the card makes of each film also come at full size. `join.py <processor's png> <folder>` holds them to the gate's limits at full size and looks at the step over the join.

## The arrow

Two cards were refused on 24 December 2026, for one spot: the corner of the ivory arrow in the opening pictures (port-000, one patch 3.2 of 255; elsewhere at most 0.3 there and 0.6 in desk-000).

- **What it was.** The arrow is three limbs that end in the same round tip, so the tip was there three times over: 1,217 of the ivory's 2,234 triangles lay exactly on another. A limb's ridge was also an open seam, so Blender's union could not clean this up, and the first repair (one baked mesh for every machine) carried the three skins along. Light that leaves one skin meets the next at no distance at all, and what happens then is left to each ray tracer.
- **How sure that is.** 384 of the 390 pixels the card changed lie where taking the extra skins away changes the picture here; the same ivory with one skin agreed everywhere else. It is not proved: Cycles' two ray tracers for processors agree with each other at that corner, so only a card can show it.
- **What was done.** `scene-one-skin.py` welds the ridge and tucks the shared ends of two limbs 0.05 mm inside the third; `bake_hand.py` joins them with the solver that keeps a mesh closed and gives the tip one rule for its light. `hand.npz` now has 528 triangles a part. `closed.py` and `layers.py` check that it is closed and that no triangle lies on another.
- **If a card still differs there,** the gate lets it make only the stretch from the first reference after which all pass, and the processor makes the opening. `gate_test.py` tries the gate itself.

Pictures made before this do not mix with pictures made after it.
