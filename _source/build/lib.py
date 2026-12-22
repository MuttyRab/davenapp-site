import math,re,json
OUT='/home/user/davenapp-site/'
APP='https://apps.apple.com/app/id6791022012'
V='70'
WALT={'now':'Now on the watch: 58 minutes and 8 seconds to Plag Hamincha at 6:38 PM, and a Daven Mincha button.','siddur':'Siddur on the watch: Shacharis, Mincha, marked now, and Maariv.','zmanim':'Zmanim on the watch for New York: Plag Hamincha 6:38, Sunset 8:06, Tzeis Hakochavim 8:52.','brachos':'Brachos on the watch: Birchas Hamazon, blessings before eating and blessings after eating.'}
def watch(n): return f'<img src="assets/app/watch-{n}.webp" width="396" height="484" alt="{WALT[n]}" loading="lazy" decoding="async" />'
def pic(n,w,h,alt,lazy=True,sizes='(max-width: 860px) 90vw, 32vw',cls=''):
    a=f'<picture><source type="image/avif" srcset="assets/app/{n}-804.avif 804w, assets/app/{n}-1206.avif 1206w" sizes="{sizes}" /><img src="assets/app/{n}-804.webp" srcset="assets/app/{n}-804.webp 804w, assets/app/{n}-1206.webp 1206w" sizes="{sizes}" width="{w}" height="{h}" alt="{alt}"'
    return a+(' loading="lazy" decoding="async"' if lazy else ' decoding="async"')+' /></picture>'
