# The moments between the pictures of the Premium shelf

The film of the Premium section has 111 pictures. In four stretches of it a page slides over the glass of the phone, and there the pictures stood too far apart. These are 56 more: 28 wide (1600x900) and 28 for phones (1080x1000), Cycles, 64 samples, denoised, the very scene of `../b3d/library.py`, at the odd ones of 221 even places. Nothing that exists is rendered again.

**Every picture comes with its layers** (`../RENDERING.md`), so the screen of the phone can be changed later without rendering the room again:

| File | What it is |
|---|---|
| `<name>.png` | the finished picture, 8 bits with fine dither, lossless |
| `<name>.json` | camera, corners of the glass, moment, samples, seed, which screen art |
| `<name>.exr` | scene-linear, lossless: the room with the screen dark; U and V of the glass; how much of each point is glass, with everything in front of it taken off; reflections and glare; depth; and what the screen throws on the room, in 32 parts |
| `manifest.jsonl` | for every file: size, SHA-256, seconds, moment, samples, seed, Blender, hashes of the art and of the code |

`swap.py` puts another screen in; `equal.py` compares the result with full renders. Proved at the two hardest angles: as near to a long clean render as an ordinary full render is.

**Who makes what.** The processor makes all of them (`cpu.py <folder> pic`, then `cpu.py <folder> layers`; it goes on where it stopped). A rented card may take part; nothing waits for it.

The worker for a card is that of `../gpu-watch` (gate of four full-size pictures against the processor's own, lossless parts of 8 MB with SHA-256 read back, stops itself, never deletes): `launch.sh` starts one pinned commit and stops the machine at 28 minutes whatever happens. `rehearse.sh <python with Blender>` tries all of it here with small pictures.

**Kept as it goes.** `night.sh <folder>` is the processor's long run (one at a time, waits for screen recordings, only what is missing). `keep.py <folder> masters` puts every finished file, checked against the manifest, into `masters/` here (lossless WebP, `.json`, `.sum`, then the `.exr`). `verify.py` counts what is whole, missing or damaged. To go on elsewhere: turn `masters/*.webp` back into `lib/*.png` with their `.sum`, put `manifest.jsonl` beside `lib/`, and start `night.sh`.
