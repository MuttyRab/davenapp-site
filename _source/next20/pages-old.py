from lib import *
import glob,os
ORIG='/tmp/claude-0/s/286183541315/scratchpad/orig/'
D={os.path.basename(f):re.search(r'<meta name="description" content="([^"]*)"',open(f).read()) for f in glob.glob(ORIG+'*.html')}
D={k:v[1] for k,v in D.items() if v}
def keep(n):
    # structured data already on the page is carried over untouched
    return ''.join('  '+m+'\n' for m in re.findall(r'<script type="application/ld\+json">.*?</script>',open(ORIG+n).read(),re.S))
def wa(t,u): 
    from urllib.parse import quote
    return 'https://wa.me/?text='+quote(t+'\nhttps://davenapp.com/'+u,safe='')
G={'siddur-for-iphone.html':'Getting started on iPhone','siddur-for-apple-watch.html':'Siddur for Apple Watch','zmanim-guide.html':'How to read your local zmanim','daily-tehillim.html':'Daily Tehillim by Hebrew date','chanukah-davening.html':'Chanukah dates and davening'}
def related(me): return '<nav class="related" aria-labelledby="more-guides"><div class="wrap related__grid"><h2 id="more-guides">More guides</h2><ul class="guides">'+''.join(f'<li><a href="{k}">{v}</a></li>' for k,v in G.items() if k!=me)+'</ul></div></nav>'
def head(h,lead='',extra=''): return f'<header class="head"><div class="wrap"><h1>{h}</h1>'+(f'<p class="lead">{lead}</p>' if lead else '')+extra+'</div></header>'
def shot(n,h,alt,cap,w=402): return f'<figure class="side"><div class="screen">{pic(n,w,h,alt)}</div><figcaption>{cap}</figcaption></figure>'
def guide(main,side='',rev=False): 
    # with a screenshot, the closing buttons come after it, so on a phone the picture stays with its text
    main=main.strip();end=''
    if side and '<div class="actions">' in main:
        k=main.rindex('<div class="actions">');main,end=main[:k],main[k:]
    c=f'<div class="copy">{main}</div>';side+=end
    return f'<div class="wrap sheet{" sheet--rev" if rev else ""}{"" if side else " sheet--one"}">{side+c if rev else c+side}</div>'
def pair(main,fig,cls=''): return f'<section class="pair{cls}"><div class="wrap pair__grid"><div class="copy">{main}</div>{fig}</div></section>'
def fig(n,h,alt,cap,w=402,cut=False): return f'<figure><div class="screen{" screen--ink" if cut else ""}">{pic(n,w,h,alt)}</div><figcaption>{cap}</figcaption></figure>'
def B(t='Get Daven free',u=APP,q=False): return f'<a class="btn{" btn--quiet" if q else ""}" href="{u}">{t}</a>'
def acts(*a): return '<div class="actions">'+''.join(a)+'</div>'
def faqs(L,first=''): return '<div class="faq">'+''.join(f'<details{" id="+chr(34)+i+chr(34) if i else ""}{" open" if i else ""}><summary>{q}</summary><div class="faq__body">{a}</div></details>' for q,a,i in L)+'</div>'
CAP='Daven on Friday, 1&nbsp;Teves&nbsp;5787, in New York.'
alt_l='  <link rel="alternate" hreflang="en" href="https://davenapp.com/siddur-for-iphone.html" />\n  <link rel="alternate" hreflang="he" href="https://davenapp.com/siddur-he.html" />\n'