T0,T1,R,S=341,1033,429,988
HE=['עלות השחר','משיכיר','הנץ החמה','סוף זמן ק״ש מג״א','סוף זמן ק״ש גר״א','סוף זמן תפילה','חצות','מנחה גדולה','מנחה קטנה','פלג המנחה','הדלקת נרות','שקיעה','צאת הכוכבים']
def nav(cur='',he=False):
    def l(h,t,c): return f'<a href="{h}"'+(' aria-current="page"' if c and c==cur else '')+f'>{t}</a>'
    if he:
        links=[('/#features','איך זה עובד',''),('/#premium','פרימיום',''),('faq.html','שאלות',''),('support.html','תמיכה','')];cta='להורדה';menu='תפריט';appl='https://apps.apple.com/il/app/daven-siddur-zmanim/id6791022012'
    else:
        links=[('/#features','Features',''),('/#guides','Guides',''),('/#premium','Premium',''),('faq.html','FAQ','faq'),('support.html','Support','support')];cta='Get the app';menu='Menu';appl=APP
    ex=[('contact.html','יצירת קשר' if he else 'Contact','contact')]
    ho='<a class="nav__brand" href="/"><img src="assets/icon-64.png" alt="" width="34" height="34" />Daven</a>'
    b='\n        '
    return f'''<a class="skip" href="#main">{'לתוכן העמוד' if he else 'Skip to content'}</a>
<header class="nav">
  <div class="wrap nav__inner">
    {ho}
    <nav class="nav__links" aria-label="{'ניווט' if he else 'Site'}">
        {b.join(l(*x) for x in links)}
        <a class="nav__cta" href="{appl}">{cta}</a>
    </nav>
    <a class="nav__cta nav__cta--bar" href="{appl}">{cta}</a>
    <button class="nav__menu" type="button" aria-expanded="false" aria-controls="nav-sheet">{menu}</button>
  </div>
  <nav class="nav__sheet" id="nav-sheet" hidden aria-label="{menu}">
        {b.join(l(*x) for x in links+ex)}
        <a href="{appl}">{cta}</a>
  </nav>
</header>'''
def footer(he=False):
    if he:
        L=[('share.html','שיתוף'),('faq.html','שאלות'),('support.html','תמיכה'),('contact.html','יצירת קשר'),('privacy.html','פרטיות'),('terms.html','תנאי שימוש'),('siddur-for-iphone.html','English')];t='לוח השנה וזמני היום משתנים לפי שיטת החישוב ומנהג הקהילה. יש לפעול לפי הוראת הרב שלכם.';lab='קישורים'
    else:
        L=[('share.html','Share Daven'),('faq.html','FAQ'),('support.html','Support'),('contact.html','Contact'),('privacy.html','Privacy'),('terms.html','Terms'),('siddur-he.html','<span lang="he" dir="rtl">עברית</span>')];t='Calendar and zmanim calculations vary by method and community custom. Follow your own halachic authority.';lab='Footer'
    return f'''<footer class="footer">
  <div class="wrap">
    <div class="footer__top">
      <p class="footer__brand">Daven</p>
      <nav aria-label="{lab}">{' '.join(f'<a href="{h}">{x}</a>' for h,x in L)}</nav>
    </div>
    <p class="footer__legal">© <span data-year>2026</span> Daven. {t}</p>
    <p class="footer__legal footer__marks"{' lang="en" dir="ltr"' if he else ''}>Apple, iPhone, Apple Watch and the App Store are trademarks of Apple Inc.</p>
  </div>
</footer>'''
ARTICLES=('chanukah-davening.html','daily-tehillim.html','siddur-for-apple-watch.html','zmanim-guide.html')
def page(name,title,desc,body,cur='',he=False,head='',og='assets/og.png',scripts='',ogtitle=None,robots='',ogdesc=None,cls='over',theme='#0f0c08'):
    url='https://davenapp.com/'+('' if name=='index.html' else name)
    ogtitle=ogtitle or title
    canon='' if name=='404.html' else f'''  <link rel="canonical" href="{url}" />
  <meta name="apple-itunes-app" content="app-id=6791022012" />
  <meta property="og:type" content="{'article' if name in ARTICLES else 'website'}" />
  <meta property="og:site_name" content="Daven" />{chr(10)+'  <meta property="og:locale" content="he_IL" />' if he else ''}
  <meta property="og:url" content="{url}" />
  <meta property="og:title" content="{ogtitle}" />
  <meta property="og:description" content="{ogdesc or desc}" />
  <meta property="og:image" content="https://davenapp.com/{og}" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta name="twitter:card" content="summary_large_image" />
'''
    gv='  <meta name="google-site-verification" content="KOYwzaF7KQ76-udQFPuBM1Hu_UAQCyKjwRdZH_Lq3cs" />\n' if name=='index.html' else ''
    html=f'''<!doctype html>
<html lang="{'he' if he else 'en'}"{' dir="rtl"' if he else ''}>
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
{gv}{robots}  <title>{title}</title>
  <meta name="description" content="{desc}" />
{canon}  <meta name="theme-color" content="{theme}" />
  <link rel="icon" href="{'/' if name=='404.html' else ''}assets/icon-64.png" />
  <link rel="apple-touch-icon" href="{'/' if name=='404.html' else ''}assets/apple-touch-icon.png" />
  <link rel="preload" href="{'/' if name=='404.html' else ''}assets/fonts/frank-{'hebrew' if he else 'latin'}.woff2" as="font" type="font/woff2" crossorigin />
  <link rel="preload" href="{'/' if name=='404.html' else ''}assets/fonts/{'assistant-hebrew' if he else 'frank-hebrew' if name=='index.html' else 'assistant-latin'}.woff2" as="font" type="font/woff2" crossorigin />
  <link rel="stylesheet" href="{'/' if name=='404.html' else ''}styles.css?v={V}" />
  <link rel="stylesheet" href="{'/' if name=='404.html' else ''}scenes.css?v={V}" />
{head}</head>
<body{' class='+chr(34)+cls+chr(34) if cls else ''}>
{nav(cur,he)}

<main id="main" tabindex="-1">
{body.strip(chr(10))}
</main>

{footer(he)}

{scripts}<script src="{'/' if name=='404.html' else ''}site.js?v={V}" defer></script>
</body>
</html>
'''
    if name=='404.html': html=re.sub(r'(href|src|srcset)="(?!https?:|/|#|mailto)',r'\1="/',html)
    open(OUT+name,'w').write(html)

X='/tmp/claude-0/s/286183541315/scratchpad/exr/'
def J(n):
    try:return json.load(open(X+n+'.json'))
    except FileNotFoundError:return {}
def badge(u=APP,he=False):
    # Apple's own artwork, unaltered
    return f'<a class="badge" href="{u}"><img src="assets/badge/app-store{"-he" if he else ""}.svg" width="{182 if he else 180}" height="60" alt="{"הורדה מה-App Store" if he else "Download on the App Store"}" /></a>'
