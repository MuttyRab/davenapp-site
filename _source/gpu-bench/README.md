# Render-only bundle

Ten frames of the Daven website's 3D scenes, for comparing a graphics card with the processor that renders them now. It holds scene scripts, one Hebrew font (OFL, licence included), one app screenshot already on the website, two engraving masks, two computed skies and ten finished reference frames. It holds no keys, no accounts, no app source and no website code, and it makes no network requests after `setup.sh`.

**Needs:** Ubuntu 22.04 or 24.04, x86-64, an RTX card with driver 535 or newer, 8 processor cores or more, 16 GB of memory, 15 GB of free disk. Blender is pinned: `bpy 5.3.1` (its OptiX kernels are inside the package), Python 3.13.

On a rented container (Vast.ai and similar), start the image with `-e NVIDIA_DRIVER_CAPABILITIES=all`. Without it the OptiX library is often left out of the container; `setup.sh` says whether it is there. `--device CUDA` works without it, only slower.

```bash
bash setup.sh
```

```bash
venv/bin/python bench.py --device OPTIX
```

```bash
venv/bin/python compare.py ref bench-optix --sheet bench-optix/sheet.png
```

```bash
tar czf result.tgz bench-optix
```

`bench.py` prints the seconds for each frame, the time spent around it (starting Blender, building the scene) and what the remaining frames would take. `--device CUDA` and `--device CPU` do the same work another way. If no card is found it stops; it never falls back to the processor quietly.

## The same picture

Samples, bounces, noise threshold, seed, size, colour and the OpenImageDenoise denoiser are all set in `b3d/*.py` as on the site, and are the same for every device. The only switches are in `b3d/device.py`. Three of the ten frames (`num3/16`, `sun/desk-022`, `sun/port-080`) are made with `DAVEN_RAILS=1`, because their reference frames were made before the window's rails were taken out. The final frames are made without it.

## How different is too different

Two renders on the same processor that differ only in their random seed are this far apart. Frames from a card should fall within it, and look right to the eye.

| Frame | PSNR | SSIM | light | light, worst patch | texture | largest difference after blur |
|---|---|---|---|---|---|---|
| gold5/port-00.png | 38.72 | 0.98712 | 0.006 | 0.43 | 1.0055 | 13.46 |
| sun/desk-022.exr | 40.57 | 0.99464 | -0.033 | 1.0 | 1.0145 | 20.25 |
| track4/008.png | 45.07 | 0.99571 | 0.009 | 0.41 | 1.0152 | 12.16 |

From a new folder on the processor, all ten frames came out identical to `ref/`, pixel for pixel.

## The rest of the frames

```bash
venv/bin/python run.py --device OPTIX --out out golddesk goldport
```

Scenes: `shelf shelfhi num hero sundesk sunport dawn golddesk goldport window`. It skips frames that exist, so it can be stopped and started. `dawn` and `window` need all their skies in `skies/`, which this small bundle leaves out. A film is never made half on one machine and half on another: a scene is given over whole, or not at all.