# iPhone guide
page('siddur-for-iphone.html','Free Siddur App for iPhone — Daven',D['siddur-for-iphone.html'],'<div class="guide-page">'+'<header class="head head--reader"><div class="wrap"><div><h1>A free siddur for your iPhone</h1><p class="lead">For Shacharis at home, Mincha between meetings or Maariv on the way back. Open Daven and today’s service is there.</p>'+acts(B(),'<a href="siddur-he.html" lang="he" dir="rtl">למדריך בעברית</a>')+'</div>'+f'<figure class="screen screen--cut">{pic("reader",402,776,"The Daven reader at the start of Shacharit in nusach Ashkenaz, with the Hebrew date and Modeh Ani.",lazy=False,sizes="(max-width: 860px) 90vw, 42vw")}</figure>'+'''</div></header>
<section class="steps"><div class="wrap">
<h2>Three things to set up</h2>
<ol>
<li><h3>Your nusach</h3><p>Choose Ashkenaz, Sefard, Edot Mizrach or Chabad when you first open Daven, or later in Settings.</p></li>
<li><h3>Your place</h3><p>Choose your city, and the Israel or Diaspora schedule that applies to you.</p></li>
<li><h3>Your minyan</h3><p>Say whether you’re davening with one or alone. Daven uses this to decide how the parts that need a minyan appear.</p></li>
</ol>
<p class="lead">Then open Today and begin the service it suggests, or pick another from the prayer library. You can change the size of the text while you read.</p>
</div></section>
<div class="pairs pairs--big">'''+pair('''
<h2>Local zmanim, with the method shown</h2>
<p>See the day’s times for your city. Calculation methods and local practice differ, so follow your community’s guidance. Premium adds six opinions side by side. <a href="zmanim-guide.html">How to read your local zmanim</a></p>
''',fig('zmanim',496,'Daven’s zmanim list at 8:50 AM: Latest Shema at 9:29, Latest Shacharis at 10:16, Chatzos at 11:49, Earliest Mincha at 12:19 and Mincha Ketanah at 2:32, each with its Hebrew name and the opinion behind it.','Zmanim in the dark theme, with the opinion under each time.',cut=True),' pair--ink')+pair('''
<h2>Find the weekly parsha</h2>
<p>Open Calendar and select an upcoming Saturday. The parsha is in the details below the month, when there is one. <a href="faq.html#weekly-parsha">Where it appears on Today, and how to choose the Israel or Diaspora schedule</a></p>
''',fig('calendar',560,'Daven’s calendar for Kislev and Teves 5787.','The calendar. Tap a Saturday to see its parsha below.'),' pair--mid')+'</div>'+'''<section class="ask"><div class="wrap"><div class="ask__grid">
<div><h2>What’s free</h2><p>The daily siddur in four nusachim, all 150 chapters of Tehillim and core zmanim. The prayers are stored on your phone, so you can read without a connection. You don’t need an account, and downloading the app doesn’t start a subscription.</p></div>
<div><h2>On Shabbos and Yom Tov</h2><p>Daven shows a rest screen by default. You can change this in Settings; follow your own practice.</p></div>
<div><h2>If you want more</h2><p>Daven Premium is optional. It adds English translation and transliteration, Daf Yomi in beta, the seasonal library, Prayer Direction, and sync between devices. Eligible new subscribers can try it free for 7 days. <a href="/#premium">Plans and renewal terms</a></p></div>
</div>'''+acts(B(),B('Share with a friend',wa('A free offline siddur for iPhone with four nusachim, all 150 Tehillim and local zmanim.','siddur-for-iphone.html'),True))+'</div></section>'+related('siddur-for-iphone.html')+'</div>',head=alt_l+keep('siddur-for-iphone.html'))

# Watch guide
WATCH='''<section class="onwatch"><div class="wrap"><h2>What’s on the watch</h2>
<dl class="names names--big">
<div><dt>Now</dt><dd>A countdown to the next zman.</dd></div>
<div><dt>Siddur</dt><dd>The day’s service in Ashkenaz, Sefard, Edot Mizrach or Chabad.</dd></div>
<div><dt>Brachos</dt><dd>The bracha you need, without a search.</dd></div>
<div><dt>Zmanim</dt><dd>The day’s times for where you are.</dd></div>
<div><dt>Calendar</dt><dd>The Hebrew date and what falls on it.</dd></div>
<div><dt>Compass</dt><dd>Which way to face.</dd></div>
<div><dt>Omer</dt><dd>The count, in season.</dd></div>
</dl></div></section>'''
page('siddur-for-apple-watch.html','Offline Siddur and Zmanim for Apple Watch — Daven',D['siddur-for-apple-watch.html'],'<div class="guide-page">'+'<header class="head head--watch"><div class="wrap"><div><h1>A siddur for Apple Watch</h1><p class="lead">Read today’s tefillah or check the next zman on your wrist. It works offline, even when your iPhone is somewhere else.</p>'+acts(B('View Daven on the App Store','https://apps.apple.com/app/id6791022012?platform=watch'))+'</div><figure class="faces">'+watch('now').replace(' loading="lazy"','')+watch('siddur').replace(' loading="lazy"','')+'<figcaption>Captured on an Apple Watch in New York, 22&nbsp;Av&nbsp;5786.</figcaption></figure></div></header>'+WATCH+guide(f'''
<h2 class="big">How to install it</h2>
<div class="routes">
<div><h3>From your watch</h3><p>Open the App Store, search for Daven: Siddur &amp; Zmanim, and tap Get.</p></div>
<div><h3>From your iPhone</h3><p>If Daven is already installed, open the Watch app, go to My Watch, find Daven under Available Apps and tap Install.</p></div>
</div>
<p>Daven needs watchOS 10 or later. Once it’s installed, the watch loads its prayers and works out zmanim on its own. If it doesn’t appear, see <a href="https://support.apple.com/en-us/109023">Apple’s installation instructions</a>.</p>
{acts(B('Share on WhatsApp',wa('A siddur for Apple Watch that works offline, with the day’s prayers and local zmanim.','siddur-for-apple-watch.html'),True))}''','<figure class="faces faces--one">'+watch('zmanim')+'<figcaption>The day’s zmanim on the watch.</figcaption></figure>')+related('siddur-for-apple-watch.html')+'</div>',head=keep('siddur-for-apple-watch.html'))