def hidden(q,c):
    # a light that stands behind the phone is not drawn over it
    if not c:return False
    x=[p[0] for p in c];y=[p[1] for p in c];return min(x)-.012<q[0]<max(x)+.012 and min(y)-.01<q[1]-q[2]*.5<max(y)
def flames(n,key=None):
    # live flames laid over the wicks of a render: x, wick, height as a share of the picture
    o=''
    for f in('desk','port'):
        L=(J(key(f)) if key else J(f'st-{n}-{f}')).get('f',[])
        if not key:L=[q for q in L if not hidden(q,J(f'st-{n}-{f}').get('c'))]
        if L:o+=f'<div class="flames flames--{f}" aria-hidden="true">'+''.join(f'<i style="--x:{x*100:.3f}%;--y:{y*100:.3f}%;--h:{h/.70*100:.3f}%;--d:-{(i*.37)%1.4:.2f}s;--t:{1.25+(i*7%5)*.09:.2f}s"></i>' for i,(x,y,h) in enumerate(L))+'</div>'
    return o
def pts(c): return ' '.join(f'{v:.5f}' for p in c for v in p)
SCR={'day-tue':'tue','day-chan':'chan','day-purim':'purim','day-av':'av','day-teshuva':'teshuva','day-hoshana':'hoshana','lean':'reader','kos':'reader','lie':'zlist-dark','lie2':'zlist','stack':'cal','teh':'tehillim','nun':'chan','share':'reader'}
def corners(n,f):
    if n=='lie2':
        c=J(f'st-lie-{f}').get('c');return c and [[1-c[k][0],c[k][1]] for k in(1,0,3,2)]
    return J(f'st-{n}-{f}').get('c')
def glass(n):
    # the same screen again at full sharpness, for displays that can show it; the picture underneath already has it
    a,b=corners(n,'desk'),corners(n,'port')
    if not a or not b:return ''
    g=f'<div class="glass" data-glass data-desk="{pts(a)}" data-port="{pts(b)}" aria-hidden="true"><img data-src="assets/screens/{SCR[n]}.avif" width="408" height="880" alt="" /></div>'
    if n=='share':
        a,b=J('st-share-desk')['c2'],J('st-share-port')['c2'];g+=f'<div class="glass" data-glass data-desk="{pts(a)}" data-port="{pts(b)}" aria-hidden="true"><img data-src="assets/screens/fri-am.avif" width="408" height="880" alt="" /></div>'
    return g
def shot(n,alt='',lazy=True,cls='',w=(1920,1080),p=(1000,1180),x=.5,y=.5,extra='',key=None,v=''):
    return f'<div class="shot {cls}" style="--rd:{w[0]/w[1]:.5f};--rp:{p[0]/p[1]:.5f};--px:{x};--py:{y}"><div class="shot__in">{art(n,alt,"shot__art",lazy,w,p,v)}{flames(n,key)}{glass(n) if n in SCR else ""}{extra}</div></div>'
def scene(n,say,alt='',cls='',**k): return f'<section class="scene {cls}">{shot(n,alt,True,"scene__shot",**k)}<div class="wrap scene__say">{say}</div></section>'

def clock(t): h=t//60; return f"{(h-1)%12+1}:{t%60:02d} {'AM' if h<12 else 'PM'}"
FINE=('day','night')
def art(n,alt,cls='',lazy=True,w=(1920,1080),p=(1000,1200),v=''):
    tall=f'assets/art/{n}-port.avif';wide=f'assets/art/{n}-desk.avif';ts=ws=''
    if n in FINE:
        tall+=f' {p[0]}w, assets/art/{n}-port-fine.avif 1197w';ts=' sizes="max(100vw, 67vh)"';wide+=f' 1600w, assets/art/{n}-desk-fine.avif 2400w';ws=' sizes="max(100vw, 178vh)"'
    return f'<picture class="{cls}"><source media="(max-width: 860px), (max-aspect-ratio: 1/1)" srcset="{tall}"{ts} type="image/avif" width="{p[0]}" height="{p[1]}" /><source srcset="{wide}"{ws} type="image/avif" /><img src="assets/art/{n}-desk.jpg" width="{w[0]}" height="{w[1]}" alt="{alt}"'+(' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"')+f'{v} /></picture>'
