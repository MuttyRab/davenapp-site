# Where the site's pictures come from

## App screens

Every app screen on davenapp.com is a real screen of Daven 1.0.11, the version on the App Store when these were made (released 6 December 2026). No wording, time or colour inside a screen was drawn, changed or filled in.

They were rendered from the 1.0.11 release source, using the app's own web target at iPhone size (402 × 874 points, 3x) with the clock set to the moment shown. They are **not** captures from a physical iPhone. Location: New York. Nusach: Ashkenaz.

What we added around them: the phone itself, the light falling on it, and the iPhone status bar with the matching time. The iPhone home bar is left out. Where a screen appears inside a rendered scene it is laid on the glass in perspective, and in some scenes the room's light passes over it. The homepage films carry the same captures, laid on the glass picture by picture; nothing in a screen is redrawn for a film. On the homepage shelf the phone comes into focus as the camera reaches it, so its screen is soft in the passing frames and sharp where the camera rests.

| File | Screen | Clock | Used on |
|---|---|---|---|
| `fri-am` | Today, morning, Shacharis ready | Fri 18 Dec 2026, 8:02 AM | Home, first picture; social image |
| `fri-pm` | Today, Mincha next | Fri 18 Dec 2026, 1:40 PM | Home, first picture |
| `fri-late` | Today, dark theme, eight minutes to candle lighting | Fri 18 Dec 2026, 4:04 PM | Home, first picture |
| `fri-gate` | Shabbos rest screen | Fri 18 Dec 2026, 4:20 PM | Home, first picture |
| `dawn` | Today before sunrise, Shacharis ready | Sun 17 Jan 2027 (9 Shevat), 6:58 AM | Home, last scene |
| `purim`, `av`, `chan` | Today on Purim (14 Adar II), Tisha B'Av (9 Av) and Rosh Chodesh on Chanukah (1 Teves) | The Hebrew and civil date is on the screen itself | Home, the year along the table; `chan` also on the Chanukah guide |
| `purim-page`, `chan-page` | Shacharis, the Amidah: Al HaNissim, marked "Add today", with the day's own paragraph under it | 23 Mar 2027 (14 Adar II) and 11 Dec 2026 (1 Teves), 8:02 AM; Ashkenaz, text size 1.5, Hebrew only | Home, the year along the table |
| `av-page` | Shacharis on Tisha B'Av: the start of the Kinnos | 12 Aug 2027 (9 Av), 8:02 AM; Ashkenaz, text size 1.5, Hebrew only | Home, the year along the table |
| `kedusha-a`, `kedusha-s` | Shacharis with a minyan: Kedusha in nusach Ashkenaz and nusach Sefard, English under the Hebrew (a Premium setting) | Wed 23 Dec 2026, 8:10 AM; on an iPhone 375 points wide (iPhone SE, 12 mini and 13 mini), text size 1.5, the app's largest | Home page, the Kedusha scene, and the way into it. Taken again for v139 (`tools/set39.cjs`): the page is scrolled so that no line with a Name, in Hebrew or in English, is on the screen or cut by its edge. Laid into the same renders (`tools/push39.py`); outside the glass the pictures are the ones they were |
| `ask-1`, `ask-2`, `ask-3` (in `assets/art/`) | The app's own first-run questions: nusach (Ashkenaz chosen), place (New York chosen), minyan (as it stands when the question opens, “On my own”) | Thu 24 Dec 2026, 9:10 AM; reached by tapping through from the first screen | iPhone guide, on three rendered phones |
| `w-a` to `w-l`, twelve captures | Zmanim list, once for every zman that can be next, from Alos to Tzeis; dark theme before sunrise and after sunset | Wed 23 Dec 2026, 5:20 AM to 4:52 PM | Home, the zmanim window; zmanim guide; the picture linking to that guide |
| `app/page-chan`, `app/page-kedusha` | The same captures as `chan-page` and `kedusha-a`, flat: the camera goes into the page between those two scenes | as above | Home, the way from Chanukah into Kedusha |
| `yaa2-page` with `kedusha-a`, in the pictures of the way from Chanukah into Kedusha | Ya'aleh V'yavo as in `app/add-yaa`, then the Kedusha page. Since v134 the first page empties to its paper and the second stands on it; the English lines at the head of the Kedusha page are never faded | as above | Home, the way from Chanukah into Kedusha |
| `app/add-*` | Pieces of two real captures of the same place in the Amidah: an ordinary weekday (end of Modim to the paragraph after it) and Purim (Al HaNissim), with the head and bar of that page and Purim's Today screen. The lines of the weekday page move apart with the scroll and the Purim lines stand where the app puts them, so that the page ends as `purim-page`. While they part, a warm light and shade cross the page; this movement is ours and is not something the app does | Tue 16 Mar 2027 and Tue 23 Mar 2027 (14 Adar II); Ashkenaz, text size 1.5, Hebrew only (`tools/set15.cjs`, `tools/lines.py`) | Home, Purim, seen from near |
| `app/leaf-home` | The same capture as `page-morning`, 520 wide: the phone beside the shelf before the machzor goes back | as below | Home, the shelf |
| `app/add-av`, `app/add-chan` | The same captures as `av` and `chan`, flat: the camera goes up to the phone until what the day adds can be read on the app's own first page | as above | Home, the year along the table |
| `app/page-morning`, `app/page-modeh` | Today before sunrise (`dawn`), and the first page of Shacharis, opened from it: Modeh Ani, English under the Hebrew (a Premium setting) | Sun 17 Jan 2027 (9 Shevat), 6:58 AM; Ashkenaz, text size 1.5 | Home, last scene |
| `app/zman-a`, `-c`, `-e`, `-i`, `-k`, `-l` | The same captures as `w-a` to `w-l`, flat and sharper: they lie on the phone's glass while the camera comes close | as `w-a` to `w-l` | Home, the zmanim window |
| `reader` | Start of Shacharis, Hebrew only (free) | 8:05 AM | iPhone guide (opening scene), Hebrew page, Share |
| `zlist`, `zlist-dark` | Zmanim list, light and dark | Fri 11 Dec 2026, 8:50 AM | Zmanim guide, iPhone guide |
| `leaf-yahrzeit` | Jewish calendar, December 2026, with one yahrzeit put in for the picture (Premium) | Wed 23 Dec 2026, 8:20 AM | Home, the shelf (Premium benefits) |
| `leaf-cholim` | Cholim, with three made-up names, and the Mi Sheberach the app makes of them (Premium) | Wed 23 Dec 2026, 8:20 AM | Home, the shelf (Premium benefits) |
| `shalom` | Shabbos at Home, page 3 of 6: Shalom Aleichem with English (Premium) | Fri 18 Dec 2026, 3:40 PM | Home, the shelf (Premium benefits) |
| `cal` | Calendar, December 2026 | Fri 11 Dec 2026 | iPhone guide |
| `tehillim` | Daily Tehillim, free version, first of the month | Fri 11 Dec 2026 | Tehillim guide |

