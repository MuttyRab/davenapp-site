# the page in WebKit itself (WebKitGTK MiniBrowser; Safari's engine family, not Safari). wk.py <url> <w> <h> <folder> <positions as share of the page...>
import json,sys,urllib.error,time,urllib.request,base64,subprocess,os
u,w,h,o,*P=sys.argv[1:];w,h=int(w),int(h);x=subprocess.Popen(['Xvfb',':71','-screen','0','1600x1100x24'],stderr=-3);time.sleep(1);d=subprocess.Popen(['WebKitWebDriver','--port=4555'],env={**os.environ,'DISPLAY':':71','WEBKIT_DISABLE_SANDBOX_THIS_IS_DANGEROUS':'1','LIBGL_ALWAYS_SOFTWARE':'1','no_proxy':'127.0.0.1,localhost'},stdout=-3,stderr=-3);time.sleep(2)
op=urllib.request.build_opener(urllib.request.ProxyHandler({}))
def c(m,p,b=None):
    try:r=op.open(urllib.request.Request('http://127.0.0.1:4555'+p,method=m,data=json.dumps(b).encode() if b is not None else None,headers={'content-type':'application/json'}),timeout=60);return json.load(r)['value']
    except urllib.error.HTTPError as e:print('DRIVER',p[-30:],e.read()[:400]);raise SystemExit(1)
try:
    s=c('POST','/session',{'capabilities':{'alwaysMatch':{'webkitgtk:browserOptions':{'binary':'/usr/lib/x86_64-linux-gnu/webkit2gtk-4.1/MiniBrowser','args':['--automation']}}}});I='/session/'+s['sessionId'];js=lambda t,*a:c('POST',I+'/execute/sync',{'script':t,'args':list(a)})
    c('POST',I+'/window/rect',{'width':w,'height':h});c('POST',I+'/url',{'url':u});time.sleep(4);print(js('return [navigator.userAgent,innerWidth,innerHeight,document.documentElement.className,document.documentElement.scrollHeight]'))
    js('window.__e=[];addEventListener("error",e=>__e.push(e.message||("load "+(e.target.src||e.target.href))),true)')
    H=js('return document.documentElement.scrollHeight-innerHeight')
    for i,p in enumerate(P):
        y=js("const e=document.querySelector(arguments[0]);return e?e.getBoundingClientRect().top+scrollY:-1",p.split('+')[0])+float((p.split('+')+['0'])[1])*h if p[0]=='#' else float(p)*H
        z=js('return scrollY')
        for k in range(1,13):js('scrollTo({top:arguments[0],behavior:"instant"})',z+(y-z)*k/12);time.sleep(.12)
        time.sleep(1.6);open(f'{o}/s{i:02d}.png','wb').write(base64.b64decode(c('GET',I+'/screenshot')));print(p,js('return [Math.round(scrollY),document.documentElement.scrollWidth-innerWidth]'),flush=True)
    if os.environ.get('PROBE'):print('PROBE',js(os.environ['PROBE']))
    print('errors',js('return __e'));c('DELETE',I)
finally:d.kill();x.kill()
