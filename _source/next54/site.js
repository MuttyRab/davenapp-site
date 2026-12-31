// Daven · davenapp.com — shared behavior for every page.
document.documentElement.classList.add('js');
// Section links glide once someone clicks. Until then the page must land at once, or late fonts leave it in the wrong place.
document.addEventListener('click', () => document.documentElement.classList.add('glide'), { capture: true, once: true });
// Far links do not glide: past twenty screens nothing on the way can be drawn, and the window would go dark. The page is there at once, and the old picture dissolves into the new one.
document.addEventListener('click', (event) => {
  const link = event.target.closest?.('a[href*="#"]'); if (!link || event.defaultPrevented || event.button || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey || link.target || link.pathname !== location.pathname || link.origin !== location.origin) return;
  const to = link.hash.length > 1 && document.getElementById(decodeURIComponent(link.hash.slice(1))); if (!to || Math.abs(to.getBoundingClientRect().top) < innerHeight * 3) return;
  event.preventDefault(); const html = document.documentElement; const go = () => { html.style.scrollBehavior = 'auto'; if (location.hash !== link.hash) location.hash = link.hash; to.scrollIntoView({ behavior: 'instant' }); setTimeout(() => { html.style.scrollBehavior = ''; }, 300); };
  // the new place has a moment to put up its picture before it is shown
  if (!document.startViewTransition || matchMedia('(prefers-reduced-motion: reduce)').matches) { go(); return; }
  document.startViewTransition(() => { go(); return new Promise((done) => setTimeout(done, 160)); }).finished.catch(() => {});
});

// A browser without AVIF (Safari before 16.4 on an older Mac) gets the same pictures as WebP, and its scenes stay still pictures (scroll.js). Nobody else asks for these files.
(function pictures() {
  const sources = (box) => box.querySelectorAll('source[srcset*=".avif"]').forEach((source) => { source.srcset = source.srcset.replaceAll('.avif', '.webp'); source.type = 'image/webp'; });
  const other = (img) => { if (img.parentElement?.tagName === 'PICTURE') sources(img.parentElement); if (img.src.includes('.avif')) img.src = img.src.replace('.avif', '.webp'); };
  const test = new Image();
  test.onerror = () => {
    sources(document);
    const text = (rules) => [...rules].map((rule) => (rule.cssRules?.length ? `@media ${rule.media?.mediaText || 'all'}{${text(rule.cssRules)}}` : ['background-image', 'border-image-source'].filter((name) => rule.style?.getPropertyValue(name).includes('.avif')).map((name) => `${rule.selectorText}{${name}:${rule.style.getPropertyValue(name).replaceAll('.avif', '.webp')}}`).join(''))).join('');
    const sheet = document.createElement('style');
    sheet.textContent = [...document.styleSheets].map((one) => { try { return text(one.cssRules); } catch { return ''; } }).join('');
    document.head.append(sheet);
    addEventListener('error', (event) => { if (event.target instanceof HTMLImageElement) other(event.target); }, true);
    document.querySelectorAll('img').forEach((img) => { if (img.complete) other(img); });
  };
  test.src = 'data:image/avif;base64,AAAAIGZ0eXBhdmlmAAAAAGF2aWZtaWYxbWlhZk1BMUEAAADrbWV0YQAAAAAAAAAhaGRscgAAAAAAAAAAcGljdAAAAAAAAAAAAAAAAAAAAAAOcGl0bQAAAAAAAQAAAB5pbG9jAAAAAEQAAAEAAQAAAAEAAAETAAAAHgAAAChpaW5mAAAAAAABAAAAGmluZmUCAAAAAAEAAGF2MDFDb2xvcgAAAABqaXBycAAAAEtpcGNvAAAAFGlzcGUAAAAAAAAAAQAAAAEAAAAQcGl4aQAAAAADCAgIAAAADGF2MUOBIAAAAAAAE2NvbHJuY2x4AAEADQAGgAAAABdpcG1hAAAAAAAAAAEAAQQBAoMEAAAAJm1kYXQSAAoHOAAGkBDQaTIRH/JihO////FgAACQNY48ftw=';
})();

