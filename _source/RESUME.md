**31 Dec 14:25 Israel, the owner changes the course: v155 IS ON HOLD, not to be deployed. On their Android phone (Qin F21, DumberOS, very high scaling) live v154 shows mostly still pictures, black gaps and long scrolling for small changes; some days before the page was animated there. First the regression on Android is understood and a working release found (likely 24-28 Dec); two independent reviewers of the owner audit source and history; no production change before their findings.**
v155 as saved in `_source/next54` (newer than the files in the root of the branch): closing scene the same both ways; `.sheen` let go under the next scene; a turned phone keeps its place on the still page too (`scroll.js`: `heard_`, `long_`, `more_`, a ResizeObserver on `main`, `window.stand_` in `still.js`). Its last gate failed on that turn and was not run again. `tools/ios-turns.cjs` was being changed: the old code must fail it before it proves anything (a loop of requestAnimationFrame hides the fault), and that had not been shown yet.

# State, 31 December 2026, evening: LIVE is release 67 (v153), main `f7575beb99423991a1c47017c1abae7860cee70a`, pull request 76. Rollback of v153, v152, main `b99d08787d3a87e9dbb6b177928cbfed9c916305`. Rollback for the next release (v154): `f7575beb`

**v156 is live** (31 December, main `6dc6da6`, rollback `b0658e1`): v154 with the cure for Android's limit of eight WebGL surfaces. Begin with `_source/android/RECOVERY.md`. v155 below is on hold and must be merged onto it.

