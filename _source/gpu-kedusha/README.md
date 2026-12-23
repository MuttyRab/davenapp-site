# The Kedusha film, for a machine with an NVIDIA card

Two gold wordings in green leather with a phone lying on them. The phone's screen is left blank here; the app's own page is put on it afterwards. Nothing in this folder is private: scene scripts, two height pictures, an open font (OFL) and reference frames.

| | |
|---|---|
| Frames | `desk` 0–359 at 1600×900, `port` 0–359 at 880×1320 (720 in all) |
| Quality | Cycles, 64 samples, adaptive threshold 0.02, OpenImageDenoise, motion blur 0.5, AgX Medium High Contrast. All fixed in the scripts; don't change them |
| Versions | Blender 5.3.1 as the Python module `bpy`, Python 3.13, numpy 2.5.3, opencv-python-headless 5.1.0.95 |
| Machine | Ubuntu 22.04 or 24.04, driver 535 or newer, 12 GB of card memory is plenty, 16 GB RAM, 15 GB disk |

```
bash setup.sh
venv/bin/python run.py --device OPTIX --bench
venv/bin/python compare.py ref bench --floor floor --sheet bench/sheet.png
venv/bin/python run.py --device OPTIX
tar cf kedusha-gpu.tar -C out kedusha frames.jsonl
```

`compare.py` puts each card frame beside the same frame from the processor. `floor` holds two of those frames from the processor with another random seed: the difference that noise alone makes. Card frames are good when their numbers are about the size of the floor's and `bench/sheet.png` (reference, card, difference ×8) shows no shape in the third column.

The `.json` beside each frame holds the corners of the phone's screen and must come back with the pictures. `run.py` can be stopped and started; finished frames are kept.

## Unattended worker (no log-in, no open port)

`worker.sh` runs by itself as the instance's entry point. It fetches this public bundle, opens an outbound Cloudflare quick tunnel to a read-only folder, renders the five benchmark frames, and waits. Its log prints `ADDRESS https://….trycloudflare.com   RUN …`. `get.sh` fetches the pictures and checks each one's SHA-256.

`signal` in this folder is the only thing the worker listens to: `go <run>` renders all 720, `done <run>` ends it. It destroys its own instance (Vast's documented `CONTAINER_API_KEY`, which never leaves the machine) when told, after 40 minutes without an answer, or after 150 minutes whatever happens. Everything it handles is public: no key, token or password goes in or out.
