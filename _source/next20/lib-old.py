import math,re,json
OUT='/home/user/davenapp-site/'
APP='https://apps.apple.com/app/id6791022012'
V='57'
WALT={'now':'Now on the watch: 58 minutes and 8 seconds to Plag Hamincha at 6:38 PM, and a Daven Mincha button.','siddur':'Siddur on the watch: Shacharis, Mincha, marked now, and Maariv.','zmanim':'Zmanim on the watch for New York: Plag Hamincha 6:38, Sunset 8:06, Tzeis Hakochavim 8:52.','brachos':'Brachos on the watch: Birchas Hamazon, blessings before eating and blessings after eating.'}
def watch(n): return f'<img src="assets/app/watch-{n}.webp" width="396" height="484" alt="{WALT[n]}" loading="lazy" decoding="async" />'
def pic(n,w,h,alt,lazy=True,sizes='(max-width: 860px) 90vw, 32vw',cls=''):
    a=f'<picture><source type="image/avif" srcset="assets/app/{n}-804.avif 804w, assets/app/{n}-1206.avif 1206w" sizes="{sizes}" /><img src="assets/app/{n}-804.webp" srcset="assets/app/{n}-804.webp 804w, assets/app/{n}-1206.webp 1206w" sizes="{sizes}" width="{w}" height="{h}" alt="{alt}"'
    return a+(' loading="lazy" decoding="async"' if lazy else ' decoding="async"')+' /></picture>'
T0,T1,R,S=341,1033,429,988
def x(t): return 5+90*(t-T0)/(T1-T0)
def y(t):
    a=math.sin(math.pi*(t-R)/(S-R)); a=a if a>=0 else math.tanh(a*4)/4
    return 78-68*a
HE=['עלות השחר','משיכיר','הנץ החמה','סוף זמן ק״ש מג״א','סוף זמן ק״ש גר״א','סוף זמן תפילה','חצות','מנחה גדולה','מנחה קטנה','פלג המנחה','הדלקת נרות','שקיעה','צאת הכוכבים']
path='M'+' L'.join(f'{x(t):.2f} {y(t):.2f}' for t in range(T0,T1+1,6))+f' L{x(T1):.2f} {y(T1):.2f}'
Z=[(341,'Alos','Four mil, 72 minutes as degrees'),(367,'Earliest tallis and tefillin','The standard measure'),(429,'Netz','Sea-level horizon'),(525,'Latest Shema','Magen Avraham'),(569,'Latest Shema','Vilna Gaon (Gra)'),(616,'Latest Shacharis','Vilna Gaon (Gra)'),(709,'Chatzos','True solar midday'),(739,'Earliest Mincha','Vilna Gaon (Gra)'),(872,'Mincha Ketanah','Vilna Gaon (Gra)'),(930,'Plag HaMincha','Vilna Gaon (Gra)'),(970,'Candle lighting','The general custom'),(988,'Shkiah','Sea-level horizon'),(1033,'Tzeis','Three small stars')]
dots=''.join(f'<i{" class=down" if t<R or t>S else " class=next" if t==569 else ""} style="--l:{x(t):.2f}%;--t:{y(t):.2f}%"></i>' for t,_,_ in Z)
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
def page(name,title,desc,body,cur='',he=False,head='',og='assets/og.png',scripts='',ogtitle=None,robots='',ogdesc=None):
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
{canon}  <meta name="theme-color" content="#fbf8f1" />
  <link rel="icon" href="{'/' if name=='404.html' else ''}assets/icon-64.png" />
  <link rel="apple-touch-icon" href="{'/' if name=='404.html' else ''}assets/apple-touch-icon.png" />
  <link rel="preload" href="{'/' if name=='404.html' else ''}assets/fonts/frank-{'hebrew' if he else 'latin'}.woff2" as="font" type="font/woff2" crossorigin />
  <link rel="preload" href="{'/' if name=='404.html' else ''}assets/fonts/{'assistant-hebrew' if he else 'frank-hebrew' if name=='index.html' else 'assistant-latin'}.woff2" as="font" type="font/woff2" crossorigin />
  <link rel="stylesheet" href="{'/' if name=='404.html' else ''}styles.css?v={V}" />
{head}</head>
<body>
{nav(cur,he)}

<main id="main" tabindex="-1">
{body.strip(chr(10))}
</main>

{footer(he)}

{scripts}<script src="{'/' if name=='404.html' else ''}site.js?v={V}" defer></script>
</body>
</html>
'''
    if name=='404.html': html=re.sub(r'(href|src)="(?!https?:|/|#|mailto)',r'\1="/',html)
    open(OUT+name,'w').write(html)
