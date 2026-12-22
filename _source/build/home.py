from lib import *
TALL='(max-width: 40em), (max-aspect-ratio: 1/1)'
def pic2(n,alt,w,p,lazy=True,cls='',port=True,x=''):
    a=f'<picture class="{cls}">'
    if port:a+=f'<source media="{TALL}" srcset="assets/art/{n}-port.avif" type="image/avif" width="{p[0]}" height="{p[1]}" />'
    return a+f'<source srcset="assets/art/{n}-desk.avif" type="image/avif" /><img src="assets/art/{n}-desk.jpg" width="{w[0]}" height="{w[1]}" alt="{alt}"'+(' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"')+f'{x} /></picture>'
def still(n,alt,cls=''):   # a film's own resting frame, for when nothing moves
    return f'<img class="reel__still" src="assets/film/{n}.avif" alt="{alt}" loading="lazy" decoding="async" />'
HUSH='<button class="hush" type="button" data-hush hidden aria-pressed="false"><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path class="hush__pause" d="M8 5v14M16 5v14" /><path class="hush__play" d="M8 5l11 7-11 7z" /></svg><span class="vh">Pause motion</span></button>'
HJ=J('desk'),J('port')
SCREENS=['fri-am','fri-pm','fri-late','fri-gate']
BEATS=[('8:02 AM','Shacharis is ready'),('1:40 PM','Mincha is next'),('4:04 PM','Eight minutes to candle lighting'),('4:20 PM','Resting for Shabbos')]
DAYS=[('purim','Purim','14 Adar II','Al HaNissim is in its place. Tachanun is gone.','the Hebrew date in gold letters and a megillah'),
('av','Tisha B’Av','9 Av','Kinnos, Aneinu and Nachem, each where it belongs.','the Hebrew date in dark letters and one low candle on the floor'),
('chan','Rosh Chodesh on Chanukah','1 Teves','Hallel, Musaf, Ya’aleh V’yavo and Al HaNissim, all there.','a silver menorah with seven lights and the shamash burning')]
faq=[('Does it work offline?','Yes. The prayers, the calendar, your bookmarks and core zmanim all work without a connection.'),
('Do I need an account?','No. An account is only there if you want to sync between your own devices.'),
('Why is my shul’s zman different?','Methods and locations differ. Check the city and the Israel or Diaspora setting, then follow your community and your own halachic authority.')]
def room(k,t,h,line,what,first):
    s=shot('day-'+k,f'Daven’s Today screen on {t}, beside {what}.',True,'room',(1920,1080),(1000,1240),.62,.7)
    s=s.replace('(max-width: 860px), (max-aspect-ratio: 1/1)',TALL)
    return s.replace('class="shot room"',f'class="shot room{" is-on" if first else ""}" data-room="{k}"')