TILES=[('iphone','siddur-for-iphone.html','Set up on iPhone'),('watch','siddur-for-apple-watch.html','The siddur on Apple Watch'),('zmanim','zmanim-guide.html','Read your local zmanim'),('tehillim','daily-tehillim.html','Tehillim by Hebrew date'),('chanukah','chanukah-davening.html','Chanukah davening')]
def shelf(me=''):
    t=[x for x in TILES if x[1]!=me]
    return f'<nav class="shelf{" shelf--four" if me else ""}" id="guides" aria-labelledby="guide-title"><h2 class="vh" id="guide-title">{"More guides" if me else "Guides"}</h2><ul>'+''.join(f'<li><a href="{u}"><img src="assets/art/tile-{k}.avif" width="560" height="760" alt="" loading="lazy" decoding="async" /><span>{n}</span></a></li>' for k,u,n in t)+'</ul></nav>'
NY=[('alos','Alos',HE[0],''),('misheyakir','Earliest tallis and tefillin',HE[1],''),('sunrise','Netz',HE[2],''),('shemaMga','Latest Shema',HE[3],'Magen Avraham'),('shemaGra','Latest Shema',HE[4],'Vilna Gaon (Gra)'),('shacharis','Latest Shacharis',HE[5],'Vilna Gaon (Gra)'),('chatzos','Chatzos',HE[6],''),('minchaGedolah','Mincha Gedolah',HE[7],'Vilna Gaon (Gra)'),('minchaKetanah','Mincha Ketanah',HE[8],'Vilna Gaon (Gra)'),('plag','Plag HaMincha',HE[9],'Vilna Gaon (Gra)'),('candleLighting','Candle lighting',HE[10],''),('sunset','Shkiah',HE[11],''),('tzeis','Tzeis',HE[12],'')]
FRI=[341,364,429,525,569,616,709,739,872,930,970,988,1033]
def horizon(id='zmanim',top='',tag='h2',cls='',link=' <a href="zmanim-guide.html">How to read your zmanim</a>'):
    return f'''<section class="horizon{cls}" id="{id}" data-sky="shkiah">
  <div class="horizon__views" aria-hidden="true">{''.join(f'<img src="assets/art/sky-{k}.avif" width="2000" height="1000" alt="" loading="lazy" decoding="async" data-view="{k}" />' for k in ('night','dawn','netz','morning','day','late','shkiah','dusk'))}</div>
  <div class="wrap horizon__grid">
    <div class="next">
      {top}<{tag}><span data-next="name">Next zman</span> <span class="next__by" data-next="by">in New York</span></{tag}>
      <p class="next__at" data-next="at">Shkiah on Friday, 11 December 2026</p>
      <p class="next__left" data-next="left" role="timer" aria-live="off">4:28 PM</p>{badge() if top else ''}
    </div>
    <div class="times">
      <p class="times__title"><span data-next="title">New York, Friday 11 December 2026</span> <span class="times__tip" data-next="tip" hidden>Choose a time to see its sky</span> <button type="button" data-next="now" hidden>Back to the next zman</button></p>
      <ol class="times__list" data-times>{''.join(f'<li data-zman="{k}"><button type="button" disabled><b>{clock(FRI[i])}</b><span>{n}{f"<small>{b}</small>" if b else ""}</span><i lang="he" dir="rtl">{h}</i></button></li>' for i,(k,n,h,b) in enumerate(NY))}</ol>
      <p class="horizon__note">These are Daven’s own times for New York. In the app they follow you, offline, and each one names the opinion behind it.{link}</p>
    </div>
  </div>
</section>'''
SCENES='<script src="scenes.js?v='+V+'" defer></script>\n'
def cover(h,lead='',extra='',name='faq',alt='',cls='',w=(1920,1080),p=(1000,1180),x=.5,y=.5,key=None):
    return f'<header class="cover {cls}">{shot(name,alt,False,"cover__shot",w,p,x,y,"",key)}<div class="wrap cover__say"><h1>{h}</h1>'+(f'<p class="lead">{lead}</p>' if lead else '')+extra+'</div></header>'
def phone(n,alt,cap=''): return f'<figure class="device"><img src="assets/art/phone-{n}.avif" width="620" height="1000" alt="{alt}" loading="lazy" decoding="async" />'+(f'<figcaption>{cap}</figcaption>' if cap else '')+'</figure>'