### The zmanim list on the sill

`w-a` to `w-l` are real captures of the app's own web build, taken in an emulated iPhone window for Wednesday 23 December 2026 in New York, one for each time of day. Each shows the app's real list scrolled to "Coming up", so the next zman in the picture is the one the app itself marks. The films `window-*` and the stills `assets/film/zman-*.avif/NN.avif` use them unchanged: only the phone's status-bar time is set to match, and the page says which day and city the phone shows. The app has no "Coming up" after nightfall, so no picture claims one.

### The two Kedusha pages

In the Kedusha film one whole page gives way to the other as the light passes. Nothing on either page is masked, faded or left out.

### The Prayer Compass

The homepage's compass is not a screenshot. It is a rendered scene (Blender, Cycles) built from the app's own measures: the size and place of the ring, the mark, the slot and the arrow, the colours, the typefaces and the wording come from the app's compass screen in version 1.0.11, and the result was checked against a real capture from an iPhone of 12 August 2026. What the app draws flat is made here in metal, ivory and glass. The turn, the gold that comes when the arrow is in line, and the change of words follow the app; the app turns gold within 10 degrees. The paving and the lit wall are artwork, not a photograph of the Kosel and not a view in the app. The visitor's scrolling turns the phone in the picture: the page asks for no location and shows no real heading. The Prayer Compass is part of Daven Premium, and the page says so.

### The rating

"Rated 5.0 on the US App Store, from 16 ratings" was looked up on 24 December 2026 in Apple's public listing for app 6791022012 (United States: average 5, 16 ratings). It is typed into the page, so it must be looked up again whenever the site is edited.

## Apple Watch screens