body=f'''
<section class="act act--open" id="friday" data-friday aria-label="Daven for iPhone and Apple Watch">
  <div class="act__say">
    <h1>The siddur that knows what today is</h1>
    <p>Open it and today’s davening is ready in your nusach, with every addition already in its place.</p>
    <div class="get">{badge()} <span>Free for iPhone<br />and Apple Watch</span></div>
  </div>
  <div class="act__see">
    <div class="set">
      {pic2('day','Daven on an iPhone, standing between two silver candlesticks in morning light. The screen shows Shacharis, ready.',(1600,900),(900,1350),False,'set__still')}
      <canvas class="set__film" aria-hidden="true"></canvas>
      {flames('night',lambda f:'fl-'+f)}
      <div class="glass" data-desk="{pts(HJ[0]['c'])}" data-port="{pts(HJ[1]['c'])}" aria-hidden="true">{''.join(f'<img data-src="assets/screens/{n}.avif" width="408" height="880" alt="" />' for n in SCREENS)}<span class="sheen"></span></div>
      <span class="set__glow" aria-hidden="true"></span>
    </div>
  </div>
  <div class="act__foot">
    <p class="hour" data-hour>{''.join(f'<span{" class=is-on" if i==0 else ""}><b>{t}</b> {n}</span>' for i,(t,n) in enumerate(BEATS))}</p>
    {HUSH}
  </div>
</section>

<section class="act act--days" id="features" data-days>
  <div class="act__say">
    <h2>The day changes, and the siddur changes with it</h2>
    <div class="takes">
      {''.join(f'<p data-take="{k}"{" class=is-on" if i==0 else ""}><b>{t}</b> <span class="takes__date">{h}</span> <span>{l}</span></p>' for i,(k,t,h,l,w) in enumerate(DAYS))}
    </div>
  </div>
  <div class="act__see">
    {''.join(room(*d,i==0) for i,d in enumerate(DAYS))}
  </div>
  <div class="act__foot">{HUSH}</div>
</section>

<section class="act act--gold" data-gold>
  <div class="act__say">
    <h2>Kedusha opens the way your shul says it</h2>
    <p>Ashkenaz, Sefard, Edot Mizrach or Chabad. Choose once, and every service follows.</p>
  </div>
  <div class="act__see">
    <div class="words is-on" data-words="ash">{pic2('ash','',(1920,920),(1000,1940))}</div>
    <div class="words" data-words="sef">{pic2('sef','',(1920,920),(1000,1940))}</div>
    <p class="vh"><span lang="he" dir="rtl">נְקַדֵּשׁ אֶת־שִׁמְךָ בָּעוֹלָם</span> in nusach Ashkenaz, <span lang="he" dir="rtl">נַקְדִּישָׁךְ וְנַעֲרִיצָךְ</span> in the others.</p>
  </div>
</section>

<section class="act act--window" id="zmanim" data-window>
  <div class="act__say">
    <h2>The next zman, wherever you are</h2>
    <p class="zman" data-zman hidden><span data-z="name"></span> <b data-z="at"></b> <span data-z="left"></span></p>
    <p>Daven works out the times on your phone, offline, and names the opinion behind each one.</p>
    <p><a href="zmanim-guide.html">See today’s zmanim</a></p>
  </div>
  <div class="act__see reel" data-reel="window" data-frames="37" data-rest="28">
    <picture><source media="{TALL}" srcset="assets/film/window-port/28.avif" /><img class="reel__still" src="assets/film/window-desk/28.avif" width="1382" height="806" alt="An arched window in a plaster wall, looking out over New York rooftops and water towers in late sun. A siddur stands on the sill." loading="lazy" decoding="async" /></picture>
    <canvas aria-hidden="true"></canvas>
  </div>
</section>

<section class="act act--watch" id="watch" data-watch>
  <div class="act__say">
    <h2>Your phone can stay in the other room</h2>
    <p>Daven on Apple Watch keeps its own siddur, brachos and zmanim, and works offline.</p>
    <p><a href="siddur-for-apple-watch.html">See what’s on the watch</a></p>
  </div>
  <div class="act__see reel" data-reel="watch" data-frames="28" data-rest="27">
    <img class="reel__still" src="assets/film/watch/27.avif" width="988" height="912" alt="Daven on a gold Apple Watch: 58 minutes and 8 seconds to Plag HaMincha, and a Daven Mincha button." loading="lazy" decoding="async" />
    <canvas aria-hidden="true"></canvas>
  </div>
</section>

<section class="shelf-run" id="premium" data-shelf>
  <div class="act__see reel" data-reel="shelf" data-frames="40" data-rest="0">
    <img class="reel__still" src="assets/film/shelf/00.avif" width="1200" height="676" alt="One long shelf in window light: a siddur and Tehillim bound in leather, and further along a Machzor, Selichos, Kinnos, Haggadah, Megillos and Daf Yomi. Two iPhones stand among them, open to Shacharis." loading="lazy" decoding="async" />
    <canvas aria-hidden="true"></canvas>
  </div>
  <div class="act__say shelf-run__free">
    <h2>The daily siddur is free, and it stays free</h2>
    <p>Shacharis, Mincha and Maariv. All 150 Tehillim. Local zmanim, the calendar and the weekly parsha. No account and no ads.</p>
    <div class="get">{badge()}</div>
  </div>
  <div class="act__say shelf-run__more">
    <h2>Premium benefits</h2>
    <ul>
      <li>English beside the Hebrew, with full transliteration</li>
      <li>Machzorim, Selichos, Kinnos, Haggadah and megillos</li>
      <li>Daf Yomi, in beta, with English line by line</li>
      <li>Six zmanim opinions, side by side</li>
    </ul>
    <p>Also Prayer Direction, yahrzeits and Hebrew birthdays in your calendar, Tehillim cycles with a cholim list, printing, and sync between your devices.</p>
  </div>
</section>

<section class="plans" aria-label="Premium prices"><div class="wrap">
  <dl>
    <div><dt>Lifetime</dt><dd><b>$79.99</b> once, with no renewals</dd></div>
    <div><dt>Yearly</dt><dd><b>$29.99</b> a year, after 7 days free</dd></div>
    <div><dt>Monthly</dt><dd><b>$3.99</b> a month, after 7 days free</dd></div>
  </dl>
  <p class="fine">Premium is optional. US prices; your local price and trial eligibility appear in the app before you buy. Trials are for eligible new subscribers. Subscriptions renew automatically; cancel in your Apple Account settings at least 24 hours before the trial or billing period ends. Lifetime has no trial and nothing to renew.</p>
</div></section>

<section class="ask" id="faq"><div class="wrap ask__two">
  <div>
    <h2>Before you download</h2>
    {''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in faq)}
    <p><a href="faq.html">All questions and answers</a></p>
  </div>
  <nav id="guides" aria-labelledby="guide-title">
    <h2 id="guide-title">Guides</h2>
    <ul>{''.join(f'<li><a href="{u}">{n}</a></li>' for k,u,n in TILES)}<li><a href="siddur-he.html" lang="he" dir="rtl">מדריך בעברית</a></li></ul>
  </nav>
</div></section>

<section class="act act--last" id="start">
  <div class="act__say">
    <h2>Ready for the next tefillah</h2>
    <div class="get">{badge()} <span>Free for iPhone<br />and Apple Watch</span></div>
    <div class="scan"><img src="assets/daven-app-store-qr.png" width="116" height="116" alt="QR code for Daven on the App Store" loading="lazy" /> <span>Or scan with<br />your iPhone</span></div>
  </div>
  <div class="act__see">{shot('night','Two Shabbos candles burning on either side of an iPhone that shows Good Shabbos.',True,'',(1600,900),(900,1350),.5,.62,'',lambda f:'fl-'+f).replace('(max-width: 860px), (max-aspect-ratio: 1/1)',TALL)}</div>
</section>
<script src="scenes.js?v={V}" defer></script>
<script src="film.js?v={V}" defer></script>
'''
head=f'''  <link rel="stylesheet" href="film.css?v={V}" />
  <script type="application/ld+json">{{"@context": "https://schema.org", "@type": "MobileApplication", "name": "Daven: Siddur & Zmanim", "operatingSystem": "iOS 16.4 or later", "applicationCategory": "ReferenceApplication", "url": "https://davenapp.com/", "downloadUrl": "https://apps.apple.com/app/id6791022012", "offers": {{"@type": "Offer", "price": "0", "priceCurrency": "USD", "description": "Free download with optional in-app purchases"}}, "image": "https://davenapp.com/assets/icon-512.png"}}</script>
'''
page('index.html','Daven: Free Siddur, Tehillim &amp; Zmanim for iPhone','A free daily siddur and all 150 Tehillim for iPhone. Four nusachim, offline prayer, zmanim and the Hebrew calendar. Optional Premium has a 7-day trial.',body,head=head,cls='over reels" data-tall="'+TALL,theme='#0f0c08')
