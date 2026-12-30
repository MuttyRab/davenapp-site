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
