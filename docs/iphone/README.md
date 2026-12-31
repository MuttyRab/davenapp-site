# iPhone Safari: what was wrong in December 2026, and the gate against it

**Report.** 30 December 2026, 19:06 in Israel. The owner's recording of 37.7 seconds from a real iPhone (Safari, 4G), live version v151: scenes jump and are cut (6 to 9.5 s), almost black (10 s), wholly white (10.5 to 11 s), then the top of the page (11.5 s); later jumps, black strips, captions apart from their pictures. It sets aside every earlier score as a judgement of the phone.

**Why no test had seen it.** Three gaps: (1) phones were tested at 390x844, a window Safari never gives a page: it gives 390x664 with its bar and 390x750 without; (2) the window's height never changed during a test; (3) the only WebKit in use could not read AVIF, so it always fell back to still pictures.

**What was measured** with Playwright's WebKit 26.6 (reads AVIF, has WebGL), `svh` and `lvh` held still as Safari holds them:

| | v151, moving | the still page |
|---|---|---|
| changes when the bar comes or goes (28 tries) | 24, up to 2,300 px of scrolling by itself | 7 on the iPhone SE by 24 px of height, reader never moved |
| browser process, highest | 1,651 MB | 863 MB |
| open pictures, highest | 101 MB | 0 |
| WebGL contexts, never given back | 10 | 10 made, none used (none at all since v1511) |
| compositor layers asked for at 3x | about 540 MB | not measured |

`v151-moving-in-webkit.jpg`: the live version in that WebKit, with black boxes where scenes should be.

**What is likely and not proven.** White page, then the top again: iOS stops a page that takes too much memory. WebKit's engineers describe exactly that in https://bugs.webkit.org/show_bug.cgi?id=302801 (about a gigabyte), and https://bugs.webkit.org/show_bug.cgi?id=295618 tells of more of it since iOS 18.4 for pages with WebGL and image bitmaps. It cannot be proven without the phone.

**The gate.** `_source/tools/iosgate.cjs <port>`; needs `ios.cjs` beside it and Playwright's WebKit in a folder of its own (`PLAYWRIGHT_BROWSERS_PATH`; libraries: libgtk-4-1 libgraphene-1.0-0 libevent-2.1-7t64 libgstreamer-plugins-bad1.0-0 libavif16). Exit 0 or no release. All 14 pages, four iPhones on the home page. It is WebKit, not Safari: no iOS scroll physics, no iOS memory limits, no Apple graphics, and no H.264. **Only a real iPhone settles it.**

## Two versions for the iPhone

**The still page** (live since v1511, `still.js`): whole pictures, every word, ordinary scrolling, no canvas in use.

**The moving page made for the iPhone** (`lean` in `scroll.js`, `html[data-lean]`), for now only with `?motion=1`; `?motion=0` goes back. `?meter=1` shows a small meter that says whether the phone stopped the page, how many frames a second there were, and what the canvases take. It sends nothing. It becomes the ordinary version only after it has run well on a real iPhone.

What it does otherwise than the page for computers:

- Every scene is an ordinary part of the page. The browser itself holds the picture (`position: sticky`); no scene lies under or over another, and no script moves the page.
- The picture goes by the place of the page alone, so the same place shows the same picture down and up.
- No WebGL. One plain canvas for each scene that is near; it is made on waking and given back on sleeping. Five open pictures for the scene in view, two for its neighbours. Far away not even the file is kept.
- Rules that ask for the height of the window are answered once, by the smallest window there is, and again only when the phone is turned. Otherwise Safari's bar changed the layout of the iPhone SE by 62 px.
- Pictures are opened in a worker, one at a time, and come back as bare pixels.

**What this WebKit cannot show.** Playwright's build on Linux has no compositor and paints every perspective flat: a plain `perspective(300px) rotateY(50deg)` box comes out as a parallelogram (`_source/tools/ios-flat.cjs`). Where the camera comes near to a phone, the page of the app that lies on its glass would stand askew there, and only there. `ios.cjs` therefore leaves those pages out in WebKit, and `ENGINE=chromium` runs the same iPhone page with real perspective. How Safari itself puts the two together is still to be seen on a real iPhone.

**A fault of WebKit to know about.** `ImageBitmap`s that a worker hands over show *another* picture as soon as two films are open: Kedusha stood under the words about Chanukah (WebKit 26.6 on Linux). Chromium, and WebKit without the worker, showed the right ones. Bare pixels are always right, and the page goes on being drawn meanwhile: 81 frames against 20 for the same 20 pictures.

| Playwright's WebKit 26.6, iPhone 402x714 | v151 | moving page for the iPhone | still page |
|---|---|---|---|
| layers asked for at 3x | 486 to 587 MB | 142 to 187 MB | 168 MB (before unused layers were taken out) |
| of these near the window | 163 to 297 MB | 81 to 118 MB | 16 to 111 MB |
| open pictures, highest | 101 MB | 52 MB | 0 |
| WebGL contexts | 10 | 0 | 0 |
| moved by a script | up to 2,300 px | never | never |
| own memory of the process after four passes | about 1,600 MB | about 1,150 MB | about 530 MB |

**The budget is a test now**: `_source/tools/ios-layers.cjs` walks the moving page at 25 places and fails above 160 MB near the window. By its count (small canvases at their own size, masks as one more picture) the page that failed on a real iPhone has 284 to 310 MB, the moving page of v152 107 MB, the candidate v153 99 to 147 MB. The candidate had grown to 278 MB before it was looked at: masks, held scenes that nobody sees, and one blurred picture for every scene. The falling off of the edges is now drawn into the small pictures themselves, and a scene far away is not held.

The last row counts this machine's software graphics and what its allocator keeps, which an iPhone does not have; only the order of the three says something. The speed of drawing cannot be judged here either: this WebKit draws without a graphics chip.

**The second gate.** `_source/tools/iosmove.cjs <port> <se|i14|i17|max>`: every place shows the same picture down and up, thirteen hard flicks with turns while the bar comes and goes, the phone turned and back, nothing moved by a script, no WebGL, bounded pictures. Exit 0 on all four or no release.