**v155, candidate** (same folders `w54`, `build54`, preview 8854; rollback is v154, main `a789aab07e4e4f1e01209a13b9e5b0fb43a9cd0c`). The moving iPhone page after BD: fewer words over Kedusha on a phone (`.far`, `.near`), so a whole passage of the page is seen; its own lengths on an iPhone (`html[data-lean] ... --len`, end of `film.css`): every hour has 0.6 to 0.7 of a screen, before 0.36 to 0.48 (`ext.cjs` measures it; longer would leave more than 16 px between two pictures of the film); the green leather shows from the first moment of the scene. The first full run failed twice on the iPhone page, and both faults are in v154 as well. (1) The last scene hung on the way one came between 0.36 and 0.40 of its way (`then.free` before the end of the film's `pace`): the film now ends at 0.355; gate `tools/ios-end.cjs`. (2) 164 MB of layers for a third of a screen while the first scene goes over into the days (budget 160): the glare on the phone that is covered already is let go (`.is-hush .sheen`), 152 now; `ios-layers.cjs` walks in 500 steps, with 25 it stepped over the place. In Playwright's WebKit a matrix3d with perspective is drawn as if it had none (`persp.cjs`: a box that ends at 171 is drawn to 240), so a strip of phone beside its page there is the tool's and not the page's. Next: blind review BE of the exact released candidate.

**v154, released (rollback `f7575beb99423991a1c47017c1abae7860cee70a`)** (`w54`, `build54`, preview 8854), the answer to blind review BD (8.4, see REVIEW-LOG). Causes found and put right: the Haggadah's page slipped off its phone because the page was reckoned about another point than the picture (`film.js` stand: `inhand.posed`, 90% 74% on wide windows); one frame of an older page flashed in the days (`scroll.js`: a picture further from the hand than the one that stands is not drawn); gold rested half gone over the first zman (`brisk` for `cover`, `through(goal, 0.485, 0.6)`); the price section on a phone held sideways (`film.css`, last landscape rule). The still iPhone page has a second wording of Kedusha and a second zman (`still-sefard-port`, `still-tzeis-port`: pictures 84 of `kedusha-port` and 97 of `window-port`). The phone comes to the candle with its light; the daf shows its own head; shelf, siddur and names are shorter (`--lists`, `--book`, `--wide`). New gate: `tools/seams.cjs` (fails on v153 in seven places). The first full run failed at the turning of the SE: `done_` in `scroll.js` learnt a place between the browser's change of the window and its word of it (6 of 84 turns under load, on v153 as well); 96 turns clean after it. New gate: `tools/ios-turns.cjs`, three at once. Looked at and left: without scripts all pictures are there when the page is scrolled; the Chanukah candle comes down into its holder with the hand.

Checked live: 539 files the same, 0 problems, iPhone gate clean on four sizes, movement clean on i17. Kit of review BD: `v/tmp/kitbd.sh`, prompt `bd-prompt.txt`, on 8853 (the same as live).

**The iPhone comes first.** Ordinary iPhones get the still page. The moving page for the iPhone (`lean` in `scroll.js`, `html[data-lean]`) is only for `?motion=1`; `&meter=1` shows a meter, `?motion=0` goes back. Turn it on for everybody only after the owner has seen it run well on a real iPhone. Evidence and the two gates: `docs/iphone/README.md`. `ended.sh` lets nothing ship without `ig<V>.out` and `mv<V>.out` clean on four phones; `rounds52.sh` runs all of it.

**State, 31 December, evening.** v153 passed all release checks (both rounds, four iPhone sizes for gate, movement and turning, layers 146 MB) and is being released with `body85.md`. Four faults the first run found are in REVIEW-LOG. The one reading of `back.cjs` that is new, "evening by 4.0% at 4%", happens while the scene is at opacity 0 (`feel/back2.cjs` writes the opacity beside it). Next: captures, kit and blind review BD of the live version; then the long middle (fewer zmanim and Premium states).

**State, 31 December, afternoon.** Review BC of v153: 8.5; its answers are done in `w53` (end of REVIEW-LOG). Now: `land53.sh 152 153`, `rounds53.sh`, `ended.sh`, `ship.sh` with `body85.md`. After the release: captures, report with BC's score to the owner, new kit and review BD.

**Earlier on 31 December.** Review BB of v153: 8.5 (in REVIEW-LOG). Its answers are in `w53`: every passage also on the moving iPhone page, free lines that follow the picture, Watch words that arrive once, shorter ending, a picture on the smallest first screen. That had made the iPhone page ask for 278 MB of layers near the window, about what the page had that failed on the owner's phone; now at most 147 (99 to 147 by run), with the same look. `tools/ios-layers.cjs` fails above 160 and is asked for by `rounds53.sh` and `ended.sh` (`ly<V>.out`). All four iPhones clean in `iosgate`, `iosmove`, `ios-turn` (run the movement test one phone at a time: two at once photograph a scene before it has come to rest). Next: kit `critic-bc` (`v/tmp/kitbc.sh`, prompt `bc-prompt.txt`), blind review BC, then `land53.sh 152 153`, `rounds53.sh`, `ended.sh`, `ship.sh` with `v/tmp/body85.md`.

**After review BA (8.5; iPhone moving 7.8, still 6.9)** the batch is done in `w53`: lit candles, two true passages in `lean` (`night`, `down`), `.plates` on the still page (`tools/still_extra.py`), one Premium list, longer way for resh and compass, Watch words legible, place kept on turning and reading anew (`span_`, `laid_`). Four iPhones clean in `iosmove`, `iosgate`, `ios-turn`. Review BB runs on the kit `critic-bb` (`v/tmp/kitbb.sh`, prompt `bb-prompt.txt`); then `land53.sh 152 153`, `rounds53.sh`, `ended.sh`, `ship.sh` with `body85.md`.

**The phone over the open siddur** is rendered in full (114 of 114, `handp/full`), assembled into `sid3/fin6` and the shelf film of v152.

**v153 in work** (`w53`, `build53`, preview 8853): on the moving iPhone page every scene gets the full-screen stage the other phones have (words, picture and line composed for `100svh`), held by Safari itself; only the passages that lay one scene over another stay off (`lean` in `lay()`), and `HIGH()` in `film.js` is the smallest window, whatever the bar does. The owner says the still page is only a stopgap (30 December). Then the blind review BA on this very candidate, laptop, Android and iPhone apart (`critic-ba`, films with `tools/ios-film.cjs`); above 9.5 the exhaustive review follows, and two independent tens stay the condition for the end.

**Found in v153 (30 December, night).** On the iPhone page no scene had its camera: `seat()` was called only by the passages, which are off there, so the phone on the sill stayed a small thing. `lay()` now seats every held scene in `lean`. Between two scenes a shade that belongs to the stretch of page takes away the straight cut. The word under the Watch was dimmed by a mask meant for the passage. An empty day in Safari was a narrow box. The bar at the top holds with type up to twice as large (`@container nav`).

**Playwright's WebKit on Linux has no compositor: it paints every perspective flat** (`perspective() rotateY()` comes out as a parallelogram), so a page of the app laid on the film's phone stands askew there and only there. `ios.cjs` hides those panes in WebKit (`GLASS=1` shows them) and `ENGINE=chromium` runs the same iPhone page with real perspective: look at both. `iosmove.cjs` now waits until the last scene's page has come to rest too, and asks that a held scene be held by `position: sticky` alone.

A phone that is turned keeps its place (`held_`, `turning` in `scroll.js`; `tools/ios-turn.cjs`, now asked for by `ended.sh` as `tn<V>.out`). Kit BA is made by `v/tmp/kitba.sh` (gate, iPhone films, pictures, then the three true recordings alone); after `KIT DONE` start the blind reviewer with `v/tmp/ba-prompt.txt`. Then `land53.sh 152 153`, `rounds53.sh`, `ended.sh`, `ship.sh`.

**After v152:** search figures from Search Console (28 full days before, by page and by query, and again after the pages have been read anew; there is no access from here); draft pull request 72 can be closed unmerged; then kit `critic-ba` and blind review BA, with real iPhone windows and WebKit; the matched comparison of v111 with the newest release is still owed.

## Before: State, 30 December 2026, 17:50 UTC: THE IPHONE COMES FIRST. The owner's real iPhone showed jumping scenes, black bars, a black and then a white screen (docs/iphone/README.md). Hotfix v1511 (`w51i`, `build51i`): still page on iPhone and iPad (`still.js`), and no phone measures the page anew when its bar moves. Rollback: v151, main `310a0e7d822e95e9bab3348dbeb5283ecff5ce7a`

**Then v152** (`w52`, `build52`, served at 8852 during the hotfix): besides what stands below, a moving page made for the iPhone (`lean` in `scroll.js`): every scene in the flow, no WebGL, one light canvas for a scene that is near, pictures opened one at a time in a worker, at most six, and the picture goes by the place of the page alone. It is asked for with `?motion=1`; `?meter=1` puts a meter on the screen that says whether the phone stopped the page (`meter.js`, sends nothing). It becomes the ordinary one only after the owner has seen it run well on a real iPhone. New gate: `tools/iosgate.cjs`, part of `ended.sh`. The render of the held phone goes on by itself (`handp/full`, then `v/tmp/then52.sh`).

## Before: State, 30 December 2026: release 64 (v151) is LIVE since 2026-12-30T14:04:22Z, pull request 73, main `310a0e7d822e95e9bab3348dbeb5283ecff5ce7a` (`w51`, `build51`, preview 8841). Live check: 524 files equal, shift 0.000 at six sizes, 14 pages 200, "Premium benefits" everywhere. Rollback: v150, main `aa593d775dcb29810859a8b15365f9467535ae11`

Blind review AZ of v151: 8.6, in REVIEW-LOG. Next: v152 (below), then kit `critic-ba` and blind review BA.

**v152, state 16:25 UTC** (`w52`, `build52`, preview 8842). Answers to AZ that are in: a list of zmanim that has begun to change is finished whether the hand goes on or not (`through(..., begun)`, `across(..., true)`; tests `tz.cjs`, `half2.cjs`); the list that leaves on the glass is the one named beside it after a hard flick (`jl.cjs`); the room's edge never comes into the passage to the compass (`gap.cjs`, it was up to 329 px at 2560); the compass scene sets out from the picture with the whole ring (`SET`, `compass-start-*`, corners in `AT.compass` from `corners-desk.json` / `corners-port.json`); from the gold the camera is back before the phone meets the words; the evening tells the names first, then the day, and goes on into the date question; the prices stand under their heading; "1 Teves, the seventh day"; on the smallest phones a camera of its own in the hours (`closer` in `flat()`), larger names of the days. Running: the render of the held phone (`handp/full`, 114 pictures), then `v/tmp/then52.sh` puts the shelf's film together by itself (`v/tmp/then52.log`). After it: look at the scene in the browser, compare the hardest angles, land (`land52.sh 152 152`), both rounds and speed, ship.

**The held phone (v152).** `handp/handphone.py` works: frames `r*` (leaf Shema to Tehillim), `h1`, `t*` (leaf to the Haggadah), `h2`, `a*` (the camera goes on to the machzor; loads `mach.py`). Drafts at 6 samples judged good; the light of the screen is to be about 0.75 of the stored strength and a little warm. App pages: `tools/set41.cjs` with `HAG=haggadah-pesach-haggadah-e22e5ef62f`, then `handp/screens.py` (Tehillim 119 and Ha Lachma Anya; no Name on either screen). Not yet rendered at full quality; never beside timing tests or recordings. Sources in `_source/hand3d/`. Full render: `PY=$S/bl/bin/python bash handp/cpu.sh $S/handp/full` (57 moments, two forms, resumable); then `PART=$S/handp/full NEARS=sid3/near CALM=sid3/calm python film.py sid3/full sid3/tex3 sid3/fin6 desk|port`, then sidfilm with `tools/library5.py` (corners of the held phone under `k`). `w52/film.js` already lays the sharp pages on it (`leaves(…, held)`, `inhand`), no longer draws near over the Haggadah, and its two captions stand under the left-hand page. First compare one full picture with the bare one for a seam: the part is rendered with a small stop.

## Before: State, 30 December 2026: release 63 (v150) is LIVE since 2026-12-30T10:19:03Z, pull request 71, main `aa593d775dcb29810859a8b15365f9467535ae11` (`w50`, `build50`, preview 8840). Live check: 524 files equal, shift 0.000 at six sizes, 14 pages 200. Rollback: v149, main `780de3ba01f8ac8a2bda17facaad9c6643184737`. Both rounds ended 09:59 UTC (`v/tmp/all150.out`, `re150.out`, `fps150.out`). Next: blind review AY on the live v150, kit `critic-ay`.

**v151 in work** (`w51`, `build51`). Mandatory, asked for by the owner: the heading of the prices says "Premium benefits", never "Premium adds" (done in `build51`, with three sentences on inner pages). It ships together with the answers to blind review AY, not alone.

**v152 in work** (`w52`, `build52`). Asked for by the owner on 30 December: the search changes of draft pull request 72 (head `5d26662d`), taken over into the generator by hand, never merged (it is an older tree). In: "watchOS 10 or later" in the app data, 19 US ratings (looked up again that day: 5.0 from 19), an overview for the home page and a set-up title for the iPhone guide, `tools/check_discovery.py`. Changed on the way: the home title keeps "Tehillim & Zmanim", which the draft had left out. Before the release: look the rating up again, run `check_discovery.py` on the built pages, and all 14 live pages after it. Baseline for Search Console (needs the owner's sign-in): 28 whole days up to the day before the release, by page and by query (Daven names, "siddur", "tehillim", "zmanim"), and the same again after Google has read the pages anew. No tie to "Cedar Apps" is stated anywhere, and none is to be made up.

## Before: State, 30 December 2026: release 61 (v148) is LIVE since 2026-12-30T02:58:31Z, pull request 69, main `dc42a70d0749a547a06d5c2697bc174bedb5a312` (`w48`, `build48`, preview 8838). Rollback: v147, main `c69d64e01808fe01479d4dd30d7a1eeb9bc95909`. Blind review AV (v147): 8.8, in REVIEW-LOG with what v148 answers. Next: blind review AW on the live v148, kit `critic-aw`.

**Release 62, v149, is live** since 2026-12-30T07:18:03Z: main `780de3ba01f8ac8a2bda17facaad9c6643184737` (pull request 70). Rollback: v148, main `dc42a70d0749a547a06d5c2697bc174bedb5a312`. Sources `next49`, `build49`. Both rounds ran twice (the first pair found a layout shift of 0.003, mended); live check: 524 files equal, shift 0.000. Blind review AX of v149: 8.7, in REVIEW-LOG. v150 in work: `next50`, `build50`.

## Before: State, 30 December 2026: release 60 (v147) shipped in the night (`w47`, `build47`, preview 8837). Rollback: v146, main `c66354c7852b10ebbc3aa1c5f26a2e59ad398a3b`. Next: blind review AV on the live v147, kit `critic-av`.

## Before: State, 29 December 2026, 22:45 UTC: v147 in work, landed in the working tree (`w47`, `build47`, preview 8837); both full rounds follow (`v/tmp/all147.out`, `re147.out`, `fps147.out`). LIVE: release 59 (v146), pull request 67, main `c66354c7852b10ebbc3aa1c5f26a2e59ad398a3b`; it is also the rollback for v147. Rollback for v146: v145, main `8a2e043a0a28af91a5f09f01837f9e52221e6046`

Blind review AU (v146): 8.9, the highest so far, in REVIEW-LOG with what v147 answers. New: `keepday3d/` (the candle of the yahrzeit question, rendered apart by the light of the room and by its flame; no screen in it), tests `mixed.cjs` (two states of the letter's scene at once) and `voidx.cjs` (half a phone without words). All 56 older shelf layers are rendered and in the checkpoint.

## Before: State, 29 December 2026: release 59 (v146) shipped in the evening (`w46`, `build46`, preview 8836). Rollback: v145, main `8a2e043a0a28af91a5f09f01837f9e52221e6046`. Next: blind review AU on the live v146, kit `critic-au`. The older shelf layers are rendered, 56 of 56 (`S/bw/lib/*.exr`): checkpoint them, then put them together.

## Before: State, 29 December 2026: release 58 (v145) is LIVE since about 16:20 UTC, pull request 66, main `8a2e043a0a28af91a5f09f01837f9e52221e6046` (`w45`, `build45`, preview 8835). Rollback: v144, main `b5e67903494a96c1f5deb4ea8c1c462c47d183d0`. Next: blind review AT on the live v145, kit `critic-at` (`v/tmp/kitat.sh`); `v/tmp/fpsm.cjs` tells moving frames from idle ones when an average looks slower.

## Before: State, 29 December 2026: v145 in work (`w45`, `build45`, preview 8835), landed in the working tree, both full rounds running (`v/tmp/all145.out`, `re145.out`, `fps145.out`). LIVE: release 57 (v144), pull request 65, main `b5e67903494a96c1f5deb4ea8c1c462c47d183d0`. Rollback for v144: v143, main `6f50f6646c7596a0e231e049620877f71d70c8b4`. In three quiet repeats v144's passage from the Watch to the siddur was about 7% slower on a laptop than v143's.

Blind review AS (v144): 8.7, in REVIEW-LOG with what v145 answers. Edits: `v/tmp/ed30.py` to `ed36.py`. New tests: `drift.cjs <port> w h step` (does a picture go on or turn back after the hand has stopped), `strip.cjs` with `sheet.py` (a stretch of the page as resting pictures).

## Before: State, 29 December 2026: release 57 (v144) shipped in the afternoon (`w44`, `build44`, preview 8834). Rollback: v143, main `6f50f6646c7596a0e231e049620877f71d70c8b4`. Review AR (v143) 8.7, answered in REVIEW-LOG; next blind review AS on the live v144, kit folder `critic-as`. Older shelf layers on CPU: count `S/bw/lib/*.exr` of 56.

## Before: 29 December 2026: release 56 (v143) is LIVE since about 09:58 UTC, pull request 64, main `6f50f6646c7596a0e231e049620877f71d70c8b4`. Rollback: v142, main `969d13435a84a2c3801a2eed887b914ccebb5424`. Blind review AR follows, kit `critic-ar` (`v/tmp/kitar.sh`)

Before: State, 29 December 2026: release 55 (v142) is LIVE since about 06:30 UTC, pull request 63, main `969d13435a84a2c3801a2eed887b914ccebb5424`. Rollback: v140, main `7d430c09df8c783409c8ccfef3bfcf512205bb90` (v141, main `2f8bb41ec9ad6504d59c7a2eb395cd5353423456`, shows the candle scene too early)

## v143 in work (`w43`, `build43`, preview 8833)

- Smallest phones: no second open book under "Premium benefits" (the film above it already ends on the row of sefarim); in the candle scene the picture follows its heading, the two lines come after it.
- Without JavaScript every picture is there (`nojs.cjs` scrolls through first): an earlier review took a full-page shot without scrolling, and pictures further down are loaded as one comes to them. Not a fault.
- Blind review AQ (v142): 8.7, see REVIEW-LOG. Answered in v143: `trailing()` in scroll.js (page, camera and words go by the picture that is there when a flick has left the film behind); words cut, not faded, where a passage is skipped or entered from below (`is-cut`); second half of the last scene waits for its film (`then.free`); the Watch's wash leaves with its words; `--down` 160svh, Kedusha 1.1, zmanim 2.05 on laptops; `.unlit` keeps the leather dark until the golden words are clear of the iPhone; the caption stands in `.ahead` too; the compass's last words leave by measure, not by an observer; small phone: closed siddur first, shelf stays 1.1 screens, pictured hours name their day, no icon in the bar.
- Landed in the working tree; both full rounds started 29 December about 08:15 UTC (`v/tmp/all143.out`, `re143.out`, `fps143.out`). The first rounds found the shelf's stay on ordinary phones too (tap 13 instead of 4); it is now set only where the shelf is not taken down (film.js fits()). The Premium and free lists change by the picture alone (`i_` 79/80). Rounds run again and clean, ended 09:19 and 09:38 UTC; shipped as v143 (pull request 64, main 6f50f6646c7596a0e231e049620877f71d70c8b4), live and checked 09:59 to 10:05 UTC. Rollback: v142, main 969d13435a84a2c3801a2eed887b914ccebb5424.
- Still open from AQ: page length (only about 4% shorter), dark first zmanim phone, machzor closing beside an empty column on the way up, plain "Premium benefits".

## v142 (LIVE; blind review AQ follows, kit `critic-aq`) (`w42`, `build42`, preview 8832): mends v141

- v141 left the candle scene whole while it was out of `one.step`'s range, and the range began at 1.5 screens while the scene lies there from 1.92 (laptop) or 1.78 (phone): its heading stood at the foot of the shelf. Range now `1.5 vh + one.early`. The fade is also bounded by the real page, not by the smoothed eye (`share(page)`): `clamp()` takes ONE value. Test: `tools/early.cjs <url>`, in both rounds. A scene that lies over another must have such a test.

## v141 (`w41`, `build41`, preview 8831), answers blind review AP (8.8 on v140)

- **A place looks the same from above and from below.** When the hand is still, a scene settles by where the page stands alone (`through()`: under a quarter of the way it goes back, over it it goes on; `LET_GO` 420 ms). Measured with `tools/hyst.cjs`: v140 rested differently at 49 of 364 places at 1280x800 and 39 of 302 at 390x844; v141 at 1 and 1 (the compass by 0.041, not visible). The price: a hand that stops part of the way up may see the passage finish forward (`back.cjs` counts these).
- **Words belong to the picture that is there** on fast ways up (`behind()`, `one.told`, the wait `late_`/`wait_` of at most 1.5 s).
- **From the books to the candle** (`film.js` evening): the shelf keeps its place about one screen longer (`--dim`, `--dark`), the scene of the candle lies over it (`one.early`, `one.prelude`), the light goes off, the flame comes, its light spreads (a mask from the flame), then the words. The page on the phone as the room goes dark is Shalom Aleichem, chosen because no Name stands on it. Not on upright tablets, where the shelf is not taken over.
- Shelf: four lines, not five (Selichos and Kinnos are one); the machzor's closing takes 1.7 s (`film.gentle`). Zmanim: the sunrise takes 1.9 s and Alos has a longer stop.

## v140 (`w40`, `build40`, preview 8830), answers blind review AO (8.4 on v139)
- Done: words of the siddur left behind after a menu jump (`film.js` sink()), words that dimmed at the start of a swipe, far links no longer glide (`site.js`, view transition), focus on a hidden link moves the page on (`scroll.js`), large hour in the first scene, narrower words beside the candle, calmer stone and larger type for the prices, one white label for the code, day changes 0.85 s, longer stop for Tzeis, softer lower edge of the page on phones.
- The siddur turns two leaves instead of three (film of 131 units) and the machzor and its page on the phone get longer. The film is packed; it was made so: `calm.py` (cover's shine even, `sid3/calm`), then `NEARS=sid3/near CALM=sid3/calm python film.py sid3/full sid3/tex3 sid3/fin5 desk|port`, then `sidfilm40.sh sid3/fin5`, then land40, all140, re140.

## v139 (`w39`, `build39`, preview 8828), answers blind review AN (8.7 on v138)

- **Siddur** (`film.js` shelf(): `WAY`, `BOOK` stays and leaf length; `film.css` `--drop`, `--book`, the overlap of `.shelf-run__more`): opening longer, closed book, Haggadah and machzor shorter. `v/tmp/share.cjs` lists which picture stands at which place of the page.
- **Words in the sink**: `on_` remembers which way it goes (`shown_`, `rising`); `lend()` hands the words back without a transition. Tests: `v/tmp/flk.cjs` (switches per way: 1), `v/tmp/blink.cjs` (lowest opacity: 1).
- **Evening**: `COME` brings the phone in within the first quarter; `leaf-eve-chosen.webp` (`tools/set39b.cjs`, `tools/chosen39.py`) comes out of the touched day; `me.lean` in `leaves()` is the camera going in.
- **Kedusha**: new captures (`tools/set39.cjs`), laid into the same renders (`tools/push39.py`), passage pictures from `_source/gpu-passage`.
- **Resting pictures by direction** (`v/tmp/same.cjs`: the page at rest at the same places from above and below): what is left are the stretches that finish by themselves.

## v138 (`w38`, `build38`, preview 8826), answers blind review AM (8.6 on v137)

- **Zmanim to compass** (`scroll.js` `PASS.lay`, `join()`): on wide windows the phone keeps its left side and grows to the right, so its edge never crosses the words; the old words leave at contact, the new come on clear ground (`j.marks`, `j.parts`). The compass film starts inside the passage (`one.before.long * 0.38`, and the passage lets go of it at q 0.82): nothing stands still. `pace` gives "A little more to your left" its time.
- **Watch to siddur** (`film.js` sink()): the Watch's words leave once (`box.wordless`), and the camera sets out 170 ms later. Going up, the words of the siddur are lent to the layer of the camera (`lend`, `.is-lent`), so they stand still until the camera takes them.
- **Order:** candle, names and the yahrzeit tool now stand before the prices. The two dark pictures meet in one dark (`.shelf-run[data-shelf]::after`, `[data-evening]::before`); that shade never lies on the page on the phone.
- **Prices in daylight:** `assets/film/onstone-*`, from `gpu-watch/wallstill.py` (with and without leaves, lossless in `gpu-watch/slab/`) and `wallmix.py`.
- Days scene a tenth shorter, and the third day no longer holds longer than the others. Status lines change without lying on each other. Note under "Kinnos as a full volume" (`roomy()`).
- The older shelf layers are PAUSED at 22 of 56 for the recordings: `pkill -CONT -f "gpu-between/between.py"` when nothing is timed or filmed.

# State, 28 December 2026: release 49 (v136) is LIVE since about 11:35 UTC, pull request 57, main `89f709c035c4620f90393eecb5a158bf1e960bea`. Rollback: v135, `25db114c0b03e6a19b8a3a122b31cb4da441308b`

## LIVE: v137 (release 50), main ce5646b96e11882caa8569f42683c75c796de7fe, pull request 58, 28 Dec ~15:00 UTC. Rollback: v136, main 89f709c035c4620f90393eecb5a158bf1e960bea

- 512 files equal to the repo, 14 pages answer 200, live gate 0.000 at six screens, problems 0. 36 phone captures looked over and sent.
- Overlap test settled (16:50 UTC): with films on and a rest at each step v136 names 47 places, v137 43; 19 photographed on v137. One is real and older than v137: the note under "Kinnos as a full volume" runs into "Daf Yomi" at 344x882 with 20px letters (19 px; also 25 px at 1290x800 with 24px letters). Fixed in v138 (`w38/film.js` shelf(): `roomy()` measures the longest note). The rest are words of a scene that another scene covers.
- `evening` 4.0% back at the start (1290x800, seen once in v137's rounds): not seen in nine traced runs (`tre.cjs`); cause unknown.
- v138 in work: `w38`, `build38`, server 8826.
- Next: blind review AM (`critic-am`, kit by `kitam.sh`, being recorded), log its score; then its points. After the kit: go on with the older shelf layers (21 of 56; `kill -CONT` the `between.py` worker or start night2.sh again).

## v137 in work (28 Dec, 12:50 UTC); live is v136, main 89f709c0

- Candidate `next37` + `build37`. Done and looked at: hard flicks upward (shelf to Watch, Kedusha to the days) play as one shot with only their own words; words of the compass come in while the camera goes through the glass; compass `--wide` 3 -> 2.1, `--len` 1.4 -> 1.2; calculator shows an example answer; table and prices on one laptop screen; the yahrzeit phone is whole before its words are centred; the App Store button at Today is white (the Watch seam begins below it); shade under "Or scan" and the zmanim words.
- Update 14:55 UTC: the near film is packed (`sid3/fin4`), landed, both rounds are over (14:04, 14:22) and good; `shelft.cjs` and `back.cjs` corrected (film length 143; the hidden set-up of the sink film is not counted). Next: ship with body66, live check, captures, review AM.
- (Before that:) **Not landed or tested yet.** The shelf scene in `next37` is timed for the NEW film (143 units) and is out of step until it is packed: when `sid3/near` has 70 `.exr`, `film.py` with `NEARS=sid3/near` for desk and port into `sid3/fin4`, then `sidfilm37.sh sid3/fin4`.
- Then: land37, frame rate against v136, two full rounds (all137, re137), ship, live check, captures, blind review AM. After that the older shelf layers (21 of 56) go on.

- Both rounds clean (11:02, 11:19 UTC), live check clean (512 files equal, 0 problems, no shift on six screens). Phone captures `out36/`. Blind review AL is next: kit `critic-al/` (`v/tmp/kital.sh`), one new reviewer, no scores or history.
- `tap.cjs` reports "covered by" (empty) for the App Store badge under the passage's copy of the words: the copy is the same link (`tapb.cjs` shows what a tap opens). Not a fault.
- To look at in the next version: the busiest part of the Watch-to-siddur shot on laptops runs at about 40 pictures a second (52 in v135), with the copy of the words over the moving picture.

# Working on v136 (28 December 2026)

- Candidate `w36`/`build36`, preview 8822. It answers blind review AK (8.5 on v135, REVIEW-LOG.md, at its end). Rollback: v135, main `25db114c0b03e6a19b8a3a122b31cb4da441308b`.
- **Al HaNissim showed for one picture inside Ya'aleh V'yavo on phones.** Cause: `.is-joining .pane { visibility: hidden }` took the page off the glass the moment the passage began, while the film under it still had its older page for one picture. Now `.is-trailing` (scroll.js, camera()) keeps it until the passage's own pictures come. Do not put the exception on the pane itself: then the page of the days shows over the opening's passage.
- **Nobody rests in an empty passage.** Watch to siddur (`film.js` sink(): `HOME`, `COME`, `had`, `since`): let go in its first 0.72 and the camera goes on the way the hand was going; what is left of the page takes it the rest of the way, so nothing stands still under a moving hand. The siddur's words are a copy in `.sink__say`, at the very place where the real ones will stand. Zmanim to compass: zone 0.03 to 0.82, same idea (`j.since`). Down to Kedusha: `LEAF_()`, and the words go by the page on the glass (`told_`).
- **Four rests in the siddur** (`LIE`, `BOOK`): Shema, Tehillim, Megillas Esther, Haggadah. Latest Shema has the longest stay of the zmanim (`film.stays`).
- **Second half:** table and prices directly under the shelf, without the second picture of it; the yahrzeit tool without a second candle, form and answer in one column.
- Tools: `rest.cjs` (what stands there when the hand has let go, a stop every n points, down or up), `vid.cjs` (a film of ordinary swipes), `strip.py`, `keep.cjs`.
- Still open: near camera on the Shema page (`nearrun.sh`, `sid3/near`: n1..n12 done for desk and port, r1..r11 being rendered), then the older shelf layers (21 of 56).

# Working on v135 (28 December 2026)

- 28 Dec, 03:00 UTC: the open siddur begins at the Shema (pictures `sid3/fin3`, textures `sid3/tex3`, packed with `sidfilm35.sh sid3/fin3`); no Name on any page. Hairline in the compass passage gone (`veil`). `#siddur` lands where its heading stands. Top bar solid behind its words. Links, keyboard, reduced motion, missing film: looked at, as in v134 or better.
- Rendering: `sinkrun.sh` (98 pictures of the Watch-to-siddur shot), then `nearrun.sh` (n1..n12, r1..r11: the camera bends over the page of the Shema and draws back while the first leaf turns; for the release after v135), then the older shelf layers.
- v135: film of the join in, both full rounds passed 28 Dec 08:12 and 08:29 UTC, frame rate compared (fps9, fpsj); shipped as release 48 (see pull request list; rollback is v134 `ec33ecd8db48e597bd24dad50bfb8fb680d7baba`). Next: near camera on the Shema page (`nearrun.sh`, `sid3/near`), then the older shelf layers.

- Candidate `w35`/`build35` (kept in `next35/`, `build35/`), preview 8820. It answers blind review AJ (8.2 on v134, REVIEW-LOG.md).
- **From the Watch to the siddur in one shot:** `gpu-sink/` (`sink.py` one picture, `run.py` the worker, 49 moments, desk and port; `put.py` puts the Watch's page on the glass and lands on both neighbours' pictures; `tools/sink_roll.py` and `sinkfilm.sh` pack it as `assets/roll/sink-*`). Scene in `film.js` sink(). While the render runs, `sink-*` in `w35` are small drafts and must not ship. Start again after a stop: `sinkrun.sh` (goes on where it was).
- **Pages go by to the side** instead of through blank paper: `film.js` days(), flow mode `k = [4, d]` in the lens (`scroll.js`), `next35/put.py` for the passage, `tools/push.py days|kedusha desk|port` for the packed films.
- **To the compass through the glass** (`PASS.lay`): a hole of the shape of the glass in the one scene, the other behind it; `veil()` opens the soft edge of the picture.
- `PASS.down` gives way only when both films stand at the picture they share. The opening's last change of page has no dark glass any more. Still page: Shkiah beside Shkiah, lists over the whole width. 18 ratings.

# State, 27 December 2026: release 47 (v134) is LIVE since 14:51 UTC, pull request 55, main `ec33ecd8db48e597bd24dad50bfb8fb680d7baba`. Rollback: v133, `69a758c6e4de94ba8989833861b0b7253940645e`

- Both rounds clean, live check clean (503 files equal, no shift). Blind review AJ is next: kit `critic-aj/` (`v/tmp/kitaj.sh`).

- **Blind review AI of v132: 8.2** (REVIEW-LOG.md). Its judder was the recorder's; record with `SLOW=6`.
- **v133** (`w33`/`build33`, kept in `next33/`): three faults mended. On phones the empty answer of the yahrzeit tool took no room and the candle stood behind the words; Ya'aleh V'yavo is shown from a line without a Name, because that page is dimmed; the caption under the zmanim picture on the smallest phones stood still at Alos (`says` had the array in place of the function that chooses it). Text of the pull request: `v/tmp/body62.md`. Both rounds clean, live check clean.
- **v134** (`w34`/`build34`, kept in `next34/`, preview 8818) is live. In it: one page on the glass from Purim to the end (`film.js` days(), `.add__paper`, `one.trail` in `scroll.js` camera(): the overlay stays until the passage's own pictures come); pages change through blank paper, in the passage (`gpu-passage/put.py`, run whole) and in the Kedusha film (`tools/paper.py`); picture 209 of the days keeps its old page for the smallest phones; the siddur rests at two openings; shorter lists; the price under the Premium list, set tighter on low landscape screens; six opinions named at Latest Shema; the compass words go before the date.
- After it: blind review AJ (new reviewer, `SLOW=6` recordings, no scores or history), then a joined way from the Watch to the siddur (AI's first point), the dark way from the zmanim to the compass, and the older shelf layers.

# State, 27 December 2026: release 45 (v132) is LIVE since 12:00 UTC, pull request 53, main `ee69dcfd2f5791e07baa8e8b37ddf5d681ee315c`

- It answers blind review AH (8.0 on v131). Live check: 503 files equal, no broken link, no layout shift on six screens. Phone captures `out33/`. Blind review AI is next: kit `critic-ai/` (`v/tmp/kitai.sh`), one new reviewer, no scores or history.

- Candidate `w32`/`build32` (kept in `next32/`, `build32/`), preview 8814. Rollback: release 44, v131, main `06471a0fe0b65e887cecb7c92110c1512e3e86e1`.
- **One headline and one prayer text at a time.** The old words go in 0.16 s (`.is-hush`), the next come after that. A prayer text on the phone changes only while its screen is dark: `gpu-passage/put.py` (`TURN`, `MID`, `lit`; run with `ONLY='(19,32)'` for those pictures alone) for the way from the menorah to the leather, `tools/dark.py` for the Kedusha film (from the scene's own pictures) and for putting both into the packed films (`ROLLS=... python tools/dark.py days|kedusha desk|port`), `.add__sleep` in `film.js` for Ya'aleh V'yavo, whose page begins with a Name and so is never slid in. Nothing was rendered again.
- **Zmanim:** the words and the glass show the same five hours. The film still passes sunrise and early afternoon, so there the pane lies on the glass however far away the camera is (`over_`); where there is no pane the words wait for the film (`spans`).
- **Today's letters:** never another day's beside today's date (`was` only when a day is chosen).
- **Free to Premium:** nobody rests between the two books (`GAPS` P(68) to P(91)), and the words follow the picture (77, 86).
- **The yahrzeit tool** stands in a picture of its own: `evening3d/alone.py` (the candle and the Tehillim without the phone; masters in `evening3d/alone/`), `show.py` for the look. The answer comes beside the flame.
- `assets/tome` is gone. `v/tmp/fps9.cjs` compares two versions in alternating order, gesture by gesture; `fps8.cjs` always measured one of them first and made it look 18 % slower.
- Both rounds ended 11:29 and 11:47 UTC. `back.cjs` counts films outside the window too: the evening sets itself to its end about 1,000 px below the window on the way back up (seen by nobody; `v/tmp/eveup.cjs`); v131 the same.
- Next, from AH: a scene for the six opinions side by side; the second half shorter; very small phones; the older shelf layers (`go.sh`).

# Release 44 (v131), live 09:39 UTC 27 December 2026

**Release 44 (v131), 27 December 2026.** All 358 pictures of the siddur and the machzor are rendered (`sid3/full`, masters on this branch) and the film is packed from them. Two rounds of tests ended 08:52 and 09:10 UTC. What the rounds taught: `o28`, `o29`, `t2` and `t10` must stay in the film (without them the letters stood double as the page came down); `v/tmp/jump.cjs` is a test of the gate, never a name for a helper (it had been overwritten; the test was restored and run by itself: no shift); `feel/back.cjs` beside other work shows movements that are not there, so it is run alone. Next: a fresh blind review of v131 with real recordings; take `assets/tome` out; the older shelf layers go on (`v/tmp/go.sh`).

- Live: release 44, v131, main `06471a0fe0b65e887cecb7c92110c1512e3e86e1` (rollback: release 43, v130, `cc5f47fc7b6c3e981f7d4dc68bd550ba5e27aa62`). The kit for the next blind review, AH, is `critic-ah/` (`v/tmp/kitah.sh`).
- Before it: v130. Blind review AG of it: 8.4.
- v131 is in `w31`/`build31` (kept in `next31/`, `build31/`), preview on port 8812. Done there: the shelf scene for the rendered machzor (`film.js` shelf(), units in `siddur3d/film.py`, TOTAL 131), the flat CSS volume removed, a name in the picture for every opening, three times the way between siddur and shelf, Tisha B'Av opens at Kinnos and Chanukah at Ya'aleh V'yavo (`assets/app/add-kin`, `add-yaa`), zmanim five stops, the desktop middle shorter, the edge of the old room no longer seen when the sun thins out, words at every resting place going up, larger notes.
- Rendering: `siddur3d/cpu2.sh` (siddur between), then `cpu3.sh` (machzor) into `sid3/full`; 358 json files in all when done. Then: `python film.py sid3/full sid3/tex sid3/fin2 desk` and `port`; hold.sh; `bash v/tmp/sidfilm.sh sid3/fin2`; full gate; ship.
- Also done: a jump lands at once even while a film is still loading; test `tools/shelft.cjs` in place of `tomet.cjs` (`all131.sh`, `re131.sh`); early functional checks clean on the draft. To do at the release: take `assets/tome` out of `w31` and of the repository (nothing names it any more).
- A draft of the film (28 %, blurred) is packed in w31 now. It must never ship.

# In the making (v130): the siddur opens on the table — `siddur3d/`

- `open.py` renders the bare pictures (scene-linear EXR with bare paper, and `-uv.npz`: for nine points in a pixel which page lies there and where on it), `page.py` lays any page on them, `film.py` puts them in order, `cpu.sh <folder> 4 40` makes what is missing (57 pictures a form). Pages: `tools/set20.cjs` (captures) and `v/tmp/tex.py`; they hold no Name, so no leaf ever goes over it.
- Then `tools/library3.py` packs the shelf film anew: pictures 0 to 10 as they were, 96 new ones, 40 to 110 as they were. Page code: `w30`, `build30`.
- After it: Premium as three scenes (Yomim Tovim; English under the Hebrew, line by line, laid on the same open book; the people you daven for: a yahrzeit candle beside the phone, and a date you can choose).

- **Evening** (`evening3d/`): `evening.py` (two renders a picture: the room with the screen dark, and what a white screen throws), `put.py` lays any screen in, `cpu.sh <folder> 4 48` makes the 16 pictures a form; then `tools/evfilm.sh eve/full eve/film`. Starts by itself after the siddur (`v/tmp/then.sh`).
- **The siddur's film**: `siddur3d/film.py sid3/full sid3/tex sid3/film desk|port`, then `tools/sidfilm.sh sid3/film` (10 minutes; `SOME=1` for a trial with the moments there are). On upright phones `film.js` `stand()` lets the camera stand back so that the whole book is seen.
- State at 01:30 UTC, 27 Dec: **v130 is live** (release 43, pull request 51, main `cc5f47fc7b6c3e981f7d4dc68bd550ba5e27aa62`; back to `ae6a61e927f81e98664798c034b3ef02d21633ec`). Both rounds ended, live files equal, no layout shift live; speed on a slowed phone 9.2 against v129's 8.0 pictures a second. Next: blind review AG of the live version with recordings (`critic-ag`), then the laptop's travel between Purim and the zmanim, and the handovers (zmanim to compass, Kedusha on the phone).
- **English line by line**: `film.js` `leaves().english(v)`, `ROWS` measured from two captures of one build (`tools/set21.cjs`, `shalomhe.py`). Needs no render.
- **When is the yahrzeit?** `yahrzeit.js`: the app's own rules, 91,429 comparisons with the app's calendar, none wrong.
- Before shipping: `v/tmp/ended.sh` (called by `ship.sh`) must say that both rounds of tests have ended. Blind review AF of live v129: 8.6 (REVIEW-LOG.md); after this release its first point: a third less travel from Purim to the end of zmanim.
- `w30/assets/roll/shelf-*` are own copies now; break the hard link (copy, then move over) before writing into any other file of `w30/assets`.

# Release 42 (v129): whole scenes on ordinary iPhones. LIVE 15:10 UTC 26 December, pull request 50, main `ae6a61e927f81e98664798c034b3ef02d21633ec`. Rollback: `912190ba78d72c28253e1ef0d3fc5156613bce85` (release 41, v128, live 14:35 UTC, pull request 49)

It went live before the last two runs of the second round had ended (movement against the hand at 1290 and 1440): a wait that gave up after eight minutes was read as the end. The last line of `re129.out` must be a time; wait for that. Run again afterwards with the render paused, beside v128: 0 against the hand at 1290 and 1440 for both; at 390 once 1.1 % in v129 (0 in v128), where both versions have the same layout and code, so it is the measurement. Speed 390 cpu/4: 7.0 (v128), 6.8 (v129) pictures a second. Layout shift on the live address 0.000 (at most 0.0001).

# Release 41 (v128), from blind reviewer AE (8.6 on live v127)

- Candidate: `w28` with `build28` (kept in `_source/next28`, `_source/build28`). Rollback: `31e0e12412c740b4d9145ff227cbe3f2904742cc`.
- Done: no words in the light sweep (`SAY.night`), Watch to shelf without black (`--rise`, `--lift`), whole Watch headline on phones, dark glass before the compass (`lay`), longer letter passage on phones (`--out`/`--in` 145svh), more way for Purim (`HAND`, `--len: 2.8`), shorter lists (500/460svh), first drawing on short phones, compass and English copy.
- Open from AE, needing renders: the books and Premium as three moments (Yomim Tovim, English line by line, the people you daven for) at half the length; the open siddur as a real book on the lit table; the phone tipping flat from the sill onto the stone; one light through compass, date, Watch and books. Also: six zmanim opinions shown; three alike zmanim states; the facing page on phones; small phone with pictures in Premium.

# Now: release 40 (v127) is live, from blind reviewer AD (8.3 on live v126)

- **Live since 26 December 2026, 12:39 UTC: main `31e0e12412c740b4d9145ff227cbe3f2904742cc`** ([pull request 48](https://github.com/MuttyRab/davenapp-site/pull/48)); 523 files the same, shift 0.000 on davenapp.com.
- **Rollback: release 39, v126, main `2ea0678a8b3a1d589abef9d28c8f90ab17e59061`** ([pull request 47](https://github.com/MuttyRab/davenapp-site/pull/47)). Sources: `next27/`, generators `build27/`.
- `film.js` siddur: the turning leaf is drawn on a canvas (`bend`, `face`), with the book's own lens. Never build it from CSS strips again: Chromium culls strips that stand nearly edge-on against the clip of the scene, which looks like a torn page. Test: `v/tmp/leaf.cjs`.
- `words(list, film, spans, quiet, own)`: words go by the picture that is on the screen (`film.when(film.drawn)`). A film's heading can carry its own `cues`, which win over the spans in the code unless `own` is true (zmanim).
- Days: `QUIET_` has the picture in which the page on the phone turns in its middle. `WIDE`/`HAND` pace the scene on a laptop and a phone; the lens never stands still (`on_`).
- `film.css`: the wall of compass, date and Watch is one (`--seam`). `#premium` has its own `scroll-margin-top`: it comes to where the list has the screen. `tools/nav.cjs` shows where every link lands.
- `shelf-row/`: the render of all the seforim on one table (`row.py`, 16-bit master `table.png`); there is no device in it, so it needs no screen layers.

# Before: release 39 (v126), from blind reviewer AC (8.1 on live v125)

- **Live since 26 December 2026, 10:12 UTC: main `2ea0678a8b3a1d589abef9d28c8f90ab17e59061`** ([pull request 47](https://github.com/MuttyRab/davenapp-site/pull/47)); 522 files the same, shift 0.000 on davenapp.com.
- **Rollback: release 38, v125, main `882c087a2abf8b434ad27523076bdbc3e38d29b4`** ([pull request 46](https://github.com/MuttyRab/davenapp-site/pull/46)). Sources: `next26/`, generators `build26/`.
- `scroll.js`: `PASS.night` is one shaft of sun that goes across the room and leaves Purim behind it (both scenes are cut along the edge of the light, so there is one headline at any moment). `PASS.lay` brings the ring of the compass before the list is gone. `calms`: when the hand has let go and the eye is nearly there, a page that is half turned goes on by itself. A scene that a passage leads into stands at its own beginning until it is over.
- `film.js` days: `one.lens` goes up to the phone on all three days (`which`, `data-day`): Purim to the added lines, Tisha B'Av and Rosh Chodesh Chanukah to the app's own first page (`app/add-av`, `app/add-chan`). Zmanim: `film.stays` gives each zman its length; the words change when the new list has reached its first line (`spans_`). Shelf: covers and pages move slower (`dt / 1050`, `dt / 760`).
- `film.css` shelf on phones: the Premium lines begin where the siddur's end (the 960 px in which nothing moved are gone).
- Tests: `v/tmp/still.cjs <port> <w> <h> <y0> <y1> <step>` lists how far the page goes while the picture stays the same.

# Before: release 38 (v125): time for the best moments, words bound to pictures

- **Live since 26 December 2026, 07:58 UTC: main `882c087a2abf8b434ad27523076bdbc3e38d29b4`** ([pull request 46](https://github.com/MuttyRab/davenapp-site/pull/46)); 518 files the same, shift 0.000 on davenapp.com.
- Answers blind reviewer AB (7.7 on live v124). **Rollback: release 37, v124, main `95b3a892df6f60f05aa4e1360bba4dc00f3ca9e6`** ([pull request 45](https://github.com/MuttyRab/davenapp-site/pull/45)). Sources: `next25/`, generators `build25/`.
- `scroll.js`: `ZONES` (by screen form) with `SAY` inside them: wherever the page rests, one scene has its words and they fit the picture. `SLOW` is longer for all three. `film.gentle = [from, to, ms]`: a stretch of a film that never plays faster than that (the change of nusach). While a passage runs, the coming scene has the words of its beginning (`only`). `PASS.lay` goes through the dark glass of the phone; `held()` keeps the edges of a picture out of the window.
- `film.js` shelf: `early` (1.6 screens) lets both lists hold their place longer than their stretch; `--book`/`--lists` in `film.css` are the lengths of the siddur and of the Premium lines. Zmanim: `near_` keeps the camera at the phone from Netz to Shkiah.
- Tests: `tests/feel/span.cjs <port> <w> <h> <y0> <y1> <out>` films a part of the page with ordinary swipes, down and up; `pass.cjs` the same for one passage.

# Before: release 37 (v124): passages tied to the hand, one steady bar, equal stops

- Answers blind reviewer AA (8.2 on live v123). **Rollback: release 36, v123, main `07accda3a40c02811f7d339f4cb55e833a7a12ce`.** Sources of the candidate: `next24/`, generators `build24/`.
- `scroll.js`: `tight(t, gaps, L, stays)` maps the scroll so that a stretch which goes on by itself takes only 84 px of page (64 on a phone); `stays` gives each stop its length. It must return exactly 1 at the end, or a passage never finishes. `film.gaps` holds these stretches for the scene's own way.
- `film.js`: words change in the middle of a changeover (`quiet`), never a blank; `BAR` keeps pictures under the bar; `.daymark--say` and `.daymark--zman` are the lines on the smallest phones; the shelf film goes on when a book has gone back, though the hand is still (`out_`).
- `film.css`: the bar of the home page is always there (`is-stuck` from 90 px, `is-early` hides its button on the first phone screen). The Premium list opens by `transform`: nothing is laid out again. The floating button is gone.
- Tests: `tools/updown.cjs <port> <w> <h> <step>` with `updown.py` (the same place from above and from below), `tools/gate2.cjs` (shift on the lower part of the page).
- **Checkpoints:** the branch is joined with its earlier checkpoints and never cut off from them. A push from a branch that starts anew at `main` sends all 2.2 GB again, which GitHub refuses (limit 2 GB). `ship.sh` makes the joining commit after each merge.

# Before: release 36 (v123) is live: one room from Chanukah to Kedusha

## Live since 26 December 2026, 03:45 UTC

- **Live: main `07accda3a40c02811f7d339f4cb55e833a7a12ce`** ([pull request 44](https://github.com/MuttyRab/davenapp-site/pull/44)); 518 files the same as main, layout shift 0.000 at six sizes on davenapp.com. **Rollback: release 35, v122, main `ce0e31d412b4d013989a23eb7fef6c94adac3a87`.** All 98 passage layers are done and committed (`gpu-passage/layers/`). Still rendering on the CPU: the 56 layers of the shelf (`gpu-between/night2.sh`), only for later screen swaps; the site does not wait for them. Next: release 37 (v124), from the blind review of v123.
- **Page change in the passage** (`put.py`, TURN): the page on the glass changes between pictures 22 and 29 of the way in both forms; `scroll.js` lets nobody rest there (22/48, 29/48), `glasspack.py` takes the edge from the same numbers. After `passage_roll.py` run `tools/passage_lead.py` (the room above goes with the camera) and `tools/passage_room.py`. Movement of the 48 new pairs: `tools/passage_flow.py` (instead of `flow.py` over the whole film), then `glasspack.py days`.
- **Smallest phones** (under 500 px wide, picture fits, scene not pinned): `data-stay` on the opening, days, zmanim and compass scenes; `stays()` in `scroll.js` adds a `.stay` block and the picture (sticky) has the screen while its film goes on. 320 px: the days are never pinned with the phone's head under the words.
- When all 98 are there: `put.py <layers> <pictures>`, then `tools/passage_roll.py`, `tools/flow.py days-desk` and `days-port`, `flowpack.py`, `feel/glasspack.py days`. (Done.)
- Both ends of the passage were compared with the films they join: offset under a tenth of a point; the flames are given the softness of the film before, and the upright film's table, which stands 1.33 % smaller than its own screens, is eased to its true size (`put.py: ease_in`).
- The passage was tried in the page with every third picture (25 Dec, 21:20 UTC): the camera move is one, both ways, at 1440 and 390. The words of the next scene now wait on a wide screen until the flames have left the window (`say_`), those of the last scene stay longer, the page on the glass changes quicker (u .45 to .62) and always to the end (`leaf_`), and on a phone the green light over the words comes in with the first of Kedusha (`--shaft`).
- The last picture of the passage is the first of the Kedusha film, and its light is taken on over the last fifth (`put.py: land`, reference pictures in `gpu-passage/ends/`): the difference where one film hands over is under 1 of 255.
- Nothing comes to rest half way any more: watch screens, the leaves of the siddur, the volumes, the page of Purim, the last page of the closing, the ways into the zmanim and the compass (`through()` with `rests`).
- **All 56 shelf pictures are finished and verified** (`gpu-between/masters`, lossless). They are packed with `NEW=<folder>/lib SITE=w23 tools/library2.py libfull/desk libfull/port`, then flow, flowpack and glasspack.
- **The passage from the menorah to the leather** (`gpu-passage/`, 98 frames in layers, coarse first) is rendering on the CPU: `gpu-between/night2.sh`. `put.py` puts screens and light together, `tools/passage_roll.py` adds the pictures to the film of the days, `tools/passage_room.py` makes the room above.
- New in the page: a fact for each of the seven zmanim; a detail for each line of Premium, two new pages on the phone (`tools/set18.cjs`, `tools/leaves2.py`), the camera near the phone; the badge beside the prices; "Get the app" at the left, where no phone stands; the ends of the wipes later, so that nobody comes to rest in half a picture.


- Answers blind reviewer X (8.4 on live v121). **Rollback: release 34, v121, main `526a35ec818dbd25f7467ca52c6b2a11aff61c13`** (pull request 42).
- `scroll.js`: `ZONE` (the only stretch of a passage that cannot stand still), `through()` (it goes on to the end of that stretch the way the hand was going, `steer`), `SAY` (when the old words go and the next come), `ahead` (the next scene's words above everything a passage draws). `film.js`: the same for the lists, the shelf and Kedusha. A resting place must lie outside ZONE and must have its words: `ZONE[0] < SAY[0]`, `SAY[1] < ZONE[1]`.
- Tests: `tests/feel/back.cjs <base> <w> <h> <cpu> <touch>` (everything that moves against the hand, down and up), `v/tmp/pass.cjs <port> <w> <h> <out> [up] [kind]` (every passage at rest), `tools/through.cjs` (words on words; counts only what can be read).
- A direct child of `main` between two scenes ends the passage between them (`joins` looks at the next element). The button `.keep` stands in the header for that reason.
- Live: main `ce0e31d412b4d013989a23eb7fef6c94adac3a87` ([pull request 43](https://github.com/MuttyRab/davenapp-site/pull/43)); 515 files the same as main, layout shift 0.000 at six sizes on davenapp.com. Fresh blind reviewer Y: brief and recordings in the scratchpad `critic-z/`.
- **Being made for release 36: 56 moments of the shelf film** (`gpu-between/`). All 28 wide pictures and the first upright ones are done and kept in `gpu-between/masters/`; the rest is made by `night.sh`, pictures first, then the 56 layer files. No card, nothing bought.

# Before: release 34 (v121) is live, main `526a35ec818dbd25f7467ca52c6b2a11aff61c13` (pull request 42): the owner's laptop correction

- Checked live: 514 files the same as main, layout shift 0.000 at six sizes, 87 random jumps and rests with no film left behind.
- Late fix in it: a film could stop half way after a jump (its goal further on than the pictures it opened). `stride` in `scroll.js`; test `tests/feel/stuck.cjs`.
- **Being made for release 35 (v122): 56 moments of the shelf film** (`gpu-between/`, 28 wide, 28 upright, only where its pages slide). `cpu.py <folder> pic 4`, then `cpu.py <folder> layers 4`: goes on where it stopped, every file with its hash in `manifest.jsonl`. About 106 s for a picture here. Then `tools/library2.py` with `NEW=<folder>` packs 111 + 28 pictures, with `at` in the heading: where on the way each picture stands. `film.when` and `film.place` in `next22/scroll.js` read it; films without `at` are even, as before.
- A rented card is not needed for this and nothing waits for one. If the owner wants one: worker pinned at `24c23f20f528b95eabe90fa7e132889d4160111c` (rehearsed), launcher `gpu-between/launch.sh`, SHA-256 `dfeaaf2f9e776115456c56979ab04ceb5c1afee97cd14445adf10a9a689cd83f`, 40 GB of disk, stops itself at 28 minutes. No card was started.

- **Rollback: release 33, v120, main `c9ddec706e1100d6c0828b702faf415163f97a1b`** (pull request 41).
- Why: the owner on a real laptop: jittery, abrupt passages, a tiny two-finger movement raced through a scene. Measured (`tests/feel/`: `gest.js` true trackpad, wheel and touch deltas; `clock.js` one picture at a time; `feel.cjs` + `read.cjs` jumps, stops, passages and captions a gesture; `matrix.sh`; `beat.cjs` what one gesture plays of each scene; `still.cjs` + `still.py` how much every resting place differs from the last): the cause was the mapping (whole pictures, tied to the page), not the number of pictures.
- What: `look()` in `scroll.js` is where the eye is (the page itself scrolls at once); films move between pictures, never faster than `film.least`; passages last at least 560 ms and settle at rest; `lay` (the zmanim phone is laid on the stones and becomes the compass); the shader works out sliding and wiping pages exactly from `k` in the head of the `.flow` files (`glasspack.py`).
- **Two lengths for every scene: `--len` for a finger, `--wide` for a trackpad or a wheel** (`.run` in `film.css`). Longer on a computer is wanted, as long as the picture goes on changing; on a phone it is not.
- `#premium` now stands at the Premium list; the section is `#siddur`.
- **New standing rule for renders: `RENDERING.md`** (screens can be exchanged without rendering the scene again). `gpu-between/` is the first to follow it: 56 moments between the pictures of the shelf film where its pages slide. The processor makes them; a card may take only what is missing.

# Before: release 32 (v119) is live, main `58df2aa3b4f3b5ab606870c0fa91483faab48ec7` (pull request 40)

- All 369 files compared with the live site; layout shift 0.000 at six sizes on davenapp.com. Fresh blind reviewer W: brief and material in the scratchpad `critic-w/`; result goes to REVIEW-LOG.
- **Rollback: release 31, v118, main `6d0a80430575e4e419fae7d27e9230dd386c0741`** (pull request 39).
- Answers blind reviewer V (8.4): A `leaf` (a solid phone that turns) and C `foil`/`night` in `scroll.js`; B, first half: `volumes()` in `film.js` takes the seforim off the shelf and opens them. Pictures: `b3d/libplate.py` (the shelf without a volume), `b3d/tome.py` (spines, boards), `tools/tome.py` packs `assets/tome/`; the renders are in `_source/tome/`.
- Tests: `tools/tomet.cjs <w> <h> <cpu>` (no leaps, right picture, nothing left out), `tools/wheelt.cjs <w> <h> <px> <ms>` (which volumes open at that speed: about 800 px a second one, 400 two, 180 all four), `v/tmp/taksh.cjs` (pictures), `v/tmp/oddtk.cjs` (odd screens).
- Page length: phone 16.6 screens (was 14.7), computer 18.2 (was 17.3), all in Premium.
- **Next (v120), B's second half: a watch that really turns, in one bright late scene on Jerusalem stone. `b3d/dayw.py` draws it, `v/tmp/dayrun.sh` (copy in `_source/next20/`) all 122 pictures into `dayw/`, about a minute each on this computer, goes on where it stopped; `tools/dayfilm.py` packs them, then `tools/flow.py watch-desk watch-port` and `flowpack.py` with `ROLLS=rollday/`. The page's side (`watch()` in `film.js`, `.beside` in `film.css`) is in `_source/next20/`. The live site still has the old watch film.**
- **Reviewer W (blind, live v119): 8.4.** Top three in REVIEW-LOG.md. In the candidate (`w21`, copy in `_source/next20/`):
  - *Third point done*: reload and back keep the place (`keep/settle/free` in scroll.js), a jump goes straight to its picture (`leapt`, `sure`), the day never runs back (`ahead`), the compass opens at its beginning (picture 0). Tests `reload.cjs, leap.cjs, hero.cjs, menu.cjs`.
  - *First point done*: `siddur()` in film.js. The green siddur leaves the shelf film at picture 10 (place from `b3d/sidplate.py`), opens, and its pages turn: Shacharis, Mincha, Maariv, Tehillim, Esther, each a real app page (`tools/set17.cjs` captures, `tools/sid.py` packs `page-*`, `next-*`, `gap-sid-*`, `clean-sid`). On phones the backs of pages are plain, so no Name is cut by the screen's edge. Premium: one volume opens, then one sweep; the lit line follows the page on the phone; prices in one row under the shelf. `v/tmp/sid.sh` renders the two gap plates; until they are there `sid.py` lends gap-0.
  - *Second point*: the daylight watch film below. `tools/daybak.py` keeps its finished pictures in `_source/dayw/`.
  - *Watch film*: all 61 phone pictures are done and in `w21`. **The processor makes all missing desk pictures** (`v/tmp/dayrun.sh`, goes on where it stopped); no card is running, wait for none. Then `bash v/tmp/usewatch.sh desk`. The worker `gpu-watch/` is corrected (window 1 by 3, `scene.py` compares the whole scene before rendering; pin `e3420aadbd255961a1d5eaf60d3a3938c8047c03`, never `22f72b41`) and kept for the next film. **Do not ship before the desk film is in: `.beside` is styled for daylight.**
  - *WebKit*: WebKitGTK 2.52 (`apt install webkit2gtk-driver`, `v/tmp/wk.py <url> <w> <h> <folder> <places>`) has no AVIF. Browsers without AVIF now get WebP pictures (site.js) and keep the stills (`blind`, `halt` in scroll.js); captions stay with the still while there is no film. `v/tmp/webprolls.py port desk mini` makes a test copy `wkt/` with WebP films (one word in scroll.js differs) to run the real scenes in WebKit. It is Safari's engine family, not Safari.
  - *Done too*: any day can be chosen (`luach.js`), words in a passage are fully there or not at all (`--say`), prices and siddur words on short wide screens, soft picture edges without motion.
  - Then: smaller faults from the log, suite, gate, fps, release 33 (rollback `58df2aa3b4f3b5ab606870c0fa91483faab48ec7`), captures, reviewer X.

# Before: release 31 (v118), main `6d0a80430575e4e419fae7d27e9230dd386c0741` (pull request 39)

- **Rollback: release 30, main `fb78812deea125607e135f687bbe0c2eae87a2e8`.**
- Frames a second on a slowed processor without a graphics chip (`v/tmp/fps.cjs`): 390 wide, 4 times slower: v116 10.4, v117 10.3, v118 10.4; 320 wide, 6 times slower: 20.1, 22.2, 20.7.
- **Blind reviewer V: 8.4 on live v118. Top three (A handover to Kedusha on desktop, B second half, C two empty ways through) are in REVIEW-LOG; A and C first.**
- Purim: the camera goes up to the page and Al HaNissim comes into the weekday Amidah between its own lines (`days()` in `film.js`, `.add*` in `film.css`, pieces from `tools/set15.cjs` and `tools/lines.py`). Scene 1.6 screens long (was 1.3). Look: `node v/tmp/addsh.cjs 390 844 out/x .8 .9 1`, odd screens `v/tmp/oddsh.cjs`.

# Before: release 30 (v117)

- **Live: release 30, v117, main `fb78812deea125607e135f687bbe0c2eae87a2e8`** (pull request 38); all 336 files compared, layout shift 0.000 at six sizes on davenapp.com. **Rollback: release 29, v116, main `277e3ed7093a1b2223120e09d0340b2dd2543cd4`.**
- The Premium film is the card's 222 pictures. **Masters: `library-masters/` (lossless, MANIFEST.sha256), also at commit `95bfcaaa56db75bb44995c6ea754a0118d0f4ef6`; fetched back and compared. The compass's 194 full-size PNGs: `compass-originals/`, also at `78d94a1b343787eb6e9574d1dc95f03ae48ea8a1`. None of the machines 67755009, 67841369, 67813766, 67874744, 67875060 holds anything that is not here.**
- Make the film again: `SITE=wlib bash v/tmp/uselib.sh <desk folder> <port folder> 1` (folders of `NNN.png` + `NNN.json`).
- `page()` in `scroll.js`: a leaf (canvas, strip by strip, `turnTo`) turns from Al HaNissim to Kedusha; nothing is spliced. `join()` lays a passage again while a film under it still moves (`j.stand`). Test: `node v/tmp/ghost2.cjs <base> <w> <h> <cpu> <n>` must say 0.
- `python3` caches: after a change of `V` delete `build*/__pycache__` (a cache of the same size and second is taken for the new file).
- Next: reviewer U's B (one large siddur page as the stage: a line arrives, Tachanun leaves) and C (something carried through the second half). See REVIEW-LOG.

# Before (25 December 2026): release 29 (v116)

- **Live: release 29, v116, main `277e3ed7093a1b2223120e09d0340b2dd2543cd4`** (pull request 37); all 331 files compared, `tools/gate.cjs https://davenapp.com/` says 0.000 everywhere. Its rollback is **release 28, v115, main `a5113c70c017df3c25ee4f669ab2768c433f2e7f`** (pull request 36: the Haggadah and the megillos are free). Before that release 27, v114, main `99176ac4f18505013689d2d4146c77d080f8ed29`.
- Release 29 answers blind reviewer T (8.4). `join()` in `scroll.js`: a passage may come after its own stretch of the page by `j.slack` and no more, so a flung page leaves pictures out, never a scene. The next scene lies uncovered under the one that leaves, and one that has gone lies whole under the next: a page that moves before the script does uncovers a scene. `.is-after::before` is the soft edge of what follows. `tools/fling.cjs` flings and counts; `tools/prof.cjs` shows what a swipe costs each thread.
- A scene in a passage stays `sticky`; nothing is taken out of the page any more (that swap was a layout shift of up to 3.2). Instead both scenes hold longer by `--lag` (1.1 screens, set in `scroll.js`, no longer page for it): `j.slack` (at most 0.45 screens) is when a passage must be over, the rest is for a browser that scrolls ahead of the script. `--lag` below about 0.6 shows a hard edge on a fast desktop fling. `tools/gate.cjs <address>` measures the shift slow, fast, in reverse and by jumps at six sizes: it must say 0.000 everywhere.
- Zmanim: the list over the picture lay 3 px off (`EDGE`); it is on the corners now, a new list comes up behind one clean edge (`tools/roll.py window`, `tools/fin.py`), and nobody comes to rest between two lists.
- Until the page is moved only the opening film and the first half of the second are fetched (`moved` in `scroll.js`). `tools/herostill.py` puts the app's first page into the opening still.
- **The compass originals:** `gpu-compass/recover/` takes the 190 full-size PNGs off the stopped machine 67813766 through a cheap worker; pinned at `295000f96d5b62f3d3abfc79b6ea3053c02eb172`, tried in a bare Ubuntu, not yet run on a rented machine.
- **The Premium film's job is ready:** `gpu-library/`, start script at `0c55c6f6c86d21db27d9844221dab6a013158f56`, bundle at `f389758e83e7309dff11a84f95267572fd3c9ca1`; four references, rehearsed, not yet run on a card. The new shelf leaves out the Haggadah and the megillos (free); the live film still shows them.
- **In the making: the library** (`wlib/` with `build21/`, `gpu-library/`): each Premium volume steps forward and its real page comes up on a phone. The films in `wlib/` are small drafts and must not be shipped. 222 pictures are wanted (111 wide, 111 upright).

# Before (25 December 2026): release 27

- **Live: release 27, v114, main `99176ac4f18505013689d2d4146c77d080f8ed29`** (pull request 35).
- **Rollback for release 27: release 26, v113, main `08c67874ca9b4ffe2c0d2f15685da68364886f8f`** (pull request 34).
- Release 27 answers blind reviewer S (8.3). `glass()` in `scroll.js`: a passage takes hold of the phone at the corners of the picture that is really drawn; for that the days and Kedusha rolls carry `c` too (`tools/split.py`, which also cuts every whole roll of `rollfull/` into `x.roll` and `x.more`; nothing is drawn again). The day scene (`#today`: `luach.js`, `today()` in `film.js`, `.day` in `film.css`) uses `assets/num`. The watch pages through its screens (`watch()` in `film.js`; corners from the Blender scene, `b3d/turn4c.py`).
- Next: let the Premium volumes open into their real app screens.

# Before (25 December 2026): release 26

- **Live: release 26, v113, main `08c67874ca9b4ffe2c0d2f15685da68364886f8f`** (pull request 34).
- **Rollback for release 26 (v113): release 25, v112, main `b084ba785c92648ca1c91a925207768bd52fa1b0`** (pull request 33: the new holiday film on computers too). Before it: release 24, v111, main `be129f6c2157fbb20b1b6c6f74f03a6c0f41fafc`.
- Release 26 answers blind reviewer R (8.7): whole pages in Kedusha and Modeh Ani (`tools/set11.cjs`, `set12.cjs`, `KG` in `tools/roll.py`); from Kedusha to the window through the gold of the letters (`cover` in `scroll.js`); on phones the shelf stays above the Premium list and each volume comes as its line is reached (`track6/`, `shelf()` in `film.js`, `.shelf-run__hold`); the camera comes close to the zmanim (`.pane` in `film.js`, `tools/corners.py`).
- `v/tmp/q19.sh` packs those films and their stills. `land.sh` now copies `assets/app` too.
- **The render machines 67755009 and 67841369 are not needed any more, nor their disks.** All 344 holiday pictures are lossless in `_source/gpu-holiday/masters/`, also by the commit `c204d512df715063b707439ca298e64b92fb6127`.
- Next: a blind review of the live site.

# Before (25 December 2026, early morning UTC): release 24 is live

- **Live: release 24, v111, main `be129f6c2157fbb20b1b6c6f74f03a6c0f41fafc`** (pull request 32). Rollback: release 23, v110, main `83eb1eb530a088df0daa9e914e036c081b151b60`.
- Before it: release 23, v110, main `83eb1eb530a088df0daa9e914e036c081b151b60` (pull request 31): compass captions, three questions on real screens, prices side by side, one layout hop on slow phones removed. Rollback: release 22, v109, main `6652927ead1bec4af5ce73a57d32e5e0287f0583`.
- All 344 holiday pictures (172 wide, 172 upright) lie as lossless masters with the SHA-256 of their pixels in `_source/gpu-holiday/masters/`; fetched back from GitHub and compared. The wide ones came off the old card's disk with `recover.sh` (25 December; gate 59.8 to 61.2 dB). **Neither machine (67755009, 67841369) is needed any more.**
- Release 24 (v111) puts the holiday film with its own objects on phones (`roll18/`, `v/tmp/phone18.sh`, `v/tmp/still18p.py`, `tools/flow.py`, `tools/flowpack.py`). Rollback: release 23. Computers keep the old film until the wide pictures are back; then the same steps with `desk`.
- Next after that: a new blind review of the live site.

# Before (24 December 2026, late evening): the compass is in

- **Live: release 22, v109, main `6652927ead1bec4af5ce73a57d32e5e0287f0583`** (pull request 30). Kedusha hand-overs, the nusach caption, the watch film back beside its words, badge and guide scenes that grow with the text. Its rollback: release 21, v108, main `e4213980df7c16b4d634c6a8943ee65000b8ca30` (pull request 29, the Prayer Compass).
- All 194 pictures come from one card (run `0764bf9fcd`, commit `40cd113eb6521f0837c36fd223b0d9777bbc5cdb`). All ten references passed, and the four end pictures at full size. How to make them again: `gpu-compass/README.md`. The card's 194 pictures at the site's size, four full-size PNGs and the checksums are in `masters/compass/` (the other 190 full-size PNGs stayed on the card); the site's own packed film is `assets/roll/compass-*`.
- Two earlier cards were refused for one spot on the arrow, which lay there three times over. The pins `6c5035c`, `11a3c96`, `b82c59e` must not be used.
- `next20/` was the page while it waited for the pictures; it has landed (`next20/land21.sh`), and `build/` is the live generator again.
- The holiday film for wide screens has its own pinned card job, `_source/gpu-holiday/` (rehearsed, four CPU references, never deletes a disk, `rescue.sh` for the old disk).
- Release 23 (v110) is being made in `w21/` and `build20/`: header, prices side by side, compass captions, guides. Rollback: release 22.
- Next: a blind review of the live site; then the calendar film for Purim and Tisha B'Av (about 200 pictures missing). Held: the upright Premium film (needs a long pinned stretch, which the owner has ruled out).

# Before (24 Dec 2026, evening UTC): release 19, the shorter journey

- Owner on v105: long pinned stretches where only the words change are unacceptable, and motion shook. Release 19 (`?v=106`) answers that before anything else. Rollback: release 18a, main `68d4c36313cc77b578511cb4aaef585caae5fb63`.
- Lengths in screens, v105 to v106: 390x844 21.0 to about 12, 1440x900 23.6 to about 13, 320x427 30.2 to 19. `tools/journey.cjs` measures them and takes a picture every quarter screen; `tools/swipe.cjs` swipes with a real finger and writes frame times; `tools/lag2.cjs` tells how far each film is behind the page; `tools/cls.cjs` finds layout shifts.
- `scroll.js`: a scene is pinned only if its words and its picture fit the screen. Otherwise it is `.is-flow`: it moves with the page and its film follows the same scroll (`pass` in `film.js` says between which places). Watch and Premium always flow. Gone: script parallax, masks redrawn while scrolling, wall painting, the watch's crown, the shelf's sayings in turn.
- Films load their first half first; the second half comes with a `Range` request when no nearer film waits. GitHub Pages answers 206. Local tests need `tools/serve.py`, not `http.server`.
- The held Premium film for phones (`track6/`) needs a long pinned stretch, so it is not to be shipped as it was planned. The new calendar pictures can still replace `days-*` when complete.

# Before (24 Dec 2026, 16:10 UTC): release 18 goes out in parts

- 18a, the interim, is live (`?v=105`, main `68d4c36313cc77b578511cb4aaef585caae5fb63`, pull request 26): all that needs no new pictures. The new Kedusha light, short phones, captions that wait. It is the rollback for 18b. Its own: release 17, main `1d2f6c8bb5efae416e651563f7deca04f98bcee9`.
- 18b, the new Premium film for phones: 101 pictures in `track6/`. When all are there: `tools/shelfnew.py on` (brings `stands`, `slim`, `lift` back into `film.js`), `tools/roll.py shelf port mini`, `tools/flow.py shelf-port`, `tools/flowpack.py shelf-port`, `tools/stills9.py` (shelf). Never the half-rate trial.
- 18c, the calendar: phone 172 pictures (137 from the card), wide screen 172 (none from the card). Then `assets/room/days.avif` from `hold18/`. `tools/r18.sh` packs both and stops while one is missing.
- `v/tmp/order18.sh` renders Premium first, then `back18.sh` the calendar, phone first. A worker writes the `.json` before the picture: ask for the `.png` when counting.
- The card's machine (Vast 67755009) is stopped, its disk kept: `/root/days/out/full`. **Never start it again: its old worker would delete the machine and what it holds.** It very probably holds the 172 wide pictures too. It can be copied while stopped, see `_source/gpu-holiday/README.md` and `_source/gpu-transfer/README.md`; `tools/fetch18.py <address>` takes only what is missing and checks each picture.
- The machine goes down a few minutes after a turn ends: run `tools/night.sh` and `back18.sh` as a tracked background task, not with setsid. Both make only what is missing.
- Google Drive (tested 24 Dec, one picture there and back, the same to the byte): private folder `daven-r18`; the connector gives one picture per call. The `.json` files need not travel: `tools/dates2j.py` makes them here in 2 s each, the same as the card's.
- `KG` in `tools/roll.py`: the light in Kedusha; `tools/kwall.py`: the leather above it under the same light.

# Before (24 Dec 2026, 13:35 UTC): release 17

- Release 17 (`?v=104`), live as main `1d2f6c8bb5efae416e651563f7deca04f98bcee9`, pull request 25, answers blind reviewer N (8.4). Rollback: release 16, main `5575fdd8e8166e49a550d36213d84bc027506c27`.
- All 133 Premium pictures are the processor's own. The rented card's 99 could not be sent; `gpu-transfer/README.md` says why and how it is done from now on. Nothing waits to render.
- `tools/kflow.py` and `tools/kfix.py`: Kedusha's movement comes from fully lit pictures, so that letters do not double beside the light.
- With reduced motion the wide Premium part shows `assets/film/shelf-first.avif` and `shelf-last.avif`. `@media print` in `film.css` makes the home page plain text.
- The whole suite in two parts: `v/tmp/s17a.sh` side by side (4 minutes), then lit, half, pip, left, jump, both stalls and `v/tmp/loc.sh` one by one (15 minutes).
- Next: blind reviewer O judges from `critic-o/`.
- `b3d/track5.py`: the wide-screen Premium film, 133 pictures 1200x675; `tools/roll.py shelf desk`, `tools/flow.py` and `tools/flowpack.py shelf-desk` pack it.
- `.is-held` (`lay()` in `scroll.js`): on a wide screen the shelf stays and three sayings take turns; if one does not fit the height, the old flowing layout is used.
- `b3d/lit.py` and `b3d/green.py`: the window's light on the plain wall (`assets/room/lit.avif`, `styles.css` end) and on the leather over Kedusha on phones (`green.avif`, `.lay`).
- Kedusha in `tools/roll.py`: the first wording goes dark, then a light from the right finds the second; the phone's page changes by a soft edge. `one.asleep()` follows the picture that is shown.
- `.dim` in the opening: the phone's screen goes dark and wakes to Good Shabbos. `quiet` in `cues()`: no caption while one day gives way to the next.

# Before (24 Dec 2026, 10:50 UTC): release 16

- Release 16 (`?v=103`), live as main `5575fdd8e8166e49a550d36213d84bc027506c27`, answers blind reviewer M (8.3). Rollback: release 15b, main `5a7a8a622f036ef30559423e307bb500c14eaaaf`.
- `night` in `PASS` (`scroll.js`): `outline()` gives the rounded glass or, let out by .05, the whole phone; the dark is a gradient that goes with the light; `join()` never lets it rest between .33 and .69.
- `camera()` in `scroll.js` puts a scene's own camera (`lens`) on; `join()` calls it in the same picture in which a passage lets go. `across()` in `film.js` lists the stretches where no film may rest.
- The sill film has six changes (`TURN` in `tools/roll.py window`, `TURNS` in `film.js`, the names in `DAYZ` in `lib.py`: keep the three in step).
- `.is-final .footer::before` is the shade at the end; `whole()` puts the line with the Name away before the shade reaches it.
- New checks: `tools/lit.cjs` (brightness), `tools/half.cjs` (resting places), `tools/jumps.py <film>` (single pictures that jump).
- Release 15b (`?v=102`): the caption shade of the sill scene covered it all at 320 px (`[data-late]`); closing line with the Name (`.wake.is-hush`). Do not go back to release 15 itself.

# Before (24 Dec 2026, 08:10 UTC): release 15

- Release 15 (`?v=101`), live as main `49813ab61443fffac16dab984c7d4b7bb9556d17`, answers blind reviewer L (8.3). Rollback: release 14b, main `84890140e2bdcf6cc84718763e765fa4abf1eeff`.
- `tools/noon.py`: warm winter grade of the sill scene's middle of the day, used by `tools/roll.py window` and `tall/pack.py`. The film's pictures changed, their `.flow` files did not.
- `assets/room/kedusha-desk.avif`: leather above the desktop picture (`UP()` in `paint()` is .6 there, 1.05 on tall screens).
- `film.whole_` and `film.gentle` in `film.js`: the light in Kedusha never rests half way. `.lid` and `one.asleep`: the phone is dark while the `cover` passage moves it, desktop only.

# Before (24 Dec 2026, 06:20 UTC): release 14

- Release 14 (`?v=99`), live since 07:04 UTC as main `d2955c2b18adfcab2928beda1a486b3e66562454`, answers blind reviewer K (8.2). Rollback: release 13d, main `bda001a34364de12cc0972a01affa31461617bb0`.
- 14b (`?v=100`) only keeps "Get the app" on one line in the header of the smallest phones (`tools/nav.cjs` checks it).
- `tools/ride.cjs` was wrong until now: with SLOW it divided the page clock twice, so in every earlier recording the scenes followed the hand three times too slowly. Fixed; compare motion only with films made after this.
- `assets/room/<scene>.avif`: the room above each upright picture, rendered from the same scene and camera in a taller frame (`TALL=2.3` in `tall/*/kit.py`), packed by `tall/pack.py`, drawn by `paint()` in `scroll.js` (`UP`, `IN`, `rooms`). `follow()` moves it with the camera's own moves.
- The ending: `.is-final` lets the footer pass over the pinned scene; `then` in `dawn()` leaves its height free. The last moves run at no more than the whole way in 0.9 seconds.
- The watch: `.crown` in `film.js` `watch()` lays three real captures into the glass of the last picture.

# Before (24 Dec 2026, 03:20 UTC): release 13

- Release 13 (`?v=95`) answers blind reviewer J (8.4): five different passages between scenes (`PASS` in `scroll.js`: `night`, `page`, `cover`, `wall`, `focus`), rooms that fill the whole phone screen (`.wall`), an ending with sunrise and Modeh Ani (`dawn()` in `film.js`). Rollback: release 12, main `3e49d196ab98bb3c0050c65241cd61c31df8e88d`.
- `STILL` in `join()`: a passage holds both scenes while the one it leaves comes to its end, 1.1 seconds at most.
- Release 13 is live: main `cc7154c9ea4340707d8fae9d9db963623b43dac2`, pull request 16.
- Release 13d (`?v=98`): passages queue in `join()` (`j.prev`, `j.next`, `j.goal`, `line`); `leap` in `frame()` tells a jump from a fling; `--off` takes held scenes up with the page past `j.end`; `film.haste` runs films faster while there is a queue. Rollback: `6098a392`.
- Release 13c (`?v=97`): `join()` in `scroll.js` lets one passage end before its neighbour begins (`j.due`, `held`), a passage under way always ends, passed scenes stand behind the next (`.is-gone` z-index 0), and `.wall` is blurred once in a small canvas instead of by a CSS filter (its `scale` keeps the browser from counting it as a layout shift). Rollback: `6215dc01`.
- Release 13b (`?v=96`): the iPhone guide's `morning` scene, 25 pictures a size. Rollback: `cc7154c9`.
- Left to render, optional: `v/tmp/dfix.sh` (a smaller mark in the Purim date letters).

# Before (24 Dec 2026, 02:00 UTC): release 12

- Release 12 (`?v=94`): joins between scenes (`join()` in `scroll.js`, phone edges in `AT` in `film.js`, `.is-joining`, `.is-past`, `.beam`, `--join`, `--rim` in `film.css`), `pace` per scene, captions that go by with the books, Chanukah scene `nights` in its guide. Rollback: release 11, main `d1f82100f218a7f60d70fecb762f93cc23973387`.
- `tools/tap.cjs` checks that every visible link is the thing under the finger; `v/tmp/land12.cjs` that every section link lands on a lit scene.
- Still rendering: the iPhone guide's `morning` scene (`v/tmp/after.sh`), then the Purim date patch (`v/tmp/dfix.sh`).
- Scores so far: A 8.5, B 8.3, C 8.5, D 8.3, E 8.1, F 8.3, G 8.6, H 8.3, I 8.2 (release 11). No 10 yet.

# Before (24 Dec 2026, 01:00 UTC): release 11

- Release 11 (`?v=93`): true in-between pictures (`.flow` beside every `.roll`), scenes that hand over to each other, full-width pictures on phones, an ending in full light, picture tiles for the guides. Rollback: release 10a, main `c769a19c08fdb35018dea048f0560e9b2fe429e3`.
- Movement files: `tools/flow.py <scene-size>` measures, `tools/flowpack.py` thins and packs. Inside a phone the movement comes from the render's own corners (`tools/flowthin.py`, `places`).
- Rendering, all resumable: `b3d/nights.py` (Chanukah guide), `b3d/lean5.py` (iPhone guide, queue `v/tmp/after.sh`), `dfix/` (the 14 Adar II letters with a smaller mark, queue `v/tmp/dfix.sh`). The guides switch to their scenes by themselves once `assets/roll/nights-*.roll` and `morning-*.roll` exist and the pages are rebuilt.
- To release: `v/tmp/full11.sh`, `v/tmp/m12.sh`, `tools/stall.cjs`, then `v/tmp/ship.sh "<title>" <body file>` and `v/tmp/files8.py`.
- Blind reviewer H gave release 10a 8.3. The next one (I) judges from `critic-i/`.

# Before (23 Dec 2026, 23:05 UTC), release 10a was live

- Live: release 10a, main `c769a19c08fdb35018dea048f0560e9b2fe429e3`, `?v=92`, pull requests 12 and 13. Rollback: `98fdbf3fd1e5d58c99886a04d8ce939c278e4d54` (release 9, `?v=90`).
- All 823 pictures from the owner's graphics card are in use; nothing waits to render.
- Blind reviewer H is judging the live build from `critic-h/`. Next: fix its top three, then two independent 10/10 on one build.
- To release: gates `v/tmp/g10.sh` and `v/tmp/move10.sh`, look at `v/tmp/hand.cjs W H` (hand-over between scenes), then `v/tmp/ship.sh "<title>" <body file>`.

## Release 33 (v120), 25 December 2026

- Goes back to `58df2aa3b4f3b5ab606870c0fa91483faab48ec7` (v119).
- The daylight Watch film is complete: 122 pictures, all from the CPU; masters in `_source/dayw/`.
- New gates to run before every release: `tools/loadall.cjs <base>` (no page moves while it loads, 14 pages, three sizes), `tools/between.cjs <page>` (a resize between scroll.js and film.js), `tools/gate2.cjs` (layout shift over the lower part of the homepage), `tools/tomet.cjs` (each volume leaves the shelf and goes back to it, at any speed), `realc.cjs` (words on the sunlit stone against what is drawn).
- Guides with an opening scene carry `FIRST` (lib.py), one line of script that decides before the first paint whether the scene holds its place, by the same measure as `one.fit` in scroll.js: change both together.
- Next: blind review X in `critic-x/`, then the A/B against v111 in `ab/` (`mk.sh`, `rec.sh`, `look.py`, `pack.py`).

## Release 8 is live (23 Dec 2026, 20:05 UTC)

- Live: release 8, main `8ffdced8242b731553334981b088752002cb1efb`, `?v=88`, pull request 10. Rollback: `2d74fbb3ddb05f03094c08ac2ea4f7e94fdab3eb` (release 7). All 308 live files match; all seven films play live at 1280, 390 and 320.
- The deploy run failed twice with "No artifacts named" (GitHub's index lags the upload); the third run of the same workflow worked. If it keeps happening, a short wait before `deploy-pages` would settle it.
- All rented renders are fetched and checked (`S/gpu/dates/salvage/unpacked/full`, `S/gpu/run/r8/kedusha`); both rentals can end. The frames are only in the scratchpad, too large for the branch.
- Next: blind creative director G judges the live build from `critic-g/`.

# Resume here

Work in progress on the Daven website redesign. Branch `claude/tender-cannon-8tlfxx`. Nothing here is live, and it must not go to `main` until both release gates below pass. This folder (`_source/`) is for work only: **delete it before the release pull request is merged**, because GitHub Pages serves everything on `main`.

## Release 6 is live (23 Dec 2026, 16:18 UTC)

Main `19870d010c46fc879f478a9dfd25f652c0d1cfab`, `?v=86`, pull request 8. Rollback: `48ebd23e85db760651eec8a6d1d8dce41bb3421e` (release 5, v85). The first deploy run failed because GitHub could not find the package it had just stored; a fresh run of the same workflow (`pages.yml` dispatch on main) worked. Next: blind creative director F judges the live site from `critic-f/`; Kedusha becomes release 7.

`tools/motion.cjs` recordings lose 267 ms whenever a scene's layers change; that is the recorder, not the page. Use `tools/screen.cjs` (a real window on a virtual display, filmed from outside) for anything a person or a reviewer will watch.

New Kedusha: `tools/kkeys.sh` renders about 100 real key views on the processor into `kedusha/` (`tools/kkeys.json`, coarse half first, resumable). `tools/ibr.py` rebuilds every frame between them from the exact camera, relief and phone (needs `v/tmp/kcam-*.npz`, made by `tools/kcam.py`). Port needs all its keys, because the lamp moves fast there.
Rented card: `gpu-kedusha/worker.sh`, pinned at `fb19aaa19d9851157fd345bec4b9e08ead8371e0`, sends archives to qurl.sh. The owner starts it and pastes the INDEX line. `get.sh` fetches; compare with `ref` and `floor`; then `signal` line 1 `go <run>`, line 2 the frames already in `kedusha/`; stop the processor queue then. `done <run>` when every archive is here. Do not merge or reset this branch while a worker is waiting: it reads `signal` from it.

## Release 5 is live (23 Dec 2026, 14:01 UTC)

Main `48ebd23e85db760651eec8a6d1d8dce41bb3421e`, `?v=85`: release 4 with the zmanim window without its upright. Rollback: `af6a8845db9214b6d6a0ce57ab482452caefda1f` (release 4, v84). Nothing is waiting to render. Next: a new blind creative director (E) judges the live site from `critic-e/`, then its top three points together. `tools/film.cjs` runs in three parts with `PART=1|2|3`.

## Release 4, how it was made

**11:10 UTC, 23 December: the finished half of release 4 is live** (main `98d2ca6b5fd7098fd802f4ffa7522b2fa9074db3`, pull request 5, `?v=83`). Rollback: `9b3cf9fcd470f2fc8e3f64d84cfa7c03569800d7` (release 3). It has the new year film, shelf, numerals, guide pictures and the stalled-film fix; Kedusha, the last scene and the window are as in release 3 (built by `tools/interim.py`, which swaps those parts back in). The files in this branch are the full release 4 and are NOT deployable until the `dawn-*` and new `gold-*` films exist. The next release must be `?v=84`. `tools/stall.cjs` tests a first film that stops arriving. **12:00 UTC:** the opening film and its stills are rebuilt from the plain arch and are clean; pages are at `?v=84`. Waiting for `dawn/` and `gold5/`.

**Change of plan, 23 December, 08:00 UTC:** the window's one upright crossed its rails and threw a cross-shaped shadow on the hero wall, the Siddur and Tehillim covers, the envelope and three more walls. The window now has two rails and no upright (`room.py` gobo, `window.py`, `dawn.py`). Everything lit through it is rendered again by `tools/q8.sh` (skips what exists; order: num3, five stills, hero light `sun/`, shelf `track4/`, dawn, gold5, window `win/` with markers in `state/xw/`). Then: `cine.py friday shelf dawn gold watch window`, `assets2.py night stills num tiles`, and the shelf stills. The year film is finished and in the page. Never render crossed bars again; look for crosses in every new picture.

**09:50 UTC, graphics card question.** The owner asked for a benchmark on a rented RTX 4090. `_source/gpu-bench/` is the portable bundle (built by `tools/mkbundle.py`; its README has the commands). On this processor the bundle repeats finished frames pixel for pixel. The queue is not to be stopped for it: it skips frames that appear in their folders. Give a scene over whole, never split one film between machines. Skies for dawn and the window are not in the bundle (add with `mkbundle.py <folder> [0,..,36]`, about 130 MB). Nothing is rented by us. Accept frames from a card only if `compare.py` puts them within the difference between two seeds on the processor and the eye agrees.

**09:35 UTC, same day.** Two rails without an upright are still not enough where something stands upright in the light: the candle's own shadow crossed the rail in the opening scene (about 3 s, desktop), and so did a few letters (vav, zayin). The opening scene (`day.py`, `dayhi.py`, `sun4.py`) and the numerals (`num3.py`) now have no bars at all, only the arch. Guide pictures (contact, share, lean, teh, privacy) were checked and keep their two rails. The queue is now `tools/q9.sh` (run from the scratchpad as `v/tmp/q9.sh`); it skips what exists. After it: `cine.py friday shelf dawn gold watch window`, `assets2.py night`, `num`, `tiles tehillim zmanim`, then a new `og.png`.

New scenes: the year (`b3d/days5.py`, frames in `days5/`), Kedusha with both wordings on one cover (`b3d/slate5.py`, `gold5/`, lettering by `tools/letters5.cjs`), daybreak at the end of the page (`b3d/dawn.py`, `dawn/`, needs the skies in `win/sky-*.npy` from `window.py`'s sky step), Tehillim numerals on the wall (`b3d/num3.py`, `num3/`).
Queue: `v/tmp/q6.sh` renders the year, then starts `v/tmp/q7.sh` for the rest; both skip what exists. Markers: `state/{days5,num3,dawn,gold5}.done`.
Then: `tools/cine.py days gold dawn watch`, `tools/assets2.py num`, `tools/assets2.py tiles tehillim`; put the printed glass corners into GD/GP in `build/home.py`; run `build/home.py` and `build/pages.py`; full checks; release as v83.
Capture for the daybreak screen: `mz-c`, Sunday 17 January 2027, 6:58 AM, New York (`tools/motzei-shots.cjs`).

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

## Release 3, in progress (22 December 2026)

Live now: release 2, `main` at `1189d78cbd9d09e7df635a511ae595b82b21b3b9`, which is also the rollback point. The owner wants every tested, better version deployed; the two 10/10 reviews are only for calling the work final. Any score above 9.5 triggers a fresh whole-site evaluation first. Keep the unique artifact name in `.github/workflows/pages.yml`.

Rebuilt because of review C (8.5): the shelf (`b3d/track3.py`, 40 frames), the watch (`b3d/turn3.py`, 28), Kedusha (`b3d/slate3.py`, 36: two wordings, two shapes, nine light positions) and the day scenes (`b3d/still.py day-purim|day-av|day-chan`). The page code in `film.css`, `film.js` and `build/home.py` already expects them. Missing frames can be rendered one by one:

```bash
bl/bin/python b3d/track3.py 26 75 4 40 5,7          # frames 0 and 39: 56 125
bl/bin/python b3d/turn3.py 28 75 4 28 3,4           # frame 27: 60 125
bl/bin/python b3d/slate3.py ash desk 28 75 4 9 4,0  # port: 24 80
bl/bin/python tools/films.py shelf watch gold window && bl/bin/python tools/assets2.py stills
```

Then: look at every scene on desktop, tall phone, short phone, landscape and enlarged text; run `v/tmp/suite.sh`'s checks (`tools/*.cjs`); pull request without `_source/`; deploy; live check; new phone screenshots; new blind review.

## Release gates, both on the same final build

1. A creative director who has not seen earlier rounds reviews real desktop and phone renders. Anything under a genuine 10/10 goes back for substantial revision and another review.
2. Then a second, new reviewer gets only the brand brief, that build's desktop and phone screenshots and the user journey. No scores, no feedback, no opinions. It must also give a genuine 10/10. Any change restarts both gates.
3. Function, accessibility and speed checks pass on that build.

Only then: pull request, merge, live check, and roll back if anything serious breaks. The builder never scores the work and never coaches a reviewer. Verdicts go in `REVIEW-LOG.md`.

**State, 22 December 2026:** the first blind reviewer rejected build `4d84546` with 8.5 (see `REVIEW-LOG.md`). A substantial revision is in progress: new staged scenes (`b3d/things.py`, `b3d/still.py`), gilt numbers in a room (`num2.py`), a new skyline (`sky2.py`), a repaired watch strap, live flames, a wide Kedusha line. `render.py` holds the queue; `tools/assets2.py` encodes the new scenes (`flame glass film night stills sky num watch leather tiles`). The page code is being rebuilt to use them.

## Done

- All three design changes of 22 December, on every page. Phone screenshots of this build sent to the owner.
- Every render except the two sharper hero sets (`hi-desk`, `hi-port`). Until those exist, the `*-fine.avif` files are copies of the normal ones, and the site works with them.
- Checks passing on this build: `qa` (0 problems), `use` (124 actions), `land` (345 landings), `a11y`, `taps`, `hero` (autoplay, pause, times, keyboard, reduced motion, no JavaScript, 5 sizes), `big` (200% text), `luach-test`, `ink` on every page. First load 412 KB on a phone, 707 KB on a desktop.

## Left

- `hi-desk` and `hi-port`, then `tools/assets.py fine`, rebuild, look at the hero on a sharp screen.
- Both release gates, revising between reviews. Rerun every check on the final build.
- At release: copy `REVIEW-LOG.md` and `SCREENSHOTS.md` to `docs/`, delete `_source/`, open the pull request, merge, check the live site and links, take live phone screenshots.

## Cannot be checked here

Safari, a physical iPhone, a screen reader, and real delivery of the contact form.

## Pictures of this state

`shots/`: `phone-hero`, `desktop-hero`, `desktop-free`, `desktop-premium`. Masters of the 3D scenes: `masters/`. App screens as captured: `screens/`. Provenance: `SCREENSHOTS.md`.

## Release rule, 22 December 2026, 18:40 Israel

Each coherent, better candidate that passes the functional, accessibility and performance checks is deployed to davenapp.com as an interim version, by pull request into `main`, without `_source/`. Two independent 10/10 reviews of the same build are still needed before the work is called final. Rollback point before the first interim release: `8c3cb7249af45e9ae87c2313658d5625583e8e5f`.

Scenes marked done with `70` in their `state` file are at 70% size. Render them again at 100 when there is time: in `render.py` change `26 70 4` to `26 100 4` and `32 70 4` to `32 100 4`, and delete their markers.

## Releases

- **Interim 1**, 22 December 2026, 19:27 Israel. PR #2, `main` at `aded654e83226adcdc37e6aa19805588fea0bcd6`, version 71. 332 live files identical to the merge, 0 problems on 13 pages. Rollback: revert that commit to return to `8c3cb7249af45e9ae87c2313658d5625583e8e5f`.
- If a deploy fails with "Found 0 artifacts", start a fresh run of `pages.yml` (workflow_dispatch). A re-run of the failed job fails again because it then sees two artifacts.
- After a merge the branch restarts from `main` and `_source/` is put back with `snapshot.sh`.


## Release 2 (22 Dec 2026)

- Live: main `1189d78cbd9d09e7df635a511ae595b82b21b3b9` (PR 3), all 431 files matched davenapp.com. The first deploy run failed on GitHub's side (artifact not yet listed); a fresh `workflow_dispatch` run succeeded. The unique artifact names in pages.yml stay.
- Roll back to `e4426d0` (v71 content, with the workflow fix).
- 28 to 29 of the 74 zmanim window frames in this release are blends of their neighbours. When `win/{desk,port}-NN.png` for odd NN exist: delete the odd `assets/film/window-*/NN.avif`, run `tools/films.py window`.

## Owner rule added after release 2

When an independent reviewer scores an exact candidate above 9.5, that is not near completion. Start a fresh, exhaustive whole-site evaluation on Opus 5.6 at Extra High effort (confirm the model and effort actually used; if not available, name the highest that is). It judges the $50k wow factor on the real desktop and mobile experience: motion, 3D, originality, cohesion, hierarchy, conversion, app screens, small details, large text. Fix the highest-impact issues. The two blind 10/10 gates on one exact candidate still decide completion. Tested interim candidates are deployed as they are ready.


## Release 3b: real films instead of picture sequences (owner feedback, 22 Dec: "it's just flicking through 2 images")

Diagnosis: 44 pictures over 15.5 s, dissolved; days were two stills behind a wipe; pictures decoded in software, 64-198 ms apart on a throttled 320 px phone.
Now: `tools/cine.py` turns dense renders into 30 fps films (`assets/film/<name>-<desk|port>.{mp4,webm}`), `film.js` `cine()` fetches each whole, then plays it over its still.
Queue `v/tmp/q5.sh` (skips finished files): `turn4` 82 (watch), `days4` 3x78 (one long table, `b3d/days4.py`), `sun` 106 x desk/port (`b3d/sun4.py`), `track4` 118 (shelf), `gold4` 25 x 4 (`b3d/slate4.py`). Then `bl/bin/python tools/cine.py watch days friday shelf gold window`; put the printed glass corners in `build/home.py` GD/GP.
Motion evidence: `tools/motion.cjs` (real-time recording and frame gaps), `tools/strip.py`.

All films done and encoded (friday and gold a second time, at about half the weight). `film.js` takes the smaller `.webm` only where `mediaCapabilities` says the device decodes it power-efficiently, else `.mp4`. Retired pictures (`assets/day`, `assets/art/day-{av,chan,purim}-*`, `assets/film/day-{av,chan}-*`) are gone. Next: release 3 from this build (rollback `1189d78`), then a new blind creative director who watches the recordings.

## Release 3 (23 Dec 2026)

- Live: main `9b3cf9fcd470f2fc8e3f64d84cfa7c03569800d7` (PR 4), all 301 files matched davenapp.com, films play on the live site at 30 a second with no waits over 100 ms. Roll back to `1189d78cbd9d09e7df635a511ae595b82b21b3b9`.
- Next: blind creative director D (`critic-d/`), who has to watch the recordings.
