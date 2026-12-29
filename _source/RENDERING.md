# How Daven pictures and films are rendered

**The standing rule (the owner's, December 2026): every new render is made so that the app screen in it can be changed later without rendering the scene again, and without any loss against what a full render would give.** It holds for stills, for films, for the processor and for a rented card. Older scenes are not rendered again only to meet it; they come under it the next time they have to be rendered anyway.

## What is kept for every picture

| Layer | File | What it is |
|---|---|---|
| Screen art | `ui/<screen>@<app version>.png` + SHA-256 | The authentic app screen, full size, never scaled, with its line in `SCREENSHOTS.md`. A new app version is a new file; the old one stays |
| Base | `base/<film>-<format>-<frame>.exr` | The scene with the screen dark (its emission zero, its glass in place), scene-linear, 16 bit half float, lossless. The glare and the reflections on the glass are in here, because they do not depend on what the screen shows |
| Screen light | `gain/….exr` | The screen alone, shining plain white, all other light off, seen directly. It says for every pixel how much of the screen reaches the eye: coverage, soft edges, what stands in front of it, the falling off through the glass |
| Spill | `spill/….exr` | The light the screen throws on other things and its reflections in them, for a white screen, without what is seen directly |
| Place on the glass | `uv/….exr` | 32 bit float U and V of the screen for every pixel, with depth (Z). And in `scene.json`: the camera matrix, the four corners of the glass in the picture, size, frame number, film position |
| Masks | `mask/….exr` | Screen, phone, and every object that can stand in front of it, with soft edges (Cryptomatte or one mask each) |
| Recipe | `scene.json` | Script and its SHA-256, Blender version, samples, seed, denoiser, view transform, light and texture hashes |

`gpu-between/` is the working example: `layers.py` makes all of these in one extra render per frame and writes them into **one** `<frame>.exr` (parts `base`, `spill0`…`spill19`, `gain`, `uv`, `z`, `m0`, `m1`); `<frame>.json` holds the camera, the corners, the lens and the recipe; `swap.py` puts a screen in; `equal.py` judges it. A new scene should use the same files.

Light adds up, so in scene-linear light the finished picture is

`base + strength × gain × screen(U, V) + the sum over the zones of the screen of spill × (mean light of the page in that zone)`

and only then come the view transform, bloom and grain, the same as in a full render. **Never** paste a screen onto a finished, tone-mapped picture: edges, glare and highlights would be wrong.

## Changing a screen

1. Put the new art beside the old one under its own version. Nothing is overwritten.
2. Sample it through U and V with an area filter (at least 4 × 4 samples in a pixel), so small text neither shimmers nor goes soft.
3. The spill is the only part that depends on the art as a whole. If the new screen is about as bright and as coloured as the old one, the white spill times the mean colour is enough. If not (light to dark, or a large block of colour), render **only the spill pass** again with the new art: no base, few samples, a small part of the time.
4. A mirror that shows readable text of the screen (a table top, a second glass) needs that pass again too.
5. When a page slides or a new one crosses the glass, the movement is written into the film's `.flow` heading (`k`), so the player works out the moments between exactly (`tests/feel/glasspack.py`). Measure it again after the change.

## What went wrong the first time, so that it does not again

- The white light that makes the spill must shine **forwards only and hide nothing**: light plus a transparent surface. A plain glowing sheet lit the glass behind it and hid the glare from the mirror.
- Cycles mixes neighbouring points of a page in the file's own colours and only then goes into linear light. `swap.py: linear` does the same; the other order makes small text too light.
- The pixel window is Blackman-Harris 1.5 pixels to each side at Blender's setting of 1.5. Another window makes the text visibly softer or harder.
- The corners of the phone's screen are not circles (exponent 2.35, `kit.py: rr`).
- Clean the light of all zones of noise **in one piece** and only share it out by zone. Twenty faint passes cleaned one by one are all a little wrong.
- Render the layers with a margin of 32 pixels and cut it off: at the very edge the denoiser invents light.
- If nothing stands before the screen, its edge is worked out from the camera's numbers (`glass.py: cover`) and carries no noise at all.

## Before anything is called equal

Render the whole picture afresh with the new screen for the hardest frames: the steepest angle, something in front of the screen, the brightest glare, the smallest text, a dark and a light screen, the fastest movement. The judge is a render of the glass and its surroundings with very many samples and **no denoiser** (`between.py`: `TRUTH=1200 ART=<page>`), after the view transform. Against it stand an ordinary full render of the same page (`SEED=0 ART=<page>`) and the composite (`equal.py`):

- inside the glass, on its edge (6 pixels each way) and outside it **separately**, the composite has to lie as near to the judge as the ordinary render does: at most 1 dB and .002 of SSIM further off (50 dB with .996 is beyond what can be seen), and no patch of 32 pixels off by more than 1.5 of 255, or .6 more than the ordinary render's own;
- two full renders with different seeds do **not** pass a fixed limit of 45 dB on edges and gold; so the ordinary render is the measure, not a number out of the air;
- text looked at side by side at 200%.

One frame refused means that the pass it depends on is rendered again. Nothing may be waved through, and a picture that was not compared is not called equal.

**The open siddur (26 December 2026)**, whose pages are laid in by the same way: one frame, a turning leaf on a laptop (`t6`), against a render of the whole scene with the pages in it, of 255: mean difference 0.71, 95 of 100 points within 2, 99 within 8, the greatest 149 at the edges of letters. That is one frame against one ordinary render, not the full judging above, so it is **not** yet called equal; the pages may be exchanged by `film.py`, and the hardest angles have still to be judged with `between.py` and `equal.py`.

## Films

- Look at the movement before asking for more frames: `tests/feel/src.py`, `ghost.py` and `gmap.py` show where the picture made between two frames does not hold. More frames are rendered only there.
- New frames go between existing ones; finished frames are not rendered again.
- On a rented card: processor references and `gate.py` first, disjoint missing frames only, lossless masters, a hash for every file, read back after sending, stops itself, never deletes. No keys in it. The owner decides about any spending.
- Masters go to the working branch (`claude/tender-cannon-8tlfxx`, `_source/`), never to the published folder.

## Always

Authentic current app screens only, with their source written down. No name of Hashem is ever faded, cropped, covered or animated apart. No sun line with dots, no crossed window bars.

## A light that is too strong in some pictures (siddur3d/calm.py)

The cover of the siddur caught the window for a few pictures and went pale. Nothing was rendered whole again: only the direct light of the cover was made twice, as it was and damped, with the same seed, and the difference is kept per picture (`siddur3d/calm/<form>-<moment>.npz`). `film.py` adds it in linear light after the pages are laid. The masters stay as they are, and the pages can still be exchanged.
