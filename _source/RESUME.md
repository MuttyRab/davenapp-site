# Resume here

Work in progress on the Daven website redesign. Branch `claude/tender-cannon-8tlfxx`. Nothing here is live, and it must not go to `main` until both release gates below pass. This folder (`_source/`) is for work only: **delete it before the release pull request is merged**, because GitHub Pages serves everything on `main`.

## Pick up from this commit

```bash
git checkout claude/tender-cannon-8tlfxx
_source/restore.sh /path/to/an/empty/work/folder     # copies scripts and masters, installs Blender's Python module
cd /path/to/an/empty/work/folder
python3 render.py status                             # what is rendered, what is left
nohup python3 render.py > render.log 2>&1 &          # renders only what is left
bl/bin/python tools/assets.py books                  # encode; also: board, slate, small, art, covers, fine, tiles, phones, sky, num
(cd build && python3 home.py && python3 pages.py)    # writes the 14 pages into the repository
(cd <repository> && python3 -m http.server 8777)     # every test uses this address
./snapshot.sh "Checkpoint: what changed"             # copy sources, commit, push this branch only
```

Finished jobs have a marker in `state/` and are never rendered twice. Final web files are already in `assets/`. The light passes (EXR, about 300 MB) are not stored: their encoded frames are in `assets/day`, and `b3d/day.py` can make them again.

## What the owner asked for

1. A redesign worthy of a top agency: massive wow factor, real 3D, original, no generic "AI" look. Direction: "Time, illuminated". Warm ivory, obsidian and gold; real Daven screens in dimensional iPhone and Watch hardware.
2. No bare gold sun line with dots, anywhere. A compact next-zman clock and times that can be scanned at once instead.
3. Only genuine current app screens, never altered or recoloured. Accurate prices, platform support, App Store links and Hebrew. Nothing the app does not do.
4. Keep every address, anchor, guide, search tag, privacy and support link, and the contact form. Website only.
5. **Latest, 22 December 2026:**
   - The light and white sections were the only ugly part. Rework all of them, on every page, to the same dark, warm, dimensional quality. Do not just recolour boxes.
   - The heading is exactly "Premium benefits".
   - The first three full-screen hero pictures were repetitive. One compact hero with a fixed headline and a prominent App Store button. The times of day become one sequence inside it. Everything important must be readable without waiting or interacting; reduced motion, keyboard and touch must work; loading must be light.
6. After each meaningful revision, export separate phone-size screenshots (1170 x 2532 PNG, no contact sheets).
7. Checkpoint often to this branch. No paid services or overages.

## Release gates, both on the same final build

1. A creative director who has not seen earlier rounds reviews real desktop and phone renders. Anything under a genuine 10/10 goes back for substantial revision and another review.
2. Then a second, new reviewer gets only the brand brief, that build's desktop and phone screenshots and the user journey. No scores, no feedback, no opinions. It must also give a genuine 10/10. Any change restarts both gates.
3. Function, accessibility and speed checks pass on that build.

Only then: pull request, merge, live check, and roll back if anything serious breaks. The builder never scores the work and never coaches a reviewer. Verdicts go in `REVIEW-LOG.md`.

**State: no reviewer has seen this direction yet.** Neither gate has started.

## Done

- New hero, "what it does" strip, free scene, "Premium benefits", price board, questions, guides, the dark inner pages, 30-day Tehillim calendar: written and building.
- Day sequence (44 frames, desktop and phone), turning phone (30), Hebrew numerals (30), skies, watch, phones: final, in `assets/`.
- Calendar tests: 38 dates and places correct. Open-tab test: correct apart from one date after the data ends in 2032.

## Left

- Renders marked LEFT by `render.py status`, then encode them.
- Look at every page at phone, tablet, desktop, short and very wide sizes. Contrast (`tools/ink.cjs`), layout and flows (`tools/qa.cjs`), accessibility (`a11y.cjs`), actions (`use.cjs`), forms, links, print, reduced motion, no JavaScript, data saver, forced colours, page weight and speed.
- `tools/qa.cjs` still expects the old hero scroll and the old Tehillim table; update it.
- New social image from the hero (`build/og.py` still draws the old one).
- Remove unused files in `assets/app` and `assets/share-video.css`; keep `watch-*.webp` and the old public `shot-*.png`.
- Update `SCREENSHOTS.md` for the new renders. Then the two gates.

## Cannot be checked here

Safari, a physical iPhone, a screen reader, and real delivery of the contact form.

## Pictures of this state

`shots/`: `phone-hero`, `desktop-hero`, `desktop-free`, `desktop-premium`. Masters of the 3D scenes: `masters/`. App screens as captured: `screens/`. Provenance: `SCREENSHOTS.md`.