# Zmanim guide
LAB=[(341,'Alos','5:41 AM','b'),(429,'Netz','7:09 AM','n'),(569,'Latest Shema (Gra)','9:29 AM','l'),(709,'Chatzos','11:49 AM','t'),(739,'Mincha Gedolah','12:19 PM','r'),(930,'Plag HaMincha','3:30 PM','r'),(988,'Shkiah','4:28 PM','s'),(1033,'Tzeis','5:13 PM','b')]
ARC=f'''<figure class="day-arc"><div class="sky"><svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><path class="sky__path" d="{path}"/></svg>{''.join(f'<i{" class=down" if t<R or t>S else ""} style="--l:{x(t):.2f}%;--t:{y(t):.2f}%"></i>' for t,*_ in LAB)}
{''.join(f'<span class="sky__label sky__label--{k}" style="--l:{x(t):.2f}%;--t:{y(t):.2f}%">{n}<b>{c}</b></span>' for t,n,c,k in LAB)}</div>
<div class="under"><dl class="wrap stations stations--all">{''.join(f'<div><dt>{n}</dt><dd>{c}</dd></div>' for t,n,c,k in LAB)}</dl><figcaption class="wrap">The times differ by place and by season. These are for New York on Friday, 11 December 2026.</figcaption></div></figure>'''
page('zmanim-guide.html','Local Zmanim and Jewish Prayer Times for iPhone — Daven',D['zmanim-guide.html'],'<div class="guide-page">'+head('How to read your local zmanim','Zmanim are the times that govern davening and much else in Jewish life. They change with your location, the date and the method of calculation.')+ARC+guide(f'''
<h2>What the names mean</h2>
<dl class="names">
<div><dt>Latest Shema</dt><dd>The morning deadline for saying Shema. Check whether the time shown follows the Gra or a Magen Avraham calculation.</dd></div>
<div><dt>Chatzos</dt><dd>Halachic midday, which can differ from noon on the clock.</dd></div>
<div><dt>Mincha Gedolah</dt><dd>The earliest standard time for Mincha. It falls after chatzos.</dd></div>
<div><dt>Shkiah and tzeis</dt><dd>Sunset and nightfall. A calendar can show several nightfall times, each based on a different definition.</dd></div>
</dl>
<h2>Why two calendars show different times</h2>
<p>First check the location, date and time zone. Then check the method. The Gra counts the hours of the day from sunrise to sunset, for example, while Magen Avraham calculations use a longer day. <a href="https://hebcal.github.io/api/core/classes/Zmanim.html">Hebcal explains the calculation definitions</a>. Follow the times and customs of your community.</p>
<h2>Find your zmanim in Daven</h2>
<ol>
<li>Open Daven on iPhone and set your location, or choose a city.</li>
<li>Open Zmanim to see the day’s times and the method behind each one.</li>
<li>When you travel, check that the location shown is where you are.</li>
</ol>
<p>Core zmanim work offline. Premium shows six opinions side by side.</p>
{acts(B('Get Daven free for iPhone'),B('Share on WhatsApp',wa('A quick guide to Jewish prayer times: latest Shema, chatzos, Mincha Gedolah, sunset and nightfall.','zmanim-guide.html'),True))}''',shot('zmanim-full',836,'Daven’s Zmanim screen for New York on Friday, 1 Teves, with the sun’s path, the four main times of the day and a list of zmanim naming the opinion behind each.',CAP))+related('zmanim-guide.html')+'</div>',head=keep('zmanim-guide.html'))

