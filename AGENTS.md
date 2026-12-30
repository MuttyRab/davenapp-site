# Working on davenapp.com

A static site: HTML, CSS and plain JavaScript, published from `main` by GitHub Pages. Everything in the root of `main` is public. The sources of the build, the render scenes and the masters are on the branch `claude/tender-cannon-8tlfxx` in `_source/`; begin with `_source/RESUME.md`.

## Renders: screens must stay exchangeable (a standing rule of the owner)

Every new render of a device is made so that the app screen in it can be replaced later **without rendering the whole scene again and without any loss of quality against a full render**. Full standard: `_source/RENDERING.md` on the branch above. In short, keep for every frame:

- the screen art itself, full size, under its app version, with a hash and its source;
- a lossless scene-linear base with the screen dark, glare and reflections included;
- the exact place of the screen: U and V for every pixel, the corners, the camera, depth;
- coverage and masks for everything that can stand in front of it;
- the light of the screen apart from the rest: what is seen directly, and what it throws on other things.

Put them together in linear light, before the view transform. If a new screen changes the light around it, render only that dependent pass again. Before calling a composite equal, compare it with full renders at the hardest angles. Do not render old scenes again only to meet this rule.

## Motion

- On a laptop one ordinary two-finger swipe plays about one step of a scene, and a tiny one a small part of a step. Longer desktop scenes are welcome as long as the picture keeps changing; never a frozen picture with only the words changing. Touch is tuned apart from the trackpad.
- The page itself always scrolls natively. Nothing takes the scroll over, nothing plays by itself, everything goes back the way it came. Reduced motion gets whole still scenes.

## iPhone Safari

- A real iPhone decides. Emulation, even in WebKit, is evidence and never proof; say which one it was.
- Every release passes `_source/tools/iosgate.cjs` and, for the moving page, `_source/tools/iosmove.cjs` on all four phones (see `docs/iphone/README.md`).
- Nothing is laid out by the height of the window at the moment: Safari's bar changes it in the middle of a movement. Use `100svh`.
- Memory is bounded: no WebGL on iPhones, one canvas for a scene that is near, a handful of open pictures, no `ImageBitmap` handed over from a worker.

## Content

- App screens are authentic and current. Prices, platforms and what is free or Premium follow the app's own code.
- Names of Hashem are never faded, cropped, covered or animated apart.
- Nothing from the private app repository, no keys and no personal data belong in this one.
