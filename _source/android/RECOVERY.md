# Android recovery, 31 December

The owner's phone (Qin F21, DumberOS, very high scaling) shows live v154 mostly as still pictures, with black gaps and long scrolling; some days before it was animated there. v155 is on hold. Nothing goes live before the findings of the owner's two reviewers are in and a candidate is proven.

All numbers: Chromium 320x360 unless said, touch, processor slowed 4 times, a stop every 0.35 of a window (`scan.cjs`; `srv.py` serves any release straight from git). An emulation, not the phone. "Moves" is the share of steps after which something was drawn in a film's canvas; "dark" is steps with more than 85% of the window nearly black.

| | screens | moves | dark |
|---|---|---|---|
| v120 (25 Dec) | 26 | 56% | 5% |
| 07accda (26 Dec) | 27 | 60% | 10% |
| v134 (27 Dec) | 33 | 54% | 17% |
| v144 | 35 | 50% | 5% |
| v150, v152 | 35 | 48% | 7-8% |
| v154 | 35 | 46-47% | 12% |
| v154, data saver on, or the network called "2g" | 35 | **3%** | 10% |
| v134, "2g" | 34 | 3% | 19% |
| v154, reduced motion | **43** | 0% | 5% |
| v154, one picture opened in 180 ms, with the guard of v154 / without it | 35 | 65% / 65% | 13% |
| v151, the same | 35 | 64% | 9% |
| Chromium 103: v120 / v134 / v151 / v154 | 26 / 33 / 32 / 32 | 57 / 58 / 55 / 55% | 20 / 23 / 18 / **26%** |
| Chromium 103, v154, svh read as vh | 35 | 48% | 16% |

At 360x560, 274x330 and 240x270 v134, v151, v152 and v154 are alike within a few points (v134 is shorter by 2-4 screens).

## What this says
1. No sudden break between releases was reproduced. The page grew from 26 to 35 screens and moves less on the way.
2. No scene is held at any of these windows in any release: all of them are ordinary flow there (`need <= innerHeight` in `scroll.js`).
3. When the films do not come (`thin()`, reduced motion, a lost file) the page stays as long as before and stands still. Of all states tried this one is nearest to what the owner describes. That it is what happens on the phone is NOT proven, and the rule is as old as v134 at least.
4. An engine before Chrome 105 does not know `cqw`/`cqh` (the holiday scene is empty, an app screen lies over the App Store button in the hero) and before 108 not `svh`. True of every release looked at since 25 December: a real fault, not the change of the last days.
5. The guard of v154 (`Math.abs(i + mix - film.x) > ...`) made no difference on a slow decoder. Not seen to stall; not proven harmless on the phone.
6. The "first picture fails, all films stop" path (`blind`) was NOT tested: the page opens pictures in a worker and the test did not reach it.

## Plan, smallest first
1. From the phone: Chrome version, data saver, animations on or off, connection. This decides which of 3 and 4 it is.
2. Films that do not come: one failed picture loses that picture and not every film; "2g" alone does not turn the films off, it lets the still stand until they come; if they do not come, the scene closes up to picture and words, with no way left over.
3. Old engines: a plain value before every `cqw`/`cqh`/`svh` one, or the size set by the script; test on Chromium 103 as well as the current one.
4. Length on small windows back towards 26-27 screens, from the second half, without taking away the content.
5. Everything Android-only stays apart from the iPhone's `still.js`/`data-lean`. Base: v154 with these repairs, not a full rollback (v154 has the search texts, the shorter late scenes and the iPhone page). v151 (310a0e7) and v152 (b99d087) are the baselines.
6. Out only when: moves and length are no worse than v120 at all four windows, no window without a picture in a scene, on both engines and in every fallback state; desktop and iPhone gates unchanged; and the owner has seen a preview on the phone.

## Done, 31 December (after the plan)

Live v154 fails these three, each with NO film running for the whole visit: the line called "2g" at 1.4 Mbit/s; one film damaged; every film failing to load once. The candidate (`next/`): 9, 8 and 9 of 9 films.