On the homepage the watch pages through `watch-siddur`, `watch-brachos`, `watch-zmanim` and `watch-now` as the visitor scrolls. `watch-now`, `watch-siddur`, `watch-zmanim` and `watch-brachos` are real captures from a 45 mm Apple Watch, 396 × 484 pixels, taken on 22 Av 5786 (5 August 2026) in New York. They are the captures used in the App Store listing. They predate 1.0.11. The labels on them were checked against the 1.0.11 watch source and still match; the app was not run on a watch again for this site.

## The seforim on one table ("What's free, and what's Premium")

`assets/film/table.avif` is our own 3D render (`_source/shelf-row/row.py` on the working branch). It shows the same bound volumes as the shelf scene, the free ones on the left and the Premium ones on the right. There is no device and no app screen in it. The volumes stand for texts in the app; Daven does not sell printed books.

## The Premium shelf: the volumes and the phone beside them

Four captures of Daven 1.0.11, its web build at 402 x 874 with Premium on, New York (`tools/capture2.cjs`, `tools/set14.cjs`); nothing on them is changed, but they are toned to the light of the scene. `m-kol`: Yom Kippur, Kol Nidrei, clock at 10 October 2027, 3:20 PM, with the app's own note to prepare before Yom Tov. `m-sel`: Selichos for the Fourth Day of the Ten Days, Selichah 1. `m-kin`: Kinnos for the day of Tisha B'Av. `m-daf`: Daf Yomi (beta), the page of Temurah 11, clock at 30 December 2026; since v145 it is on the site at 1040 px wide (`tools/leafdaf.py`), because the camera goes up to it until it can be read. Only the printed page is shown. The app's English of the daf is the William Davidson translation (CC BY-NC, as the app says itself), and it is not reproduced on the site. The fifth is the Shalom Aleichem page with English that the site shows already.

The same four captures are the pages of the volumes that are taken off the shelf and opened (`assets/tome/page-*.webp`, `tools/tome.py`). Each is the app's own screen from its top down to the end of a line above the app's toolbar; nothing on it is changed but the tone. For `m-daf` the picture is cut to the page of Gemara and its heading. A volume with an app screen between its covers is this site's own staging: the app shows the page on the phone.

## The free siddur that opens (release 43)

Five passages of Daven 1.0.11, its web build, New York, nusach Ashkenaz, Hebrew, without Premium (`tools/set20.cjs`): Shacharis (Eizehu mekoman) at 23 December 2026, 8:10 AM; Maariv (Adon olam) the same day, 6:10 PM; Tehillim 119 (from "gemol"); the Haggadah (Ha lachma anya and Mah nishtanah); and Megillas Esther (Ish yehudi) at 22 March 2027, 7:10 PM. They are passages in which the Name does not stand, so no leaf and no cover ever goes over it. `siddur3d/tex.py` cuts each between two lines into a right and a left page and puts ink on the paper of the book; not a word is changed or left out within a page. Since v140 the film shows three of them: the Shema, Tehillim and the Haggadah. On small phones two stills of the same film stand with the words (`assets/film/leaf-shema`, `leaf-machzor`): the Shema page and Kol Nidrei in the machzor. A printed siddur is this site's own staging: the app shows its pages on the phone, one under the other.

Since release 48 the siddur opens at the Shema, from "V'hayu hadevarim ha'eleh" to "u'vish'arecha", with the lines after it in the app's own Shacharis ("Atah hu ad shelo nivra ha'olam") on the facing page. Same app, day, hour and settings; reader text at 125% (`tools/set31.cjs`). The first verse and the line that carries the Name are not on these pages, so again no leaf and no cover goes over it. Eizehu mekoman is no longer shown.

## English with the Hebrew (release 43)

Shalom Aleichem of Daven 1.0.11 with Premium, 23 December 2026, 3:40 PM, twice from one build (`tools/set21.cjs`): Hebrew alone, and with the English under it. The page goes from the first to the second line by line; both ends are the app's own pictures, and the lines between them are cut from these two.

## The day you keep, and the names you carry (release 43)

The app's calendar and its list for the sick, Daven 1.0.11 with Premium in the dark theme, New York, 29 December 2026, 6:20 PM (`tools/set19.cjs`). The yahrzeit and the three names are made up, and the page says so. The candle, the Tehillim and the iPhone are a 3D scene (`evening3d/`); the screens are laid into it with the light they throw. `leaf-eve-chosen` is the same calendar after the 30th, the day of the made-up yahrzeit, has been touched (`tools/set39b.cjs`); since v145 the three screens are toned a little lighter (gamma 0.8), nothing else: the app names it under the date. It lies over the calendar page and differs from it only where the app itself changes it.

