// Daven · davenapp.com — shared behavior for every page.
document.documentElement.classList.add('js');
// Section links glide once someone clicks. Until then the page must land at once, or late fonts leave it in the wrong place.
document.addEventListener('click', () => document.documentElement.classList.add('glide'), { capture: true, once: true });

// Bring the result of an action onto the screen when it would land outside it.
const show = (element) => element.scrollIntoView({ block: 'nearest', behavior: 'instant' });

// Footer year.
document.querySelectorAll('[data-year]').forEach((el) => { el.textContent = String(new Date().getFullYear()); });

// Retire dated promotions while keeping the guide available from the guide list.
document.querySelectorAll('[data-hide-after]').forEach((element) => {
  element.hidden = Date.now() >= Date.parse(element.dataset.hideAfter);
});

// Mobile menu: the hamburger toggles the sheet; any link tap, outside tap,
// or Escape closes it.
(function menu() {
  const button = document.querySelector('.nav__menu');
  const sheet = document.getElementById('nav-sheet');
  if (!button || !sheet) return;
  const setOpen = (open) => {
    sheet.hidden = !open;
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

// Zmanim: moving the sun shows which zman comes next, on the day and in the city the page names.
(function sky() {
  const box = document.querySelector('[data-sky]');
  const zmanim = window.DAVEN_ZMANIM;
  if (!box || !zmanim) return;
  const input = box.querySelector('input');
  const sun = box.querySelector('.sky__sun');
  const out = (name) => document.querySelector('[data-now="' + name + '"]');
  const [first, , netz] = zmanim;
  const shkiah = zmanim[zmanim.length - 2];
  const last = zmanim[zmanim.length - 1];
  const board = [...document.querySelectorAll('[data-board] li')];
  const dots = [...box.querySelectorAll('i')];
  const all = document.querySelector('[data-board-all]');
  // On a phone the list shows the five times around the sun until the rest are asked for.
  const around = (k) => {
    const start = Math.max(0, Math.min(board.length - 5, k - 1));
    board.forEach((row, n) => row.classList.toggle('near', n >= start && n < start + 5));
  };
  // Rows differ in height, so keep room for the tallest five and nothing below moves under a dragging thumb.
  const hold = () => {
    const list = all.parentElement;
    const short = list.classList.contains('board--short');
    list.classList.remove('board--short');
    const heights = board.map((row) => row.offsetHeight);
    list.classList.toggle('board--short', short);
    const tallest = Math.max(...heights.slice(4).map((_, n) => heights.slice(n, n + 5).reduce((sum, h) => sum + h, 0)));
    list.style.setProperty('--five', tallest + 'px');
  };
  if (all) {
    around(4);
    all.hidden = false;
    all.parentElement.classList.add('board--short');
    hold();
    if (document.fonts) document.fonts.ready.then(hold);
    window.addEventListener('resize', hold);
    all.addEventListener('click', () => {
      const before = all.getBoundingClientRect().top;
      const open = all.parentElement.classList.toggle('board--short') === false;
      all.setAttribute('aria-expanded', String(open));
      all.textContent = open ? 'Show fewer' : 'All 13 zmanim';
      // Closing the list takes rows out above the button, so keep the button where it was pressed.
      if (!open) window.scrollBy({ top: all.getBoundingClientRect().top - before, behavior: 'instant' });
    });
  }
  const clock = (t) => ((Math.floor(t / 60) + 11) % 12 + 1) + ':' + String(t % 60).padStart(2, '0') + (t < 720 ? ' AM' : ' PM');
  input.disabled = false;
  input.addEventListener('input', () => {
    const t = Number(input.value);
    let height = Math.sin(Math.PI * (t - netz[0]) / (shkiah[0] - netz[0]));
    if (height < 0) height = Math.tanh(height * 4) / 4;
    sun.style.setProperty('--x', 5 + 90 * (t - first[0]) / (last[0] - first[0]) + '%');
    sun.style.setProperty('--y', 78 - 68 * height + '%');
    sun.classList.toggle('down', t < netz[0] || t > shkiah[0]);
    const next = zmanim.find((zman) => zman[0] > t) || last;
    const upcoming = zmanim.indexOf(next);
    board.forEach((row, k) => {
      row.classList.toggle('past', k < upcoming);
      row.classList.toggle('next', k === upcoming);
    });
    dots.forEach((dot, k) => dot.classList.toggle('next', k === upcoming));
    around(upcoming);
    out('at').textContent = next[0] > t ? 'At ' + clock(t) + ', next is' : 'At ' + clock(t) + ', the stars are out';
    out('time').textContent = clock(next[0]);
    out('name').textContent = next[1];
    out('by').textContent = next[2];
    input.setAttribute('aria-valuetext', clock(t) + '. Next: ' + next[1] + ', ' + clock(next[0]));
  });
})();