Correction to 6 above: the page opens pictures on the page itself on Android (the worker is the iPhone's), and has a second way through an ordinary image; the first test never reached the failure. With really damaged files it does.

| window | screens v154 -> candidate | moves |
|---|---|---|
| 360x560 | 31 -> 23 | 61 -> 71% |
| 320x360 | 35 -> 30 | 46-47 -> 54% |
| 274x330 | 39 -> 34 | 45 -> 53% |

Still over 26-27 at the two smallest: the names and the yahrzeit (3.8 screens) are newer than the 25 December page. Nearly black stayed at 12-13% there (mostly windows of words on the dark page). Chromium 103 shows every scene (`old.js`). Desktop and both iPhone pages: nothing placed otherwise, but one element of 598 on the moving iPhone page in one run of three: settle before a release.

Preview 1 is at /preview-android.html (noindex, linked from nowhere, four files of its own: preview-android.html, film-preview.css, scroll-preview.js, old.js; main b98617f, before it a789aab). To go live: land `next/` as the next version, WITHOUT the v155 files in the root of the branch, run the whole gate, take the preview files away.

## THE CAUSE (31 December, 15:23 correction: it was an ordinary good Android phone)

Chrome keeps at most 8 WebGL surfaces alive on Android, 16 on a computer, and takes the oldest away. Every film opened one when the page loaded: 8 films until 26 December, 9 on 28 December (ec33ecd), 10 since v151 at the latest. So the first two scenes, the hero and the holidays, NEVER moved on any Android phone, and both are held for several swipes: stills, long scrolling for nothing, and a black gap before Kedusha. Every emulated test ran with the computer's limit and could not see it. ALWAYS test Android with `--max-active-webgl-contexts=8` (`gl.cjs`, `jour8.cjs`, `back.cjs`).

412x780, limit 8, swipes in which a film moved: 07accda 77%, v154 60% (6 frozen swipes, 4% black), candidate 88% (0, 0%). Flick to the end, back and reverse twice: v154 hero and holidays never alive, candidate all alive at once. Cure: `film.open` / `film.shut` in `scroll.js`, at most five surfaces, only for scenes that are near.

The iPhone's default page is still by design (0% moves); the moving one is `?motion=1`. Preview 2 holds the cure. Before a release: add the limit to `rounds55.sh`, whole gate, then land without v155.

## v156, in test (31 December, 14:00 UTC)

The root of the branch is v154 plus `next/` with the version number 156, and nothing of v155 (that is in `_source/next54`, and must be merged onto this: `scroll.js`, `film.css`, the line for `old.js` after the stylesheets in `build54/home.py`). Gate: `tools/rounds56.sh`, then `tools/ended56.sh`. New: `tools/android.cjs` (four ordinary phones, limit 8); v154 fails it, v156 is clean. Rollback of the release: main `b0658e1338bb622cfe23ccea94ca9bf9d49f3e13` (v154 with the hidden preview). The tests of the turned iPhone are those v154 was released with (`*-54.cjs`): the stricter ones belong to v155.

First full gate of v156 (15:04 UTC): clean. After it the cure was limited to phones (`few` in `scroll.js`): on a computer all surfaces open at the start, as in v154. Whole gate again on the final file, then `v/tmp/ship56.sh` (copy: `_source/tools/ship56.sh`), which refuses anything not clean. `feel/back.cjs` at 1440x900 upwards: v154 twice 1 and 3 small steps (watch 1.7%, shelf 0.9%), v156 1 to 2: old, not new.

## v156 IS LIVE (31 December 2026, about 18:20 UTC)

Main `6dc6da659e7b3b9c282e72dfe7f3b3cff440a596`, pull request 80. Rollback `b0658e1338bb622cfe23ccea94ca9bf9d49f3e13`. Whole gate clean on the released files. Not confirmed on a physical phone. Lesson of the gate: a bare `wait` also waits for a server started in the same script (94 minutes lost); the servers stand outside now.

Next: (1) the owner's own phones; (2) merge v155 (`_source/next54`) onto v156, also in `build54/home.py` (the `old.js` line) and `lib.py` (V); (3) the wide redesign the owner asked for: length (29 screens against 24), the names, the yahrzeit, the iPhone's default page, which stands still by design; (4) small steps against the hand on a computer when a scene is entered from below (watch 1.7%, shelf 0.9%); (5) take the preview files away; (6) blind review BE of the released version.