// Bring the result of an action onto the screen when it would land outside it.
const show = (element) => element.scrollIntoView({ block: 'nearest', behavior: 'instant' });

// Footer year.
document.querySelectorAll('[data-year]').forEach((el) => { el.textContent = String(new Date().getFullYear()); });

// Retire dated promotions while keeping the guide available from the guide list.
// Scrolling back up brings the way to the app along.
(function follow() {
  const nav = document.querySelector('.nav');
  if (!nav) return;
  let last = scrollY;
  let turned = scrollY;
  addEventListener('scroll', () => {
    const y = Math.max(0, scrollY);
    if (document.querySelector('.reels') && document.documentElement.matches('.is-live, .is-still')) { nav.classList.toggle('is-stuck', y > 90 || y > 4 && document.querySelector('h1').getBoundingClientRect().top < 66) /* on a phone on its side the words come under the bar at once */; nav.classList.toggle('is-early', y < innerHeight * 1.2); last = turned = y; return; } // on the first page the bar has one place, and keeps it
    if ((y < last) !== (last < turned)) turned = last;
    if (y < 140 || y - turned > 40) nav.classList.remove('is-stuck');
    else if (turned - y > 90 && y > innerHeight * 0.9) nav.classList.add('is-stuck');
    last = y;
  }, { passive: true });
})();

document.querySelectorAll('[data-hide-after]').forEach((element) => {
  element.hidden = Date.now() >= Date.parse(element.dataset.hideAfter);
});

// Mobile menu: the hamburger toggles the sheet; any link tap, outside tap,
// or Escape closes it.
(function menu() {
  const button = document.querySelector('.nav__menu');
  const sheet = document.getElementById('nav-sheet');
  if (!button || !sheet) return;
  const label = button.textContent;
  const setOpen = (open) => {
    sheet.hidden = !open;
    button.textContent = open ? button.dataset.close : label;
    button.setAttribute('aria-expanded', String(open));
  };
  button.addEventListener('click', () => setOpen(sheet.hidden));
  sheet.addEventListener('click', (event) => { if (event.target.closest('a')) setOpen(false); });
  document.addEventListener('click', (event) => {
    if (!sheet.hidden && !event.target.closest('.nav')) setOpen(false);
  });
  document.addEventListener('keydown', (event) => {
    if (event.key !== 'Escape' || sheet.hidden) return;
    setOpen(false);
    button.focus();
  });
})();

// Contact form → the Daven contact endpoint. The message is emailed to the
// developer; replies go to the address the sender enters.
(function contact() {
  const form = document.getElementById('contact-form');
  if (!form) return;
  const ENDPOINT = 'https://rmzhcaofizqyjvfunfiy.supabase.co/functions/v1/contact';
  const chips = form.querySelectorAll('.chip');
  let kind = 'suggestion';
  chips.forEach((chip) => {
    chip.addEventListener('click', () => {
      kind = chip.dataset.kind;
      chips.forEach((c) => c.setAttribute('aria-pressed', String(c === chip)));
    });
  });

  const errorEl = form.querySelector('.form__error');
  const button = form.querySelector('button[type="submit"]');
  const clear = () => {
    errorEl.textContent = '';
    [form.email, form.message].forEach((field) => field.removeAttribute('aria-invalid'));
  };
  // An error sits under the field it is about, or above the button when sending failed.
  const fail = (text, field) => {
    if (field) {
      field.after(errorEl);
      field.setAttribute('aria-invalid', 'true');
      field.focus({ preventScroll: true });
      show(field);
    } else {
      button.parentElement.before(errorEl);
    }
    errorEl.textContent = text;
    show(errorEl);
  };
  form.addEventListener('submit', async (event) => {
    event.preventDefault();
    clear();
    const email = form.email.value.trim();
    const message = form.message.value.trim();
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) { fail('Enter the email address you want a reply at.', form.email); return; }
    if (message.length < 10) { fail('Add a little more detail so we can help.', form.message); return; }
    button.disabled = true;
    button.textContent = 'Sending…';
    const controller = new AbortController();
    const timeout = setTimeout(() => controller.abort(), 12000);
    try {
      const res = await fetch(ENDPOINT, {
        method: 'POST',
        signal: controller.signal,
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ kind, email, message, website: form.website.value }),
      });
      const body = await res.json().catch(() => ({}));
      if (!res.ok) throw new Error(body.error || 'The message could not be sent right now — please try again shortly.');
      form.hidden = true;
      const sent = document.getElementById('contact-success');
      sent.hidden = false;
      sent.focus({ preventScroll: true });
      show(sent);
    } catch (err) {
      button.disabled = false;
      button.textContent = 'Send message';
      if (err.name === 'AbortError') fail('The connection timed out. Try again or use the email link on this page.');
      else if (err instanceof TypeError) fail('The message didn’t go through. Check your connection and try again, or use the email link on this page.');
      else fail(err.message);
    } finally {
      clearTimeout(timeout);
    }
  });
})();

