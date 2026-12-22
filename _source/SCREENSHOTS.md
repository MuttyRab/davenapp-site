# Where the site's app images come from

Every app image on davenapp.com shows a screen that exists in Daven 1.0.11, the version on the App Store when these were made (released 6 December 2026). Nothing was drawn, retouched or filled in. Crops only remove rows from the edges, and no crop cuts through a line of text that contains the Shem.

## iPhone screens

Rendered from the 1.0.11 release source, using the app's own web target at iPhone size (402 × 874 points, 3x). They are **not** photographs or captures from a physical iPhone. The clock was set to Friday, 11 December 2026 (1 Teves 5787) in New York. The status bar and the tab bar are not shown.

| File in `assets/app/` | Screen and feature | Time shown | Used on |
|---|---|---|---|
| `today` | Today, with that day's Shacharis, reminders and candle lighting | 7:32 AM | Home, Chanukah guide, social image |
| `zmanim` | Zmanim list, dark theme | 8:50 AM | iPhone guide |
| `zmanim-full` | Zmanim, light theme, cropped after Mincha Ketanah | 8:50 AM | Zmanim guide |
| `reader` | Reader, start of Shacharis, nusach Ashkenaz | 7:32 AM | iPhone guide |
| `reader-he` | The same reader screen, prayer text only | 7:32 AM | Hebrew page |
| `calendar` | Calendar, December 2026 | 9:00 AM | iPhone guide |
| `tehillim` | Daily Tehillim, free version, cropped after Psalm 9 | 10:00 AM | Tehillim guide |
| `rest` | Shabbos rest screen, top trimmed | 4:45 PM | Home |

## Apple Watch screens

`watch-now`, `watch-siddur`, `watch-zmanim` and `watch-brachos` are real captures from a 45 mm Apple Watch, 396 × 484 pixels, taken on 22 Av 5786 (5 August 2026) in New York. They are the captures used in the App Store listing. They predate 1.0.11. The labels on them were checked against the 1.0.11 watch source and still match; the app was not run on a watch again for this site.

## Not screenshots

The date page at the top of the homepage, the two-Fridays table, the sun and its list of zmanim, and the Chanukah lights are drawn by the website. Their data comes from the app's own calendar and zmanim code. `luach-data.js` covers 1 December 2026 to 31 December 2031; after that the page still shows the Hebrew date but lists nothing for the day.
