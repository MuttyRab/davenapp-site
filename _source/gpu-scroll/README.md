# Release 9: the pictures behind the scroll

Four camera moves, 823 pictures, for a homepage in which the camera, the sun and the words follow the reader's scrolling, forwards and back.

| scene | what moves | pictures | size | samples |
|---|---|---|---|---|
| `fri` | one Friday: the sun goes round and the candles light while the camera comes in to the phone | 2 × 121 | 1600×900, 900×1350 | 64, linear OpenEXR |
| `ked2` | Kedusha in gold: the camera settles over the leather, then a light crosses from one nusach to the other | 2 × 127 | 1600×720, 880×1100 | 40 |
| `sill` | the zmanim sill: a winter day passes while the camera comes in | 2 × 109 | 1600×900, 880×1100 | 48 |
| `shelf` | along the seforim to the phone, for a phone held upright | 109 | 880×1400 | 48 |

`worker.sh` runs unattended on a rented Ubuntu machine and needs no login, key or answer:

1. It proves its way out (a small file, there and back) before anything is installed.
2. It installs Blender 5.3.1 as a Python module and checks every sky picture against `skies/sums.json`.
3. **Quality gate.** It makes the seven reference pictures in `ref/` at full quality and compares them with the processor's own (`compare.py`, `gate.py`). Two random seeds on one processor are 38 to 45 dB apart; here each picture must reach PSNR ≥ 46 dB, SSIM ≥ .997, and no change of light, texture or shape. Each scene stands or falls by its own references: scenes that pass are rendered at once, a scene that fails is left out. If none passes it sends all seven, waits 15 minutes for a person, and ends.
4. It renders every third picture of every scene first and then the ones between, so a run cut short is still even.
5. It sends archives of at most 72 MB (never above 80), each with its SHA-256, reads each one back from the store and compares it, and lists them in an INDEX. At the end a manifest gives the SHA-256 of every file.
6. It stops rendering 16 minutes before `LIMIT` (90 minutes), sends what it has, and destroys its own instance. Names in `skip.txt` are not made: that is how a later run finishes an earlier one.

`get.sh <INDEX link> <folder>` fetches, checks and unpacks, and names any picture that is missing.