// Sharing is always initiated by the visitor. No contacts are read or sent.
(function sharing() {
  const message = document.getElementById('share-message');
  if (!message) return;
  const status = document.getElementById('share-status');
  const copy = document.querySelector('[data-copy-share]');
  const share = document.querySelector('[data-share]');
  copy.hidden = false;
  copy.addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(message.value);
      status.textContent = 'Message copied. Paste it into a conversation you choose.';
    } catch {
      message.focus({ preventScroll: true });
      message.select();
      status.textContent = 'Select and copy the highlighted message.';
    }
    show(status);
  });
  if (navigator.share) {
    share.hidden = false;
    share.addEventListener('click', async () => {
      try {
        await navigator.share({ title: 'Daven — a free siddur for iPhone', text: message.value });
      } catch (error) {
        if (error.name === 'AbortError') return;
        status.textContent = 'Sharing is unavailable here. You can copy the message instead.';
        show(status);
      }
    });
  }
})();

// Guide share links keep WhatsApp as a universal fallback. On devices with the
// native share sheet, offer every installed sharing destination instead.
(function guideSharing() {
  const links = document.querySelectorAll('.guide-page a[href^="https://wa.me/?text="]');
  if (!links.length || !navigator.share) return;

  links.forEach((link) => {
    let message;
    try {
      message = new URL(link.href).searchParams.get('text') || '';
    } catch {
      return;
    }
    const lines = message.split('\n');
    const finalLine = lines[lines.length - 1];
    const hasSharedUrl = /^https?:\/\//.test(finalLine);
    const url = hasSharedUrl ? finalLine : window.location.href;
    const text = hasSharedUrl ? lines.slice(0, -1).join('\n') : message;
    const fallback = link.href;
    link.textContent = document.documentElement.lang === 'he' ? 'שיתוף המדריך' : 'Share this guide';

    link.addEventListener('click', async (event) => {
      event.preventDefault();
      try {
        await navigator.share({ title: document.title.replace(/ — Daven$/, ''), text, url });
      } catch (error) {
        if (error.name !== 'AbortError') window.location.href = fallback;
      }
    });
  });
})();

// candle flames move while the page moves (scenes.css)
if (document.querySelector('.flames')) { let rest = 0; addEventListener('scroll', () => { document.documentElement.classList.add('is-moving'); clearTimeout(rest); rest = setTimeout(() => document.documentElement.classList.remove('is-moving'), 400); }, { passive: true }); }
// a link to one answer opens it
(() => { const show = () => { const at = location.hash && document.getElementById(decodeURIComponent(location.hash.slice(1))); if (at && at.tagName === 'DETAILS') { at.open = true; at.scrollIntoView(); } }; show(); addEventListener('hashchange', show); })();
