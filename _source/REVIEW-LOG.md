# Design review log

An independent creative director reviewed each build from its own renders and running pages, and scored it from 1 to 10. The person building the site never scored it. Anything under 10 was sent back.

| Round | Score | Verdict | Main reasons | What changed next |
|---|---|---|---|---|
| Concepts | – | Direction chosen | Several routes compared. The date page won: it shows what the app does before you install it | Built around the date page, the two Fridays and the sun |
| 1 | 7.5 | Rejected | Date page ended Shabbos at sunset; Morid HaTal shown outside Israel; no Omer; collapsed word spaces; clipped labels on the zmanim guide; English screen on the Hebrew page; weak Watch section | Calendar rules corrected and tested on 38 dates and places; type fixed; real Watch captures; new layouts for the Hebrew, Chanukah, FAQ and policy pages |
| 2 | 8.6 | Rejected | Zmanim section broke between 861 and 1180 px and at 200% text; prices wrapped; the Fridays table said the Amidah was unchanged; crowded day 30; Free and Premium flat; iPhone guide weakest | Sections sized by their own width; Amidah row added; page turn, dark Shabbos page, large Watch face, larger free list and phone Kedusha; iPhone guide rebuilt |
| 3 | 9.1 | Rejected | On phones, tapping "Tomorrow" twice led back to today; a large hole beside the Fridays table on tablets; two prayers ran together at 200% text; soft Watch captures; stray single words on phones; date page caption wrong on Shabbos | Back and forward can no longer move; sections recomposed for tablets; lists balanced; Watch captures shown at a sharper size; captions follow the page being shown; Watch and Chanukah guides tidied |
| 4 | 9.4 | Rejected | "Back to today" printed over the heading on narrow phones and at larger text; screenshot started too low beside the Fridays table on tablets; empty corner in the homepage Watch section | Control bar rebuilt to follow text size and tested in 550 combinations; screenshot level with the table; Watch section recomposed; Chanukah screenshot stays in view |
| 5 | 9.7 | Rejected | Homepage Watch section squeezed its text between 561 and 679px; "Al HaNissim" split over two lines on large iPhones | Watch section stacks at those widths; the name stays together; every page swept at 12px steps from 320 to 1500, which also led to stacking the Watch install steps below 1020px |
| 6 | 9.7 | Rejected | "Rosh Chodesh" control past the margin at 357 to 372px; a time touching the curve on the zmanim guide on tablets; table type shrinking as the screen widened; two dates split over lines | All four fixed; new automatic checks for margins, split dates, type size and the distance from every label to the curve |
| 7 | 9.9 | Rejected | Two lists on the Support page started at slightly different places on wide screens | Lists share one edge; curve ends brought onto the margin on very wide screens; new check for edges that nearly line up |
| 8 | 9.9 | Rejected | On phones "Message sent" could appear off screen after sending the contact form; dragging the sun to the end widened the page by up to 4px on narrow phones | Both fixed. A new test of 158 actions at 9 screen sizes also led to clearer form errors, a plain offline message, a steady "Show fewer" button, a visible copy result and correct focus after closing the menu |
| 9 | 9.9 | Rejected | On a first visit, a link straight to a homepage section could land too far down, with the heading cut off | Gliding now starts only after the first click; 1,455 test landings across every section link had no faults |
| 10 | 9.9 | Rejected | A Tehillim tab left open overnight still showed the day before | Dates refresh when a tab is reopened and at sunset; 100 comparisons against fresh page loads |
| Owner | – | **Direction rejected** | The bare gold sun line with dots on the zmanim guide; no wow factor; not agency quality. A separate assessment put the wow standard at 5.5 out of 10: an outsized date and ivory newspaper look instead of a product reveal, long beige text blocks, loose Watch strips | Whole visual direction retired. "Time, illuminated" started from zero: a modelled room, phone, watch and candlesticks, lit by a real sun path |

## Review AO, live v139 (main dad3b82), 28 December 2026: 8.4

Independent, no earlier scores given. Wow 8.8, 3D 8.7, motion and handovers 8.3, scroll control 8.5, information 7.7, clarity and conversion 8.4, phone 8.7, small phone 7.8, typography 7.9, faithfulness 9.3, accessibility 8.3. "The first half is about a 9. The second half brings it down."

Holds it back most: (1) the shelf (desktop film 82-105 s): one headline while four books turn, printed pages and not the app, words blink at 82.0 s, the green cover jumps colour in single frames (82.5-82.9 s, phone 42.4-42.7 s), then machzor, shelf, phone, Kol Nidrei and Selichos in one swipe (96.7-97.3 s); do: two page turns, each book becomes its app screen, the machzor its own step. (2) Craft drops after the shelf: dark app in a dark room, words touch the candle's glass at 1280 and 1440 (109-112 s), prices in small serif on mottled stone, small phone almost all text there. (3) Uneven pace: hero four swipes with only a small caption changing; Tzeis passes in one swipe; Purim to Tisha B'Av and to Rosh Chodesh are 2-3 pictures. Thin social proof.
Smaller: after a jump to the top and a click on Guides the siddur's words stayed over the Guides (2 of 3 scripted runs); an empty dark page 0.5-0.7 s after a menu click; y 11,600 rests on Alos or Tzeis by direction; phone Kedusha rests half and half; the white page ends in a hard edge (phone 45 s); the plain home screen shows under Tisha B'Av's words on the small phone; 844x390 Kedusha shows only the tops of the letters; a dark smudge behind the QR label; Watch in summer times; focus on "See today's zmanim" while it cannot be seen (y 7,834); personal mailbox on the contact page.
Not to be lost: letter into windows; through the phone to the compass; ledge to shelf; Purim's light; exact Jewish detail; the hero; native scrolling; honest labels; Today; yahrzeit calculator; dawn; reduced motion; guides.

## Review AN, live v138 (main fbf9c5f), 28 December 2026: 8.7

Independent, no earlier scores given. Wow 9.0, 3D 8.6, motion and handovers 8.5, scroll control 8.3, information 8.3, clarity and conversion 8.7, phone 8.8, small phone 8.0, typography 8.8, faithfulness 9.1, accessibility 8.6.

Holds it back most: (1) the best beats pass too fast while quiet ones hold: Al HaNissim on the phone (11.2-11.6 s), the Watch countdown (phone 39 s), Shema to Tehillim (desktop 86.9 s), while the closed siddur creeps for 800 px; (2) the siddur opening is the least smooth passage (desktop 83.5-84.6 s, phone 41.6-42.2 s); (3) one position rests on different pictures by direction (1280x800: 2600, 24500, 28800; 9900 finishes by itself).
Smaller: "Adonoy" in English letters cut by the edge as the Kedusha phone slides away (desktop 42.5-42.9 s, phone 19.3 s), thin seams on that screen; "The daily siddur is free" flickers (desktop 81.0-81.5 s); machzor rests cropped (97.6 s); "Nusach Ashkenaz" small; yahrzeit scene dark, no marked yahrzeit to be seen; phone zmanim small before the near picture; 320x427 plain; long; social proof thin.
Not to be lost: first screen; resh into windows; light sweep; shelf; compass; quiet accuracy; live today list and yahrzeit calculator; free/Premium table; reduced motion stills.

## AJ, blind, on live v134 (27 December 2026, evening UTC): 8.2 overall

Wow 8.6, 3D 8.5, motion 7.9, control of the scroll 8.2, information 7.9, clarity and conversion 8.6, phone 8.5, small phone 7.3, type 8.3, faithfulness 9.0. Evidence: `critic-aj/own/`.

1. **Never a blank phone and never two scenes over each other.** The "empty paper" between two prayer pages (v134) reads as a fault; a flick back up shows two Kedushas; the phone of the opening goes black at candle lighting.
2. **The middle as one continuous shot:** zmanim, compass, today, Watch, siddur. The phone stays lit and the compass rises out of its glass; the Watch's ledge leads to the siddur in the same light; the new headline only after the old one has gone.
3. **The second half with fewer, brighter, larger moments:** a page of the siddur that people know, the Tehillim open, the Premium shelf with two or three stops and a phone as large as the English one, the names and the yahrzeit tool as one candle scene, one scene by daylight.

Also: the same place shows different pictures by direction in the opening; small phones: the change of the Kedusha outside the window; the still page shows Alos beside a phone at Shkiah, and lists pressed into a third of the width; words small on laptops; "Choose another day" should offer days to tap; 18 ratings, not 16. Not to be lost: the one day of the opening, the blade of sun, Al HaNissim unfolding, the light over the gold Kedusha, the compass going gold, the Watch turning with its words, the live Hebrew date, the yahrzeit tool, the plain table, native scrolling.

## AI, blind, on live v132 (27 December 2026, 12:37 to 12:55 UTC): 8.2 overall

Wow 8.8, 3D 8.7, motion and handovers 7.8, control 8.5, information 7.6, clarity and conversion 8.0, phone 8.4, small phone 7.4, type and copy 8.2, faithfulness 8.4.

Three highest: (1) Watch to siddur (desktop 98.4 to 101 s) judders, nearly every second picture repeats; join it as the resh is joined. (2) The second half tells free and Premium twice: two spreads of the book instead of four, a shorter shelf, prices beside it (42 screens, 168 s of ordinary swiping). (3) "The day changes": Home flashes between prayers; on the phone Kinnos, Home, Kinnos again; the screen dims with a Name on it.

Also, certain: flame behind the yahrzeit words on phones; the left half empty between the two books (desktop 117 s); "You are facing the Western Wall" and "Today is" in one column; small phone: caption stays at Alos in full day, and live 8:53 beside 5:49; black glass between screens looks like a fault (43.8, 51.2 s); gold Kedusha words partly behind the phone (phone 17.5 to 18.5 s). Taste: zmanim to compass nearly all dark; Ashkenaz Kedusha two swipes of slow drift; the machzor joins the shelf too quickly; summer date on the Watch; calculator dark and quiet; the free scene made it think all opinions are free.

Checked afterwards: the judder of point 1 is the recorder's. Filmed at a sixth of the speed instead of a third, the same stretch moves in every picture (`hand.cjs` with FROM, N, SLOW=6), and the browser's own trace counts 55 to 60 pictures a second there. The score stands as given.

Not to be lost: the day passing into Shabbos; the resh into windows; the compass and its line; the working date tools; Premium labels beside each feature; exact way back, native scroll, stillness.

## AH, blind, on live v131 (27 December 2026, 10:17 to 10:30 UTC): 8.0 overall

New reviewer, not told version, changes or earlier scores; true scroll recordings of davenapp.com (laptop 1280x800, phone 390x844, small phone 320x427), then own tests in Chromium. Not verified: real iPhone, Safari, touch momentum, the lower half of the phone page live, reduced motion.

| wow | 3D | motion | control | information | clarity, conversion | phone | small phone | type | faithfulness | **overall** |
|---|---|---|---|---|---|---|---|---|---|---|
| 8.4 | 8.5 | 7.3 | 8.6 | 7.1 | 8.5 | 7.8 | 7.0 | 8.0 | 7.9 | **8.0** |

What would raise it most: (1) handovers: one headline and one prayer text at a time (phone 17.50, desktop 45.5: two headlines over each other at Chanukah to Kedusha; the text on the phone wiped while it is seen; the enlarged Amidah cut at the word before the Name's place, desktop 35.1, phone 15.1); (2) the words of the zmanim and the phone from one step (Sunrise and Mincha on the phone while the words say Alos and Latest Shema; the gold date letters show another day before today's are ready); (3) the second half shorter and livelier (2.5 s with no words between the siddur and Premium; Kol Nidrei nearly still; six opinions only a line in a list; the yahrzeit tool plain).
Must not be lost: the candles and Shabbos closing the app; the page making room for Al HaNissim; light into Purim; the gold letter into windows; the compass turning gold; the siddur opening the right way with pages without the Name; native scrolling.
What was wrong with v131 itself: the five stops of the zmanim left the phone going past two pages without words; the words between siddur and Premium were taken away too early.

## AG, blind, on live v130 (27 December 2026, 02:10 to 03:00 UTC): 8.4 overall

New reviewer, not told version, changes or earlier scores; true scroll recordings of davenapp.com (laptop 1280x800, phone 390x844, small phone 320x427), then own tests in Chromium. Not verified: real iPhone, Safari, touch momentum, inner pages' motion, reduced motion.

| wow, craft | 3D | motion | control | information | clarity, conversion | phone | small phone | type, copy | faithfulness | **overall** |
|---|---|---|---|---|---|---|---|---|---|---|
| 9.0 | 8.5 | 8.0 | 8.2 | 7.7 | 8.7 | 8.8 | 7.2 | 8.5 | 9.2 | **8.4** |

