from lib import *
TALL='(max-width: 40em), (max-aspect-ratio: 1/1)'
def hero():
    return f'<picture class="set__still"><source media="{TALL}" srcset="assets/film/friday-port.avif" type="image/avif" width="900" height="1350" /><source srcset="assets/film/friday-desk.avif" type="image/avif" /><img src="assets/film/friday-desk.jpg" width="1600" height="900" alt="Daven on an iPhone, standing between two silver candlesticks in morning light. The screen shows Shacharis, ready." fetchpriority="high" /></picture>'
# what the moving page shows one after the other stands on the still one (an iPhone, or whoever asks for less motion) as pictures of its own. Hidden, and never fetched, anywhere else
def plate(n,w,h,alt,say,cls=''):
    return f'<figure class="plate{cls}"><img src="assets/film/{n}.avif" width="{w}" height="{h}" alt="{alt}" loading="lazy" decoding="async" /><figcaption>{say}</figcaption></figure>'
def pic2(n,alt,w,p,lazy=True,cls='',port=True,x=''):
    a=f'<picture class="{cls}">'
    if port:a+=f'<source media="{TALL}" srcset="assets/art/{n}-port.avif" type="image/avif" width="{p[0]}" height="{p[1]}" />'
    return a+f'<source srcset="assets/art/{n}-desk.avif" type="image/avif" /><img src="assets/art/{n}-desk.jpg" width="{w[0]}" height="{w[1]}" alt="{alt}"'+(' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"')+f'{x} /></picture>'
    return f'<img class="reel__still" src="assets/film/{n}.avif" alt="{alt}" loading="lazy" decoding="async" />'
# the phone's corners in the first picture of the opening scene
HJ=[dict(c=[[x,y] for x,y in zip(v[::2],v[1::2])]) for v in([0.59941,0.27064,0.77299,0.26793,0.76437,0.96145,0.58749,0.94816],[0.31831,0.35458,0.69516,0.35307,0.6811,0.91522,0.2958,0.90843])]
SCREENS=['fri-am','fri-pm','fri-late','fri-gate']
BEATS=[('8:02 AM','Shacharis is ready'),('1:40 PM','Mincha is next'),('4:04 PM','Eight minutes to candle lighting'),('Candle lighting','is at 4:12 PM'),('4:20 PM','Closed for Shabbos until nightfall')]
DAYS=[('purim','Purim','14 Adar II','Al HaNissim is in its place. Tachanun is gone.','a megillah on a long table in the morning sun'),
('av','Tisha B’Av','9 Av','Kinnos, Aneinu and Nachem, all free.','one low candle in a dim room'),
('chan','Rosh Chodesh on Chanukah','1 Teves, the seventh day','Hallel, Musaf, Ya’aleh V’yavo and Al HaNissim.','a silver menorah with seven lights and the shamash burning')]
faq=[('Does it work offline?','Yes: the prayers, the calendar, your bookmarks and core zmanim.'),
('Do I need an account?','No, only if you want to sync between your own devices.'),
('Where do the texts come from?','The app names every edition, with its source and license.')]
def room(k,t,h,line,what,first):
    s=shot('day-'+k,f'Daven’s Today screen on {t}, beside {what}.',True,'room',(1920,1440),(1000,1240),1,.7)
    s=s.replace('(max-width: 53.75em), (max-aspect-ratio: 1/1)',TALL)
    return s.replace('class="shot room"',f'class="shot room{" is-on" if first else ""}" data-room="{k}"')
