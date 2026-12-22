from lib import *

def same(t): return f'<tr class="same"><td colspan="2"><span>{t}</span></td></tr>'
def own(a,b):
    f=lambda v: f'<span class="own__line">{v[0]} <b lang="he" dir="rtl">{v[1]}</b></span>'+(f'<small>{v[2]}</small>' if len(v)>2 else '') if v else ''
    return f'<tr class="own"><td>{f(a)}</td><td>{f(b)}</td></tr>'
faq=[('Does it work offline?','Yes. The prayers, the calendar, your bookmarks and core zmanim all work without a connection.'),
('Do I need an account?','No. An account is only there if you want to sync between your own devices.'),
('Why is my shul’s zman different?','Methods and locations differ. Check the city and the Israel or Diaspora setting, then follow your community and your own halachic authority.')]
def row(k):
    t,n,b=Z[k];return f'<li{" class=past" if t<=530 else " class=next" if k==4 else ""}><b>{clock(t)}</b><span>{n}<small>{b}</small></span><i lang="he" dir="rtl">{HE[k]}</i></li>'
import os
J=json.load(open('/tmp/claude-0/s/286183541315/scratchpad/exr/desk.json')),json.load(open('/tmp/claude-0/s/286183541315/scratchpad/exr/port.json'))
def pts(c): return ' '.join(f'{v:.5f}' for p in c for v in p)
SCREENS=[('fri-am','8:02 AM. Good morning. Shacharit, the complete service. Candle lighting 4:12 PM, in 8 hours 10 minutes. Next zman 8:49 AM.'),('fri-pm','1:40 PM. Good afternoon. Minchah, the complete service. Next zman 2:34 PM, Mincha Ketanah.'),('fri-late','4:04 PM. Good afternoon. Candle lighting 4:12 PM, in 8 minutes.'),('fri-gate','4:20 PM. Good Shabbos. Daven rests with you. Returns at nightfall, 5:21 PM.')]
def scr(n): return f'src="assets/screens/{n}-804.avif"'
NUM={'tue':5,'chan':1,'purim':14,'av':9,'teshuva':4,'hoshana':21}
DAYS=[('tue','An ordinary Tuesday','ה׳','5 Teves','15 December 2026',[('תַּחֲנוּן','Tachanun is said'),('וְתֵן טַל וּמָטָר','V’sein Tal U’Matar')],'Nothing to skip, and nothing to look up.'),
('chan','Rosh Chodesh on Chanukah','א׳','1 Teves','11 December 2026',[('הַלֵּל','Hallel'),('קְרִיאַת הַתּוֹרָה','Krias HaTorah'),('מוּסָף','Musaf'),('יַעֲלֶה וְיָבֹא','Ya’aleh V’yavo'),('עַל הַנִּסִּים','Al HaNissim')],'No Tachanun. It isn’t there to turn past.'),
('purim','Purim','י״ד','14 Adar II','23 March 2027',[('עַל הַנִּסִּים','Al HaNissim'),('קְרִיאַת הַתּוֹרָה','Krias HaTorah')],'No Tachanun.'),
('av','Tisha B’Av','ט׳','9 Av','12 August 2027',[('קִינוֹת','Kinnos'),('קְרִיאַת הַתּוֹרָה','Krias HaTorah'),('עֲנֵנוּ','Aneinu'),('נַחֵם','Nachem, at Mincha')],'The end of the fast is on the first screen.'),
('teshuva','The Ten Days','ד׳','4 Tishrei','5 October 2027',[('זָכְרֵנוּ לְחַיִּים','Zochreinu'),('לְדָוִד','LeDavid, Psalm 27')],'The additions of the Ten Days are in their places.'),
('hoshana','Hoshana Rabbah','כ״א','21 Tishrei','22 October 2027',[('הַלֵּל','Hallel'),('קְרִיאַת הַתּוֹרָה','Krias HaTorah'),('מוּסָף','Musaf'),('יַעֲלֶה וְיָבֹא','Ya’aleh V’yavo')],'Candle lighting for Yom Tov counts down below.')]
SPIN=json.load(open('/tmp/claude-0/s/286183541315/scratchpad/exr/spin.json'))
def adds(L): return ''.join(f'<li><b lang="he" dir="rtl">{h}</b><span>{e}</span></li>' for h,e in L)
WS=[('now','Now'),('siddur','Siddur'),('brachos','Brachos'),('zmanim','Zmanim')]
WJ=[json.load(open(f'/tmp/claude-0/s/286183541315/scratchpad/exr/watch-{f}.json'))['c'] for f in('desk','port')]
BEATS=[('8:02 AM','Shacharis is ready'),('1:40 PM','Mincha is next'),('4:04 PM','8 minutes to candles'),('4:20 PM','Resting for Shabbos')]
FACTS=[('Four nusachim','Ashkenaz, Sefard, Edot Mizrach and Chabad'),('All 150 Tehillim','Today’s portion, or any chapter'),('Zmanim where you are','Each time names its opinion'),('Works offline','No account and no ads')]
body=f'''
<section class="friday" id="friday" data-friday aria-label="Daven for iPhone and Apple Watch">
  <div class="stage" data-stage>
    <div class="set">
      {art('day','Daven on an iPhone, standing on a stone ledge between two silver candlesticks. Morning light comes through a window. The screen shows Shacharis, ready.','set__still',False,(1600,900),(900,1350))}
      <canvas class="set__film" aria-hidden="true"></canvas>
      <div class="glass" data-desk="{pts(J[0]['c'])}" data-port="{pts(J[1]['c'])}" aria-hidden="true">{''.join(f'<img {"" if k else ""}data-src="assets/screens/{n}-804.avif" width="402" height="874" alt="" />' for k,(n,a) in enumerate(SCREENS))}</div>
    </div>
    <div class="wrap hero">
      <h1>The siddur that knows what today is</h1>
      <p>Open it and today’s davening is ready in your nusach, with every addition already in its place.</p>
      <div class="hero__get"><a class="btn btn--light" href="{APP}">Get it on the App Store</a> <span>Free for iPhone and Apple Watch</span></div>
    </div>
  </div>
  <div class="hours"><div class="wrap">
    <p class="hours__title">One Friday with Daven <button type="button" data-play hidden>Pause</button></p>
    <ol>{''.join(f'<li><button type="button" data-beat="{k}" disabled{" aria-current=true" if k==0 else ""}><b>{t}</b> <span>{n}</span></button></li>' for k,(t,n) in enumerate(BEATS))}</ol>
  </div></div>
</section>

<section class="facts" aria-label="Free in Daven"><ul class="wrap">{''.join(f'<li><b>{t}</b> <span>{d}</span></li>' for t,d in FACTS)}</ul></section>

<section class="turn" id="features">
  <div class="wrap turn__grid">
    <h2 class="big">Turn to any day, and the siddur turns with it</h2>
    <div class="turn__stage" data-spin="assets/spin/">
      <p class="turn__number" lang="he" dir="rtl" aria-hidden="true" data-turn="number"><img src="assets/num/1.avif" width="1000" height="800" alt="" loading="lazy" decoding="async" /></p>
      <div class="turn__phone"><img class="turn__still" src="assets/spin/still.avif" width="620" height="1000" alt="" loading="lazy" decoding="async" /><canvas width="620" height="1000" aria-hidden="true"></canvas>
      <img class="turn__glass" src="assets/screens/chan-804.avif" width="402" height="874" loading="lazy" decoding="async" alt="Daven’s Today screen on 1 Teves: Shacharit, complete with today’s Hallel, Musaf and Torah reading." data-turn="screen" hidden /></div>
    </div>
    <div class="turn__adds" aria-live="polite">
      <p class="turn__date"><b data-turn="hebrew">1 Teves</b> <span data-turn="civil">11 December 2026</span></p>
      <ul data-turn="adds">{adds(DAYS[1][5])}</ul>
      <p class="turn__note" data-turn="note">{DAYS[1][6]}</p>
      <p class="turn__fine">Shacharis, nusach Ashkenaz. Every screen is from the app.</p>
    </div>
    <div class="turn__days" role="group" aria-label="Choose a day">
      {''.join(f'<button type="button" data-day="{k}" aria-pressed="{"true" if k=="chan" else "false"}"><b>{t}</b> <span>{h}</span></button>' for k,t,n,h,c,a,z in DAYS)}
    </div>
  </div>
  <script type="application/json" id="turn-data">{json.dumps({'days':{k:{'t':t,'n':NUM[k],'h':h,'c':c,'a':a,'z':z} for k,t,n,h,c,a,z in DAYS},'spin':[[round(x,4) for p in SPIN[str(i)]['c'] for x in p]+[SPIN[str(i)]['f']] for i in range(30)]},ensure_ascii=False,separators=(',',':'))}</script>
</section>

<section class="luach" id="luach" aria-label="Today in Daven">
  <div class="wrap today">
    <div class="leaf"><div class="leaf__date">
      <p class="leaf__number" lang="he" data-luach="number"><img src="assets/num/1.avif" width="1000" height="800" alt="א׳" /></p>
      <div class="leaf__foot">
        <p class="leaf__civil"><b data-luach="weekday">Friday</b> <span data-luach="civil">11 December 2026</span></p>
        <p class="leaf__month" lang="he" data-luach="month">טֵבֵת תשפ״ז</p>
        <p class="leaf__names"><span class="leaf__event" data-luach="event">Rosh Chodesh Teves and Chanukah, day 7</span> <span data-luach="latin">1 Teves 5787</span></p>
      </div>
    </div></div>
    <div class="day">
      <div class="day__head"><div class="day__bar">
      <h2 data-luach="heading">For example, on the first of Teves</h2>
      <button class="luach__back" type="button" data-luach="today" hidden>Back to today</button>
      <div class="luach__turn" hidden>
        <button type="button" data-luach="prev">Yesterday</button>
        <button type="button" data-luach="next">Tomorrow</button>
        <button type="button" data-luach="rosh" aria-label="Next Rosh Chodesh">Rosh Chodesh</button>
      </div>
      </div></div>
      <ul class="day__items" data-luach="items" data-count="5">
        <li><b lang="he" dir="rtl">הַלֵּל</b><span>Hallel</span></li>
        <li><b lang="he" dir="rtl">קְרִיאַת הַתּוֹרָה</b><span>Krias HaTorah</span></li>
        <li><b lang="he" dir="rtl">מוּסָף</b><span>Musaf</span></li>
        <li><b lang="he" dir="rtl">יַעֲלֶה וְיָבֹא</b><span>Ya’aleh V’yavo</span></li>
        <li><b lang="he" dir="rtl">עַל הַנִּסִּים</b><span>Al HaNissim</span></li>
      </ul>
      <p class="day__rest" data-luach="rest" hidden></p>
      <p class="day__where" data-luach="where">Nusach Ashkenaz, as Daven shows it.</p>
      <p class="vh" role="status" data-luach="say"></p>
    </div>
  </div>
</section>
<script src="luach-data.js?v={V}"></script>
<script src="luach.js?v={V}"></script>

<section class="stone" data-stone="ash">
  <div class="stone__cut">
    {art('ash','','stone__ash',True,(1920,1180),(1000,1940))}
    {art('sef','','stone__sef',True,(1920,1180),(1000,1940))}
  </div>
  <div class="wrap stone__say">
    <h2 class="big">Kedusha opens the way your shul says it</h2>
    <p class="lead">Choose your nusach once. The services, the brachos and the wording inside them all follow.</p>
    <div class="stone__pick" role="group" aria-label="Nusach">
      <button type="button" data-nusach="ash" aria-pressed="true">Ashkenaz</button>
      <button type="button" data-nusach="sef" aria-pressed="false">Sefard, Edot Mizrach, Chabad</button>
    </div>
  </div>
  <p class="vh" lang="he" dir="rtl" data-nusach-text="ash">נְקַדֵּשׁ אֶת־שִׁמְךָ בָּעוֹלָם</p>
  <p class="vh" lang="he" dir="rtl" data-nusach-text="sef" hidden>נַקְדִּישָׁךְ וְנַעֲרִיצָךְ</p>
</section>

{horizon()}

<section class="wrist" id="watch">
  <div class="wrist__set">
    {art('watch','Daven on a gold Apple Watch with a dark band, in low sun on black stone.','wrist__art')}
    <div class="wrist__glass" data-desk="{pts(WJ[0])}" data-port="{pts(WJ[1])}">{''.join(f'<img data-face="{k}" src="assets/app/watch-{k}.webp" width="396" height="484" alt="{WALT[k]}" loading="lazy" decoding="async"{"" if k=="now" else " hidden"} />' for k,t in WS)}</div>
  </div>
  <div class="wrap wrist__say">
    <h2 class="big">Your phone can stay in the other room</h2>
    <p class="lead">Daven on Apple Watch keeps its own siddur, brachos and zmanim, and works offline. <a href="siddur-for-apple-watch.html">See what’s on the watch</a></p>
    <div class="wrist__pick" role="group" aria-label="Watch screen">{''.join(f'<button type="button" data-face-pick="{k}" aria-pressed="{"true" if k=="now" else "false"}">{t}</button>' for k,t in WS)}</div>
  </div>
</section>

<section class="gift">
  {art('free','Two leather-bound seforim, a siddur and a Tehillim, with an iPhone standing in front of them. Daven is open to Shacharis on the phone.','gift__art',True,(1920,1080),(1000,1100))}
  <div class="wrap gift__say">
    <h2 class="big">The daily siddur is free, and it stays free</h2>
    <ul class="free">
      <li>Shacharis, Mincha and Maariv</li>
      <li>All 150 Tehillim</li>
      <li>Local zmanim, each with its method</li>
      <li>The calendar and the weekly parsha</li>
      <li>Search, bookmarks and a tefillin mirror</li>
    </ul>
    <a class="btn btn--light" href="{APP}">Get Daven free</a>
  </div>
</section>

<section class="library" id="premium">
  <div class="library__top">
    {art('set','Six leather-bound volumes with gilt Hebrew titles: Machzor, Selichos, Kinnos, Haggadah, Megillos and Daf Yomi.','library__art',True,(1920,900),(1000,1000))}
    <div class="wrap library__say"><h2 class="big">Premium benefits</h2><p class="lead">The rest of the shelf, and more to help you use it. Premium is optional.</p></div>
  </div>
  <div class="wrap library__grid">
    <figure class="library__phone">{art('flat','Daven’s siddur on an iPhone lying on a dark leather desk, with English beside the Hebrew.','',True,(1300,1500),(1000,1160))}<figcaption>English beside the Hebrew</figcaption></figure>
    <ul class="paid">
      <li><b>English beside the Hebrew</b> <span>Translation and full transliteration</span></li>
      <li><b>The whole library</b> <span>Machzorim, Selichos, Kinnos, Haggadah and megillos</span></li>
      <li><b>Daf Yomi, in beta</b> <span>The daf as a printed page, with English line by line</span></li>
      <li><b>Six zmanim opinions</b> <span>Side by side, each one named</span></li>
      <li><b>Prayer Direction</b> <span>A live arrow toward Yerushalayim</span></li>
      <li><b>Yahrzeits and Hebrew birthdays</b> <span>In your phone’s calendar, with the Yamim Tovim</span></li>
      <li><b>Tehillim cycles</b> <span>Your place kept through the month or the week, and a cholim list for Mi Sheberach</span></li>
      <li><b>Printing and sync</b> <span>Prayer sheets on paper, and your settings on every device</span></li>
    </ul>
  </div>
  <div class="wrap library__plans">
    <div class="board">
      <dl class="price">
        <div><dt>Lifetime</dt><dd>$79.99 <small>once, with no renewals</small></dd></div>
        <div><dt>Yearly</dt><dd>$29.99 <small>a year, after 7 days free</small></dd></div>
        <div><dt>Monthly</dt><dd>$3.99 <small>a month, after 7 days free</small></dd></div>
      </dl>
    </div>
    <p class="fine">US prices. Your local price and trial eligibility appear in the app before you buy. Trials are for eligible new subscribers. Subscriptions renew automatically; cancel in your Apple Account settings at least 24 hours before the trial or billing period ends. Lifetime has no trial and nothing to renew.</p>
  </div>
</section>

{shelf()}

<section class="ask" id="faq">
  <div class="wrap">
    <h2 class="big">Before you download</h2>
    <div class="ask__grid">
      {(chr(10)+'      ').join(f'<div><h3>{q}</h3><p>{a}</p></div>' for q,a in faq)}
    </div>
    <p class="ask__more"><a href="faq.html">All questions and answers</a> <a href="siddur-he.html" lang="he" dir="rtl">מדריך בעברית</a></p>
  </div>
</section>

<section class="last" id="start">
  {art('night','Two Shabbos candles burning on either side of an iPhone that shows Good Shabbos.','last__art',True,(1600,900),(900,1350))}
  <div class="wrap last__say">
    <h2 class="big">Ready for the next tefillah</h2>
    <p class="lead">Free on iPhone and Apple Watch, with no account to set up.</p>
    <div class="night__get">
      <a class="btn btn--light" href="{APP}">Get Daven free</a>
      <div class="scan"><img src="assets/daven-app-store-qr.png" width="116" height="116" alt="QR code for Daven on the App Store" loading="lazy" /> <span>Or scan with<br />your iPhone</span></div>
    </div>
  </div>
</section>
<script src="scenes.js?v={V}" defer></script>
'''
head='''  <script type="application/ld+json">{"@context": "https://schema.org", "@type": "MobileApplication", "name": "Daven: Siddur & Zmanim", "operatingSystem": "iOS 16.4 or later", "applicationCategory": "ReferenceApplication", "url": "https://davenapp.com/", "downloadUrl": "https://apps.apple.com/app/id6791022012", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD", "description": "Free download with optional in-app purchases"}, "image": "https://davenapp.com/assets/icon-512.png"}</script>
'''
page('index.html','Daven: Free Siddur, Tehillim &amp; Zmanim for iPhone','A free daily siddur and all 150 Tehillim for iPhone. Four nusachim, offline prayer, zmanim and the Hebrew calendar. Optional Premium has a 7-day trial.',body,head=head,cls='over home',theme='#0f0c08')