"When is the yahrzeit?" (`yahrzeit.js`) reckons on the visitor's own device by the rules of the app's calendar: compared with the app's own code for 91,429 dates, none different. Nothing that is typed there leaves the page.

## Pages new in release 44

| Used as | Capture | Where in the app | Moment, settings |
|---|---|---|---|
| Pages of the rendered machzor | `kol2` (`set27.cjs`, `tex.py`) | Yom Kippur machzor, Kol Nidrei | 10 October 2027, 15:20 New York, Premium on, type 1.5; the lines shown carry no Name |
| `assets/app/add-kin` | `n-av0` (`set7.cjs`) | Shacharis, Kinnos of the day | 9 Av 5787, 12 August 2027, Hebrew, type 1.5, no Premium |
| `assets/app/add-yaa` | `n-yaaleh2` (`set30.cjs`) | Shacharis, the Amidah, Ya'aleh V'yavo, scrolled to its second line, so that no Name is on the glass while the page changes | 1 Teves 5787, 11 December 2026, Hebrew, type 1.5, no Premium |

The status bar above the two reader pages is the one of the other pictures of that scene.

## Everything else

The App Store badges are Apple's own artwork, English and Hebrew, used unaltered.

The candlesticks, menorah, leather volumes, gold Hebrew letters, skies, rooms, iPhone and Watch bodies are 3D scenes made for this site. Each scene is a sequence of finished pictures (`assets/roll/`) that moves with the visitor's scroll and with nothing else. The marbled endpapers and the hammered gold are made for this site too. The volumes stand for the texts in the app; they are not products and not pictures of published editions. The `.flow` files beside them say how each picture moves into the next; the page uses them to draw the moments between two pictures, so nothing in them is invented content. `assets/film` holds the still of each scene, which stands when a visitor asks for less motion, has no JavaScript or a slow connection. The small guide pictures (`assets/art/guide-*.avif`) are crops of these same scenes and app screens. The eight nights on the Chanukah guide are eight renders of one menorah, with the shamash and one more candle each night, set from right to left. No stock photographs, stock video or image generators were used. On tall screens `assets/room/` carries the same scenes on above the picture: sky, leather and wall from the same camera, with no app screen and no text in them.

Calendar text on the site comes from the app's own calendar and zmanim code:

- `luach-data.js` covers 1 December 2026 to 31 December 2031. After that the pages still show the Hebrew date but list nothing for the day.
- `ny-zmanim.js` covers New York from 20 December 2026 to 2 January 2032. After that date the section keeps its printed example times, labelled with their own date, and the live countdown stops.

## The candle of the yahrzeit question (v147)

`assets/film/keepday2-room-*.avif` and `keepday2-lit-*.avif` (since v149; the same two passes with more light, composed again in linear light by `keepday3d/view2.py 2.5 2.4`, nothing rendered again): an own render (Blender, `_source/keepday3d/keepday.py`), the candle of the evening scene alone. The light of the room and the light of the flame are kept apart as lossless linear layers (`keepday3d/masters`) and put together by `view.py`. There is no app screen and no text in it.

## The phone held over the open siddur (v152, in work)

`assets/app/leaf-teh.webp`, `leaf-hag.webp` and the same two pages inside the shelf's film: Daven 1.0.11, its web build at 402 x 874, Hebrew, without Premium, 23 December 2026, 8:10 AM New York (`tools/set41.cjs`): Tehillim 119 from "Gemol al avdecha", and the Pesach Haggadah (`haggadah-pesach-haggadah-e22e5ef62f`) at Ha Lachma Anya. The capture lists every Name on the screen: none on either. The status line, the island and the warm tone are laid on as for every phone of the site (`hand3d/screens.py`). Phone and light: own render (`hand3d/handphone.py`), screen apart from the picture.

- `assets/film/still-sefard-port.avif` and `still-tzeis-port.avif` (v154): single moments of the two films already described here, `kedusha-port` (picture 84: the Amidah in nusach Sefard) and `window-port` (picture 97: the zmanim of New York, 23 December, dark appearance). No new capture and no new render.
