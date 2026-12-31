"""Run with python check_discovery.py SITE_ROOT after generating Daven HTML.
Requires html5lib, playwright and chromium on PATH. Uses a loopback server only.
"""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import shutil
import sys
from threading import Thread
from urllib.parse import urljoin, urldefrag
import xml.etree.ElementTree as ET

import html5lib
from playwright.sync_api import sync_playwright

os.chdir(sys.argv[1])
root = 'https://davenapp.com/'
pages = {}
for loc in ET.parse('sitemap.xml').iterfind('.//{*}loc'):
    url = loc.text
    assert url.startswith(root) and url not in pages
    parser = html5lib.HTMLParser(namespaceHTMLElements=False)
    doc = parser.parse(Path(url[len(root):] or 'index.html').read_text())
    assert not parser.errors, (url, parser.errors)
    assert [e.get('href') for e in doc.findall('.//link[@rel="canonical"]')] == [url]
    assert len(doc.findall('.//h1')) == 1
    assert not any('noindex' in e.get('content','').lower() for e in doc.findall('.//meta[@name="robots"]'))
    pages[url] = doc

for url, doc in pages.items():
    for a in doc.findall('.//a[@href]'):
        target, fragment = urldefrag(urljoin(url, a.get('href')))
        if target.startswith(root):
            if target.startswith(root+"assets/"):
                assert Path(target[len(root):]).is_file(), target
                continue
            assert target in pages, (url, target)
            if fragment:
                assert pages[target].find(f'.//*[@id="{fragment}"]') is not None, (url, fragment)
app = json.loads(pages[root].find('.//script[@type="application/ld+json"]').text)
assert app['downloadUrl'].endswith('/id6791022012')
assert 'aggregateRating' not in app
assert any('watchOS' in os for os in app['operatingSystem'])
print(len(pages), 'pages passed')
with ThreadingHTTPServer(('127.0.0.1',0), SimpleHTTPRequestHandler) as server, sync_playwright() as pw:
    Thread(target=server.serve_forever,daemon=True).start()
    base = f'http://127.0.0.1:{server.server_port}/'
    browser = pw.chromium.launch(executable_path=shutil.which('chromium'))
    for w,h in [(390,844),(1440,900)]:
        p = browser.new_page(viewport=dict(width=w,height=h),is_mobile=w<500,has_touch=w<500)
        errors = []
        p.on('pageerror',lambda e: errors.append(str(e)))
        p.route('**/*',lambda r: r.continue_() if r.request.url.startswith(base) else r.abort())
        for guide in ('iphone','apple-watch'):
            p.goto(base)
            assert 'Siddur App' in p.title()
            assert p.locator('.get__rate').evaluate('(e)=>e.scrollWidth<=e.clientWidth')
            if w<500:
                p.locator('.nav__menu').click()
            p.locator('a[href="/#guides"]:visible').first.click()
            path = f'siddur-for-{guide}.html'
            p.locator(f'#guides a[href="{path}"]').click(timeout=8000)
            p.wait_for_url(base+path); p.locator('main a[href^="https://apps.apple.com/app/id6791022012"]').first.wait_for(state='attached') # the click returns before the page is there
            assert p.url == base+path
            assert p.locator('main a[href^="https://apps.apple.com/app/id6791022012"]').count()
            assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
            assert not errors, errors
            print(w, p.title())
        p.close()
    browser.close()