# Tehillim
T=['1–9','10–17','18–22','23–28','29–34','35–38','39–43','44–48','49–54','55–59','60–65','66–68','69–71','72–76','77–78','79–82','83–87','88–89','90–96','97–103','104–105','106–107','108–112','113–118','119:1–96','119:97–176','120–134','135–139','140–144','145–150']
def heb(n):
    l='טו' if n==15 else 'טז' if n==16 else ['','י','כ','ל'][n//10]+['','א','ב','ג','ד','ה','ו','ז','ח','ט'][n%10]
    return l+'׳' if len(l)==1 else l[0]+'״'+l[1]
TODAY='<section class="portion" data-tehillim-today hidden><div class="wrap"><p data-portion="date"></p><a href="#monthly-tehillim"></a></div></section>'
rows=''.join(f'<tr id="day-{i}"><th scope="row">{i} <span lang="he" dir="rtl">{heb(i)}</span></th><td><a href="https://www.sefaria.org/Psalms.{t.replace(":",".").replace("–","-")}">{"Psalm" if t.startswith("119") else "Psalms"} {t}</a></td></tr>' for i,t in enumerate(T,1))
page('daily-tehillim.html','Daily Tehillim by Hebrew Date &amp; Free iPhone App — Daven',D['daily-tehillim.html'],'<div class="guide-page">'+head('Daily Tehillim by Hebrew date','Find the day of the Hebrew month in the schedule below. In the free Daven app, today’s portion is already open, and all 150 chapters work offline.',acts(B(),B('Share on WhatsApp',wa('Daily Tehillim by Hebrew date, with links to read each portion.','daily-tehillim.html'),True)))+TODAY+guide(f'''
<h2 id="monthly-tehillim">Monthly Tehillim schedule</h2>
<p>Each link opens the text on Sefaria. You can also <a href="https://www.hebcal.com/learning/psalms">look up today’s portion on Hebcal</a>.</p>
<table class="table table--days" aria-labelledby="monthly-tehillim"><thead><tr><th scope="col">Hebrew day</th><th scope="col">Reading</th></tr></thead><tbody>{rows}</tbody></table>
<p>In a 29-day month, say both final portions on day 29, <a href="https://www.sefaria.org/Psalms.140-150">Psalms 140–150</a>.</p>
<h2>Tehillim in Daven</h2>
<p>Open Daily Tehillim for the portion that goes with the Hebrew date, or search for a chapter by number. The full Hebrew text is free, offline and needs no account. Premium adds weekly cycle tracking and chapter checkmarks.</p>
{acts(B('Get Daven free for iPhone'))}''',shot('tehillim',722,'Daily Tehillim in Daven on the first of Teves: the monthly cycle, Psalms 1 to 9.','The first of the month: Psalms 1–9.'))+related('daily-tehillim.html')+'</div>',head=keep('daily-tehillim.html'),scripts='<script src="luach-data.js?v='+V+'"></script>\n<script src="luach.js?v='+V+'"></script>\n')

# Chanukah
N=[('Fri, Dec 4','2026-12-04'),('Sat, Dec 5','2026-12-05'),('Sun, Dec 6','2026-12-06'),('Mon, Dec 7','2026-12-07'),('Tue, Dec 8','2026-12-08'),('Wed, Dec 9','2026-12-09'),('Thu, Dec 10','2026-12-10'),('Fri, Dec 11','2026-12-11')]
EIGHT='<section class="eight"><div class="wrap"><h2 id="chanukah-dates">The eight nights</h2><ol aria-labelledby="chanukah-dates">'+''.join(f'<li style="--k:{i}"><span class="eight__lights" aria-hidden="true">{"<i></i>"*i}</span><b>{i}<span class="vh"> {"light" if i==1 else "lights"},</span></b> <time datetime="{d}">{t}</time></li>' for i,(t,d) in enumerate(N,1))+'</ol></div></section>'
page('chanukah-davening.html','Chanukah 2026 Dates, Candle Count &amp; Davening — Daven',D['chanukah-davening.html'],'<div class="guide-page">'+head('Chanukah 2026 dates and davening','Chanukah began on Friday evening, December 4, and ended after nightfall on Saturday, December 12. Here is the candle count for each night, and what is added to davening.')+EIGHT+'<div class="pairs">'+pair('''
<p>These counts leave out the shamash. Light before Shabbos candles on both Fridays, December 4 and 11, and after Shabbos ends on Saturday, December 5. For exact times and the order at home, follow your local calendar and minhag. See <a href="https://www.hebcal.com/holidays/chanukah-2026">Hebcal’s dates</a> and <a href="https://www.chabad.org/holidays/chanukah/article_cdo/aid/605036/jewish/Hanukkah-2026-FAQ.htm">Chabad’s lighting guide</a>.</p>
<h2>Al HaNissim in the Amidah and bentching</h2>
<p>Al HaNissim is said in <strong>Modim</strong> in the Amidah, and in the second bracha of bentching, the bracha for the land. It starts with Maariv on the first night and continues through the eighth day.</p>
<h2>Full Hallel and Krias HaTorah</h2>
<p>Full Hallel is said at Shacharis every day. The Torah reading is from Parshas Naso, about the offerings brought to dedicate the Mishkan. See <a href="https://www.chabad.org/holidays/chanukah/article_cdo/aid/597180/jewish/Prayers-Blessings-Overview.htm">Chabad.org’s guide to Chanukah prayers</a> for the details.</p>
<h2>When Chanukah meets Rosh Chodesh Teves</h2>
<p>In 5787, Rosh Chodesh Teves fell on Thursday, December 10, and Friday, December 11. Ya’aleh V’yavo and the Musaf of Rosh Chodesh are added, and Hallel stays full because it is Chanukah. If you’re unsure about the order or your shul’s minhag, follow your community’s practice.</p>
''',fig('today',752,'Daven’s Today screen on the seventh day of Chanukah, with Hallel, Musaf and Torah reading in Shacharit and a reminder for Al HaNissim.','The seventh day of Chanukah, which was also Rosh Chodesh Teves.')).replace('</div></section>',f'''<div class="copy copy--on">
<h2>Outside Israel: V’sein Tal U’Matar from December 5</h2>
<p>In 2026, V’sein Tal U’Matar began in the weekday Amidah at Maariv on Saturday night, December 5, after Shabbos. This date is for communities outside Israel; Israel follows a different schedule. See <a href="https://www.chabad.org/calendar/view/day_cdo/aid/603606/jewish/Prayer-for-Rain.htm">Chabad.org’s calendar for December 5, 2026</a>.</p>
<h2>The day’s service in Daven</h2>
<p>Choose your nusach and open Today. The siddur follows the Jewish calendar and puts the day’s additions where they belong. The daily services and all 150 Tehillim are free and work offline. The separate seasonal library is part of Premium.</p>
{acts(B('Get the free daily siddur'),B('Share on WhatsApp',wa('Chanukah 2026 candle counts and what to add to davening, all on one page.','chanukah-davening.html'),True))}</div></div></section>''')+'</div>'+related('chanukah-davening.html')+'</div>',head=keep('chanukah-davening.html'))

# Hebrew
page('siddur-he.html','סידור תפילה חינם לאייפון, תהילים וזמני היום — Daven',D['siddur-he.html'],'<div class="guide-page">'+'<header class="head head--watch"><div class="wrap"><div><h1>סידור תפילה חינם לאייפון</h1><p class="lead">שחרית, מנחה וערבית לפי היום והנוסח שלכם, לצד כל ספר תהילים וזמני היום לפי המיקום.</p>'+acts(B('להורדה בחינם','https://apps.apple.com/il/app/daven-siddur-zmanim/id6791022012'),B('שיתוף בוואטסאפ',wa('סידור תפילה חינם לאייפון עם ארבעה נוסחים, כל ספר תהילים וזמני היום.','siddur-he.html'),True))+'</div>'+fig('reader-he',424,'פתיחת שחרית בסידור: מודה אני, ראשית חכמה ותורה צווה, בנוסח אשכנז','תחילת שחרית בנוסח אשכנז.')+'</div></header><section class="ask"><div class="wrap ask__grid"><div><h2>תפילות היום בנוסח שלכם</h2><p>בחרו נוסח אשכנז, ספרד, עדות המזרח או חב״ד. במסך ״היום״ תוכלו לפתוח את התפילה המתאימה. הסידור מתעדכן לפי הלוח העברי וכולל את תוספות היום, למשל יעלה ויבוא בראש חודש ועל הנסים בחנוכה.</p></div><div><h2>זמני היום בארץ ובחו״ל</h2><p>בחרו עיר ובדקו את ההגדרה של ארץ ישראל או חו״ל. מסך הזמנים מציג, בין השאר, את סוף זמן קריאת שמע, חצות, מנחה גדולה ושקיעה. ליד כל זמן מופיעה שיטת החישוב.</p></div><div><h2>מה כלול בחינם?</h2><p>הסידור היומי בכל ארבעת הנוסחים, כל 150 מזמורי תהילים וזמני היום הבסיסיים זמינים גם בלי חיבור לאינטרנט. אין צורך לפתוח חשבון או להתחיל מינוי. תרגום לאנגלית, תעתיק ותכונות נוספות זמינים בגרסת הפרימיום.</p></div></div></section>'+'</div>',he=True,ogtitle='סידור תפילה חינם לאייפון — Daven',ogdesc='תפילות היום בארבעה נוסחים, כל ספר תהילים וזמני היום לפי המיקום.',head=alt_l+keep('siddur-he.html'))

# FAQ
Q=[('Does Daven work offline?','<p>Yes. The prayers, the calendar, your settings, bookmarks, reading progress and core zmanim all work without a connection. That includes the daily siddur and all 150 chapters of Tehillim, and the seasonal library if you have Premium. Daf Yomi pages need a connection the first time you open them.</p>',''),
('Which nusachim does Daven include?','<p>Ashkenaz, Sefard, Edot Mizrach and Chabad. Your setting changes the whole library: the services, the brachos and the text inside them.</p>',''),
('What does “the siddur that knows what today is” mean?','<p>Daven follows the Jewish calendar. On Rosh Chodesh, Shacharis has Hallel and Musaf in it. On Chanukah you’ll find Al HaNissim, on a fast day Aneinu, and on motzei Shabbos Atah Chonantanu and Havdalah. On an ordinary Tuesday, none of them appear. The same goes for every tefillah, bentching included.</p>',''),
('Where can I find the weekly parsha?','<p>On <strong>Today</strong>, look below the Hebrew date. The coming parsha is there when no Yom Tov or calendar event is using that line.</p><p>You can also open <strong>Calendar</strong>, select an upcoming <strong>Saturday</strong> in the month, and scroll to the details below it. Selecting a weekday does not show the parsha.</p><p>Use the <strong>Israel schedule</strong> switch near the bottom of Calendar for your location: on for Israel, off for the Diaspora.</p>','weekly-parsha'),
('Is an account required?','<p>No. An account is only for optional sync of your settings, bookmarks and reading progress between devices. You sign in with an emailed link, so there’s no password.</p>',''),
('What’s free and what’s Premium?','<p>The daily siddur in all four nusachim, with the complete services, and all of Tehillim are free, and will stay free. Premium adds English translation and transliteration, the specialty and seasonal library, Daf Yomi in beta, six zmanim opinions side by side, Prayer Direction, monthly and weekly Tehillim cycles, a cholim list for Mi Sheberach, calendar sync, printable prayer sheets, and sync between devices.</p>',''),
('How much does Premium cost?','<p>$29.99 a year, $3.99 a month, or $79.99 once (US prices). Both subscriptions include a 7-day free trial for eligible new subscribers. Your local price and eligibility appear in the app before you buy. Apple handles all billing.</p>',''),
('How do I cancel a subscription?','<p>Subscriptions are managed by Apple, not inside the app. Open <a href="https://apps.apple.com/account/subscriptions">Apple’s subscription settings</a>, or on your iPhone go to Settings, your name, then Subscriptions. Cancel at least 24 hours before the period ends to avoid the next charge.</p>',''),
('How do refunds work?','<p>Purchases are made through Apple, so ask Apple for a refund at <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>. Apple reviews and decides every request.</p>',''),
('How do I restore Premium on a new phone?','<p>Sign in with the Apple Account that made the purchase, then in Daven open Settings, Premium, Restore purchases.</p>',''),
('Why is a zman different from my shul calendar?','<p>Zmanim depend on the method and the exact location. Check the selected city and the Israel or Diaspora setting, and look at the method Daven names beside the time. Then follow your community calendar and your own halachic authority. Daven is an aid, not a posek.</p>',''),
('Does the app work on Shabbos?','<p>By default, Daven shows a rest screen on Shabbos and Yom Tov and returns after they end. You can change this in Settings; follow your own practice.</p>',''),
('Does the tefillin mirror record me?','<p>No. It’s a live preview from your front camera. Nothing is recorded, stored or uploaded.</p>',''),
('How do I delete my synced account?','<p>In Daven, open Settings, Account, Delete synced account. This permanently removes the account and everything synced to it. It does not cancel an Apple subscription; do that in your Apple Account settings.</p>',''),
('What data does Daven collect?','<p>As little as possible. There are no ads, no sale of data and no cross-app tracking. Anonymous analytics leave out prayer text and anything personal you write, and you can turn them off in Settings. Optional sync stores what you choose to sync, and location lookups can use your coordinates. The details are in the <a href="privacy.html">privacy policy</a>.</p>','')]
GR=[('Davening',[0,1,2,11]),('Zmanim and the calendar',[3,10]),('Premium and billing',[5,6,7,8,9]),('Your data',[4,14,12,13])]
page('faq.html','FAQ — Daven',D['faq.html'],head('Questions and answers')+'<div class="wrap groups">'+''.join(f'<section class="related__grid"><h2>{t}</h2>{faqs([Q[i] for i in k])}</section>' for t,k in GR)+f'<section class="related__grid"><h2>Didn’t find it?</h2><div class="copy"><p>Write to the person who makes Daven. Complaints and suggestions are equally welcome.</p>{acts(B("Contact the developer","contact.html",True))}</div></section></div>',cur='faq',head=keep('faq.html'))

# Support
W=[('faq.html','Questions and answers','Offline use, nusachim, Premium, sync, zmanim and more.'),('contact.html','Contact the developer','Send a suggestion, report a problem or ask a question.'),('https://apps.apple.com/account/subscriptions','Manage your subscription','Change or cancel your plan with Apple. Cancel at least 24 hours before it renews.'),('https://reportaproblem.apple.com','Request a refund','Apple bills every purchase, so refunds come from Apple.')]
F=[('I can’t find the weekly parsha','<p>Open Calendar, tap an upcoming Saturday and look below the month. Weekdays don’t show the parsha. <a href="faq.html#weekly-parsha">The shortcut on Today, and the Israel or Diaspora setting</a></p>',''),
('Premium isn’t showing after I paid','<p>In Daven, open Settings, Premium, Restore purchases, signed in with the Apple Account that made the purchase. If it still doesn’t appear, use the <a href="contact.html">contact form</a> and include the approximate purchase date.</p>',''),
('The times look wrong','<p>Check the city shown above your zmanim, and the Israel or Diaspora setting. Every zman names its method, so you can choose the opinion your community follows.</p>',''),
('Sync isn’t working between my devices','<p>Sign in to the same account on both devices, under Settings, Account, and connect both to the internet for a moment. Sync is part of Premium.</p>',''),
('The app shows a rest screen','<p>It’s Shabbos or Yom Tov at the location Daven is using. The app returns after it ends. You can change this in Settings.</p>','')]
page('support.html','Support — Daven',D['support.html'],head('How can we help?')+'<div class="wrap"><ul class="ways">'+''.join(f'<li><a href="{u}"><b>{t}</b><span>{d}</span></a></li>' for u,t,d in W)+f'</ul></div><section class="fixes"><div class="wrap related__grid"><h2>Quick fixes</h2>{faqs(F)}</div></section>',cur='support',head=keep('support.html'))

# Contact
mail='mailto:muttyrabb@gmail.com?subject=Daven%20support'
page('contact.html','Contact — Daven',D['contact.html'],head('Tell us what to fix, or what to build','Every message reaches the developer. Replies go to the email address you enter.')+f'''<div class="wrap sheet"><div>
<form class="form" id="contact-form" novalidate>
<div role="group" aria-labelledby="kind-label"><p class="form__label" id="kind-label">What is it about?</p><div class="chip-row">
<button type="button" class="chip" data-kind="suggestion" aria-pressed="true">Suggestion</button>
<button type="button" class="chip" data-kind="complaint" aria-pressed="false">Complaint</button>
<button type="button" class="chip" data-kind="question" aria-pressed="false">Question</button>
<button type="button" class="chip" data-kind="billing" aria-pressed="false">Billing and refunds</button>
</div></div>
<div class="field"><label for="email">Your email</label><input id="email" name="email" type="email" autocomplete="email" inputmode="email" required placeholder="you@example.com" aria-describedby="form-error" /></div>
<div class="field"><label for="message">Your message</label><textarea id="message" name="message" required minlength="10" placeholder="What happened, or what would make Daven better?" aria-describedby="form-error"></textarea></div>
<div class="hp" aria-hidden="true"><label for="website">Leave this field empty</label><input id="website" name="website" type="text" tabindex="-1" autocomplete="off" /></div>
<p class="form__error" id="form-error" role="alert"></p>
<div><button class="btn" type="submit">Send message</button></div>
</form>
<noscript><p>Please email <a href="{mail}">muttyrabb@gmail.com</a> instead. The form needs JavaScript.</p></noscript>
<div class="sent" id="contact-success" tabindex="-1" hidden><h2>Message sent</h2><p>Thank you. Replies go to the email address you entered.</p></div>
</div>
<aside class="side copy"><h2>Prefer email?</h2><p>Write to <a href="{mail}">muttyrabb@gmail.com</a>.</p><h2>Billing</h2><p>Apple handles every purchase. Ask for a refund at <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>, and cancel a subscription in your <a href="https://apps.apple.com/account/subscriptions">Apple Account settings</a>. We can point you the right way, but Apple decides.</p></aside></div>''',cur='contact',head=keep('contact.html'))

# Share
src=open('/tmp/claude-0/s/286183541315/scratchpad/orig/share.html').read()
wh=re.search(r'https://wa\.me/[^"]*',src)[0]; msg=re.search(r'<textarea[^>]*>(.*?)</textarea>',src,re.S)[1]
page('share.html','Share Daven — A Free Siddur for iPhone',D['share.html'],head('A siddur to pass along','Know someone who’d use it? The daily siddur and all 150 Tehillim are free, and there’s no account to set up.')+f'''<div class="wrap sheet share-page"><div class="copy">
<h2><label for="share-message">Send a message</label></h2>
<textarea class="share-text" id="share-message" readonly rows="5">{msg}</textarea>
<div class="actions"><button class="btn" type="button" data-share hidden>Share Daven</button><button class="btn" type="button" data-copy-share hidden>Copy message</button><a class="btn btn--quiet" href="{wh}">Share on WhatsApp</a></div>
<p id="share-status" role="status" aria-live="polite"></p>
<noscript><p>Select and copy the message above to share it.</p></noscript>
<h2 id="share-video-title">Or send a short video</h2>
<p>A 19-second introduction, for a friend or a community that welcomes app recommendations.</p>
<details class="film"><summary>Watch the introduction</summary><video controls playsinline preload="none" width="1080" height="1920" poster="assets/daven-introduction-poster.jpg" aria-label="Daven introduction, 19 seconds" aria-describedby="video-transcript"><source src="assets/daven-introduction.mp4" type="video/mp4" /><a href="assets/daven-introduction.mp4">Download the Daven introduction video.</a></video>
<p id="video-transcript">A quieter place to daven. The daily siddur, free on iPhone. Four nusachim, ready offline: Ashkenaz, Sefard, Edot Mizrach and Chabad. No account needed to start. Daven: a free siddur for iPhone. Daily prayers. All 150 Tehillim. Download on the App Store at davenapp.com. Optional in-app purchases.</p></details>
<div class="actions"><a class="btn btn--quiet" href="assets/daven-introduction.mp4" download="Daven-introduction.mp4">Download video (MP4)</a></div>
</div>
<aside class="side" id="scan"><div class="qr"><img src="assets/daven-app-store-qr.png" width="820" height="820" alt="QR code for Daven on the App Store" /></div><p class="cap">Scan with an iPhone camera to open Daven on the App Store.</p><div class="actions">{B('Get Daven free')}<a href="assets/daven-app-store-qr.png" download="Daven-App-Store-QR.png">Download QR code</a></div><p class="cap">Premium is optional. <a href="siddur-for-iphone.html">What’s free and how to start</a></p></aside></div>''',head=keep('share.html'))

# Legal: wording unchanged
for n,t in(('privacy.html','Privacy policy — Daven'),('terms.html','Terms of use — Daven')):
    o=open('/tmp/claude-0/s/286183541315/scratchpad/orig/'+n).read()
    m=re.search(r'<h1>(.*?)</h1>\s*(<p class="updated">.*?</p>)(.*?)</div>\s*</main>',o,re.S)
    page(n,t,D[n],f'<header class="head"><div class="wrap"><h1>{m[1]}</h1>{m[2]}</div></header><div class="wrap legal">{m[3].strip()}</div>',head=keep(n))
page('404.html','Page not found — Daven','This page is not on davenapp.com.',head('There’s no page here','The address may have changed, or it may have been typed wrong.',acts(B('Go to the homepage','/'),'<a href="support.html">Support</a>')),robots='  <meta name="robots" content="noindex" />\n')
