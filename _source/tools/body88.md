On Android, Chrome keeps at most 8 WebGL surfaces alive for a page (16 on a computer) and drops the oldest. The home page opened 10 when it loaded, so on Android its first two scenes, the hero and the holidays, never moved: several swipes with nothing changing, then a black screen before Kedusha.

**The cure.** A scene opens its surface only when it is near, and there are never more than five.

**Also in this release**
- One film that cannot be opened no longer stops the others, and a download that fails is tried again.
- A connection reported as "2G" is checked against its real speed before films are left out. Data Saver, a truly slow line and reduced motion still get still pictures.
- Browsers from before Chrome 108 get sizes they understand (`old.js`; current browsers never load it).
- Very small Android windows get a shorter page.

Based on v154. iPhone and desktop layouts are unchanged.

**Tests.** The whole gate, both rounds, and a new one: four ordinary Android sizes (360 to 430 wide) with the limit of 8, by swipes, throws and reversals. The version before fails it. All of this is emulation; no physical phone has confirmed it yet.
