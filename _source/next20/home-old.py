from lib import *
def clock(t): h=t//60; return f"{(h-1)%12+1}:{t%60:02d} {'AM' if h<12 else 'PM'}"
def same(t): return f'<tr class="same"><td colspan="2"><span>{t}</span></td></tr>'
def own(a,b):
    f=lambda v: f'<span class="own__line">{v[0]} <b lang="he" dir="rtl">{v[1]}</b></span>'+(f'<small>{v[2]}</small>' if len(v)>2 else '') if v else ''
    return f'<tr class="own"><td>{f(a)}</td><td>{f(b)}</td></tr>'
faq=[('Does it work offline?','Yes. The prayers, the calendar, your bookmarks and core zmanim all work without a connection.'),
('Do I need an account?','No. An account is only there if you want to sync between your own devices.'),
('Why is my shul’s zman different?','Methods and locations differ. Check the city and the Israel or Diaspora setting, then follow your community and your own halachic authority.')]
def row(k):
    t,n,b=Z[k];return f'<li{" class=past" if t<=530 else " class=next" if k==4 else ""}><b>{clock(t)}</b><span>{n}<small>{b}</small></span><i lang="he" dir="rtl">{HE[k]}</i></li>'
body=f'''
<section class="luach" id="luach" aria-label="Today in Daven">
  <div class="wrap">
    <div class="luach__top">
      <div class="luach__say">
        <h1>The siddur that knows what today is</h1>
        <p class="luach__sub">Open it and today’s davening is ready, in your nusach. All 150 Tehillim and your local zmanim are there too, even offline.</p>
        <p class="luach__sub luach__sub--rest">From candle lighting until nightfall, Daven steps aside. The rest of the week, today’s davening is ready when you open it, in your nusach.</p>
        <div class="luach__get">
          <a class="btn" href="{APP}">Get Daven free</a>
          <span>iPhone and Apple Watch. No account.</span>
        </div>
      </div>
      <div class="leaf">
        <div class="leaf__date">
          <p class="leaf__civil"><b data-luach="weekday">Friday</b> <span data-luach="civil">11 December 2026</span></p>
          <p class="leaf__number" lang="he" data-luach="number">א׳</p>
          <div class="leaf__foot">
            <p class="leaf__names"><span class="leaf__event" data-luach="event">Rosh Chodesh Teves and Chanukah, day 7</span> <span data-luach="latin">1 Teves 5787</span></p>
            <p class="leaf__month" lang="he" data-luach="month">טֵבֵת תשפ״ז</p>
          </div>
        </div>
      </div>
    </div>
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

<section class="fridays" id="features">
  <div class="wrap fridays__grid">
    <figure class="fridays__shot screen screen--cut">{pic('today',402,752,'Daven’s Today screen on the morning of Friday, 1 Teves: Shacharit complete with Hallel, Musaf and Torah reading, reminders for Ya’aleh V’yavo, Al HaNissim and V’sein Tal U’Matar, and candle lighting at 4:10 PM.')}</figure>
    <div class="fridays__copy">
      <h2 class="big">Two Fridays, two different Shacharis</h2>
      <p class="lead">When Rosh Chodesh and Chanukah met on one Friday morning, Daven opened to a Shacharis with all of it in place. A week later, it was a plain Friday again.</p>
      <table class="order">
        <caption class="vh">The order of Shacharis on two Fridays, nusach Ashkenaz</caption>
        <thead><tr><th scope="col">1 Teves <span>Rosh Chodesh, Chanukah</span></th><th scope="col">8 Teves <span>An ordinary Friday</span></th></tr></thead>
        <tbody>
          {same('Birchos HaShachar through Shema')}
          {own(('Amidah','עמידה','with Ya’aleh V’yavo and Al HaNissim'),('Amidah','עמידה'))}
          {own(('Hallel','הלל'),('Tachanun','תחנון'))}
          {own(('Krias HaTorah','קריאת התורה'),None)}
          {same('Ashrei')}
          {own(None,('Lamenatze’ach','למנצח'))}
          {same('Uva Letzion')}
          {own(('Musaf','מוסף'),None)}
          {same('Aleinu and Shir Shel Yom')}
          {own(('Barchi Nafshi','ברכי נפשי'),None)}
        </tbody>
      </table>
    </div>
  </div>
</section>

<section class="nusach">
  <div class="wrap">
    <div class="nusach__head">
      <h2 class="big">Kedusha opens the way your shul says it</h2>
      <p class="lead">Choose it once. The services, the brachos and the wording inside them all follow. If you’re davening alone, the parts that need a minyan fold away.</p>
    </div>
    <dl class="kedusha">
      <div><dt>Ashkenaz</dt><dd lang="he"><span>נְקַדֵּשׁ אֶת־שִׁמְךָ</span> <span>בָּעוֹלָם</span></dd></div>
      <div><dt>Sefard, Edot Mizrach and Chabad</dt><dd lang="he"><span>נַקְדִּישָׁךְ</span> <span>וְנַעֲרִיצָךְ</span></dd></div>
    </dl>
  </div>
</section>

<section class="zman" id="zmanim">
  <div class="wrap zman__head">
    <h2 class="big">Every zman tells you whose opinion it is</h2>
    <p class="lead">Drag the sun through that same Friday in New York.</p>
  </div>
  <div class="skybox">
    <div class="sky" data-sky>
      <svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><path class="sky__path" d="{path}"/></svg>
      {dots}
      <input type="range" min="{T0}" max="{T1}" step="1" value="530" aria-label="Time of day" aria-valuetext="8:50 AM" disabled />
      <span class="sky__sun" style="--x:{x(530):.2f}%;--y:{y(530):.2f}%"></span>
    </div>
    <div class="now">
      <p class="now__at" data-now="at">At 8:50 AM, next is</p>
      <p class="now__time" data-now="time">9:29 AM</p>
      <p class="now__name"><span data-now="name">Latest Shema</span> <span class="now__by" data-now="by">Vilna Gaon (Gra)</span></p>
    </div>
  </div>
  <div class="under"><div class="wrap">
    <ol class="board" data-board aria-label="Zmanim for New York, Friday 11 December 2026">
      {(chr(10)+'      ').join(row(k) for k in range(13))}
    </ol>
    <button class="board__all" type="button" data-board-all hidden aria-expanded="false">All 13 zmanim</button>
    <p class="under__note">Daven works these out on your phone, for wherever you are, and you choose the opinion it follows. Seeing six opinions side by side is part of Premium. <a href="zmanim-guide.html">How to read your zmanim</a></p>
  </div></div>
</section>

<section class="wrist">
  <div class="wrap wrist__grid">
    <div class="wrist__say">
      <h2 class="big">Your phone can stay in the other room</h2>
      <p class="lead">Daven on Apple Watch keeps its own siddur, brachos, zmanim, calendar and Omer count, and works offline. <a href="siddur-for-apple-watch.html">See what’s on the watch</a></p>
    </div>
    <div class="wrist__main">{watch('now')}</div>
    <div class="wrist__faces">{watch('siddur')}{watch('brachos')}{watch('zmanim')}</div>
    <p class="wrist__cap">Captured on an Apple Watch in New York, 22&nbsp;Av&nbsp;5786.</p>
  </div>
</section>

<section class="terms" id="premium">
  <div class="wrap">
    <div class="terms__free">
      <h2 class="big">The daily siddur is free, and it stays free</h2>
      <ul class="free">
        <li>Shacharis, Mincha and Maariv</li>
        <li>All four nusachim</li>
        <li>All 150 Tehillim</li>
        <li>Local zmanim, each with its method</li>
        <li>The calendar and the weekly parsha</li>
        <li>Search, bookmarks, a tefillin mirror</li>
        <li>Offline, with no account and no ads</li>
      </ul>
    </div>
    <h3>Premium adds</h3>
    <ul class="paid">
      <li><b>English beside the Hebrew</b> <span>Translation and full transliteration</span></li>
      <li><b>The whole library</b> <span>Machzorim, Selichos, Kinnos, Haggadah and megillos</span></li>
      <li><b>Daf Yomi, in beta</b> <span>The daf as a printed page, with line-by-line English</span></li>
      <li><b>Six zmanim opinions</b> <span>Side by side, each one named</span></li>
      <li><b>Prayer Direction</b> <span>A live arrow toward Yerushalayim</span></li>
      <li><b>Yahrzeits and Hebrew birthdays</b> <span>In your phone’s calendar, with the Yamim Tovim</span></li>
      <li><b>Tehillim cycles</b> <span>Your place kept through the month or the week, and a cholim list for Mi Sheberach</span></li>
      <li><b>Printing and sync</b> <span>Prayer sheets on paper, and your settings on every device</span></li>
    </ul>
    <dl class="price">
      <div><dt>Lifetime <span>No renewals</span></dt><dd>$79.99 <small>once</small></dd></div>
      <div><dt>Yearly <span>7 days free first</span></dt><dd>$29.99 <small>a year</small></dd></div>
      <div><dt>Monthly <span>7 days free first</span></dt><dd>$3.99 <small>a month</small></dd></div>
    </dl>
    <p class="fine">US prices. Your local price and trial eligibility appear in the app before you buy. Trials are for eligible new subscribers. Subscriptions renew automatically; cancel in your Apple Account settings at least 24 hours before the trial or billing period ends. Lifetime has no trial and nothing to renew.</p>
  </div>
</section>

<section class="ask" id="faq">
  <div class="wrap">
    <h2 class="vh">Questions</h2>
    <div class="ask__grid">
      {(chr(10)+'      ').join(f'<div><h3>{q}</h3><p>{a}</p></div>' for q,a in faq)}
    </div>
    <nav class="reading" id="guides" aria-labelledby="guide-title">
      <h2 id="guide-title">Guides</h2>
      <p>Read about <a href="siddur-for-iphone.html">setting up on iPhone</a>, <a href="siddur-for-apple-watch.html">the siddur on Apple Watch</a>, <a href="zmanim-guide.html">your local zmanim</a>, <a href="daily-tehillim.html">Tehillim by Hebrew date</a> and <a href="chanukah-davening.html">Chanukah davening</a>, or see <a href="faq.html">all questions and answers</a>. <a href="siddur-he.html" lang="he" dir="rtl">יש גם מדריך בעברית</a></p>
    </nav>
  </div>
</section>

<section class="night" id="start">
  <div class="wrap night__grid">
    <div class="night__say">
      <h2 class="big">And on Shabbos, it rests</h2>
      <p class="lead">From candle lighting until nightfall, on Shabbos and Yom Tov, Daven shows this screen instead of a siddur. It’s on by default. You can change that in Settings, and there’s a way in if you need one.</p>
      <div class="night__get">
        <a class="btn" href="{APP}">Get Daven free</a>
        <div class="scan"><img src="assets/daven-app-store-qr.png" width="116" height="116" alt="QR code for Daven on the App Store" loading="lazy" /> <span>Or scan with<br />your iPhone</span></div>
      </div>
    </div>
    <figure class="night__shot screen screen--cut">{pic('rest',402,700,'Daven’s rest screen: Good Shabbos. Daven rests with you. Returns at nightfall, 5:19 PM.',sizes='(max-width: 860px) 340px, 32vw')}</figure>
  </div>
</section>
'''
head='''  <script type="application/ld+json">{"@context": "https://schema.org", "@type": "MobileApplication", "name": "Daven: Siddur & Zmanim", "operatingSystem": "iOS 16.4 or later", "applicationCategory": "ReferenceApplication", "url": "https://davenapp.com/", "downloadUrl": "https://apps.apple.com/app/id6791022012", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD", "description": "Free download with optional in-app purchases"}, "image": "https://davenapp.com/assets/icon-512.png"}</script>
'''
zjs='<script>window.DAVEN_ZMANIM='+json.dumps(Z,ensure_ascii=False,separators=(',',':'))+';</script>\n'
page('index.html','Daven: Free Siddur, Tehillim &amp; Zmanim for iPhone','A free daily siddur and all 150 Tehillim for iPhone. Four nusachim, offline prayer, zmanim and the Hebrew calendar. Optional Premium has a 7-day trial.',body,head=head,scripts=zjs)