1. The siddur's fall and opening tear between the pictures (desktop 191.8 to 192.2 s, phone 47.8 to 48.5): real in-between pictures, no warp of what moves far; hold back the white glare on the cover (191.0, scroll 20330 to 20370); page turns double (205.5, 320.5). The machzor is a leather spine on flat brown card with a grey slab for pages: one modelled book. Siddur to shelf three times as long, first text gone before the second comes (207.0).
2. Desktop middle a quarter shorter, every stop something new: Purim whole; Tisha B'Av and Chanukah open on what differs (Nachem, Hallel, Yaaleh V'yavo), not on the same home card; zmanim four or five stops instead of seven; six opinions side by side; every opening of the siddur labelled in the picture.
3. Small phone: each scene changes while its picture is between header and foot (Kedusha's gold letters, 18 to 20 s); the siddur under its own heading, Premium with its own shelf.

Smaller: hard flick Shabbos to Purim shows a straight cut (398.37); going up, zmanim and Kedusha stand without words (scroll 10520 to 10340); grey bead behind the compass paragraph going up (486); Premium to yahrzeit half empty (234 to 240); phone black between Mincha and Shabbos (22.5); compass, date, Watch crowded (151 to 158); captions small and dim at 1280; Watch in summer beside Teves; prices in the compass before what is free; the yahrzeit form a bare field before the pricing; Alos 5:50 and 5:49 on the small phone.

Must not be lost: Friday opening, Al HaNissim making room, resh into windows, table into leather, compass gold, legible real screens, Watch with its sentence, quiet copy and free and Premium table, native scrolling, one palette and one light.

## AF, blind, on live v129 (26 December 2026, 17:10 UTC): 8.6 overall

New reviewer, not told version or earlier scores; true scroll recordings of davenapp.com (laptop 1280x800, phone 390x844, small phone 320x427), then own tests in Chromium. Not verified: real iPhone, Watch, Safari, trackpad; phone touch at three places only.

| wow, craft | 3D | motion | control | information | clarity, conversion | phone | small phone | type, copy | faithfulness | **overall** |
|---|---|---|---|---|---|---|---|---|---|---|
| 9.0 | 8.9 | 8.8 | 8.4 | 7.6 | 8.5 | 8.8 | 7.9 | 8.4 | 9.2 | **8.6** |

1. Laptop: a third less travel between Purim and the end of zmanim (film 40 to 158 s), or something new in it: Tachanun that is not there, Kinnos, Aneinu, Nachem one by one, Hallel, Yaaleh V'yavo, Musaf as three arrivals; Kedusha's tilt half as long and the letter, gold and windows longer; no zman stop where only the hour changes. Longest still stretches: 82.7 to 88.8, 147.2 to 152.7, 67.7 to 73.1, Kedusha 98 to 113.7.
2. Premium's second half with its own objects: the daf opened and readable, a yahrzeit candle beside its Hebrew date, the names in the Mi Sheberach; Selichos and Kinnos open too; the benefits are listed twice.
3. Handovers: zmanim to compass goes through empty navy (158.2 to 159.6; phone 30.4); compass, date, Watch stacked (187 to 197); siddur to shelf leaves half the screen empty (239 to 240); phone: the phone stands on the gold words of Kedusha with a dark void above (18.07 to 19.3), headings doubled 17.93 to 18.13.

Smaller: secondary text small on desktop; white zmanim copy over the pink sky; the compass price leaves out the yearly plan; the same home screen six times; "Kinnos" free and Premium; Watch in summer (sunset 8:06) beside a phone in December; the date note repeats; free siddur: Haggadah and parsha never shown, right page blank on the phone; small phone: the book never opens. For the owner and their rav: the Name on turning leaves and under the closing cover (the new siddur scene has no Name on its pages).

Must not be lost: the Friday opening, "knows what today is", light into Purim, table into Kedusha, letter to windows, opinions named, compass gold, siddur opening the right way, machzor off the shelf, free and Premium table, dawn into Modeh Ani, native scrolling, restraint on the phone.

## Blind review BA, 30 December 2026, 22:00 UTC: candidate v153 as it stood at commit 956e99b and the one after (preview 8853), laptop, Android and iPhone apart: **8.5**

Visual wow 9.0, 3D craft 9.0, motion and handovers 8.6, scroll control 8.3, information per screen 8.3, clarity and conversion 8.7, Android 8.7, **iPhone moving page 7.8, iPhone still page 6.9**, small phone 7.9, typography and layout 8.4, faithfulness 9.2, accessibility 8.5. The reviewer had the films, the page and a brief without versions or scores; Chromium and Playwright's WebKit only, no real iPhone.

1. iPhone visitors get the weakest version. Still page: one morning hero, one Purim picture for three holidays, no Shabbos, one Watch screen, no bar that stays. Moving page: the flames of the hero never seen under the App Store row (2.5-3.75 s), dark gaps between chapters, no beam, no resh, no walk into the phone.
2. The last third stops being cinema: calculator, prices, questions, guides; "Premium benefits" twice with much the same list; a candle after a candle.
3. Pace and resting places: resh to gold to windows over in 0.75 s, Alos holds 2.5 s, Ashkenaz 2 s; compass on Android turns to gold in half a second; swipes end between states (two app screens side by side; Watch and Today; the machzor half closed); the same place settled on different pictures going down and coming back at 4 of 12 stops (1280x800: 3,500, 4,500, 15,000, 17,000).

Smaller: Watch heading cream on tan, 3.4-3.8:1, and its colour flips word by word; cholim words over a candle and a sliver of phone (laptop 94-95.5); "The daily siddur is free" unchanged through three books; "the Western Wall" on the gold glass hardly legible; Kedusha comes through a nearly black screen on Android (17-17.5), another near 54.0; menorah partly behind the phone; the heading jumps about 8 px in the first quarter of a second on Android; hairlines at the seams of the iPhone film (10.0, 48.5); small phone: words and scene apart (40-56), empty band under the Watch, a caption touches the phone. Missed after one viewing: that every text names its source.

Not to be lost: the hero's day going into Shabbos; the beam into Purim; Al HaNissim opening its place; gold Kedusha; resh to windows; walking into the phone; the compass going gold; the Watch turning with its list; the machzor going to its shelf; "Today is"; exact words about free and Premium.

# Blind reviewer W, live v119 (release 32), 25 December 2026: 8.4

Fresh context, no earlier scores. Dynamic wow 8.6; originality 8.7; motion 8.7; information per screen 7.9; clarity and conversion 8.5; typography 8.4; mobile 8.5; small phone and large text 7.8; Orthodox fit 9.3; subpages 8.3.

1. **The free siddur has the weakest scene, and Premium has the longest.** Desktop 9,780-11,000, phone 8,080-8,560: two closed books stand almost still while words pass, a shadow bar crosses the title Tehillim, no app screen. Premium 4.4 screens; out, open, close, back repeats; the last 800 px (12,180-13,000) frozen while prices pass; on fast passes the lit line and the page on the phone disagree. Wanted: the green siddur opens under the scroll and its pages become Shacharis, Mincha, Maariv, Tehillim, the Haggadah and the megillos; Premium half as long, one sweep; prices in one calm still screen.
2. **The page loses its nerve after the compass.** Desktop 8,190-14,560: Today, Watch, free books, shelf, questions and guides share one brown and amber light. Also 1,080-1,180 near black with only a phone, 3,020-3,480 a phone alone in empty brown and green, no words. Wanted: one place and one day; light and scale change at least twice (one bright daytime scene, one very close, one very wide); the compass gold becomes the date letters, the date the watch face; one thing for the visitor to do.
3. **The illusion breaks when people do not scroll neatly.** Reload lands elsewhere (desktop 3,900 -> 9,526, 5,200 -> 3,310, 6,500 -> 3,260; phone 3,900 -> 2,448, 4,300 -> 2,848, 4,700 -> 1,797, 5,200 -> 2,297). After a jump to 3,600 at 1920x1080 the phone shows Chanukah's addition beside the megillah. Fast scrolling: "Tisha B'Av" beside the megillah (desktop recording 42.0-42.5). Menu to the compass opens on "You are facing" and turns back. Slow small phone: the day runs backwards at 5-6 s and the candles never light.

Smaller: desktop 2,850 home card and Al HaNissim printed over each other when stopped there; "Sefard, Edot Mizrach and Chabad" readable only briefly; 4,130-4,530 no words; same Shacharit card after each day; English shown free in Kedusha and the finale while the shelf lists it as Premium; zmanim text small and pale; compass message twice; date letters change while dark; Modeh Ani's English fades into the footer; thin proof; small dim fine print. Phone: "its place." alone; "the Western Wall" cropped on the compass; wordless 2,430-2,800 and 3,320-3,600. 320: no rating in the hero, holiday list after its picture, prices two and one. 200%: rating runs on to the candlestick, headline tight to the brand, narrow Premium column, dark subpage tops. Reduced motion: zmanim phone 4:32 PM beside Alos 5:49 AM. Subpages: same tilted zmanim phone on three; small setup screens; gap in "If you want more"; one FAQ answer open; Gmail; long tracking link in the share text; Hebrew page short.

Must not be lost: hero; headline; Al HaNissim in gold; Kedusha on leather and the dive into the city; the day outside the window; compass gold; "Today is" with its additions; the first book opening; the dawn; the Chanukah page; mezuzah and sealed letter; exact control; the tone.

## Reviewer V, blind, live v118 (25 December 2026): 8.4

Wow 8.7, originality 8.3, smoothness 8.0, information 8.4, clarity and conversion 8.8, type 8.6, mobile 8.5, small phone and large text 8.0, fit 9.0, guides 8.0. Al HaNissim opening its own space is named among what must not be lost.

- **A. Chanukah to Kedusha on desktop (1440x900, 3060 to 3300):** the phone stops reading as an object, a flat brown slab with a hard edge stands beside it, at 3300 it melts into an empty beige panel. The turning page crosses "Blessed are You, Adonoy". Wanted: the phone whole and lit, a passage without a Name in the sweep.
- **B. The second half is a brochure:** Today, watch, free siddur, Premium, prices: text left, brown object right, one amber register. Wanted: the shelf as second climax (each sefer opens towards you and becomes its page at reading size), one real move for the watch, one bright scene late.
- **C. Two ways through nothing:** Kedusha to zmanim goes through an empty gold field (4280 to 4320; 3460 to 3500 on a phone); hero to festivals through near-black (1080; 910). Wanted: the gold resolves into the lit windows; the flame carries over.
- Small: brand and Menu close to the headline at 200% text; the near phone's top smudged by the shade under the words (Purim, phone); "to your left" half lost at the foot of the compass (5460); the Wall too regular; inactive Premium lines look disabled; festival descriptions apart from the picture at 320x427; guides alike below the first screen; personal Gmail.

## Time, illuminated

New rule for release: a new creative director, told nothing about earlier rounds, must reach a genuine 10. Then a second reviewer, given only the brand brief, screenshots and user journey of that exact build, must independently reach 10 as well. Any change after that restarts both. Functional, accessibility and performance checks must also pass on the same build.

| Round | Reviewer | Score | Verdict | Main reasons | What changed next |
|---|---|---|---|---|---|
| 1 | Creative director A (new, no earlier context) | 8.5 | Rejected | Watch page strap does not join; screen edges step on the 3D phones; the hero ends on morning instead of the lit candles; inner pages thinner than the homepage; leather tile looks like mud; banding in the dark renders; menu lost over the light; plain App Store button; gold letters look like plastic; the zmanim sky is only a gradient; the same scenes reused too often | In progress: see commits after `d73df95` |
| 2 | Creative director B (new, no earlier context), on interim release 1, live | 8.3 | Rejected | (1) The zmanim skyline is a tier below the rest: boxy towers, murky day sky, towers cutting the numerals. (2) Hero cropped at 1920, moves like four slides, and the phone says "Good Shabbos" before both candles are lit. (3) After the hero it becomes still lifes: weak opening day, ghosted day change, one repeated layout for Watch, free and Premium. Smaller: old floating numerals, heading over a book title, prayer text sinking into a fade, Kedusha phrases dissolving through each other, flat candles on the eight nights, shofar unreadable, repeated caption, mezuzah under the menu | In progress |


### Release 2 (live, main 1189d78), new blind creative director: 8.5, not signed off

Desktop home 8.6, phone home 8.4, motion and 3D 8.4, guides 8.6. "The opening is award-level. The rest is a handsome run of vignettes that never tops it."

1. Shelf: the phone is the smallest, blurriest thing in the scene, its prayer page fades and slides off, the middle of the move is an empty table.
2. Kedusha: dim lettering that goes black between wordings, and nothing names the nusach.
3. After the opening the scenes become separate slides: soft-edged boxes, a ghost phone in the day change, a watch that turns and then does nothing.

Smaller: ד under the headline, Tisha B'Av letters too dark, block-model city, two different Plag times in neighbouring scenes, late first paint, phone prices too long, menu button wording.

### Owner on the live site (22 Dec 2026): rejected for motion

"None of the transitions are smooth; it's just flicking through 2 images and it's jarring."

Recorded in real time before changing anything (`tools/motion.cjs`), the cause was plain: 44 pictures spread over 15.5 seconds and dissolved into each other, day changes that were two stills behind a wipe, and pictures decoded in software. On a slowed 320 px phone the gap between pictures was 64 to 206 ms, with 46 to 149 long tasks.

Release 3 replaces every picture sequence with one real film each, 30 pictures a second:

- The year is one unbroken camera move along a long table: Purim, Tisha B'Av, Rosh Chodesh on Chanukah, and round again. 234 newly rendered pictures; the join measures 0.4 out of 255.
- The watch turn, the shelf, the hero's sunlight and the gold lettering are rendered three to four times more densely.
- A film is fetched whole before it starts and lies exactly over its still. If it is late, broken, refused, or the connection is slow, the still stays.
- Flames lean and stretch on the graphics chip instead of swapping sixteen pictures.

Recorded again in real time on the finished build (`tools/motion.cjs`; time between new pictures, median / 95th percentile, and waits over 100 ms while a film plays):

| | Live before, 320 px slowed | Now, 320 px slowed | Now, phone 390 px | Now, desktop 1280 px |
|---|---|---|---|---|
| Opening | 23 / 48 ms, 1 | 33 / 50 ms, 0 | 33 / 34 ms, 0 | 33 / 50 ms, 0 |
| The year | two stills and a wipe | 33 / 50 ms, 0 | 33 / 34 ms, 0 | 33 / 50 ms, 0 |
| Gold lettering | not measured | 33 / 50 ms, 0 | 33 / 34 ms, 0 | 33 / 67 ms, 0 |
| Window | 24 / 87 ms, 3 | 33 / 50 ms, 0 | 33 / 50 ms, 0 | 33 / 66 ms, 0 |
| Watch | 29 / 94 ms, 12 | 33 / 50 ms, 0 | 33 / 34 ms, 0 | 33 / 50 ms, 0 |
| Shelf | 64 / 206 ms, 12 | 33 / 50 ms, 0 | 33 / 34 ms, 0 | 33 / 50 ms, 0 |

"Slowed" is a 320 by 427 screen, processor six times slower, 1.6 Mbit/s, nothing cached. A film runs at 30 pictures a second, so 33 ms is every picture on time. Long tasks fell from 46 to 2. The opening of the slowed run shows only 29 pictures because the visitor scrolls on before that film has arrived: it holds its still until then.

At 0.4 Mbit/s with the largest text, hardly any film arrives before the visitor has moved on, and the stills stay, whole, without flicker.

This is an emulated small phone, not a real Qin F21, and Chromium, not Safari.

### Release 3 (live, main 9b3cf9f), new blind creative director D, judged from motion: 8.3, not signed off

Desktop home 8.5, phone home 8.1, motion and 3D 8.2, guides 8.0. No stutter seen in the sampled frames.

1. The year: the props are beautiful but the phone is small and its screen looks the same each time; what changed is a tiny chip. Push in until "Remember today" is readable; on a phone roughly double the device.
2. Changes are weaker than the held shots. Between days the stage is nearly empty for a second and the caption lags. In Kedusha the light swaps letters one by one, so for two seconds the line is a splice of two nuschaos that says nothing.
3. One composition and one mood throughout, and the ending repeats the opening while its screen says the app is closed for Shabbos.

Smaller: the window plays before it is in view; only New York is named; three nuschaos lit together; ghosted volumes behind the Premium text; status lines overprint in the opening; the watch's glare bar; guides mostly still; Tehillim thumbnails alike; the iPhone tile's text over its phone; the iPhone guide's last line in shadow; the contact address; no hint of the scene on a 320 px first screen.

### Release 4, first part (interim, 23 December): answering D

- **The year** is filmed again: on every day the camera now closes in until "Remember today" can be read, and the words change with the picture instead of after it.
- **Window light.** We found ourselves that the window's upright crossed its rails and threw a cross on walls and covers. The guide pictures, the numerals and the shelf are rendered again without it. The opening film has lost the upright too, but for about a second one candle's shadow still crosses a rail; that light is being rendered again.
- **Films that stop arriving.** Films load one after another, and one that stalled held back all the rest. On the live build with the first film stalled, no other film had started after 80 seconds. Now a film that has sent nothing for 8 seconds gives up its place and its still stays (`tools/stall.cjs`).
- **On a very short phone screen** the opening film waits until its picture is in view, instead of playing under the edge.
- Left for the second part: Kedusha, the ending and the window.

### Release 4, second part (23 December): answering D

- **Kedusha** is one leather cover with both wordings pressed into it, each named beneath, always whole. A light travels along one and over to the other. No letter ever changes, so there is no moment that says nothing.
- **The ending** is a new scene and a new mood: a city before sunrise, a siddur on the sill, and a phone that wakes to Shacharis. It replaces the night candles, which repeated the opening.
- **The opening** has a plain arch of sun with no bars, so nothing crosses the candles' shadows. The social image is made from it.
- A hairline at the top edge of some pictures on phones with fractional pixel sizes is gone.
- The zmanim window has two rails and no upright (release 5, v85).

## Blind creative director E, release 5 (23 December 2026): 8.1 / 10

Fresh reviewer, no history, neutral brief, live site, three recordings, 74 stills. Desktop home 8.4, phone home 8.0, motion and 3D 8.2, guides 7.4.

1. After the hero, the film stops selling the siddur. Kedusha is a light on words with no app; the window has no app and then stands still; no daily prayer page is ever shown.
2. "The day changes" hides its own idea: three near-identical Shacharit cards, the difference in small chips; headline runs over the props on desktop; props pushed out on the phone; two seconds dead still at each hold.
3. The spectacle thins out: one recipe repeated, long plain lists after Premium, guides from one template, watch guide stops at four of seven states, Tehillim letters like stock effects.

Smaller: 320 px first screen shows only candle tips; muddy dissolve from Mincha to Good Shabbos; black phone for 1.5 s in the last scene, Latin D on the sefer's spine, QR code over the book; captions behind the sticky watch on a phone; "Psalms" beside "Tehillim"; small desktop body text; a personal Gmail address on the contact page.

Must not be lost: the hero, headline and one calm download action, the shelf move, real light on leather, silver and gold, the serif, restraint, live zmanim and Hebrew date, eight nights, wax seal, 404 shelf.


### Release 6 (23 December): answering E

- **The day changes.** The camera never stands still. Each day starts at its Today card and opens to its own prayers: Al HaNissim on Purim and Chanukah, Kinnos on Tisha B'Av, all real app pages. The words no longer lie over the props.
- **The window** runs through one whole day while the clock steps through its zmanim, then rests on the next real one.
- **The opening** changes screens with a moving edge of light instead of a muddy dissolve.
- **After Premium:** prices beside the questions, and guides in one line, instead of long lists.
- **Guides:** each leads to one other guide, seen large. The Tehillim month is plain type. The watch tour covers only its real screens. Reading text on wide screens is larger.
- **The ending:** the phone wakes sooner, the letters on the spine are gone, the code sits beside the button.
- Left for the next release: Kedusha with the app in the scene.

## Blind creative director F, release 6 (23 December 2026): 8.3 / 10

Fresh reviewer, no history, neutral brief, exact live build (main `19870d01`), three true screen recordings, 76 stills. Desktop home 8.4, phone home 8.4, motion and 3D 8.2, guides 7.7. No stutter or loop jump seen.

1. **Kedusha has no payoff.** A light drifts over two phrases that never change; no app. Wanted: light finds the nusach, the words are tooled in, the same words resolve on the real app screen; let visitors choose.
2. **"The day changes" is the best idea, badly staged.** Desktop: letters slide under the headline's dark fade, the phone covers part of the yud. Phone: in the close hold the date shrinks to a letter or two and the menorah loses half its lights. Both: in the fast pans a torn outline flickers down the phone's edge (desktop 21.4 to 21.9 s, 30.0, 38.2; phone 21.8).
3. **A stack of similar dark vignettes that fades out before the end.** Scenes do not hand over; feathered rectangles; after the shelf only plain benefits, prices, questions, links; guides repeat a formula with stills.

Smaller: the watch freezes after its turn, its screen is small and dim and never shows a prayer; no download button between the opening and "The daily siddur is free"; on a small phone the first screen shows only the phone's tip and the shelf journey does not play; the green siddur ghosts behind the Premium list and the titles blur away; desktop opening's lit wall behind the end of the intro; Kedusha's lamed dims into the fade; a murky phone in the iPhone guide; the Tehillim oval; personal Gmail; a long tracking link in the share message.

Must not be lost: the opening, the zmanim window, free books leading to Premium, real screens, calm type, plain copy, honest prices, uncluttered phone, the dawn, the candle count.

## Blind creative director G, release 8 (23 December 2026): 8.6 / 10

Fresh reviewer, no history, neutral brief, exact live build (main `8ffdced8`), three true screen recordings, 77 stills. Desktop home 8.9, phone home 8.3, motion and 3D 8.8, guides 8.2. No jump seen at the loop points.

1. **Kedusha**, most of all on a phone: the device squeezes the two openings to the edges, the nusach names are tiny and break up, the camera tilts away just when the words should be compared. Wanted: one opening at a time, large, with its nusach as live type; light, cover and screen change together; the camera holds still while there is something to read.
2. **The zman window:** the weakest render, boxy buildings, a black stub of a siddur, no app; seven zmanim in ten seconds under "next zman". Wanted: a view to hero standard, the real zmanim screen on the sill in the changing light, the true next zman dominant, the day's others as a quiet track.
3. **Free to Premium:** the pan is not tied to the words. Prices arrive beside free books; on a phone the shelf scrolls away before it is composed; scrolling back shows "free" beside Premium volumes.

Smaller: gold letters and menorah slide behind the caption on desktop; candles burn while the caption still says eight minutes to lighting; 320 px opening shows only the phone's top; price notes wrap on 320; the Hebrew guide link alone on a line at 1280; a bad heading break on the iPhone guide; small watch in a dark void on the watch guide; guides mostly still with thin text below.

Must not be lost: the opening and its Shabbos ending, the gold, pewter and menorah sequence, the pan between days, the band of light, the watch waking, the dawn, restrained type, plain copy, early App Store button, the live "Today is" line, Tehillim letters, eight nights, mezuzah, wax seal.

## Blind creative director H, release 10a (23 December 2026): 8.3 / 10

Fresh reviewer, neutral brief, exact live build (main `c769a19c`), true recordings, and its own scrolling of the live site at both sizes. Desktop home 8.6, phone home 8.1, motion and 3D 8.2, response to scrolling 8.8, guides 7.7.

1. **Moving pictures double-expose:** neighbouring pictures are laid over each other while objects travel (bookshelf, holiday change), so lettering doubles; seen once at rest on the menorah. Wanted: true in-between pictures, crisp lettering, always a clean picture at rest.
2. **Scenes stop and start through darkness, and the ending fades out:** captions float in the gap, most scenes share one layout, and the last screen has no headline and a dimmed phone. Wanted: one light or move carried from scene to scene, one full-frame spectacle, a fully lit ending with headline, badge and product.
3. **On a phone the pictures are boxed and trimmed:** the holiday phone grows out of the top, the Kedusha phone is cut at the foot, the film is a strip under black, captions go blank. Wanted: shots composed upright, the whole device or a deliberate close view, full-bleed, a label always there.

Smaller: the Purim gershayim on posts read like extra yuds; the hero caption lags the screen; captions small on desktop; the holiday caption is empty mid-change; the zmanim picture enters narrower than the screen; three plain screens after Premium on a phone; the 320 px shelf caption on the phone; guides repeat other heroes and mostly stand still; the share message shows a raw link.

Must not be lost: the Friday opening, Kedusha under the passing light ("the best moment on the site"), the zmanim window, the watch waking, free beside Premium, restrained type and palette, honest prices, scroll that obeys the visitor.

## Blind creative director I, release 11 (24 December 2026): 8.2 / 10

Fresh reviewer, neutral brief, exact live build (main `d1f82100`), true recordings and its own scrolling of the live site. Desktop home 8.5, phone home 8.2, motion and 3D 8.2, response to scrolling 8.4, guides 7.6.

1. **Hand-overs look like two pages colliding:** overlapping sheets, two phones at once, text over devices. Wanted: one move or one light that carries the visitor from scene to scene.
2. **The peaks are under-staged:** candle lighting and Good Shabbos last about a second, Tisha B'Av is held longer; one composition (a leaning phone and a prop) repeats. Wanted: a held beat for Shabbos, a shorter Tisha B'Av, one radical change of scale.
3. **The second half stops being cinema:** plain text from Premium benefits to Guides, and in the guides' lower halves. Wanted: benefits tied to the books, legal and questions folded down, one scroll idea a guide.

Smaller: the Kedusha caption changes before the letters on desktop; broken Hebrew mid-change; a black gap on the Kedusha phone; date letters cropped on phones; "Today is 14 Teves" under other dates; "1 Teves" indent; hard picture edges at 320 px; a personal Gmail on the contact page; black pictures on very fast upward flicks.

Must not be lost: headline and first screen, the moving window light, candles that light, gold letters on green leather, the day turning behind the large zman, the bookshelf from free to Premium, restraint, real screens, halachic precision, true scroll control.

## Blind creative director J, release 12 (24 December 2026): 8.4 / 10

Fresh reviewer, neutral brief, exact live build (main `3e49d196`), true recordings and its own scrolling of the live site. Desktop home 8.6, phone home 8.1, motion and 3D 8.4, response to scrolling 9.0, guides 8.2.

1. **Five joins, one trick:** the same slanted light at every change, with two pictures seen through each other (two phones, two prayer texts, a watch through a book). Wanted: one phone matched in place and angle, and a physical cause of its own for each join.
2. **On a phone the picture is a strip under a text panel:** near-black top with streaks and a seam, "Ashkenaz" stranded, a small first phrase, a 95 px zmanim phone, the crown cut. Wanted: portrait first, the room filling the height, the object dominant.
3. **The peak is early:** the last third repeats one layout, the ending is a quieter window. Wanted: a climax of its own, a moment of davening in the app, one verifiable sign of trust.

Smaller: hard edges on the desktop zmanim picture; the returning header crowds headlines; the phone clock ahead of the device; "Right now" under a changing clock; 23 and 24 December on one guide; the eighth-night title touches a candle; a seam on the iPhone guide; 22 Av on the watch; the personal Gmail.

Must not be lost: the opening and its Shabbos rest, Purim to Tisha B'Av to Chanukah, the gold Kedusha leather and its light, the shelf, the Chanukah guide, calm type, plain copy, honest prices, no autoplay.

## Blind creative director K, release 13d (24 December 2026): 8.2 / 10

Fresh reviewer, neutral brief, exact live build (main `bda001a3`), true recordings and its own scrolling of the live site. Desktop home 8.4, phone home 7.9, motion and 3D 8.4, response to scrolling 8.8, guides 8.0.

1. **Scenes smaller than the screen:** on a phone the sky, the leather and the wall end in a blurred, streaked copy behind the words. Wanted: the real room where the words stand.
2. **The ending is weakest where it asks for the download:** the phone sliced by a straight soft line, links under it, and the last move over in one jump. Wanted: a whole phone or a clean edge, the footer after the scene, a slower last move.
3. **The middle repeats one shot:** a dark watch, then one menu; a long plain page after the shelf. Wanted: an idea of its own for each scene, something on the watch.

Smaller: a ghost phone at 320 px; no "Get the app" at 320 px; a pale caption over the white desk at midday; "Or scan with your iPhone" lost in the sun; the returning header against the headlines; small letters in the Purim date.

Must not be lost: Friday light, candles and the Shabbos rest; the phone alone in the dark; Al HaNissim into Kedusha and gold letters in leather; the doorway to the watch; books named for Premium; the Chanukah candles; calm type, plain copy, real screens, no autoplay.

Answered in release 14: rooms rendered from the same cameras above every tall picture (`assets/room/`), a whole phone at the end with the footer passing over the scene, a longer and capped last move, the watch paging through its real siddur, brachos and zmanim screens, and all the smaller points except the Purim letters.

## Blind creative director L, release 14b (24 December 2026): 8.3 / 10

Fresh reviewer, neutral brief, exact live build (main `84890140`), true recordings and its own scrolling of the live site. Desktop home 8.4, phone home 7.9, motion and 3D 8.4, response to scrolling 8.7, guides 7.9.

1. **Two broken joins on a phone:** the last scene arrives with a pink panel over the blue sky; going back into the opening shows a phone within a phone.
2. **Desktop Kedusha:** the phone leaves over the right edge, greyed, so the Name is cut and dimmed; the light sweep is a pale smear and can rest with half of each wording; a grey smudge above the phone.
3. **Desktop zmanim is the weakest picture:** grey at midday, an oblong with soft black edges, a small dull phone; the same at the top of the zmanim guide.

Smaller: mid-change between the watch and the books is a blur; the phone alone on black after the opening; the midday caption on a phone crosses the bright sill; the Tisha B'Av caption touches the metal letter; the watch holds a little long; long plain text after Premium; the Chanukah words run into the menorah; similar guide endings.

Must not be lost: the Friday opening, three holiday climates, into the page and out into Kedusha, the doorway to the watch, dawn into Modeh Ani, type, copy, honest prices, the early App Store button.

Answered in release 15: both joins; the phone goes dark before the camera leaves Kedusha, and the light always crosses the whole way; real leather above the desktop picture; the zmanim, holiday and watch pictures fill the whole desktop screen, with winter sun at midday; the midday caption; the menorah set clear of the words.

## Blind creative director M, release 15 (24 December 2026): 8.3 / 10

Desktop home 8.7, phone home 8.2 (much lower at 320 px), motion and 3D 8.6, answer to scrolling 8.9, guides 7.8.

1. Zmanim is weakest on phones: almost black at 320 px, the phone small and unreadable at 390, the light crossing too often, the large time and the marked row not in step.
2. Shabbos into Purim: room and phone body vanish, a flat screen floats on black, square corners on the light, a screen held half wiped.
3. The ending: the line with the Name cut and covered while it slides, the phone chopped by a flat footer.

Smaller: one picture jumps wide on arrival at zmanim; empty top over Kedusha on phones; small dates on phones; Premium small; watch long; seam beside the Chanukah picture; guides plain below their openings; raw link in the share message.

Done: the black scene at 320 px and the line with the Name at once in release 15b; points 1 to 3, the jump, Kedusha's top, Premium's names and the seam in release 16. Left: dates on phones, watch, guides below their openings, share link (kept, it carries the owner's campaign tags).

## Blind creative director N, release 16 (24 December 2026): 8.4 / 10

Fresh reviewer, neutral brief, exact live build (main `5575fdd8`), true recordings and its own scrolling of the live site. Desktop home 8.3, phone home 8.7, motion and 3D 8.5, answer to scrolling 9.0, guides 7.8.

1. After the watch the desktop film turns into a web page: a narrow free line, a long Premium column, books out of focus, questions and thumbnails on flat black.
2. The great moments are wiped, not performed: the candles light too fast behind a bar of glare, the two Kedusha wordings are seen through each other under a pale green band, and the same glare changes every screen.
3. Words, objects and app are not composed together: the days text runs into the metal letters, the zmanim phone starts too small, the phone's Kedusha has an empty black top, the watch barely moves.

Smaller: faint edges of the old picture between the opening and Purim on phones; the Tisha B'Av caption over Purim on the way up; the phone in Kedusha suddenly black, and after a flick its dark glass beside the phone; the last line of Modeh Ani sinking into the footer's shade; soft book titles at 3x; "English beside the Hebrew"; the same Shacharis screen twice; 5.0 from 16 ratings; captions only at 320 px; guides sparse.

Must not be lost: the travelling window light and the candlestick shadows, the headline with the App Store button, the Good Shabbos screen, Al HaNissim into Kedusha, the way past the window frame to the watch, the zmanim sky, the Chanukah guide's nights, restraint, type, no autoplay.

Answered in release 17: a shelf that stays on the screen, with each volume stepping out as it is named and the prices beside the phone; the window's light on the wall behind the parts that are read; one wick and then the other, and the phone going to rest without glare; a Kedusha change in which one wording goes dark before the light finds the other; the compositions in point 3; the edges, the caption, the dark glass and the last line. Left: the two Shacharis screens, titles at 3x, 320 px captions, the rating's small number.

## Blind creative director O, release 17 (24 December 2026): 8.6 / 10

Fresh reviewer, neutral brief, exact live build (main `1d2f6c8b`), true recordings and its own scrolling of the live site. Desktop home 8.8, phone home 8.4, motion and 3D 8.6, answer to scrolling 8.1, guides 8.3.

1. The change of wording in Kedusha is not driven by the scroll: the words drop into a hard black box, the next ones wipe in by themselves, the label lags, and 600 to 800 px around it move nothing. Milder in the day changes.
2. The Purim and Tisha B'Av date letters are the weakest objects: inflated, the gershayim as large as a yud, cropped on phones; the caption runs ahead of the day.
3. Premium on the phone: the iPhone covers the Daf Yomi volume as it is named, much empty table, soft at 3x.

Smaller: dark strips at the left edge at Shkiah (7 px) and the right edge at the end (3 px); a bright line under the phone as the opening goes dark; the app screen sliced by the bezel in the Chanukah scene; "Edot Mizrach" beside Ashkenazi spelling; "Today is 14 Teves" under Chanukah; the day name crowding the heading on the way up; the caption shade over the app screen at 320 px; a seam above the device in the iPhone guide; the closing rating line.

Must not be lost: the opening with its travelling shadows and Good Shabbos, the dive from Chanukah into Kedusha, the day passing in the window and the way through the wall to the watch, the sunrise into Modeh Ani, calm type and real screens, the Chanukah guide's opening, the envelope and the mezuzah, the small-phone version.

Answered in release 18: one light that crosses the leather with the scroll and leaves the other wording behind it; for Purim a Megillah in its case and the coins, for Tisha B'Av one low candle, and captions that wait for their pictures; a Premium film of its own for phones, one volume at a time with the iPhone last. Also the strips, the bright line, the seam in the iPhone guide, "Today is 14 Teves" on one line, the day's name under the returning header, the shade at 320 px, the closing rating. Left: "Edot Mizrach" is the app's own name for it; the app screen meets the bezel where a real iPhone's would.

## Owner, on release 18a live (24 December 2026)

"Some sections are genuinely cool", but: motion shakes, above all while scrolling; several animations are not worth their effort; and, most important, long pinned stretches where almost the same picture stays and only the words change, up to five times in a row, are unacceptable. Later the same day: the Prayer Compass, the part of the app the owner likes best, is missing.

Answered in release 19: the page is about 40% shorter, a scene holds the page only while its picture moves, the watch and Premium flow, no more script parallax or masks redrawn per frame. The Premium film of its own for phones is held back: it would need the long pinned stretch that is refused here. The compass comes next, as a rendered scene.

## Blind creative director P, release 19 (24 December 2026): 8.6 / 10

Fresh reviewer, neutral brief, exact live build (`?v=106`, main `6717c831`), true recordings and its own scrolling of the live site. Desktop home 8.7, phone home 8.5, motion and 3D 8.8, answer to scrolling 9.0, guides 8.3, dynamic visual wow 8.5, information per viewport 8.3, motion smoothness 8.7, mobile and conversion 8.5.

1. The spectacle peaks early, then the page becomes a document: from "Premium benefits" to the end there are more than two phone screens of lists, prices, small print and questions. The second half needs one new spectacle as strong as Kedusha.
2. The hand-overs go empty, and a visitor can stop inside them: Kedusha to zmanim is almost black at 3300 px, Shabbos to Purim has about 300 px without a word.
3. The product is the softest, smallest thing in several scenes: the zmanim screen is grey, the "remember today" chips cannot be read, the props change more than the app does.

Smaller: the metal gershayim behind the words on the way out of Tisha B'Av; the menorah under fading words; date letters cropped on phones; "Ashkenaz" tiny on wide screens; the "Purim" caption late on the small phone; the small phone's first screen without the app; the Chanukah guide after Chanukah; two like watches in a row in the watch guide; "from 16 ratings".

Must not be lost: the Friday opening, the gold Kedusha letters, the way through the Amidah, the exact, reversible, silent scroll control, restrained type, real screens, the early App Store button, the menorah night by night, the live Tehillim date.

Answered in release 20: the way from Kedusha to zmanim goes through the gold of the letters into the lit windows across the street, and is no longer black; the calendar's headline comes with the light; a brighter app screen on the sill; the nusach's name larger and in gold; the app on the first screen of the smallest phone; shorter questions and small print. The new spectacle for the second half is the Prayer Compass, in the release after it. Checked: the zmanim screen is at its full sharpness 150 ms after a stop at a phone's own resolution.

## Reviewer Q, blind, live v108 (24 December 2026): 8.4

Desktop home 8.8, phone home 8.2, motion and 3D 8.7, answer to scrolling 8.7, guides 7.9, dynamic wow 8.6, information per screen 8.2, smoothness 8.0, mobile and conversion 8.4.

Holding it back: (1) phone Kedusha: the film ends above the foot of the screen, with a grey smear and a white block below, and on a fast flick a blurred slab over the compass headline; (2) the nusach caption lags behind the gold words, so "Ashkenaz" stands beside another wording; (3) little invention after the compass: the watch hardly changes, the phone is mostly text from Premium down, the three holidays share one layout.

Smaller: nearly black between the first two scenes; the shade under the phone in the hero; candle lighting caption 4:12 PM against the phone's clock 4:04; the compass's own words cut at the foot and faint on gold; wall not clearly the Kosel; header over the phones on the way up; small zmanim rows; rating thin and late; watch guide sparse, no App Store button near its end; iPhone guide's steps without pictures; Chanukah guide's long opening on phones; App Store badge does not grow with 200% text; on the very small phone the holidays' words come after the picture.

Answered in release 23 (v110): the header no longer crowds the Kedusha words on a computer; the compass has large captions of its own; the prices stand side by side on a phone; the dark between the first two scenes is lighter; real first screens in the iPhone guide; a shorter Chanukah opening. Still open: the holiday scenes look alike (the new film answers that), the arrow and the wall of the compass, the header over tall phones, small zmanim rows on a phone. Not reviewed yet.

## Reviewer R, blind, live v111 (25 December 2026): 8.7

Desktop home 8.9, phone home 8.7, motion and 3D 8.9, answer to scrolling 8.9, guides 8.4, dynamic wow 8.8, information per screen 8.3, smoothness 8.4, mobile and conversion 8.6. (The new holiday film was on phones only.)

Holding it back:
- **A. The joins around Kedusha.** Below "v'amar" the page is blank and then the Kadosh lines come in whole; the same with the lines after Modeh Ani at the end. It reads as a fault. On a phone the way from Kedusha to the window is two pictures laid over each other.
- **B. The cinema stops after the compass.** On a phone two screens of nearly black lists, prices, questions and guides; the shelf has gone before the benefits it shows are read.
- **C. The product is often too small to read**: the zmanim rows and the "Remember today" chips.

Smaller: captions behind the scene after a fast flick; a bright line under the phone and a double edge on the way from the first scene to the second (computer); "the Western Wall" on the gold compass; the rating only at the foot; empty dark above Kedusha on a phone; the watch only turns; at 200 per cent "Lifetime" breaks and Kedusha meets zmanim at a hard seam; 320 x 427: words and pictures apart; the lower halves of the guides.

Must not be lost: the Friday opening, one phone through three days, the dive into the Amidah and out onto the leather, the window's daylight, the compass turning gold, the books as free and Premium, the menorah night by night, restrained type, no autoplay.

## Blind reviewer S, live release 26 (v113), 25 December 2026: 8.3

Desktop home 8.6, phone home 8.2, motion and 3D 8.3, answer to scrolling 8.2, guides 7.9, dynamic wow 8.2, information per screen 8.0, smoothness 7.6, mobile and conversion 8.4, originality and brand fit 9.1. (Different reviewers are not a clean scale: R gave 8.7 to v111.)

Holding it back:
- **A. Fast scrolling shows double pictures and a broken phone.** Flick up from Purim to Friday on a phone: half of one device beside half of another, at different sizes. Zmanim, 9:36 to 2:37, also in the slow pass: two phones over each other. Fast up through Chanukah on a computer: the Amidah text doubled for a moment.
- **B. After the compass the film becomes a web page.** The watch only turns; the shelf is quiet; prices, small print, questions and thumbnails on black.
- **C. The strongest proof is whispered.** "Today is 15 Teves" is one small line at the foot of Chanukah; the big zmanim scene speaks of 23 December.

Smaller: at 200 per cent on a computer the nusach line lies on the gold letters, and a seam between Kedusha and zmanim; on a phone the zmanim picture stops short of the right edge; Friday to Purim snaps when scrolled in 35 px stops, with a black wordless screen; "to your left" stays too long on the compass; header coming back moves the held scene; Chanukah guide leads with past dates; three setup phones hard to read; guide pages look alike.

Must not be lost: the Friday opening, Al HaNissim into Kedusha and out to the letters, the plunge through gold into the city, the compass turning gold, real screens, the Tehillim date letters, the menorah night by night.

## Blind reviewer T, live release 27 (v114), 25 December 2026: 8.4

Desktop home 8.8, phone home 8.4, motion and 3D 8.8, answer to scrolling 8.0, guides 8.3, dynamic wow 8.7, information per screen 8.2, smoothness 7.7, mobile and conversion 8.0, originality and brand fit 9.3. (T reported that a line of the owner's with the last score, 8.3, had been in its view when it started. So it was not wholly blind to the last score; later briefs must keep scores out.)

Holding it back:
- **A. Fast flicks on a phone break the film.** Kedusha is cut by a hard edge with the compass beneath it, and the zmanim scene is never seen. Reproduced here on v114. Release 29.
- **B. Double text on the zmanim phone at rest.** Cause: the list over the picture lay 3 px off and half see-through. Release 29.
- **C. A heavy arrival and no download button for seven screens.** 10.9 MB on a computer and 10.4 MB on a phone before any scrolling; the opening phone black on a slow line. Release 29: 5.2 and 4.4 MB, the app's page in the opening still, a button after today's date.

Smaller, open: reversals with a wheel play on for two seconds; empty gold before words on a computer; compass caption before its picture on very wide screens; the seams at 200 per cent; small secondary text on computers; the Chanukah guide leads with a past date; the guides share one template and end quietly.

Must not be lost: the headline and the Friday opening, one phone through three days into the Amidah, the gold Kedusha that changes with the nusach, the compass turning gold, today's date with its real additions, the shelf from free to Premium with plain prices, restrained type, no autoplay, the clean page at 320 x 427, the reduced-motion version.

## Blind reviewer U, live release 29 (v116), 25 December 2026: 8.3

Wow 8.5, originality 8.1, smoothness 8.0, information per screen 8.0, clarity and conversion 8.9, type and detail 8.4, phone 8.1, small phone and large text 7.9, fit 8.6, guides 8.5. (Saw no earlier scores.)

Holding it back:
- **A. From Chanukah into Kedusha it breaks, on prayer text.** After a quick return the page stands beside its phone, doubled, in 11 of 12 tries. Reproduced, cause found: with the scroll at rest the page was not laid again while the film under it still came to its place. Two prayers were spliced on one app page; the camera cut-out greyed; the page ran on past the picture. Release 30: the page follows the film, and Al HaNissim turns over as a leaf with Kedusha whole beneath it.
- **B. One composition, repeated:** an upright phone beside a prop, words in a column. The promise "the siddur changes" is told with props, never by a line that arrives. Proposed: one large siddur page as the stage. Open, the next big pass.
- **C. The film ends half way.** After the compass the page is a stack of blocks. Proposed: one object or light carried through; every Premium line draws out its own volume and its real page (release 30 does this one); one scene in daylight. Rest open.

Smaller, done in release 30: caption over the gold letters at 200 per cent on a computer, straight cuts between scenes sideways and at 200 per cent, a dark line of 2 px under the holiday scenes, a black slab of a phone at the start of the last scene. Open: dates on the phones differ from today's date; the three holidays barely register on the smallest phone over a slow line; a personal address on the contact page (the owner's to decide).

Must not be lost: the opening, the compass turning to gold, the flight through the gold letters into the window, the dawn on Modeh Ani, the accuracy of days and lights, the plain copy and prices, the live Tehillim table and zmanim guide.

## The owner, on a real laptop, live release 33 (v120), 25 December 2026 (counts before any score)

"Many scenes look under-sampled or jittery, handoffs are immediate and jarring, and tiny two-finger scrolls race through entire animations so he misses the app's features." Then: "On laptop the issue is explicitly the opposite of too much scrolling ... A longer meaningful desktop scene is welcome; the old complaint was repetitive stationary art and text (especially mobile). Tune desktop trackpad separately from touch."

| 1280 by 800, one gesture in the middle of a scene | v120 | v121 |
|---|---|---|
| Tiny movement (90 px), opening | 24% of the scene in 0.37 s | 4% in 0.78 s |
| Tiny movement, compass | 7% in 0.20 s | 4% in 0.88 s |
| Ordinary swipe (650 px), compass | 46% in 1.4 s | 23% in 2.2 s |
| Most pictures passed in a sixtieth of a second, ordinary swipe | 7 to 19 | 2 or less |
| Times a scene stops and starts | 5 to 34 | 0 to 2 |
| Shortest passage, ordinary swipe | 240 ms | 850 ms (most about 2 s) |
| Shortest caption, ordinary swipe | 100 ms | 317 ms |


## Live v121, blind reviewer X (Opus, fresh; brief, recordings made with real trackpad and thumb movements, live site; no scores or release names given; the working rules in AGENTS.md were in its context by themselves): **8.4**

Visual wow and craft 9.0, 3D 9.0, motion 7.8, scroll control 7.7, information a screen 8.0, clarity and conversion 8.0, phone 8.4, small phone 7.2, type 8.6, faithfulness 8.6. Recall after one pass: 10 features rightly, all prices rightly; missed that Kinnos and English are Premium, Shabbos rest, yahrzeits and the cholim list.

1. **Scenes move by themselves after the hand has stopped, sometimes backwards** (laptop: scroll 8371 backwards, 8728 forwards and then the letters out and in again, 10500, 10800, 14500; phone 3900, 5050; in the film 17.0, 50.0, 76.5 s).
2. **Free and paid blurred**: Kinnos and English shown without a word; going up, "The daily siddur is free" beside the Premium shelf; going down, the green siddur beside "Premium benefits".
3. **Dark, wordless joins and uneven rhythm**: 19.4 to 22.1, 46.8 to 51.4, 61 to 62.9, nearly blank at 81.0; seven zmanim too long on the laptop, three in half a second on the phone; no App Store button for 14,000 px going down.

Smaller: Names on turning leaves; Shabbos rest undersold; Kol Nidrei twice; the watch small on a phone; empty lower half at Today on a phone; small phone (candles over "Purim", siddur not seen opening); the three days begin alike; thin social proof.


## Live v122, blind reviewer Y (Opus, fresh; same brief, new recordings of the live site; no scores or release names given): **7.8**, the lowest so far

Wow and craft 8.5, 3D 7.5, motion 8, control under the hand 7.5, information a screen 7, clarity and conversion 7.5, phone 7.5, small phone 6, type and copy 8, faithfulness 8.5. Recall: free and paid, all prices, the watch and the days right; missed six opinions, Perek Shirah, Yizkor, sync, yahrzeits and the cholim list, and that English is Premium.

1. **Chanukah to Kedusha** (film 44.4 to 55.2; 1280x800 y 8200 to 10500): a phone on a flat brown, then green glow, no ground, no shadow; the edge of the render shows (grey strip right 48.5 to 54, left border and silver band 54.8, at 1920 a hard edge at x 125); a nudge of 60 px plays the whole change. On the phone the gold words are small and squeezed. Wanted: one room, the same phone laid on the leather with its shadow, tied to the scroll, the leather 10 to 15% beyond the frame.
2. **Zmanim and Premium: a new fact with every swipe.** Zmanim 25 s for one idea: opinion changes, city changes. English, yahrzeits and cholim come as the section leaves; no button at the prices. "Today is" gets 3 s and is the most useful thing on the page.
3. **No stop in an unfinished picture; small phones get the story.** 17.6 to 20.5 (half-wiped phone, dark room), 105 to 110; phone 7.25, 13.25, 24.0 to 24.9, 29.25, 44, 66 to 69; going down and going up do not rest in the same place; small phone: words and picture apart, no lit candles, no menorah, no open siddur.

Smaller: "Get the app" lies on the phone's corner and on $3.99; double rows in zmanim 60.5, 63.5, 70; double edge 82.5; compass copy touches the phone 83.5; "to your left" cut; watch shows August; two watch screens at once 100.5; Premium list cut at the foot 123; stacked screens 131.5; small notes too grey; contrast on pink 154; "English is Premium" too small; Chanukah page's floating candle. For a rav and the owner: lines with the Name bend and are covered by turning leaves and by the cover (111.8 to 113.5, 120): turn pages that carry none.

Not to be lost: the hero to the closing for Shabbos, Al HaNissim opening, the light that changes the nusach, the gold letter into the windows (best on the site), compass gold, real siddur and machzor, sunrise, native scroll.


## Release 36 (v123), measured before it went live (26 December 2026)

Nothing moves against the hand at 390 and 1440 (98 and 102 movements, down and up); one step of 1.7 % on the way up at 1280 (the watch). Layout shift 0.000 at six sizes, here and live. 234 resting places, none dark. 600 jumps, no film left behind. Emulated slow phones, same hour, v122 against v123: 390 wide 9.1 / 9.2 pictures a second, 320 wide 16.9 / 20.0. Seam from the passage to the Kedusha film: mean difference 0.8 of 255. A fresh blind review follows.

## Live v123, blind reviewer AA (Opus, fresh; same brief, new recordings of the live site; no scores or release names given): **8.2**

Wow and craft 9.0, 3D 9.0, motion 7.9, control under the hand 7.3, information a screen 8.0, clarity and conversion 8.4, phone 7.7, small phone 8.3, type and copy 8.4, faithfulness 9.2. Recall: free and paid, all prices, the watch and the days right; missed six opinions, Yizkor, Tehillim cycles, transliteration, Ashkenaz only, sync.

1. **Every resting place a finished picture, the same in both directions.** The same place shows another picture coming up than going down (desktop y 7900, 15100, 26000 without words; phone 3210); a movement of 80 px plays a whole passage (phone 5300) and the next three nothing; phone film 103.8 up: a lone gold letter and loose patches; phone y 5700 up: a black rectangle (seen once).
2. **Four handovers as camera moves, words carried across**: candles to Purim (29.1 to 30.0, a hard edge, the glass flickers), gold letter to windows (88.2 to 90.3, flat tiles double the windows; on the phone far too quick), zmanim to compass (110.4 to 112.7, two phones), menorah to leather (69 to 73.9, five seconds without words).
3. **Pace of the phone, room for Premium**: Al HaNissim one swipe to open, one to read; every main benefit its own stop; six opinions, cycles, Yizkor and sync out of the small paragraph.

Smaller: words of the days blank between two days (43.5, 54.0); shelf without words 177.4, 238.4; "The day changes" flashes over Kedusha going up 268.6; the "Get the app" pill comes and goes; small text at 1280; Kinnos of Tisha B'Av not said to be free; small phone: the words of the days after all three pictures, first screen shows only the candles' tips, no label for the phone's date.


## Release 37 (v124), measured before it went live (26 December 2026)

Dead scroll (page that moves while the picture plays alone): 390 wide 2,720 px in v123, 720 now; 1280 wide 2,320 and 1,360. Layout shift 0.000 at six sizes over the whole page (`gate`, `gate2`). Against the hand: 390 none down, 0.9 % once up; 1280 none down, 1.0 % once up; 1440 3.3 % once down (first picture of the watch), none up. 234 resting places, none dark; 600 jumps, none left behind. Emulated slow phones, same hour, v123 against v124: 390 wide 6.7 / 7.4 pictures a second, 320 wide 14.3 / 16.0. A fresh blind review follows.


## Live v124, blind reviewer AB (Opus, fresh; same brief, new recordings of the live site; no scores or release names given): **7.7**

Wow and craft 8.6, 3D 8.2, motion 7.3, control under the hand 7.4, information a screen 7.0, clarity and conversion 7.9, phone 7.6, small phone 6.3, type and copy 7.6, faithfulness 8.8. Recall: free and paid, all prices, the watch, the days and most of Premium right; missed transliteration, Ashkenaz only, the names of the additions, "every text names its source", and came away unsure which Kinnos are free.

1. **Re-time the scenes**: siddur book and machzor open, turn and close within one swipe (157.6 to 164.3, 166.6 to 167.9); nusach change and gold letter to windows about half a second each; zmanim seven stops, compass 8 s of little after the gold.
2. **Every handover one shot, picture and words bound to the same place, down and up**: hero to Purim black (28.5 to 29.75); Premium list drops out going up, half the screen black (phone 68.6 to 69.9, desktop 220.9); another day's caption over the Shabbos candles going up (phone 81.9, desktop 263.3); headline over the phone's list going up into the letter (244.3); zmanim to compass empty and blue (106.75 to 109); leather without a headline (y 8000); lone letter (y 10500); the same place shows another picture from above and from below (phone 12400, 14000).
3. **Premium with the craft of the hero**; Kinnos free and paid said in one sentence; "nusach Ashkenaz" beside "Machzorim"; larger type.

Smaller: Netz caption about tallis and tefillin beside 7:17; date letters go black and are lit again (130); small phone: captions cut at the picture's edge, first screen without the app; watch words brown to cream; rating thin.

Not to be lost: the hero, Al HaNissim opening, menorah to leather, letter to windows, compass gold, the watch, books that open the right way, restraint, voice, stability.


## Blind reviewer AC, live v125, 26 December 2026: 8.1 overall

New reviewer, no scores, names of releases or earlier notes shown; laptop, phone and small-phone films of davenapp.com plus own tests.

### Review of davenapp.com: independent creative director

**What I did**
- I watched the desktop and phone films first and wrote my recall before opening any page text.
- I then stepped through the handovers frame by frame, looked over the small-phone film and the supplied stills, and tested the live site.
- The live desktop test covered 12 positions: stop, one 600 px swipe, then the same swipe back. I also timed how long the picture keeps moving after the scroll ends.
- On the live phone size I walked the page down and up in 200 px steps.

**What I could not verify**
- A real iPhone, Safari, real finger momentum, or a real trackpad. Everything here is Chromium with emulated sizes on a machine with no graphics chip.
- Smoothness is judged from the films only.
- I did not test whether the QR code scans.
- I did not run the small phone live. It is judged from its film, and that slow-machine film exaggerates its jumps.
- My full desktop walk was stopped part-way, so desktop reversal rests on the 12 positions and the film.
- There were no script errors and no failed requests in either live run that logged them (12-position desktop, full phone walk).

---

#### 1. Recall, written before reading the page

**Features**

| What I remembered | Saw it or only read it |
|---|---|
| Home screen follows the day: Shacharis, Mincha, dark, candle lighting 4:12, then closed for Shabbos | saw and read |
| Al HaNissim appears in its place on Purim and Chanukah | saw and read |
| Tachanun drops out | read only |
| Tisha B'Av Kinnos, free | both |
| Nusach choice, shown through Kedusha | both |
| Zmanim: next one on top, both shitos, how each is reckoned, offline | both |
| Prayer Compass: turns gold when you face right, Premium | both |
| Today's Hebrew date, and choosing another day | both |
| Tehillim and megillos | both |
| Haggadah and weekly parsha | read only |
| Machzorim, Selichos, Kinnos volume, Daf Yomi beta, English, yahrzeits, cholim list | both, but fleeting |
| Yizkor, Perek Shirah, printing, sync, Tehillim cycles | read only |

**Free and paid**
- The daily siddur is free.
- Premium is $79.99 once, $29.99 a year or $3.99 a month, with 7 days free on the last two.
- English and the Compass are Premium.

**The Watch**
- It has its own siddur, brachos and zmanim, and works offline.
- It showed 58m 08s to Plag with a "Daven Mincha" button.
- It turns as you scroll, and the words light up in step.

**Moments I would see again**
- Candles lighting against the wall.
- The gold resh opening into lit windows.
- The Purim insertion opening inside the text.
- The compass screen turning gold.

**Moments I wished were over**
- The middle of zmanim (9:36 and 2:37).
- The Rosh Chodesh Chanukah hold.
- The plain text stretch before the end.

**What I missed or got wrong (desktop film)**
- **Four nusachim.** I could not say whether it was three or four. Kedusha (66–81 s) shows two wordings and puts three nusachim under one label. "Four" appears only in a small list at about 189–191 s.
- **Aneinu and Nachem**, 42.5–50 s. In the caption, never on the screen.
- **Hallel, Musaf and Ya'aleh V'yavo**, 51.5–66 s. Named only. The phone shows Al HaNissim again.
- **"When your phone goes dark for the night, Daven does too"**, 103.0–103.4 s. On screen about 0.4 s. A lovely idea, lost.
- **Earliest tallis and tefillin at 6:14**, 85–88 s.
- **Hebrew written in English letters**, 179.5–183 s. This matters a great deal to a beginner, and I did not register it.
- **Six zmanim opinions side by side, and personal prayers**, 189–191 s.
- **No account, no ads**, 149–167 s. It is in body copy beside a moving book. It is one of the best selling points and I missed it.
- **What the "Today is" section was for.** I took it for decoration.

---

#### 2. Scores

| | /10 |
|---|---|
| Visual wow and craft | **8.8** |
| 3D | **8.7** |
| Motion smoothness | **7.9** |
| Control under the hand | **7.8** |
| Information gained per screen | **7.2** |
| Clarity and conversion | **7.8** |
| Phone | **7.7** |
| Small phone | **7.0** |
| Type and copy | **8.4** |
| Faithfulness to the subject | **9.0** |
| **Overall** | **8.1** |

- **Visual wow and craft.** The candlesticks, tooled leather, menorah, spines and dawn are real art direction with one light throughout. The page does not hold that level between 124 and 152 s, or from 188 to 197 s.
- **3D.** Metal, leather and compass are excellent. The open siddur is weaker: app buttons printed on paper, near-rigid leaves. On the phone the windows behind the resh read as gold tiles.
- **Motion smoothness.** Tiny movements are clean, with no spikes on desktop. The marks are lost at the handovers.
- **Control under the hand.**
  - The good: stopping is exact. At all 12 positions the picture was identical 1.5 s apart.
  - The less good: the picture carries on after the scroll stops. After a 600 px swipe it kept changing for about 0.7–1.3 s, and in one case 2.1 s. This slow machine inflates those numbers.
  - A swipe down and the same swipe back did not always return the same picture. Four of the eleven usable positions (y 2600, 6900, 9500, 21600) landed one step earlier. At 2600, "Good Shabbos" came back as "Mincha, candle lighting". At 6900, the open Amidah came back as the home screen. The same scroll position can therefore show two different scenes.
- **Information per screen.** The page is about 39.5 screens long. Several screens repeat a fact, while the richest ones (Premium, Tzeis) pass in under a second.
- **Clarity and conversion.** The hero says what it is, that it is free, and gives the button, all in one view. "Get the app" stays in reach. Prices arrive at about 188 s of a 215 s walk.
- **Phone.** Beautifully framed, but with blank rests and crowded passes.
- **Small phone.** Correctly simplified and readable. But text and picture separate: you often see a heading over black, then a picture with no heading. It feels like a reduced site, not a small version of this one.
- **Type and copy.** Calm, confident, plain. "Your phone can stay in the other room" is the best line on the page.
- **Faithfulness.** Shabbos closing the app, a real date, a sefer that opens the right way. It loses a point on the book pages (below).

---

#### 3. Transitions that are broken, blank, doubled, abrupt or stalled

**The one I noticed first: desktop 26.0–29.5 s, hero to Purim (scroll about y 2600–3200)**
- The old headline and App Store badge hang half-faded through a whole rest (26.0–27.2).
- The left two thirds are then black with no words (about 27.4–28.8).
- The hand rests in the middle of the wipe, and the two phones do not register. At 28.3 s the halves are about 8 px apart, with a visible step at top and bottom and a double edge on the right.
- At 29.8 s the Purim room snaps from black to lit in about three frames.
- It shows again on the flick down at 308.45–308.6 s, and on the phone at 8.9–9.6 s.
- This is the first handover a visitor meets, and it is the weakest on the page.

**Desktop, on the way down**

| Second | Fault |
|---|---|
| 42.5–50.8 | Tisha B'Av holds long with very little change |
| 51.5–66 | Rosh Chodesh Chanukah stalls longest and repeats Purim's text |
| 65.9–66.6 | The Kedusha heading crosses the table edge as the camera tilts. Minor |
| 83–84 | Windows are flat rounded gold squares before they become a street |
| 88.9–93.5 and about 98.5 | 9:36, 2:37 and 4:32: near-still picture, only the list and numerals change |
| 102.8–103.5 | One swipe crosses two steps. Tzeis 5:18 is never rested on |
| 106.8–107.0 | The phone slides over the still-visible headline and 5:49 AM |
| 107.15–107.35 | Whole screen empty navy before the compass |
| 117.5–119.5 | "You are facing the Western Wall" appears about 2 s before the screen turns gold. Words and picture disagree at the climax |
| 120–121.5 | "ahead" is cut and faded at the foot of the compass. "the Western Wall" is nearly unreadable on gold |
| 124.5–128.5 | Compass to Today: an ordinary page join through a dark gap. The film's camera stops existing here |
| 128.5–135 and 146–152 | Same again. The tan watch wall meets black as a slab |
| 132.0 | Watch words fade up as a ghost over a light patch |
| 155.6–156.1 | The siddur opens in about 0.4 s |
| 158.6, 160.0, 162.0, 164.6 | Page turns of about 0.2–0.3 s, each followed by 1.5–2 s of near stillness |
| 167.4–168.5 | Book closes, camera pans and the Premium shelf arrives, all in one swipe |
| 174–175 | Selichos about 0.7 s |
| 178.3–179.5 | Daf Yomi about 1 s |
| 183.5–184 | Yahrzeits about 0.5 s |
| 147–152 and 187.6–196 | Where the page simply flows, the film repeats about every third frame. This may be the recording |

**Desktop flicks**

| Second | Fault |
|---|---|
| 254.0–254.2 (up) | Largest single-frame jump. The dive in reverse goes from three gold tiles, to a full slab of gold, to the resh in three frames |
| 246.9 (up) | A dark, half-transparent zmanim list fills the screen while passing into the compass |
| 326.8, 329.1, 334.6 (down) | Single-frame scene changes. 5:49 to 7:17 swaps the whole phone, dark to light, in one step |

**Phone**

| Second | Fault |
|---|---|
| 9.2–9.4 | Black headline area, doubled phone edge |
| 10.3–10.5 | The Purim zoom jumps |
| 16.3–16.6 | Two headings ghosted over each other ("The day changes" and "Kedusha opens") |
| 16.9–17.4 | The phone covers half the gold words as they rise |
| 21.2–21.8 | The words run over "Sefard, Edot Mizrach and Chabad". The dive is only 4–5 distinct pictures, and the gold is a seamed slab |
| 22.0–22.2 | **A rest that contradicts itself**: the words say "Alos 5:49 AM" while the phone already shows 7:17 on a light screen |
| 26.3–26.5 | The phone covers the end of "already there." |
| 27.2–27.4 | **Whole screen blank navy.** The supplied still `phone-home-12` is this frame, so a thumb can rest on an empty screen |
| 33.2–34 | Today and Watch headings stacked, with black between |
| 40–41 and 64–64.75 | Rests in black gaps |
| 42.1 and 47.8 | The cover opens and closes in 1–2 frames |
| 43–47.5 | The right page is blank paper, cut by the screen edge |
| 48.9–49.5 | No words at all between the free shelf and Premium |
| 53.7–57.2 | Five Premium items in 3.5 s. English (55.6–55.9) is effectively invisible |
| Live, y 14,800–15,400 | Four steps in a row were pixel-identical. The Premium shelf is frozen for about 600 px, then everything rushes |
| 79.2, 85.7, 106.9 (flicks) | Hard single-frame cuts |

**Small phone**
- 4.5 s: the App Store badge slides under the header, colliding with "Daven".
- 8.5–9.5 s: the Shabbos phone is cut in half above the next heading.
- 19.5–21.5 s: about 2 s of mostly black around "5:50 AM", then a heading-less window.
- 27–28.5 s: the compass is cropped to a fragment, with "…ern Wall" cut off at the left edge.
- 34.5–35 s: mostly empty black.
- 41.5–45.5 s: Premium is a text list with no picture beside it.

---

#### 4. The three changes that would raise the overall score most

##### 1. Rebuild the two bad handovers, and forbid an empty or contradictory rest
- **Hero to Purim.**
  - Use one phone, not two: same shell, camera and pixels. Wipe only the screen and the room light across it.
  - Keep the candles visible until morning light from the Purim window reaches the wall behind them.
  - Bring the new headline in at the same spot as the old one leaves. Never have fewer than one headline at 80% strength or more.
  - Raise the room light over at least a third of the swipe, not three frames.
- **Zmanim to compass.**
  - Clear the headline before the phone passes over it.
  - Let the dark phone screen become the compass phone's screen, with the gold ring's rim already glinting. Never plain navy.
- **A standing rule.** No resting position may be blank, half-wiped, or show words that disagree with the phone. Test every resting step on the phone by still. Today at least the 27.3 s and 22.1 s phone rests fail.
- **Reversal.** Make the resting step depend on scroll position alone, so a swipe down and back returns the same picture.

##### 2. Re-pace: take time from the repeats and give it to the riches
- **Cut.**
  - Shorten 9:36, 2:37 and 4:32 to two rests.
  - Halve the Tisha B'Av hold.
  - Remove the frozen phone stretch at y 14,800–15,400.
- **Replace the repeat.** On Rosh Chodesh Chanukah, open Ya'aleh V'yavo or Hallel, not Al HaNissim again. That proves "the siddur knows what today is" with two things falling on one day, the hardest case and the best argument for the app.
- **Give Tzeis its own full rest.** Let the room and phone go dark together, with that sentence alone on screen.
- **Slow the book.** Spread the cover over about 60% of a swipe and each leaf over at least half. Let the paper bend and catch light. Use three turns, not four.
- **Give Premium one swipe per item.** Give Daf Yomi, English with transliteration, and yahrzeits a real rest each. If that is too long, show four well and list the others.
- **Show four nusachim.** Name all four under the gold words, lighting each in turn.

##### 3. Carry the camera through the second half, and make the offer earlier
- **Join the scenes.**
  - From 124 s the film turns into a web page.
  - Let the lit wall above the compass become the wall where the gold date hangs.
  - Let the same sunlight cross to the stone behind the Watch.
  - Let the watch wall's shadow become the bookshelf.
  - The materials already match, so only the joins are missing. On the phone, close every black gap longer than about a quarter of a screen.
- **Bring the offer forward.**
  - Put "Free. No account. No ads." in the hero, beside the badge, in place of the smaller grey line.
  - Put a single price line where Premium is first mentioned at the compass: "Premium from $3.99 a month, or $79.99 once".
- **Shorten the text stretch at 188–197 s.** Make it one composed free-and-Premium view with a picture, so the dawn follows directly.

##### Smaller faults
1. Pages bearing the Name are curled, darkened and covered by the next leaf or cover: desktop 155.9, 158.6, 160, 162–164.6 s and phone 43–45.75 s. By the site's own rule ("never faded, cropped or covered") this fails as worded. Choose passages without the Name for turning leaves, or have the owner rule on it.
2. App controls (back arrow, bookmark, chevrons) are printed on the paper pages. Keep the text authentic, but reconsider the book as its carrier, or present it plainly as a screen.
3. Megillas Esther sits inside a volume titled סידור.
4. "English is part of Daven Premium." appears as an orphan line under Kedusha and again under the closing call to action. The last thing before the button should not be a restriction.
5. The QR code turns brown under the sunrise glow (from about 209 s). Keep it black on white, above the light.
6. The Watch scene is summer (22 Av, Plag 6:38) while the phones say December.
7. The compass's "to your left" and "ahead" are always half off the bottom edge.
8. "Today is 16 Teves" needs one line saying why it is there.
9. The subtitle over the bright arch on the phone (16.6–17.0 s) loses contrast.
10. The zmanim list on the phone in the desktop scene is too small to read. Trust three large rows.
11. 5.0 from 16 ratings is honest but thin. One real review sentence would do more.
12. The Contact page shows a personal Gmail address. An address at the site's own domain would suit this level of finish.
13. The FAQ and Support pages are long and dark beside the homepage. The Chanukah page, lighting night by night, is the best of the inner pages.

---

#### 5. What must not be lost
- The hero: one room, one phone, the day passing over the wall, candles lighting, and the app closing for Shabbos. It explains the product without a word.
- The Al HaNissim insertion opening inside the text (34–35 s). The clearest product proof on the page.
- The gold letters in leather, the change of nusach, and the resh opening into lit windows. This is the signature on desktop.
- The compass turning gold as the wall lights.
- Today's real Hebrew date in gold, and "Good Shabbos. Daven rests until it's over."
- The Watch turning while its words light in step.
- The dawn ending on Modeh Ani.
- Native scrolling, nothing playing by itself, exact stillness when the hand stops, and clean response to tiny movements.
- The quiet copy and the honest "Free for everyone / Also in Premium" lists.

**Verdict.** The first half contains five or six moments I would be proud of. I would not yet put my name on the whole, because the first handover is visibly broken, a phone can rest on an empty screen, and the second half stops being a film. All three can be fixed without inventing anything new.

My working frames and scripts are in `/tmp/claude-0/s/286183541315/scratchpad/critic-ac/own/`. I changed nothing outside that folder and did not submit the contact form. No remembered facts about the user were used.


## Reviewer AE, blind, on v127 (release 40): overall 8.6

# Review of davenapp.com

**Verdict: 8.6 overall.** The first half is close to world class. The second half is a good shop display. The phone version is well made but hurried at its best moments. I would not yet put my own name on it.

#### How I looked, and what I could not verify

- **No playback.** I read the films as frame sheets, not as moving video.
  - The way down: 2 frames a second for all three films, 10–15 a second through the main handovers, and frame differences at 30 a second.
  - The flick, tiny-movement and return parts: coarser sheets. I sampled these and did not go through every frame.
- **Smoothness** is judged from those films, not from my live runs.
- **Emulation only.** Everything was Chromium with emulated phone sizes. I could not check a real iPhone, Safari, a real trackpad, heat, battery, or memory.
- **Momentum.** My live touch flicks moved exactly as far as the finger and never coasted. How a flick coasts on a real phone is unverified.
- **Not tested:** reduced motion, screen readers, the contact form (not submitted), and the App Store link past the badge.
- **Other pages** were seen only as still pictures.

---

#### 1. What I remembered, written before reading the page text

**Features seen working**
- The siddur follows the hour: Shacharis 8:02, Mincha 1:40, eight minutes to candle lighting at 4:04, closed for Shabbos at 4:20.
- It follows the day: Purim, Tisha B'Av, Rosh Chodesh Chanukah.
- Four nusachim, shown through Kedusha.
- The next zman, with how it is reckoned.
- The prayer compass.
- The Hebrew date, with another day to choose.
- The Watch.
- A free book: Shacharis, Mincha, Maariv, Tehillim, Megillah.
- A Premium shelf: machzorim, Selichos, Kinnos, Daf Yomi beta, English, yahrzeits, cholim.

**Features I only read about:** Haggadah, parsha, calendar, offline, no account, no ads, sources named, dark at night.

**Free, paid, prices**
- Free: daily siddur, Tehillim, zmanim, Watch.
- Premium: $3.99 a month, $29.99 a year, $79.99 once. Seven days free on the monthly and yearly plans.

**The Watch:** a siddur list with Mincha marked "now", then brachos, zmanim, and a countdown to Plag with "Daven Mincha". It has its own siddur and works offline.

**Moments I wanted again**
- The candles taking over from the daylight, then the shaft of light that sweeps in Purim.
- The gold reish becoming lit city windows.
- The compass turning gold in front of the Wall.
- The siddur opening.

**Moments I wished were over:** the Premium shelf, the hold on Tisha B'Av, the middle of the zmanim.

**What I missed or got wrong**

| Missed | Where it went by |
|---|---|
| Six zmanim opinions side by side, Tehillim cycles, Yizkor and memorial prayers, personal prayers, Perek Shirah, printing and export, sync | One text list, desktop 3:55–3:57, phone 1:01–1:02. None is ever pictured. |
| "If you forgot Al HaNissim, see the law", one of the best reasons to trust the app | Only inside the phone screen, desktop 0:43–0:48 |
| The compass price | Small line, desktop 2:09 |
| Machzorim are Nusach Ashkenaz only | Desktop 3:18 |

---

#### 2. Scores

| | /10 |
|---|---|
| Visual wow and craft | **9.0** |
| 3D | **8.8** |
| Motion smoothness | **8.5** |
| Control under the hand | **8.5** |
| Information gained per screen | **7.8** |
| Clarity and conversion | **8.7** |
| Phone | **8.4** |
| Small phone | **7.6** |
| Type and copy | **8.7** |
| Faithfulness to the subject | **9.3** |
| **Overall** | **8.6** |

**Control, in detail**
- *Tiny movement:* very good in the hero. The shadow crosses the wall a little at a time (desktop 5:42–5:57). It is dead inside the holds listed below.
- *Ordinary swipe:* good on desktop up to the books, where some swipes return almost nothing. On the phone one swipe can swallow a whole transformation.
- *Flick:* scenes stay coherent; I saw no blank or broken landing in the parts I sampled.
- *Stopping:* the page stops dead and the finished picture then holds still. In my live runs the picture went on easing for roughly 0.6–1.5 s after the hand stopped. My machine was slow, so measure that on a real device.
- *Reversing on desktop:* 8 of 8 positions gave the same settled picture from above and below.
- *Reversing on the phone:* not always the same. In a pass every 100px from 300 to 3300, two of 31 positions settled differently by direction: 700 (1:40 or 4:04) and 1700 (Shabbos or Purim). A separate check at 2151 gave the Amidah from above and the home screen from below. It looks like switch points with separate up and down thresholds. Few visitors will notice, but it is not strictly "back the way it came".

---

#### 3. Broken, blank, doubled, abrupt or stalled transitions

**First noticed: desktop 0:34.5–0:35.0, hero to Purim** (scroll about 3400–3800). The light sweep is beautiful, but the new headline appears as chopped white scraps on cream, unreadable. At 0:35.0 the bright sweep drops to the dark text side, the largest single-frame jump of the way down.

**Desktop**

| Time | Fault |
|---|---|
| 0:43–0:47.5 | Purim hold, almost still |
| 0:50 and 1:04 | Sets change in about 0.3 s. At 1:04.0–1:04.3 the caption still says Tisha B'Av over the Chanukah set. |
| 1:00.2–1:03.3 | Tisha B'Av: no measurable change. The clearest stall in the first half. |
| 1:06–1:11, 1:12.5–1:17.5 | Chanukah, nearly still |
| 1:25.3 | Headlines briefly doubled during the drop to the green leather |
| 1:41.5–1:44 | The reish: foil goes soft and molten when it fills the screen. The windows first read as flat gold stickers. All over in about 2 s. |
| 1:54.5 | Two zmanim rows collide while the list reorders |
| 2:08.9–2:09.0 | Zmanim to compass: a ghosted double exposure of list and arrow. The weakest handover on the site. |
| 2:28–2:37 | Compass, date and watch become an ordinary stacked scroll, with two headlines, a date field and a badge in view and text sliding under the bar |
| 2:54–3:01 | Bright sand, black band, then books. Abrupt after what came before. |
| 3:05.0–3:07.3, 3:07.8–3:09.7, 3:11.7–3:13.0, 3:13.6–3:15.3 | Open siddur holds, nothing moving |
| 3:17.0 | Left text column blank for an instant |
| 3:35.1–3:37.6, 3:38.9–3:40.3, 3:45.2–3:48.4 | Premium shelf stalls |

Live, the same dead stretches showed as almost no picture change over 200px of scroll. They end at 2800, 20600, 21800, 22400, 23000, 23200 and 23800.

**Phone (390)**

| Time | Fault |
|---|---|
| 0:09.8–0:10.0 | Purim wipe: old and new headlines on top of each other |
| 0:10.4–0:10.7 | Zoom into the Amidah, over in a blink |
| 0:12.1–0:12.5, 0:14.1–0:14.4 | Sets change in about four sampled frames (at 10–15 a second). Caption blank for a moment. |
| 0:17.6–0:17.9 | Dips almost to black before the gold letters. The phone covers the gold line as it arrives. |
| 0:21.5–0:22.07 | Headline over the giant letters, then foil to windows in about three sampled frames. The biggest jump in this film, and the signature moment is thrown away. |
| 0:26.7–0:27.0 | The phone slides over "The day is over, and tomorrow's first zman is already there" |
| 0:27.4–0:27.7 | Same ghosted list and compass as desktop |
| 0:35–0:39 | "Your phone can stay" is cut under the bar for the whole watch scene, so only "in the other room" can be read |
| 0:42.5–0:49 | Siddur cropped at the right, its facing page blank, a large black space under the badge |
| 0:56.5 | "Premium benefits" fades out under the picture |

I measured no stalls on the phone. Its problem is the opposite: haste.

**Small phone (320)**
- 0:00–0:02.5: a fallback serif, then a visible font swap.
- 0:10–0:12: the pale "Purim" label over gold is hard to read.
- 0:39–0:42: the siddur scene is only closed books.

---

#### 4. The three changes that would raise the score most

##### 1. Rebuild the books and Premium part as three moments, not a list of seven
Free book plus shelf is about 9,900 of 33,100px, 30% of the page. Seven items share one composition, and only the machzor truly does anything.

- Cut the section by roughly half, to about 5,000px.
- **Moment one, the Yomim Tovim.** The machzor comes out and opens. Selichos and Kinnos open behind it in the same movement, each to its real screen.
- **Moment two, English.** The Hebrew page stays still and the translation arrives line by line beside it, tied to scroll.
- **Moment three, the people you daven for.** Yahrzeit and cholim list together, with a yahrzeit candle lighting as the date is entered.
- Daf Yomi beta becomes a line of text.
- Give one freed step to **six zmanim opinions side by side**. It is a strong paid feature and is currently invisible.
- Rule: no 200px of scroll without a visible change of picture.

##### 2. Make the open siddur a real book
This is the emotional centre and the least physical object on the site. It floats, near black, with flat pages.

- Model a page block with visible edges, a gutter, pages that curve as they turn, and paper with slight show-through.
- Rest it on the lit wooden table with a contact shadow, using the hero's window light.
- Turn to the Haggadah as well. It is promised and never shown.
- On the phone, fit the whole book in the frame, print the facing page, and close the black gap.
- Turn pages so that no leaf or cover passes across a page bearing the Name mid-movement. At desktop 3:02.5 and 3:13, and phone 0:43–0:46, covers and leaves cross printed text.

##### 3. Repair the handovers, and slow the phone at its best moments
- **Zmanim to compass:** replace the dissolve with one physical act. The phone tips flat from the windowsill onto the stone, its screen goes dark, and the arrow rises out of the glass.
- **Compass to date to watch to books:** compose it as one passage. The gold of the Wall becomes the light behind ט״ז, the same light slides onto the watch, then sunset takes the sand down to the bookshelf. One headline in view at a time.
- **Phone:** give reish-to-windows about three times its present scroll, and the Purim zoom about twice.
- **Everywhere:** the old headline is fully gone before the new one starts, and no words appear inside the light sweep.
- **Watch on phone:** pin the scene lower so the full headline shows.

##### Smaller faults
- The zmanim scene has seven states, and three (9:36, 2:37, 4:32) look alike in tan. Give each its own light or drop one.
- Text on the phone in the zmanim scene is too small to read on desktop. The Daf Yomi page is unreadable.
- The machzor cover covers the phone at desktop 3:19.5–3:22.
- "English is part of Daven Premium" and the compass price are too quiet for facts about money.
- "What's free, and what's Premium" repeats much of what the shelf just said.
- At the dawn ending, "Or scan with your iPhone" and the ratings lose contrast over the sun (desktop 4:14–4:19). The phone's lower text fades into the footer.
- "5.0 from 16 US ratings" is honest, but a small number to put beside the badge in gold. One real sentence from a user would do more.
- Phone, 1:06–1:07: the closing words arrive well before the phone does.
- Small phone: words and pictures are separated by long text blocks, the hero needs a scroll before the phone appears, Premium has no pictures, and "Get the app" takes a large share of the bar.
- Spellings differ between site and app screens (Shacharis/Shacharit, Mincha/Minchah). I know this is deliberate, but a newcomer sees them side by side in the first five seconds.
- The contact page gives a personal Gmail address. An address at the site's own domain would suit the rest.
- Inner pages are handsome and consistent. Contact, support and share are ordinary below their first picture.

---

#### 5. What must not be lost

- The hero: real candlesticks, window light that moves with the hour, and the phone closing itself for Shabbos. It explains the product without a word.
- The App Store badge, price and platform visible at once on desktop and at 390.
- The light sweep into Purim. Fix the words, keep the light.
- The single camera move from the table down to green leather and gold letters.
- The idea of the reish becoming windows.
- The compass going gold as the Wall lights. The best union of feature and image here.
- The watch turning while its words light up in the sentence. The clearest feature explanation on the page.
- Real app screens, plain prices, no autoplay, native scrolling, and full reversal on desktop.
- The restraint: one light, few colours, a calm serif, and no kitsch. It looks made by people who daven.
- The Chanukah page's menorah lighting night by night, and the Tehillim page's gold date.

## Reviewer AD, blind, on v126 (release 39): overall 8.3

# Independent creative-director review: davenapp.com

Seconds refer to the film named: D = desktop.mp4, P = phone.mp4, S = small-phone.mp4. "Live" means my own test in Chromium at 1280×800, 390×844 and 320×427.

#### Verdict
**Overall 8.3.** This is rare work: real light, real objects, real subject knowledge, and a headline that is the product. It is not yet work I would sign beside the best in the world, for three reasons:
- The pace is uneven. The dullest pictures hold for 4–6 s, while the best moments and half the feature list pass in under 1 s.
- Captions and device screens often disagree.
- The second half falls from one continuous film into separate blocks with black between them.

#### 1. What I remembered after one viewing (written before I read the page text)

**Features seen and read**
- The right tefillah for the time of day (Shacharis, then Mincha).
- The candle-lighting countdown, then the app closing for Shabbos.
- The day's additions: Al HaNissim, kinnos, Rosh Chodesh Chanukah.
- Kedusha by nusach (four of them).
- Zmanim from alos to tzeis with named opinions, going dark at night.
- The compass that turns gold.
- Today's Hebrew date, with a choice of another day.
- The Watch.
- A free siddur, Tehillim and megillah.
- A premium shelf: machzor, selichos, kinnos, Daf Yomi beta, English, yahrzeits, cholim list.

**Read only, never seen:** Haggadah, parsha, offline, no account or ads, text sources, yizkor, Perek Shirah, printing, sync, Tehillim cycles, six zmanim opinions.

**Free or paid**
- Free: the daily siddur in four nusachim, all Tehillim, zmanim and calendar, megillos and Haggadah, Tisha B'Av kinnos inside the davening, and the Watch.
- Premium: $3.99 a month, $29.99 a year or $79.99 once, with 7 days free on the first two. I remembered this correctly.

**The Watch:** siddur list, brachos, zmanim, then "58m 08s" to Plag with a "Daven Mincha" button. The matching words light up in the sentence as it goes.

**I would watch again:**
- The bar of light carrying Friday night into Purim.
- The resh turning to gold and then to lit windows.
- The stone and compass turning gold.
- The siddur opening.

**I wished these were over:**
- The three near-identical "Good morning / Shacharit" close-ups.
- The last premium items.
- The long dawn at the end.

**What I missed or got wrong**
- Netz 7:17 (D 99.75–101.5) and Mincha Ketanah 2:37 (D 106.25–107.5) flew by.
- Selichos (D 195.75–196.4), Daf Yomi (D 200.75–201.5) and Yahrzeits (D 205.75–206.5) each got about 0.7 s.
- I missed that "English with the Hebrew" includes transliteration.
- I missed "Tachanun is gone" and "When your phone goes dark, Daven does too".
- I nearly missed that the compass is Premium, because it is only in small print.
- The small print on the Good Shabbos screen is unreadable.
- On the phone, Latest Shema lasted under 0.3 s (P ~23.25), and candle lighting at 4:12 about the same (P 7.25–7.5).

#### 2. Scores

| | /10 |
|---|---|
| Visual wow and craft | 8.8 |
| 3D | 8.6 |
| Motion smoothness | 8.1 |
| Control under the hand | 7.6 |
| Information gained per screen | 7.8 |
| Clarity and conversion | 8.6 |
| Phone | 7.9 |
| Small phone | 7.7 |
| Type and copy | 8.7 |
| Faithfulness to the subject | 9.1 |
| **Overall** | **8.3** |

##### Control: what I tested
- **It is truly scroll-driven.** Nothing plays when you arrive and leave it alone. The page scrolls natively: 30 px moved 30, 500 moved 500, 2,500 moved 2,500. Space, PageDown, arrows, Home and End all work.
- **Tiny movement:** right. The light creeps and candle shadows slide in proportion (D 310–325). In the resting parts of the zmanim list and on the watch, 30 px changed nothing visible.
- **Going back is not always the same.** At the same scroll position the settled picture depends on the direction you came from. Of 22 desktop stops, 18 matched exactly or almost exactly; 4 showed a different picture. On the phone, 5 of 16 differed. All 16 small-phone stops matched.
  - y 5500: the kinnos page coming down, the home screen coming back.
  - y 24000: "Premium benefits" coming down, "The daily siddur is free" coming back. A nudge of 30 px down and 30 px up is enough to flip it.
  - Phone y 3055: Chanukah coming down, Tisha B'Av coming back.
  - It looks like a deliberate settle to the nearest pose in your direction. In the hand it reads as the page changing its mind.
- **Stopping:** the scroll position stops at once, but the picture carries on to its pose. On the phone at y 1700, my finger stopped on Good Shabbos and the page then played the whole light bar into Purim by itself. I measured 0.4–2.2 s of run-on. This computer inflates that figure, but the behaviour is real.

##### Pace, scene by scene

| Scene | Tiny | Ordinary swipe | Hard flick |
|---|---|---|---|
| Hero, Friday | right | right, about one time of day | fine |
| Day changes | right | desktop too slow in the close-ups; phone too fast (all of Purim in one swipe) | phone pumps in and out |
| Kedusha | right | slow start (~5 s nearly still), then the resh too fast | resh is a blink |
| Zmanim | right | desktop skips every other zman; phone plays four in 1.5 s | captions lose the list |
| Compass | right | right, but the payoff comes late | right |
| Today | plain scroll | plain scroll | plain scroll |
| Watch | right | **the best pace on the site**, one state per swipe | skims past |
| Free siddur | right | opens in under 1 s, too fast | flashes past |
| Premium shelf | right | two items per swipe, too fast | unreadable |
| Finale | right | ~14 s with little event, too slow | fine |

**Small screens:** scenes move with the page instead of holding. That is calm and stable, but many rests fall between two compositions.

#### 3. Broken, blank, doubled, abrupt or stalled

**The first one I noticed: D 29.67–29.93.** The light bar wipes one headline into another of a different size and position. For about 0.3 s it reads as gibberish ("The sidd|ges, / iddur / with it"), and the last piece jumps. The same happens at P 9.75–10.1, with stray letters left at the left edge. It spoils the best transition on the site.

**Desktop**
- 30.5–31 and 41.7–42: the megillah case ghosts, half-faded, beside the text.
- 37.25–41.25: about 4 s stalled on Al HaNissim.
- 43.0–43.2: caption blank and room empty. The candle jumps from the right of the phone to the left.
- 44.25–48.25: Tisha B'Av home close-up still for 4 s, with its candle out of frame.
- 53.25–54.05: the caption still says "Tisha B'Av" while the phone and menorah are already Chanukah. This is the worst mismatch in tone on the page.
- 55.75–62.5: about 6.5 s nearly still. The menorah is cut down to one to four floating candles.
- 70–74: the desk edge runs through the caption.
- 76–81.25: engraved letters almost still, and the "Ashkenaz" label only arrives at the end.
- 87–88.2: one Kedusha turns into the other through a murky grey dissolve.
- 94.93–95.0: a one-frame break from solid gold to panes. The third pane shrinks and fades (95.8–95.95) instead of landing as a window.
- 101.5 and 117.75: list rows clipped mid-roll. At 275.0, going up, the caption says 9:36 while the phone highlights 7:17.
- 122.73–122.87: the zmanim list ghosts over the compass.
- 131–133.5: "is to your left" while the arrow is almost straight.
- **133.75–136: the text says "You are facing the Western Wall" but the screen stays dark for over 2 s**, next to copy promising gold "the moment you face".
- 141.75–152: black gap, headline cut under the nav, then another black band before the Watch. At 145.5 the Hebrew-date letters come in dark with a hard vertical edge.
- 149.5: the watch headline flips from white to dark over stone, briefly unreadable.
- 167–175: watch cropped under the nav, then black, then books.
- 178–178.75: siddur opens in under 1 s. Turning leaves are cropped by the nav at 185.0 and 187.25.
- 190.53–190.93: left column blank and the picture nearly empty.
- 192.5–194.25: the machzor is pulled out, opened at Kol Nidrei and closed again in one swipe.
- 220.75–231.5: stalled finale. "Or scan with your iPhone" loses contrast against the sun (232–238).

**Phone**
- 10.4–10.65: the phone leaps from small to filling the screen in 0.25 s. The same pumping comes at about 12.1, 13.0–13.05 (large to small between frames 0.05 s apart), 13.9–14.05 and 14.6.
- 16.65–17.35: "Kedusha opens…" rests over the menorah room with no letters on screen. At 17.45–17.75 the phone covers the engraved words.
- 21.35–21.9: the whole resh-to-windows change takes about 0.5 s. The largest jump in the film is at 21.77.
- 22–25.75: captions run ahead of the list. At 24.0 it says Shkiah with 2:37 lit. Going up at 84.75–85.25 it says "Alos 5:49" over a daylight list with 9:36 lit.
- 26.25–26.5: the growing phone slides over its own caption. At 27.2–27.4 the list ghosts over the compass.
- 29.75–30.25: "You are facing" over a dark screen again.
- 32.0–33.75: rests on two half compositions. At 38.75–39.5 it rests on the watch with its heading gone. At 40–40.75 it rests on black.
- **44.5–44.7 and 43.1–43.2: a real rendering fault.** The turning leaf has a stair-stepped, torn bottom corner, and a scrap of the old page's text shows through the bottom. I confirmed it frame by frame.
- 43.25–48.1: the right-hand page is blank cream.
- 48.7–48.9: the lower half of the screen is empty.

**Small phone**
- 8.4–9.6, 14.8–15.6, 19.6–21.6, 26–28 and 42–42.4: rests between compositions, with a cropped picture above and a headline cut below.
- 21.2–21.6: rests on half of "5:50 AM", cut by the nav.
- Two different alos times sit a swipe apart: live "5:50 AM", then "5:49 AM" in the scene.
- 40.4–41.2: the siddur never opens. At 41.6–45.6 the premium list is plain text with no pictures.

**Live**
- **The "Premium" link in the nav lands on the wrong thing.** Clicked from the top, it passes a blank dark screen (seen at 0.6 s) and settles at y 22758 on the open siddur under "The daily siddur is **free**, and it stays free". Clicked after "Features", it was at the shelf with the whole text column missing 2.5 s later.
- Clicking "Features" lands at y 3540 with the Purim caption half-faded.

#### 4. The three changes that would raise it most

**1. Re-pace so that every rest is a finished statement.**
- Give one ordinary swipe to each premium item, each zman, the siddur opening, the machzor opening and the resh-to-windows change. Two swipes for the last one: fill with gold, then become the city.
- Pay for it by cutting the three held home-screen close-ups to under a second, or going straight to the one line that changed. Give each day its own camera: Purim close, Tisha B'Av low and still, Chanukah wide with the whole menorah.
- On the phone, never change scale by more than about a third per swipe, and cut Purim's zoom to one move.
- Take a third out of the finale.
- Make each scroll position settle to one picture, whichever way you came, and let nothing cross a scene boundary after the finger stops.

**2. Lock words to pictures, starting with the compass.**
- Use one trigger for caption, device screen, highlighted row and object. No caption may change before its picture.
- Flood the compass with gold on the exact frame the text becomes "You are facing the Western Wall". Drop "to your left" once the arrow is within about 20°. Tilt the camera up so the words on the phone can be read.
- In the light bar, give both headlines the same size and baseline, or fade the first fully before the bar reaches it.
- Fix the Premium link so it lands on "Premium benefits", fully lit.

**3. Finish the second half to the standard of the first.**
- Replace the black gaps between compass, Today, Watch and books with real handovers. For example, the Wall's light becomes the patch on the plaster behind the date, the same patch falls on the watch's stone, and the watch's low sun crosses to the bookshelf.
- Rebuild the open siddur. It needs printed pages rather than app screens with back buttons, visible page thickness and a shadow on the desk. The opening should be slower, and leaves should not be cut by the nav.
- On the phone, put text on the right-hand page and repair the torn leaf. On the small phone, let the book open at least once.

##### Smaller faults
- The compass being Premium belongs beside its headline, not in small print.
- "The page on the phone is shown with English, which is part of Daven Premium" is a flat last note beside the final button. Show the free Hebrew page there instead.
- "5.0 from 16 US ratings" is honest but thin. A quoted review would do more.
- The app's "Shacharit / Minchah" sits beside the site's "Shacharis / Mincha". It is authentic, but a newcomer may stumble.
- The orange volume is always hidden behind the phone. The last three premium items change nothing on the shelf.
- The zmanim small type on the phone screens is unreadable at rest on mobile.
- 39.5 screens is long on desktop. Change 1 should bring it down, not up.
- Names of Hashem: I saw none faded for effect. Turning leaves and the cover do pass over text containing them (D 178.5, 184.75, 187.25, 190). That is natural for a book, but the owner should decide it knowingly. The torn leaf on the phone (P 43.1–43.2) is less defensible.

#### 5. What must not be lost
- "The siddur that knows what today is", and the whole Friday hero: one candle-lit day under your finger, ending with the app closing itself for Shabbos. It is the best product idea on the page.
- The bar of light, the resh becoming the lit city, and the dive from the zmanim list into the compass (D 121.7–123.1).
- The objects: silver candlesticks, megillah case, lone candle, menorah, tooled leather, Yerushalayim stone. Nothing generic, nothing kitsch.
- The Watch scene's pace. Make it the model for every other scene.
- The date picker. It gives real answers: Purim, Tisha B'Av, and "Daven rests on Yom Kippur".
- The plain free and Premium lists, clear prices, and an App Store button always in reach.
- Native scrolling and the quiet. Nothing shouts.
- The sub-pages share the same light. The sealed envelope on Contact is lovely.

#### What I could not verify
- **Real devices:** no real iPhone, Safari, trackpad or graphics chip. Phone sizes were emulated in Chromium. Momentum, notch and toolbar behaviour are untested.
- **Smoothness:** judged from the films, not my live runs. In the flat desktop stretches (about D 143, 168–173 and 210–214) every second to fourth frame repeats. I can't tell whether that is the site or the recording.
- **Not tested:** reduced motion and sound-reader use. I did not submit the contact form. I only glanced at the first screens of most sub-pages.
- The blank screen after clicking "Premium" may be shorter on a fast machine. The wrong landing place is not a matter of speed.

I changed nothing outside `/tmp/claude-0/s/286183541315/scratchpad/critic-ad/own/`. The evidence is there: `recall.md`, plus `z/book.png` (torn leaf), `live/prem.png` (Premium link), `live/cmpd.png` and `live/cmpp.png` (same position, two different pictures), and `live/nud.png` (30 px nudge test).


## Blind reviewer AK, live release 48 (v135), 28 December 2026: 8.5

Wow 9.0, 3D 9.1, motion and handovers 8.3, control by the scroll 8.4, information per screen 7.7, clarity and conversion 8.8, phone 8.4, small phone 7.4, typography 8.3, faithfulness 9.1. (Saw the working rules of the repository in its context, no earlier score.)

Holding it back:
- **A. Handovers that rest on nothing.** One swipe can end inside one: the Watch cut by the bar over bare stone without words; the words "Western Wall" cut, without words; two half scenes; a cut candle over a second one like it. On a phone the lower half black.
- **B. Facts an ordinary swipe skips.** Latest Shema with the six opinions, Tehillim and Megillas Esther in the siddur, Kinnos.
- **C. The second half is long and says things twice.** The free list and the price stand there twice; the daf, calendar and cholim pages are too small or dark to read. About a quarter less.

Smaller: on a phone Al HaNissim stands double in Ya'aleh V'yavo for a moment, and the phone covers the last word of the gold Kedusha line; the last scene shows behind the Kedusha heading; on the smallest phone Alos stands over daylight; the compass arrow cut at the right edge; a calendar phone cut at the right; Kol Nidrei or the Haggadah at one position, by direction.

Must not be lost: the letter becoming lit windows, the opening's light and "Good Shabbos", Al HaNissim opening, the siddur opening, the compass turning gold, the accuracy, native scrolling, restraint, "no account, no ads".

## Blind reviewer AL, live release 49 (v136), 28 December 2026: 8.8

Wow 9.2, 3D 9.1, motion and handovers 8.7, scroll control 8.7, information 8.3, clarity and conversion 8.6, phone 9.1, small phone 7.8, typography 8.4, faithfulness 9.4, accessibility and robustness 8.8. Recalled no fact wrongly.

What holds it back: (1) hard flicks upward: shelf to Watch cuts and the siddur's heading and button ghost over the stone (desktop 155.3, phone 86.2); Kedusha under the heading of Rosh Chodesh, over the gold letters (169.0, 93.2). (2) after the prices the page is a row of small dark blocks; the yahrzeit phone comes in half out of the frame; the calculator shows nothing of what it gives. (3) stretches that spend scroll: 39 screens on a laptop, the compass about nine movements for one point, a wordless rest between zmanim and compass (57.7 to 58.7).

Smaller: 320x427 first scroll, headline collides with the logo because the header has no backing yet; the App Store button under Today is dulled to grey on desktop; list of Today cut at the fold on landing; zmanim paragraph over the bright sill; Watch heading unreadable for a moment between light and dark (75.9); the same place shows Zmanim going down and Brachos going up on the Watch (1440x900); Kedusha mid-sweep neither wording can be read, device over the gold words on phones; "Or scan with your iPhone" washes out against the sunrise; without JavaScript most scenes are empty.

Not to be lost: opening and the day turning into Shabbos, Al HaNissim pushing the text open, sweep into Purim, gold into windows, ledge down to the bookshelf, siddur opening, correct menorah, the Today picker, the phone composition, honest wording, reduced motion stills.

## AM: blind review of live v137 (28 December), overall 8.6

Fresh reviewer, no earlier scores, films of the live site.

**1. Recall after one viewing**

*Does:* knows the hour and the day, and closes for Shabbos. Puts in Al HaNissim, Kinnos and Ya'aleh V'yavo. Four nusachim with their Kedusha; zmanim offline with the next on top; a compass that turns gold; today's additions with a date picker; a siddur on the Watch; yahrzeits and a cholim list.

*Free or Premium:* I had the split and all three prices right ($79.99, $29.99, $3.99).

*Watch:* siddur, brachos, zmanim, countdown, offline.

*Wanted again:* the sun crossing to candle lighting; the gold resh becoming lit windows; the drop from Watch to books; the compass going gold. *Wished over:* the tables, the Premium list, Rosh Chodesh on Chanukah.

*Missed:* Hebrew written in English letters (desktop about 103.5–105, phone about 55). "A little more to your left" was never readable going down on desktop (about 65.0). I got nothing wrong.

**2. Scores**

| | |
|---|---|
| Visual wow | 9.0 |
| 3D craft | 9.1 |
| Motion and handovers | 8.3 |
| Scroll control | 8.8 |
| Information per screen | 8.2 |
| Clarity and conversion | 8.7 |
| Phone | 8.8 |
| Small phone | 7.7 |
| Typography and layout | 8.3 |
| Faithfulness | 9.2 |
| Accessibility and robustness | 8.5 |
| **Overall** | **8.6** |

*Scroll control:* the page moved exactly with every wheel step. In emulated touch, ten 40 px drags and ten 350 px swipes each way also moved it exactly. One tiny movement plays a small part of a scene, an ordinary swipe about one step, a flick one or two. No scene trapped me.

**3. What holds it back most**

**First: words and pictures collide in the handovers.** This is the first fault I noticed.
- Desktop 57.0–59.75, zmanim to compass: no words for about 1.6 s. Then "Face the right way" fades in cut by the phone's edge, a bright vertical edge crosses heading and paragraph, and the glowing ball sits on the text. The same going up (about 160). On the phone, the copy lies over the phone's top edge (28.5–29.1; upward about 90).
- Desktop 80.2–81.7, Watch: the copy goes out, returns and goes again while the picture barely moves.
- Desktop upward 150.8–153.3: "The daily siddur is free" slides down until its App Store badge is cut off, then reappears at the top. The cream heading also crosses pale stone.
- Two lines cross-fade on top of each other: compass status (desktop 65.0); Purim and Tisha B'Av (phone, about 95.8).

*Do:* one rule everywhere. Old words leave fully, the object passes, new words arrive on a clear ground. Swap status lines without overlap. Fade the Watch copy once.

**Second: it is long and repeats itself.** The desktop page is about 38 screens of 800 px.
- Rosh Chodesh on Chanukah holds about 28.5–37 on desktop (phone 14.3–18) with one app screen and one line of copy; only the camera moves.
- Premium is told as a scene (95–107), then again as a table with prices (108–110.5). A third Premium scene, yahrzeits and cholim, comes after the prices (111–121).

*Do:* halve the Chanukah hold, or use it to show Hallel or Musaf. Put the yahrzeit scene before the prices. Let the table carry only what the scenes did not show.

**Third: the app itself is often too small to read, and the second half goes dark and wordy.**
- Phone screens are small beside the copy: the hero, the "Good Shabbos" explanation (desktop 14.5–16), the Alos list (desktop 48–50, phone 23.25).
- Desktop 107.75–110.5 and 120–125 are near-black text.
- Copy left, device right, amber on brown recurs until scenes blur together.

*Do:* bring each screen close once, as Al HaNissim and the midday zmanim on phone already do. Give the lower half one light scene and one different composition.

**4. Smaller faults**
- Desktop 111–113.5: the calendar scene starts under the previous section's badge and legal lines.
- Phone about 29.33: compass copy dips almost to nothing and returns.
- Desktop upward 163.7–163.8: a gold pane covers half the zmanim heading.
- Small phone (320×427), 42.7–55.3: text only. At 18.7–19.3 Kedusha changes wording while the letters are off screen. The "Purim" label is pale on gold (9.7–11.7).
- At 1280×800, scroll position 17680 rests on the books going down but on the Watch coming back.
- Handovers finish themselves after the hand stops. My machine took 1.5–2.9 s, which its slowness may stretch.

**5. What must not be lost**
- The first screen: what it is, free, rating and App Store at once.
- The sun reaching candle lighting, then the app closing for Shabbos. This is the best idea here.
- Al HaNissim opening in its place; the embossed Kedusha; resh into windows; the compass turning gold into today's real date; the drop to the books; the turning pages.
- Real screens and plain Free and Premium labels.
- Native scrolling both ways, and the steady "Get the app".
- Reduced motion: whole, readable still scenes on a page about a third as long.
- The subpages. The Chanukah menorah and the live zmanim table are useful in themselves.

**6. What I could not judge**
- Safari, a real iPhone, real trackpad or finger momentum: this was Chromium with emulated phones, and my touch tool produced no momentum. True smoothness I judged only from the films.
- Screen readers and measured contrast. I saw a skip link, sensible headings, hidden canvases and a sensible Tab order.
- Subpages in motion (stills only), the contact form (not sent), and whether every app screen matches the current app.
- Once, after a scripted jump, the compass showed no words for over 3 s. I could not repeat it in three tries, so I do not count it.

## Review AP: live v140, 29 December 2026: 8.8

Blind, from recordings and the live page, without earlier scores. Visual wow 9.2, 3D 9.1, motion 8.7, scroll control 8.0, information per screen 8.5, clarity and conversion 8.8, phone 8.8, small phone 7.8, typography 8.7, faithfulness 9.4, accessibility 8.4.

**Three biggest:** (1) some passages play themselves and do not run back at the same place: at 1280x800 one 20 px movement at 17,060 carried the whole Watch-to-sefarim passage while the page stood still, Kedusha at 8,590 the same; at rest 17,150-17,300, 20,900, 24,450 and 8,600 show another scene by direction. (2) Fast reversals on the phone collide words and pictures (phone film 91.3-97.1 s: compass copy cut by the phone, "Alos 5:49" over a screen of 9:36, gold windows over zman text, "Purim" over "Rosh Chodesh on Chanukah" and then over the Tisha B'Av screen). (3) The last third loses the film: five Premium items on one shelf (91-104 s), the yahrzeit scene comes by plain scroll through black (104-107), calculator, table, prices, FAQ and guides are one strip of text (113-124).

**Smaller:** Alos jumps to 9:36 in a third of a second and sunrise is lost; the machzor closes and becomes a shelf in half a second (93.0-93.5); Rosh Chodesh Chanukah holds for several swipes (28-36); "19 Teves" rises while the compass words fade and the page rests on half-cropped numerals (64.3-66.8); small phone: "Premium benefits" between two similar open books (43-44), Alos 5:51 live over 5:49 sample (19-21.5), mostly text (45-47, 54-72); small supporting text on desktop; flat "Premium benefits"; without JavaScript most pictures after the second scene were black.

**Not to be lost:** the hero day of light, Al HaNissim opening in the Amidah, resh into windows, compass, Watch ledge to sefarim, authentic screens, the free line and plain prices, reduced motion, calm phone layout.

**Answered in v141:** resting by place alone (`tools/hyst.cjs`: 49 of 364 and 39 of 302 places down to 1 and 1); words belong to the picture that is there on fast ways up; the shelf goes dark and the candle is lit in its place; four Premium lines instead of five; the machzor closes in 1.7 s; the sunrise takes 1.9 s. Not answered: the stretch of calculator, table, prices, questions and guides (about two and a half screens on a laptop), small phones, the plain "Premium benefits", pictures without JavaScript.

## Review AQ, live v142 (main 969d134), 29 December 2026: 8.7

Wow 9.2, 3D craft 9.1, motion and handovers 8.7, scroll control 8.9 (8.0 before), information per screen 7.9, clarity and conversion 8.7, phone 8.6, small phone 7.7, typography 8.6, faithfulness 9.1, accessibility 8.5. Recall: nothing wrong; missed Hebrew in English letters and "every text names its source". "The scroll truly drives the scenes", and going back is identical to the pixel.

**The three biggest:** (1) stretches that bring nothing new: Rosh Chodesh on Chanukah holds one caption and passage (desktop 28-36 s), 9:36 AM (48-51 s) and "Alos, tomorrow" (54-57 s) outstay their news. (2) words and pictures part at speed: phone 110.0-110.3 s Tisha B'Av's words over the gold Ya'aleh V'yavo; desktop 206.7 s 9:36 and 4:32 beside the compass; phone 92.4 s the zman heading over the gold panes; desktop 125.37 s the phone of the last scene jumps in one frame; 78.87 and 221.2 s the wash behind the Watch's words switches in one frame. (3) phones are staged with less care: phone 17.0-17.9 s the iPhone lies across the gold words of Kedusha and rests there; small phone 38-42 s the open siddur before the closed one; small phone 21-27 s a live Alos 5:51 and a pictured 5:49.

**Smaller:** `/#today` then Rosh Chodesh prints the date over the compass's words; choosing a day can leave the date heading under the header; "Ashkenaz" rests half faded (desktop 36.8-38.5 s) and Premium grey (phone 58.5-59 s); the first zmanim phone is small and dark; the machzor closes beside an empty column on the way up (desktop 145.5-147.5 s); at 320 px the header is squeezed; "Premium benefits" is flat.

**Not to be lost:** the hero day, the beam into Purim, resh into windows, zmanim into compass, Watch down to the shelf, Al HaNissim in the Amidah, the compass turning gold, the book, the Watch's sentence, plain Premium labels and prices, native scrolling, focus, reduced motion.


## Blind review AR, live v143, 29 December 2026: 8.7

One new reviewer, live site and recordings only, no earlier scores. Wow 9.1, craft 9.0, motion and handovers 8.5, scroll control 9.1, information per screen 8.2, clarity and conversion 8.4, phone 8.6, small phone 7.8, typography 8.4, faithfulness 9.4, accessibility 8.8.

Three biggest: (1) the Premium chapter is rushed on the phone (four benefits in under two seconds at 53.5 to 55.2, then the English page held for two); (2) joins below the best ones: near black before the candle, the zmanim words still beside the compass, a rest with the date cut by the bottom edge, menorah to Kedusha a lurch with cropped letters; (3) the second half repeats itself (four open spreads alike) and says the price too late (7.5 laptop screens after the menu's "Premium").

Smaller: "Ashkenaz" on the gold letters at 1280 by 800; doubled times while the zmanim list changes; a grey smudge on the sill (73.5 to 75.25); Kedusha rests near black on the phone before the light; small phone: Watch leaves before the countdown, Sefard letters unseen, 5:51 beside 5:49, Premium mostly words; small supporting text on desktop; thin proof; personal mailbox; one H2 twice.

Recalled everything important; missed that the machzor is nusach Ashkenaz, transliteration, the parsha, and that every text names its source.

**Answered in v144:** Premium lines weighted alike and longer on the phone; one open spread less (`OVER`, `SPREAD(0)` to `SPREAD(LAST)`); the flame before the dark; zmanim words leave with the camera; the date waits until it can be read whole (`is-coming`); no rest on cropped letters; app pages laid over the last two zmanim changes; a price line under Premium benefits; Watch and Kedusha stay on the smallest phones. Open: the smudge on the sill (stone texture of the render), small text on a laptop, thin proof, the owner's mailbox.

## Blind review AS, live v144 (main b5e6790), 29 December 2026: 8.7

One new reviewer, live site and recordings only, no earlier scores. Wow 9.2, craft 9.1, motion and handovers 8.3, scroll control 7.8, information per screen 8.2, clarity and conversion 8.8, phone 8.8, small phone 8.0, typography 8.7, faithfulness 9.5, accessibility 8.7.

Three biggest: (1) scenes do not always stop when the hand stops, and sometimes run backwards: desktop film 73.7 to 76.3 s the Watch pulls away, comes back and pulls away again; up 211.3 to 214.5 s the same; live at 1280 by 800, stopped at 16,263 px, the picture reversed after about a second; at 19,272 px the machzor shut, stood on the shelf and a phone slid in after the stop; also 8,994 and 10,279 px. Wants: never settle against the last direction, settle only over a few per cent, shorter passages. (2) long, with uneven weight: 28,054 px; the menorah holds 5.5 s with one sentence, the wordless Watch, the Shema zoom; Tehillim gets under a second. (3) the second half is quieter and darker: Premium benefits flat, the daf too small to read, the yahrzeit phone almost black on black, two date tools.

Smaller: the zmanim phone slides behind the heading flicking up (149.3 to 149.7); lower half blank under the machzor flicking up (phone 85 to 86.7); the Watch rests with the date panel and a button still above it (65.5 to 67); the Watch heading changes from white to black by fading (65.8); the bright arch touches the hero heading at 4:04 PM; small phone hero shows only the top of the device; thin proof; "all free" beside Kinnos under Premium.

Not to be lost: hero light, letter to windows, compass out of the phone, ledge to shelf, real screens, the date tool, plain Premium statements, reduced motion.

### Answered in v145

- (1) A scene stands where the hand stops. Every passage that used to finish by itself (Shabbos to Purim, Chanukah to Kedusha on a laptop, the gold letter to the windows, the zmanim to the compass, the Watch to the siddur, the phone beside the candle) now follows the scroll only. What still completes itself is what cannot stand half way: a turning leaf, a light going over two pages, the flame before the page goes dark. It completes the way the hand was going, never back. Measured with `drift.cjs` (stops every 220 px, both ways): places where a picture turned back or ran on, laptop 29 on v144 against 10, phone 33 against 6; the large ones left are scenes that are out of sight.
- (2) Shorter where nothing changed: Tisha B'Av, the menorah, the open siddur, the candle. Laptop page 28,054 to 26,974 px. Tehillim has its own stop and its name.
- (3) The camera goes up to the daf until the page can be read and back again; the yahrzeit phone is lighter and comes in under the hand.

Not answered: two date tools, thin proof, the small phone's plain hero, the zmanim phone behind the heading on a hard flick up, the date panel above the resting Watch.

## Blind review AT, live v145 (main 8a2e043), 29 December 2026: 8.7

One new reviewer, live site and recordings only, no earlier scores. Wow 9.2, craft 9.2, motion and handovers 8.7, scroll control 8.3, information per screen 8.5, clarity and conversion 8.7, phone 9.0, small phone 8.3, typography 8.7, faithfulness 8.7, accessibility 8.8.

Three biggest: (a) zmanim words and phone can disagree: `/zmanim-guide` at 1440 by 900 opens on "Latest Shema 9:36 AM" beside a phone at 6:50, its list caught between two lists; further down "Shkiah 4:32" beside a phone at 1:40; on the homepage a hard flick shows 9:10, 6:50, 5:20 in turn beside 9:36. (b) the best moments rush past (letter to windows 0.4 s, siddur lifting and opening 1 s, Tehillim 0.3 s, Kol Nidrei never rests) while weaker states rest (light beam, Watch without words, grey daf page D87.6 to 90, candle beside a sliver of phone); after a flick the picture runs on 2 to 6 s. (c) the second half loses force: dark, black between shelf and candle, text from calculator to guides.

Smaller: Kedusha words cut by the bottom edge at D31.3; half words of two nusachos in the wipe can rest; sliver of the next scene at the phone's edge D48.5; compass arrow cropped above, badge cut by the fold D59; badge band over the Watch D62.5; Watch words weak brown on stone; last line of the Shema page half under the fade P44.75; yahrzeit heading partly under the header P60.5; small phone: words and pictures often apart.

Answered in v146: (a) the app's own page lies on the glass wherever the scene has no camera of its own (`page_()` in film.js), checked with `zgm.cjs`; a hard flick leaves the zmanim from the hour shown (`parted()` in scroll.js, `zfl.cjs`). (b) `WAY`, `BOOK`, `--lists`, `--book`; `film.hurry` (catch-up after a flick, `chase.cjs`: longest 5.9 s to 3.7 s on a laptop, 5.3 s to 3.3 s on a phone); `--out`/`--in` 118svh between the letter and the windows; `DESCENT` for Kedusha. (c) `.act__shade`: the dark closes on a warm glow and the candle is lit from it. Smaller: badge and line of the date panel on laptops, Watch words, Shema close-up, names under the picture on the smallest phones (`.leafmark.is-under`). Not answered: two date tools, thin proof, the yahrzeit heading under the header while it scrolls, the compass arrow's crop.
The first test rounds on v146 found the phone of the candle scene at the edge over the shelf (`early.cjs`: 378): the mask of the flame's light does not cover the phone, which lies outside it. Now the act has opacity 0 until its time and the phone comes with the light. `early3.cjs` compares pixels with and without the scene and is part of both rounds.

## Blind review AU, live v146 (main c66354c), 29 December 2026: 8.9

One new reviewer, live site and recordings only, no earlier scores. Wow 9.2, craft 9.2, motion and handovers 8.7, scroll control 8.7, information per screen 8.6, clarity and conversion 8.7, phone 8.8, small phone 8.1, typography 8.6, faithfulness 9.4, accessibility 9.0.

Three biggest: (1) hard flicks mix states: desktop film 183.6 to 183.9 the Sefard resh over the Ashkenaz word, 146.3 to 146.6 up the zmanim heading over a blurred phone and foil windows; phone 111.5 one-frame cut from menorah to leather, 84.1 to 85.1 up nearly a second with the lower 60% empty, 95 to 96.7 up Purim skipped. (2) ordinary swipes rest between ideas, no words: desktop 17.0 to 18.4 haze, 48.8 to 50.2 phone cropped with blurred city, 71 to 72.6 the Watch cut at the top over bare stone. (3) the last third loses energy: Daf held long and unreadable (desktop 88 to 90.3, phone 53.5 to 56), then yahrzeit, prices, FAQ read as an ordinary page.

Smaller: foil to windows about 1 s; Watch copy illegible while changing colour 62.0 to 62.4; candle handover nearly black 93.3, phone 58; Amidah sheet crosses in one frame, phone 10.53; menorah mostly hidden by the phone at 390; 320x427 Purim label half under the bar, Chanukah insertion passes, words-only screens; 844x390 strips; 1920 small secondary text; footer fade cuts the English of Modeh Ani; hero heading unchanged about 12 s; 18 ratings thin; one empty H2 near the end.

### Answered in v147

1. The order of the letter's scene cannot be broken any more. Behind a very fast hand the Kedusha comes to the Sefard wording at once and the letter waits for it (at most half a second); from below the windows wait in the same way for the hour they belong to. `mixed.cjs`, 18 hard flicks: pictures with two states at once 237 before and 0 now (1280x800), 300 before and 0 now (390x844). On a phone the way back over the shelf no longer leaves the lower half empty: 1.8 s before, 0.3 s at the worst now (`voidx.cjs`).
2. Between two headlines (light beam, zmanim to compass, Watch to siddur) a laptop now needs about half the scrolling it did.
3. The last third: the camera goes up to the Gemara column until it can be read, and stays there for about half as long; the price that is paid once is cut into the stone, large, with the other two beside it (the app itself chooses lifetime first and calls it best value); the yahrzeit question has the candle beside it, and the day that is entered lights it (rendered for this, `keepday3d/`); the closing scene no longer stands still for most of a screen, its sun rises until the page ends, and the page on the phone scrolls up under its own bar so that the footer covers none of Modeh Ani.
4. Smaller: more scroll for letter to windows on a laptop, the name of the day clear of the bar on the smallest phones, larger small print at 1920.

Not found: the empty H2 near the end of the page (no heading without text in the document as served or after it has run). Not changed: the headline of the first scene, 18 ratings, the hero of the smallest phone.

## Blind review AV, live v147 (main c69d64e), 30 December 2026: 8.8

One new reviewer, live site and recordings only, no earlier scores. Wow 9.1, craft 9.1, motion and handovers 8.7, scroll control 8.6, information per screen 8.3, clarity and conversion 8.7, phone 8.6, small phone 7.9, typography 8.6, faithfulness 9.3, accessibility 9.0. Recall: free, Premium and prices all right; nothing recalled was wrong; missed the Haggadah (its caption about 0.25 s, desktop 81.75), sources, transliteration.

Three biggest: (1) the best moments are spent in one swipe on a desktop: resh to foil to windows 1.1 s (38.5-39.75), siddur opening 0.6 s (75.65), Tehillim, Haggadah and the machzor in one swipe (81.75), the Daf in and out without a rest (89.6-90.3), while three swipes of the hero look alike (5-9.9) and Tisha B'Av and Chanukah are pushed in on again (24.4-28.5). (2) The last third loses drive: 101-112 tool, lists, price, FAQ, guides; stops cut $79.99 at the fold and under the bar; free and Premium told twice; on the smallest phone 20 s of text. (3) Pictures without words or an empty screen: desktop 50.3-51.2 and 72; phone nearly black 17.25-17.9 and 57.7-58.4, grey 28.2-29.0; on the smallest phone headline, picture and caption on different screens, the Kedusha words after their scene, Premium without pictures.

Smaller: home-screen fragments under the toolbar in the last scene (phone 76.55, live near the foot at 390x844; ours, new in v147); at y=4300 and y=11500 another state at rest coming up than going down; "Daf Yomi ... English line by line" is never shown; the last desktop phone jumps from dim to bright in one frame (113.15); the phone cuts lines of the Kedusha from 38.0; headline on the megillah case 22.75; phone menorah tiny and half hidden 15-17; Tisha B'Av and Chanukah zoom in and back off; one empty H2 at the end of the list of headings.

Not to be lost: the hero with candles and the closing for Shabbos; Al HaNissim unfolding in its place; compass, turning Watch, drop to the shelf, pace of the machzor; the candle that the date lights ("quiet and perfect"); date tools, Ashkenazi copy, honest free and Premium; button and rating on the first screen even at 320x427; reduced motion, no script, focus.

Answered in v148: on a laptop every ordinary swipe now brings one whole thing (looked at swipe by swipe, `swipes.cjs`: 26 wheel turns, 480 px): the gold letter and its windows have about two swipes and move along the whole of their stretch; Shema, Tehillim, Haggadah, Kol Nidrei, Selichos, the Daf (rests zoomed in) and English one each; the hero is shorter and each of its swipes ends at another hour; the still stretch at the end of the Watch is gone, and no stop there is without words. Prices and the two lists are one spread on wide screens; on phones the price comes first, whole. The words beside the candle come while it is lit. Smallest phones: the compass and the Watch say on the picture what is seen. Last scene: nothing of the first page under the toolbar; the screen wakes over about 200 px and not in one picture. Not changed: the resting state that depends on the way one came (rests, by design); the picture of the Daf's English; 18 ratings.

## Blind review AW, live v148 (main dc42a70), 30 December 2026: 8.6

One new reviewer, live site and recordings only, no earlier scores. Wow 9.0, 3D craft 9.0, motion and handovers 8.7, scroll control 8.4, information per screen 8.0, clarity and conversion 8.4, phone 8.6, small phone 7.6, typography 8.1, faithfulness 9.2, accessibility 8.4. Recall right, all prices right; missed: the further Premium things (107-110 s), "every text names its source", the parsha, the machzor being Ashkenaz only, that closing for Shabbos is meant.

Three biggest: (1) after a flick words and picture part company: desktop 150.9-151.1 "Always know the next zman / 5:49 AM" over the phone's own list while the windows fly by; phone 94.4-94.6 gold over "5:49 AM", 94.2 caption 4:32 PM and phone 2:37; desktop 192.5 caption 9:36, phone 4:32; the picture goes on for 1.5-3 s after the page stands (no graphics chip). (2) ordinary swipes stop at empty or half finished places: desktop 36.7-41.3 the letter and then a dark phone in a night room, almost five seconds without a heading; 62.7-64.1 the Today tool cut off above and the Watch below, the Watch's heading turning from cream to dark (61.9-62.7); 71.3-72.7 bare stone; 104.7-106.8 cropped cholim phone over an unlit candle. (3) the last third: 23 s of books in one layout (73-96), a nearly black yahrzeit calculator, lists; the largest thing on the price screen is $79.99 on a site whose promise is free.

Smaller: the Daf's close-up cropped and blurred, "English line by line" not shown (92.7-93.4); zmanim rows over each other while changing (44.75-45.1); small phone: "Alos 5:51 AM, tomorrow" and then "5:49 AM Alos, New York on 23 December" (22-25), words and picture on separate screens, captions half faded (44-45); phone: Kedusha's handset crowds the words (18-21); "Eight minutes to / candle lighting" (6.25); supporting copy small at 1280x800; Shacharis beside the app's Shacharit; 18 ratings, no human voice; personal Gmail; some links 23 px high; scene canvases without a label.

Not to be lost: the hero into Shabbos; letter to windows, through the phone, Watch to shelf; Al HaNissim opening; plain free and Premium; live date tools; native scroll; App Store button always there, QR; still scenes for reduced motion, focus; the Chanukah guide.

### Answered in v149

1. After a flick the words go out as soon as the hand is heading past them: words over a moving scene, nine flicks each way at 1280 px, 1067 ms in v148, about 17 to 38 ms now; on a phone 1000 ms, now 0. The wrong hour was found: the list laid over the glass for the compass passage was the one the film was only turning to. The passage now takes the list that is named beside it (2.5 s in all before, 0 now).
2. The letter, the windows and the zmanim lie closer together on a laptop, and the heading comes with the windows. The bare stone under the Watch is no longer a place to stop: the camera goes on to the books, or back to the Watch, the way the hand was going. On a phone that passage is also shorter. The Watch's heading no longer changes colour slowly.
3. The price screen is led by the word "free" with what is free under it; Premium stands beside it with its twelve parts and three prices of one size. The candle of the yahrzeit question stands in more light.
Small: links in the running text of a phone are 44 px high to the finger; the smallest phones no longer show a second Alos beside the one in the picture; the hour in the first scene is a line of its own.
Open: the books' run still keeps one layout; English beside the Hebrew is named and not shown line by line.

## Blind review AX: v149, live, 30 December 2026: 8.7

A new independent reviewer, told no version and no earlier score. Visual wow 9.0, 3D craft 8.8, motion and handovers 8.6, scroll control 8.9, information 8.0, clarity and conversion 8.7, phone 9.0, small phone 7.8, typography and layout 8.0, faithfulness 9.5, accessibility 8.5. Overall 8.7.

What holds it back, in the reviewer's order:
1. The second half is long and even in tone (desktop 72 to 106 s): Tehillim and Haggadah pages too small to read, Kol Nidrei, the daf as a grey wall of text, English, a candle with a sliver of a phone. Cut it by about a third, give each Premium item one close, readable payoff, let one scene be bright.
2. App screens often cannot be read where the visitor rests: the first zmanim phone small and nearly black (40 to 41.7 s), the list cut at its left edge (48.3 to 49.7 s), the yahrzeit and cholim phone dim and small (98.7 to 103.7 s), the zmanim phone at 320x427 a thumbnail.
3. Kedusha to compass has the weakest joins. Defect: at 1366x650 the caption "Sefard, Edot Mizrach and Chabad" stands over the gold letters. The letter stands alone for 1.7 s, its squares look pasted on the windows, zmanim to compass is a hard upright seam at which one can stop; the phone's way through the glass is far better.

Smaller: "A little more to your left" while the arrow already points ahead (53.7 to 54.8 s); half of the old compass above Today; the header clips "The daily siddur is free" at 1366x650 and 1280x720; upward flicks show Kedusha without its heading (151.2 s, phone 92.6 s); phone caption over the list in motion (92.0 s); Purim's push takes three pictures on a phone (10.4 s); on a small phone the Shacharis home still shows as Tisha B'Av and Chanukah arrive (12.5, 14 s), words-only dark stretches (29, 52 s); small captions at 1280 and 1920; pictures below the second section missing without JavaScript; the same place shows two pictures by direction (Watch 14,000 px, Kol Nidrei 18,500 px).

Must stay: the hero, Al HaNissim in gold, the exact dates, the Kedusha letters, the compass, Watch to shelf to siddur, Today and the yahrzeit candle, native scroll, reduced motion, the inner pages, plain free and Premium.

### Answered in v150 (`next50`, `build50`)

- **Second half too long and even.** The run of the books is about 14% shorter on the page (free 290 to 256 svh, Premium 316 to 268 on wide screens; 250 to 226 and 356 to 306 on phones). Tehillim, the Haggadah and Kol Nidrei no longer lie still at one distance: while the hand goes on the camera comes down to the lines and sits back as the leaf goes over. The daf is seen from margin to margin on a wide screen, so the shape of the page is there. Not done: a line of the daf with its English (that translation is CC BY-NC and is not reproduced here); a scene in a bright light.
- **Screens not to be read at rest.** The phone of the zmanim is large from the first Alos to the last hour and never cut at the left edge; the app's own page lies on its glass from the moment the camera draws back from the windows. In the candle scene the camera is under way before the last of the light is there, so the calendar comes in at once.
- **Kedusha to compass.** In low windows (1366x650) the caption stands under the letters, the blurred second phone beside the phone is gone, and the leather ends softly. The gold becomes lamplight and then the real windows, and the letter alone is shorter. From the zmanim to the compass the camera goes through the middle of the glass on a laptop as on a phone.
- Smaller: the compass's caption keeps up with the arrow; the heading of the siddur stands under the header in windows up to 700 px high.
- Left: half of the old compass above Today, the words-only stretches on the smallest phones, small captions at 1280 and 1920, pictures without scripts below the second section.

## Blind review AY: v150, live, 30 December 2026: 8.5

Wow 8.9, craft 8.8, motion and handovers 8.2, scroll control 8.5, information 8.0, clarity and conversion 8.4, phone 8.7, small phone 7.6, typography 8.3, faithfulness 9.3, accessibility 8.6. (The reviewer said that the wording "Premium adds" was also in background notes it had been handed, so that one finding was not blind.)

1. Ordinary swipes come to rest where there is nothing to know: the gold letter alone on black (desktop film 36.7-38.6, about 720 px of the page without words), half a compass in a phone beside black (48-50.1), a gold bar on the phone (y 5940).
2. The books and Premium are the weakest telling (73-93): three printed spreads of one kind, a book and not the app; a rest on a half-shut machzor (86.5); the daf a wall of small text without its phone (90.25-92.75), "English line by line" said and not shown.
3. "Alos, tomorrow" is lost at ordinary speed (47.3-47.8): about 320 px, the list still rolling, back to Tzeis as the compass comes.

Smaller: two states after a hard flick into Premium for 1.5 s; "Premium benefits" for a moment over "The day you keep" on a flick up (129.25); "free" alone on a line of the prices at 1280; the zmanim background ends in a vertical edge at the right (39-47); the nusach label tiny on phones (a fault of v150: its new rule for low windows reached phones too); cholim list arrives as its heading leaves (101.5-103); bright wall under the end of the hero's heading (10.75-13); small phone: picture 1.5-2 s after the words, caption on the edge of the phone (11-12), long dark screens of words (52-72).

**Answered in v151:**
- (1) The next heading and its hour come in while the gold still fills the window, in a shade that falls beside it (laptop: about 135 px of the page without words, was 720; the same on phones). The way into the compass waits until the last list is whole, then takes its wordless part in about 140 px. On phones the compass heading was missing for part of that way, also in v150: the layer that carries it was a copy of a scene whose words were hidden just then.
- (3) "Alos, tomorrow" has a step of its own, as long as the others.
- (2) In part: Tehillim is a page on the way, not a stop with its own camera move; Kol Nidrei stays open until the machzor closes in one movement; the daf begins with the head of the app's page and stays inside its phone. Still open: an app page in place of a printed spread in the free part (needs a render: the phone on the open siddur). The daf's English is not shown (licence, see before).
- Smaller: "Premium benefits" over the prices too, as the owner asked, and in three guides; "7 days free" is never split; the zmanim picture has no edge at the right, and on every laptop the phone in it stands whole all day (it was cropped from the wrong side); the nusach label on phones has its size again; shade under the end of the hero's heading; the first zman on phones is near and readable.

## Blind review AZ, live v151 (30 December 2026): 8.6

Blind, new reviewer, films first. Wow 9.1, craft 9.0, motion 8.5, scroll 8.7, information 8.4, clarity 8.6, phone 8.2, small phone 7.8, type 8.4, faithfulness 8.2, robustness 8.7. "Extraordinary in its best scenes. Held back by a few errors this audience will notice, two exposed seams and a plainer last third."
1. Errors in the subject: "Rosh Chodesh on Chanukah, 1 Teves" shows eight lights and the shamash (1 Teves is the sixth or seventh day); on the phone at rest on Tzeis (26.8 to 27.6 s) the list of zmanim is caught half changed (Chatzos twice, once without its time; Earliest Mincha twice).
2. Seams in the zmanim scene: zmanim to compass at 1280x800, scroll position 10000, the backdrop ends short (64 px dark strip at the left, stays); first rest (desktop 38 to 40 s) phone dissolves into the words; phone 28 to 28.75 s a nearly empty phone and half a compass.
3. The last third: yahrzeit twice in a row, "Premium benefits" twice, "The daily siddur is free" held for 12 s; page flow after 103 s, rests cut the prices in half.
Smaller: Kol Nidrei's letters double while moving (desktop 83.7, 85.5 to 86.7, phone 48.5); "Alos, tomorrow" more than one swipe with only the background moving (46 to 48.3); rests at half a compass, a cut letter, half a Watch (57 to 62); phone: panes over the new heading (22.25), Kedusha opens almost black (17.25), Selichos a quarter second (51.5), daf unreadable (52.25), candle cropped by the words (57); small phone: zmanim screen too small, "Purim" weak on the pale wall (10.5); 22000 rests differently by direction; zmanim guide 1440: phone touches the words, mark faint.
Keep: the closing for Shabbos, Al HaNissim in the text, the tooled letters, compass, Watch to shelf, turning pages, the dawn, native scroll, honest wording, the date tool, reduced motion.

In v152 (work in progress, not live): 1 list never left half changed at rest, list that leaves is the one named, "1 Teves, the seventh day" (the menorah was right: seven lights, the shamash and one empty cup). 2 no gap beside the picture at seven window sizes, camera back before the phone meets the words, whole ring at every stop on the way to the compass. 3 names first, then the day, then the date question; prices directly under their heading. "Premium benefits" stays twice: the owner asked for that wording. Small phone: nearer camera in the hours, larger names of the days. Zmanim guide: phone clear of the words, dark behind the bar. To come: the phone held over the open siddur (answers the 12 s hold).

## BB, blind, 31 December 2026 (UTC): v153 second state, overall 8.5

New reviewer, same brief, no earlier scores. Visual wow 9.0, 3D craft 9.0, motion and handovers 8.6, scroll control 8.5, information per screen 8.2, clarity and conversion 8.6, Android 8.8, iPhone moving 8.0, iPhone still 7.4, small phone 6.0, typography 8.4, faithfulness 9.3, accessibility 8.0.

1. The iPhone still gets the weakest version: still page long (14,392), moving page without the gold letter and the crane; hard edge Kedusha to zmanim (12.4-14 s), nearly empty black zmanim to compass (17-18.6 s), Kedusha phone shows only its top.
2. The hand rests on screens that say little (laptop 37.2-38.7 gold, 48.9-50.1 bare stone, 71-85 same words over three books), names scene dark (96.5-104), calculator to guides one static run (104.5-113.5). Missed: every text names its source.
3. 320x427: the first scene has no picture (4.2-10 s). A regression of this candidate.

Smaller: same place, other picture down and up (1440x900 y=1500, 22500); Watch heading blinks and leaves a smudge (62.2, 193); leftover line above the Watch; Android 22.1 words over gold, 26-27.5 New York note on the phone, 52.5-54 Daf Yomi without an edge; reduced motion desktop y 2550 hard edge; "Rosh Chodesh on Chanukah" in four lines at 320.

## BC, blind, 31 December 2026 (UTC): v153 third state (`a2f65f3`), overall 8.5

New reviewer, same brief, no earlier scores. Visual wow 9.1, 3D craft 9.0, motion and handovers 8.6, scroll control 8.7, information per screen 8.3, clarity and conversion 8.7, Android 8.8, iPhone moving 8.5 (was 8.0), iPhone still 7.4, small phone 7.8 (was 6.0), typography 8.5, faithfulness 9.2, accessibility 8.6. "The best four passages are 9.5 work; the seams, the length and what an iPhone gets today are not."

1. The iPhone gets the still page. Test on real phones and make the moving page the default; until then two light live scenes in the still page.
2. Four seams: Premium to names (laptop 95.97-96.07, Android 55.83-56.0) bright to black in two frames, and calendar and Mi Sheberach over each other (96.33-96.5; 56.17-56.42); free to Premium (84.6-84.9) in 0.25 s; compass to Today (58.6-58.8) black rectangle in the sun; Today to Watch (60.5-64) plain scroll, hard dark band.
3. The middle is long and repeats (zmanim 37-47, Premium 11 s); useful facts in small lines (English is Premium, six opinions, every text names its source, parsha, Kinnos, transliteration).

Smaller: 1280x800 at 2300 and 2250 "Good Shabbos" from above, "Candle lighting" from below; phone over the line about New York (Android 26.9-27.4); ghost of the phone on the Haggadah (Android 47.2); nearly black screen (Android 17.0); gold to windows only about 1 s, time over gold 36.92; candle glass close to the headline 102-104; handset late and cropped on phones 56.3-57.2; "Chol HaMoed" alone on a line; no way for an Android visitor to send the link to an iPhone; still iPhone page: hour cut at the fold; small phone: menorah without a title 13.0, books in three swipes 49-51, long runs of text; one empty H2 near the end.

**Answers to BC, in `w53` (31 December).** The camera of the names scene waits until the light is whole, so no prayer is ever faded in or stands over the calendar; `--dim` 95 (76 upright); the free-to-Premium way takes 1.3 s (`film.gentle`), and while the phone leaves the table every picture is a whole one (`film.whole`: the in-between pictures were the ghost). No night on the wall of today unless another day is chosen. The copy of the words at the end of a passage goes together with its dark ground (`tellAhead(..., there)`; removed at once it dimmed the words for about 0.1 s). New York line, Chol HaMoed line, Android offer, larger second lines, softer upper edge of the Watch. "Empty H2" is the aria-hidden copy of words in the sink. Not done: still iPhone page (waits for the owner's phone test), fewer zmanim and Premium states, the state that differs by direction at 1280x800.

**Found by the release rounds (31 December), before anything shipped.** (1) `whole` in the drawing step hid the function of that name: a script error, the camera faults on i17 and max, the candle scene seen early. Now `entire`; `ended.sh` ships nothing while a script error stands in any report. (2) The Android offer was seen on every device (a stronger rule in `film.css`; the author's own pictures were all made as an Android). (3) The hero picture hopped 12 to 50 px when the script arrived (since the change for the smallest phones): the same place from the first paint now, 14 sizes, layout shift 0. (4) `iosmove` waits for a passage that is still on its way.

## BD, blind, 31 December 2026: live v153 (`f7575beb`), overall 8.4

New reviewer, same brief, no earlier scores. Visual wow 9.0, 3D craft 8.7, motion and handovers 8.5, scroll control 8.7, information per screen 8.0, clarity and conversion 8.4, Android 8.7, iPhone moving 7.9, iPhone still 7.3, small phone 8.0, typography 8.0, faithfulness 9.3, accessibility 7.7.

1. Those who can install it get the weakest version. Still page: Kedusha in one nusach, one zman. Moving page: one swipe runs 5:49, 9:36, 4:32 (9:36 for 0.25 s, iphone-glass 15.0-15.5), Sefard wipe 11.3 and Tehillim 31.5 as quick; rest on wordless gold 13.0-13.75; phones low, Kedusha shows barely a line.
2. Second half long, dark, repeating (laptop 71-104): daf fills the window and cannot be read (90.5-93, Android 54.3-55.5); candle beside a sliver of the phone 96.5-98.7; prices at 88% of the page.
3. Visible errors: free list falls into columns of a few letters on a phone held sideways (844x390, 932x430; "fre/e" at 700x500, 768x500); laptop 84.8-85.1 the Haggadah phone leaves with two islands; laptop 37.2-38.8 a grey-tan square cut off at the left; Android 15.1 one frame of a half-wiped home screen in Chanukah.

Smaller: "Always know" over the gold 37.0; "Kol Nidrei" over the Haggadah phone on a flick up (iphone-glass 59.3); Android 17.3 Kedusha opens almost black; names on near-black on the iPhone 40-43; still page hour at the fold (done in w54), empty yahrzeit field without a hint; laptop body copy small; 1920 rest on bare stone between Watch and books; Chanukah guide second night candle in mid-air; without JavaScript almost no picture from Kedusha down; small phone long.
Keep: first screen, closed for Shabbos, letter-gold-windows, phone-compass-21 Teves, light Watch scene, tools, honest wording, native scroll, exact return.
