# The dates film, for a machine with an NVIDIA card

One long table with three days on it: Purim, Tisha B'Av, Chanukah. The camera travels along it and an iPhone travels with it. The phone's screen is left blank here; the app's own pages are put on it afterwards. Nothing in this folder is private: scene scripts, open fonts (OFL), two height pictures and reference frames.

| | |
|---|---|
| Frames | `dates/desk` 0–755 at 1600×1000, `dates/port` 0–755 at 880×1100. Then 458 pictures of the Kedusha film's low part again, from a little farther back, because a letter touched the edge there. 1970 in all |
| Quality | Cycles, 64 samples, adaptive threshold 0.02, OpenImageDenoise, motion blur 0.5, AgX Medium High Contrast. All fixed in the scripts; don't change them |
| Versions | Blender 5.3.1 as the Python module `bpy`, Python 3.13, numpy 2.5.3, opencv-python-headless 5.1.0.95 |
| Machine | Ubuntu 22.04 or 24.04, driver 535 or newer, 12 GB of card memory is plenty, 16 GB RAM, 20 GB disk |

Every second picture is made first, all the way round, then the ones between, so a run that is cut short is still even.

`worker.sh` is the instance's entry point, the same as the one in `gpu-kedusha`: no log-in, no open port, no key. It tests the way out, renders five benchmark frames, compares them with `ref` and `floor`, sends them, and waits up to 40 minutes. `signal` in this folder is the only thing it listens to: `go <run>` renders, `done <run>` ends it. A second line may name frames to leave out (`dates/desk-012 kedusha/port-007`).

Every 108 frames go out as one archive. `get.sh <INDEX link> <folder>` fetches, checks and unpacks. Links last 24 hours or 4 downloads. It stops rendering at 136 minutes, sends what is left, and destroys its own instance at 150 minutes, or earlier when told or when nobody answers.