body=f'''
<section class="run" id="friday" data-friday style="--len: 1.9; --wide: 3.1" aria-label="Daven for iPhone and Apple Watch"><div class="act act--open act__stage" data-stay="1.3" data-room=".7">
  <div class="act__say">
    <h1>The siddur that knows what today is</h1>
    <p>Open it and today’s davening is ready in your nusach, with every addition in its place. No account, no ads.</p>
    <div class="get">{badge()} <span>Free for iPhone <br />and Apple Watch <br /><span class="get__rate">5.0 from 19 US ratings</span><a class="get__send" href="share.html">Send to an iPhone</a></span></div>
  </div>
  <div class="act__see">
    <div class="set">
      {hero()}
      <div class="glass" data-desk="{pts(HJ[0]['c'])}" data-port="{pts(HJ[1]['c'])}" aria-hidden="true">{''.join(f'<img data-src="assets/screens/{n}.avif" width="408" height="880" alt="" />' for n in SCREENS)}<span class="sheen"></span><div class="dim"></div><span class="sweep"><i></i></span></div>
    </div>
  </div>
  <div class="act__foot">
    <p class="hour" data-hour>{''.join(f'<span{" class=is-on" if i==0 else ""}><b>{t}</b> {n}</span>' for i,(t,n) in enumerate(BEATS))}</p>
  </div>
</div>
<div class="plates">{plate('still-shabbos-port',1080,1620,'The same iPhone at dusk, between the two candles, which are lit. The screen says Good Shabbos: Daven is closed until nightfall.','<p class="hour"><span class="is-on"><b>4:20 PM</b> Closed for Shabbos until nightfall</span></p>',' plate--shabbos')}</div></section>

<section class="run" id="features" data-days style="--len: 2.7; --wide: 2.83"><div class="act act--days act__stage" data-stay="1.5" data-room=".7" data-full="1.22">
  <div class="act__say">
    <h2>The day changes, and the siddur changes with it</h2>
    <div class="takes" data-stay>
      {''.join(f'<p data-take="{k}"{" class=is-on" if i==0 else ""}><b>{t}</b> <span class="takes__date">{h}</span> <span>{l}</span></p>' for i,(k,t,h,l,w) in enumerate(DAYS))}
    </div>
  </div>
  <div class="act__see">
    <p class="daymark" aria-hidden="true">{''.join(f'<b data-mark>{t}</b>' for k,t,h,l,w in DAYS)}</p><p class="daymark daymark--say" aria-hidden="true">{''.join(f'<b data-say>{l}</b>' for k,t,h,l,w in DAYS)}</p><div class="table"><div class="table__in">
      <picture><source media="(prefers-reduced-motion: reduce) and (max-width: 40em), (prefers-reduced-motion: reduce) and (max-aspect-ratio: 1/1)" srcset="assets/film/day-purim-page-port.avif" type="image/avif" width="880" height="1100" /><source media="(prefers-reduced-motion: reduce)" srcset="assets/film/day-purim-page-desk.avif" type="image/avif" /><source media="{TALL}" srcset="assets/film/day-purim-port.avif" type="image/avif" width="880" height="1100" /><source srcset="assets/film/day-purim-desk.avif" type="image/avif" /><img class="reel__still" src="assets/film/day-purim-desk.jpg" width="1600" height="1000" alt="Daven on an iPhone on Purim, beside a megillah on a long table in window light." loading="lazy" decoding="async" /></picture>
    </div></div>
  </div>
</div>
<div class="plates">{plate('still-av-port',1080,1350,'Daven on an iPhone on Tisha B’Av, open to Kinnos, beside one low candle in a dim room.',f'<p><b>{DAYS[1][1]}</b> <span class="takes__date">{DAYS[1][2]}</span> <span>{DAYS[1][3]}</span></p>')}{plate('still-chan-port',1080,1350,'Daven on an iPhone on Rosh Chodesh Teves, open to Ya’aleh V’yavo, beside a silver menorah with seven lights and the shamash.',f'<p><b>{DAYS[2][1]}</b> <span class="takes__date">{DAYS[2][2]}</span> <span>{DAYS[2][3]}</span></p>')}</div></section>

<section class="run" data-gold style="--len: 0.8; --wide: 0.84"><div class="act act--gold act__stage" data-stay="1.4" data-plain data-room=".9">
  <div class="act__say">
    <h2>Kedusha opens the way your shul says it</h2>
    <p><span class="far">Ashkenaz, Sefard, Edot Mizrach or Chabad: choose</span><span class="near">Choose</span> once, and every service follows.</p>
    <p class="act__note">English is part of Daven Premium.</p>
  </div>
  <div class="tooled">
  <div class="act__see" data-words>
    <picture class="words"><source media="{TALL}" srcset="assets/film/nusach-port.avif" type="image/avif" width="880" height="1100" /><img src="assets/film/nusach-desk.avif" width="1600" height="720" alt="An iPhone lies on green leather. Pressed into the leather in gold are the first words of Kedusha in nusach Ashkenaz, and Daven’s Amidah on the phone opens with the same words." loading="lazy" decoding="async" /></picture>
  </div>
  <p class="nusach" data-nusach data-stay aria-hidden="true"><b class="is-on">Ashkenaz</b><b>Sefard, Edot Mizrach and Chabad</b></p>
  </div>
  <p class="both"><span lang="he" dir="rtl">נְקַדֵּשׁ אֶת־שִׁמְךָ בָּעוֹלָם</span> in nusach Ashkenaz, <span lang="he" dir="rtl">נַקְדִּישָׁךְ וְנַעֲרִיצָךְ</span> in Sefard, Edot Mizrach and Chabad.</p>
</div>
<div class="plates">{plate('still-sefard-port',880,1024,'The same leather in nusach Sefard: other words of gold open Kedusha, and Daven’s Amidah on the phone opens with them.','<p><b>Sefard, Edot Mizrach and Chabad</b></p>')}</div></section>

{window('<h2>Always know the next zman</h2>'+ZMAN+'<p class="act__later act__later--once">Wherever you travel, Daven works out the times on your phone, offline, and names the opinion behind each one.</p><p class="act__later"><a href="zmanim-guide.html">See today’s zmanim</a></p>',after='<div class="act__foot" data-late><p><span class="act__where">The phone shows New York on 23 December. </span><span class="act__off">Worked out on your phone, offline. </span><a href="zmanim-guide.html">See today’s zmanim</a></p></div>').replace('</div></section>','</div>\n<div class="plates">'+plate('still-tzeis-port',880,1100,'Daven on the same window sill at dusk. The screen is dark, and Tzeis Hakochavim at 5:18 PM stands on top.','<p><b>Tzeis</b> <span class="takes__date">5:18 PM</span> <span>Nightfall by three small stars. When your phone goes dark for the night, Daven does too.</span></p>')+'</div></section>')}

<section class="run" id="compass" data-compass style="--len: 1.6; --wide: 2"><div class="act act--compass act__stage" data-stay="0.9" data-room=".67">
  <div class="act__say">
    <h2>Face the right way from anywhere</h2>
    <p>The Prayer Compass is part of Daven Premium. Hold your iPhone flat and turn with the arrow: the moment you face the Western Wall, the whole screen goes gold.</p>
    <p class="facing" data-facing aria-hidden="true"><b>The Western Wall is to your left</b><b>A little more to your left</b><b class="is-on">You are facing the Western Wall</b></p>
    <p class="act__note turns">Here, your scrolling does the turning.</p>
  </div>
  <div class="act__see reel">
    <picture><source media="{TALL}" srcset="assets/film/compass-port.avif" type="image/avif" width="880" height="1320" /><img class="reel__still" src="assets/film/compass-desk.avif" width="1600" height="900" alt="An iPhone lies on Jerusalem stone with Daven’s Prayer Compass open. The arrow points straight ahead, to the Western Wall, and the screen has turned gold: Facing the Western Wall." loading="lazy" decoding="async" /></picture>
  </div>
</div></section>

<section class="today" id="today" data-luach-today data-today aria-labelledby="today-title" hidden>
  <div class="act__see" aria-hidden="true"><div class="day"><img src="assets/num/wall.avif?v={V}" width="2400" height="1500" alt="" loading="lazy" decoding="async" /><img class="day__was" data-day="was" width="1000" height="800" alt="" loading="lazy" decoding="async" /><img class="day__now" data-day="now" width="1000" height="800" alt="" loading="lazy" decoding="async" /><i class="day__night"></i></div></div>
  <div class="today__say">
    <h2 id="today-title"><span data-day="when">Today is</span> <b data-day="date"></b></h2>
    <p data-day="wish" hidden></p>
    <ul data-day="adds"></ul>
    <p class="pick"><label for="pick-day">Choose another day</label> <input id="pick-day" type="date" data-day="pick" min="2026-12-01" max="2031-12-31" /> <button type="button" data-day="back" hidden>Back to today</button></p>
    <p class="pick pick--next"><span>Or go to</span> <button type="button" data-next="Rosh Chodesh">Rosh Chodesh</button> <button type="button" data-next="Purim">Purim</button> <button type="button" data-next="Chol HaMoed Pesach">Chol HaMoed</button></p>
    <p data-day="ready">Open Daven now and all of it is in its place.</p>
    <div class="get">{badge()}</div>
  </div>
</section>

<div class="beside-run" id="watch"><section class="beside" data-watch>
  <div class="act__see reel"><picture><source media="{TALL}" srcset="assets/film/watch-rest-port.avif" width="1080" height="1000" /><img class="reel__still" src="assets/film/watch-rest.avif" width="1600" height="900" alt="A gold Apple Watch on a sunlit sill of Jerusalem stone, open to Daven’s siddur: Shacharis, Mincha, marked now, and Maariv." loading="lazy" decoding="async" /></picture></div>
  <div>
    <h2>Your phone can stay in the other room</h2>
    <p>Daven on Apple Watch has its own <span data-face>siddur</span>, <span data-face>brachos</span> and <span data-face>zmanim</span>, <span data-face>counts down to the next one</span>, and works offline.</p>
    <p><a href="siddur-for-apple-watch.html">See what’s on the watch</a></p>
  </div>
</section><div class="plates">{plate('still-watch-port',1080,1000,'The same Apple Watch, turned a little: 58 minutes to Plag HaMincha, and a button to daven Mincha.','<p>58 minutes to plag, and Mincha is one tap away.</p>')}</div></div>

<section class="shelf-run" id="siddur" data-shelf>
  <div class="shelf-run__hold">
  <div class="run shelf-run__stage"><div class="act__stage">
  <div class="act__see reel">
    <picture class="reel__first"><source media="{TALLF}" srcset="assets/film/shelf-first-port.avif" width="1080" height="1000" /><img class="reel__still" src="assets/film/shelf-first.avif" width="2000" height="1125" alt="A siddur and Tehillim bound in leather, standing together in window light." loading="lazy" decoding="async" /></picture>
    <picture class="reel__end"><source media="{TALLF}" srcset="assets/film/shelf-last-port.avif" width="1080" height="1000" /><img class="reel__still reel__last" src="assets/film/shelf-last.avif" width="2000" height="1125" alt="Further along the same shelf: a Machzor, Selichos, Kinnos, Daf Yomi and Perek Shirah, and beside them an iPhone open to Shalom Aleichem, with the English under the Hebrew." loading="lazy" decoding="async" /></picture>
  </div>
  </div></div>
  <div class="act__say shelf-run__free"><div class="shelf-run__in is-on">
    <h2>The daily siddur is free, and it stays free</h2>
    <ul class="gift">
      <li data-leaf class="is-on">Shacharis, Mincha and Maariv <small>In four nusachim, and every text names its source.</small></li>
      <li data-leaf>All 150 Tehillim <small>The weekly parsha as well.</small></li>
      <li data-leaf>The Pesach Haggadah <small>And the megillos.</small></li>
    </ul>
    <p>Local zmanim and the calendar too. No account, no ads.</p>
    <img class="bookpic" src="assets/film/leaf-shema.avif" width="960" height="782" alt="The siddur open to the Shema in Shacharis, near enough to read." loading="lazy" decoding="async" />
    <div class="get">{badge()}</div>
  </div></div>
  <div class="act__say shelf-run__more" id="premium"><div class="shelf-run__list">
    <div class="shelf-run__lines"><div>
    <h2>Premium benefits</h2>
    <p class="from"><a href="#prices">From $3.99 a month, or $79.99 once</a></p>
    <ul>
      <li>Machzorim for Rosh Hashanah and Yom Kippur <small>Nusach Ashkenaz, from Kol Nidrei through Ne’ilah.</small></li>
      <li>Selichos and Kinnos <small>Selichos for each day, and Kinnos as a full volume. Kinnos inside the Tisha B’Av davening are free.</small></li>
      <li>Daf Yomi, in beta <small>Today’s daf as the printed page, with English line by line.</small></li>
      <li>English with the Hebrew <small>A translation under the Hebrew, or the Hebrew written out in English letters.</small></li>
    </ul>
    </div></div>
  </div></div>
  </div>
</section>

<section class="run" id="names" data-evening style="--len: 1.1; --wide: 1.4"><div class="act act--evening act__stage" data-stay="0.9" data-room=".74">
  <div class="act__say">
    <h2>The names you carry, and the day you keep</h2>
    <ul data-eve>
      <li class="is-on">A cholim list <small>Your names, said in the Mi Sheberach.</small></li>
      <li>Yahrzeits by their Hebrew date <small>Entered once, marked every year.</small></li>
    </ul>
    <p class="act__note">Daven Premium. Names and dates are made up.</p>
  </div>
  <div class="act__see reel">
    <picture><source media="{TALLF}" srcset="assets/film/evening-port.avif" width="1080" height="1000" /><img class="reel__still" src="assets/film/evening-desk.avif" width="1600" height="900" alt="A yahrzeit candle burns on a dark table. Beside it an iPhone leans on a Tehillim, open to the calendar in Daven, with a yahrzeit marked on 20 Teves." loading="lazy" decoding="async" /></picture>
  </div>
</div></section>

<section class="keepday" data-yahrzeit aria-labelledby="keep-title"><div class="wrap">
  <div>
    <h2 id="keep-title">When is the yahrzeit?</h2>
    <p>Choose the day of the petirah. It stays on this page and is sent nowhere.</p>
    <p class="pick"><label for="keep-day">Date of petirah</label> <input id="keep-day" type="date" min="1800-01-01" /></p>
    <p class="keepday__night"><label><input type="checkbox" /> <span>It was after sunset</span></label></p>
  </div>
  <div class="keepday__glow" aria-hidden="true"></div>
  <div>
    <p class="keepday__eg" data-eg><b></b><span></span></p>
    <output for="keep-day" hidden><b data-hebrew></b><span>Next on <span data-next></span>, from sunset on <span data-eve></span>.</span><small data-adar hidden>In a leap year this shows Adar I. Customs differ; ask your rav.</small></output>
  </div>
</div></section>

<section class="shelf-run shelf-run--cost">
  <picture class="onstone"><source media="(max-width: 40em), (max-aspect-ratio: 1/1)" srcset="assets/film/onstone-port.avif" type="image/avif" width="1000" height="2400" /><source srcset="assets/film/onstone-desk.avif" type="image/avif" /><img src="assets/film/onstone-desk.jpg" width="2000" height="1300" alt="" loading="lazy" decoding="async" /></picture>
  <div class="act__say shelf-run__cost plan">
    <div class="gift">
      <h2><span>Daven every day for</span> <b>free</b></h2>
      <ul class="also"><li>The daily siddur in four nusachim</li><li>All 150 Tehillim</li><li>Zmanim and the Jewish calendar</li><li>The megillos and the Haggadah</li><li>Kinnos inside the Tisha B’Av davening</li><li>Daven on Apple Watch</li></ul>
      <div class="get">{badge()}</div>
    </div>
    <div class="extra">
      <h2 id="prices">What Premium costs</h2>
      <dl class="cost">
        <div><dt>Lifetime</dt><dd><b>$79.99</b> <span>once, with no renewals</span></dd></div>
        <div><dt>Yearly</dt><dd><b>$29.99</b> <span>a year, after 7&nbsp;days&nbsp;free</span></dd></div>
        <div><dt>Monthly</dt><dd><b>$3.99</b> <span>a month, after 7&nbsp;days&nbsp;free</span></dd></div>
      </dl>
      <p class="extra__all">All the Premium benefits above, from the machzorim to the Prayer Compass, and with them:</p>
      <ul class="also"><li>Six zmanim opinions, side by side</li><li>Tehillim cycles</li><li>Yizkor and memorial prayers</li><li>Personal prayers</li><li>Perek Shirah</li><li>Printing and export</li><li>Sync between your devices</li></ul>
    </div>
    <p class="fine">US prices; the app shows your local price and trial eligibility before you buy. Trials are for eligible new subscribers. Subscriptions renew automatically unless you cancel in your Apple Account settings at least 24 hours before the trial or billing period ends.</p>
  </div>
</section>

<section class="plans"><div class="wrap">
  <div class="ask" id="faq">
    <h2>Before you download</h2>
    <div class="ask__all">{''.join(f'<div><h3>{q}</h3><p>{a}</p></div>' for q,a in faq)}</div>
    <p><a href="faq.html">All questions and answers</a></p>
    <p class="fine">Calendar and zmanim calculations vary by method and community custom. Apple, iPhone, Apple Watch and the App Store are trademarks of Apple Inc.</p>
  </div>
</div>
<nav class="onward onward--home" id="guides" aria-labelledby="guide-title"><div class="wrap">
  <h2 id="guide-title">Guides</h2>
  <ul>{''.join(tile(k,u,n) for k,u,n in TILES)}{tile('hebrew','siddur-he.html','מדריך בעברית',' lang="he" dir="rtl"')}</ul></div>
</nav></section>

<section class="run" id="start" data-dawn style="--len: 0.8; --wide: 1.2"><div class="act act--last act__stage" data-room=".74">
  <div class="act__say">
    <h2>Ready for the next tefillah</h2>
    <div class="get">{badge()} <span class="get__free">Free for iPhone <br />and Apple Watch <a class="get__send" href="share.html">Send to an iPhone</a></span>
    <div class="scan"><img src="assets/daven-app-store-qr.png" width="116" height="116" alt="QR code for Daven on the App Store" loading="lazy" /> <span>Or scan with<br />your iPhone</span></div></div>
    <p class="rated"><i aria-hidden="true"></i><span>Rated 5.0 on the US App Store, from 19 ratings</span></p>
    <p class="act__note">The Hebrew siddur is free. The English shown with it is part of Daven Premium.</p>
  </div>
  <div class="act__see reel">
    <picture><source media="{TALL}" srcset="assets/film/dawn-port.avif" type="image/avif" width="800" height="1000" /><source srcset="assets/film/dawn-desk.avif" type="image/avif" /><img class="reel__still" src="assets/film/dawn-desk.jpg" width="1600" height="900" alt="Daybreak over the rooftops of New York, seen from a window sill. A siddur lies beside an iPhone that has just woken to Daven: Good morning, Shacharis, and sunrise at 7:17. One tap opens Shacharis at Modeh Ani." loading="lazy" decoding="async" /></picture>
    <div class="sunup" aria-hidden="true"></div>
    <div class="wake" aria-hidden="true"><img data-src="assets/app/page-morning.avif" width="402" height="874" alt="" /><i></i><img data-src="assets/app/page-modeh.avif" width="402" height="874" alt="" /></div>
  </div>
</div></section>
<script src="scenes.js?v={V}" defer></script>
<script src="scroll.js?v={V}" defer></script>
<script src="film.js?v={V}" defer></script>
<script src="yahrzeit.js?v={V}" defer></script>
<script src="luach-data.js?v={V}" defer></script>
<script src="luach.js?v={V}" defer></script>
'''
head=f'''  <link rel="stylesheet" href="film.css?v={V}" />
  <script src="still.js?v={V}"></script>
  <script type="application/ld+json">{{"@context": "https://schema.org", "@type": "MobileApplication", "name": "Daven: Siddur & Zmanim", "operatingSystem": ["iOS 16.4 or later", "watchOS 10 or later"], "applicationCategory": "ReferenceApplication", "url": "https://davenapp.com/", "downloadUrl": "https://apps.apple.com/app/id6791022012", "offers": {{"@type": "Offer", "price": "0", "priceCurrency": "USD", "description": "Free download with optional in-app purchases"}}, "image": "https://davenapp.com/assets/icon-512.png"}}</script>
'''
page('index.html','Daven: Free Siddur App with Tehillim &amp; Zmanim for iPhone','Daven prepares today’s prayers in your nusach. Read offline on iPhone or Apple Watch, check local zmanim and get all 150 Tehillim on iPhone. Premium is optional.',body,head=head,cls='over reels" data-tall="'+TALL,theme='#0f0c08')
