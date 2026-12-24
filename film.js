// Daven · davenapp.com: what each scene does with the scroll. scroll.js says how far along a scene the page stands, from 0 to 1; this file says what stands there.
(function film() {
  const { roll, run, cues, clamp, ease, cut, tall, lay, onto, scale, EDGE } = window.DAVEN.roll;
  const all = (root, what) => [...root.querySelectorAll(what)];
  // a film may carry the stretches its words belong to; until it is here, these stand in for them
  const words = (list, film, spans) => { let mine = null; let of = null; return (u) => { const now = film.head?.cues || spans; if (now !== of) { of = now; mine = cues(list, now); } mine(u); }; };

  // ---- One Friday. The sun goes round the room and the camera comes in between the candlesticks. Shabbos is on the screen when the candles burn.
  (function friday() {
    const root = document.querySelector('[data-friday]'); if (!root) return;
    const set = root.querySelector('.set'); const glass = set.querySelector('.glass'); const screens = all(glass, 'img'); const sheen = glass.querySelector('.sheen'); const sweep = glass.querySelector('.sweep');
    const TURN = [0, 0.33, 0.68, 0.93]; const WIDE = 0.05; const film = roll(set, 'friday', { after: set.querySelector('.set__still') });
    const hour = words(all(root, '[data-hour] span'), film, [[0, 0.345], [0.345, 0.69], [0.69, 0.86], [0.86, 0.95], [0.95, 1]]);
    let w = 0; let h = 0; let put = '';
    const size = () => { w = set.clientWidth; h = set.clientHeight; put = ''; };
    const place = (u) => {
      // the screen stands exactly on the glass in the picture that is being shown, and moves with it
      const c = film.head?.c; const own = film.on && c && film.drawn >= 0; let points;
      if (own) { const i = Math.min(c.length - 1, Math.floor(film.drawn)); const f = film.drawn - i; const next = c[Math.min(c.length - 1, i + 1)]; points = c[i].map((v, k) => v + (next[k] - v) * f); } else points = glass.dataset[tall.matches ? 'port' : 'desk'].split(' ').map(Number);
      const matrix = onto(402, 874, scale(points, w, h)); if (matrix !== put) { put = matrix; screens.forEach((img) => { img.style.transform = matrix + EDGE; }); sheen.style.transform = matrix; sweep.style.transform = matrix; }
      // a light crosses the glass with the scroll, and the next screen stands where it has passed
      let q = 1; screens.forEach((img, i) => { const k = i ? ease((u - TURN[i]) / WIDE) : 1; const here = k > 0 && (i === 0 || img.complete && img.naturalWidth); img.classList.toggle('is-on', Boolean(here)); img.style.clipPath = here && k < 1 ? 'inset(0 0 0 ' + (100 - k * 108).toFixed(2) + '%)' : ''; if (here && k < 1) q = k; });
      sweep.firstElementChild.style.opacity = q < 1 ? 1 : 0; if (q < 1) sweep.firstElementChild.style.transform = 'translateX(' + (372 - q * 434).toFixed(1) + 'px)';
    };
    let at = 0; const tell = (u) => { at = u === null ? 0 : u; place(at); hour(u); };
    new ResizeObserver(() => { size(); place(at); }).observe(set); size(); screens[0].src ||= screens[0].dataset.src; place(0);
    addEventListener('load', () => screens.forEach((img) => { img.src ||= img.dataset.src; }), { once: true });
    const still = set.querySelector('.set__still img'); const ready = () => still.decode().catch(() => {}).then(() => root.classList.add('is-ready'));
    if (still.complete) ready(); else still.addEventListener('load', ready, { once: true });
    run(root, { film, tell, first: true, to: -0.14 });
  })();

  // ---- The day changes. One long table: the camera travels along it, and the year goes by behind the phone.
  (function days() {
    const root = document.querySelector('[data-days]'); if (!root) return;
    const film = roll(root.querySelector('.table__in'), 'days', { after: root.querySelector('.table picture') });
    run(root, { film, tell: words(all(root, '[data-take]'), film, [[0, 0.26], [0.33, 0.62], [0.7, 1]]), from: 0.2, to: 0.05 });
  })();

  // ---- Kedusha. The camera comes down to the leather; a light crosses it, and where it has passed, the gold and the page on the phone carry the other opening.
  (function gold() {
    const root = document.querySelector('[data-gold]'); if (!root) return;
    const film = roll(root.querySelector('[data-words]'), 'kedusha', { rest: 0.379, after: root.querySelector('.words') });
    run(root, { film, tell: words(all(root, '[data-nusach] b'), film, [[0, 0.52], [0.54, 1]]), from: 0.22, to: 0.12 });
  })();

  // ---- The sill. One winter day passes over the city as the page goes by; the phone's own list and the words beside it move on with the light.
  (function zmanim() {
    const root = document.querySelector('[data-window]'); if (!root) return; const box = root.querySelector('.reel');
    const film = roll(box, 'window', { rest: root.matches('header') ? 0.25 : 0.78 }); const line = root.querySelector('[data-zman]'); const part = (n) => line.querySelector('[data-z="' + n + '"]');
    const NAMES = ['Alos', 'Earliest tallis and tefillin', 'Netz', 'Latest Shema, Magen Avraham', 'Latest Shema, Vilna Gaon', 'Latest Shacharis', 'Chatzos', 'Mincha Gedolah', 'Mincha Ketanah', 'Plag HaMincha', 'Candle lighting', 'Shkiah', 'Tzeis'];
    const DIGITS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_';
    const format = new Intl.DateTimeFormat('en-US', { timeZone: 'America/New_York', year: 'numeric', month: 'numeric', day: 'numeric', hour: 'numeric', minute: 'numeric', hourCycle: 'h23' });
    const say = (t) => ((Math.floor(t / 60) + 11) % 12) + 1 + ':' + String(t % 60).padStart(2, '0') + ' ' + (t < 720 ? 'AM' : 'PM');
    const rows = all(document, '[data-times] li'); const date = document.querySelector('[data-z-date]'); const day0 = root.querySelector('[data-zman-day]'); const live = root.querySelector('[data-now]'); const steps = day0 ? all(day0, 'p') : [];
    function tick() {
      const data = window.DAVEN_NY; if (!data) return;
      const now = Object.fromEntries(format.formatToParts(new Date()).map((p) => [p.type, Number(p.value)]));
      const index = Math.round((Date.UTC(now.year, now.month - 1, now.day) - Date.parse(data.start + 'T00:00:00Z')) / 86400000);
      if (index < 0 || (index + 2) * 26 > data.d.length) { line.hidden = true; return; }
      const day = (i) => NAMES.map((_, k) => DIGITS.indexOf(data.d[(i * 13 + k) * 2]) * 64 + DIGITS.indexOf(data.d[(i * 13 + k) * 2 + 1]));
      const m = now.hour * 60 + now.minute; let times = day(index); let base = 0;
      if (m >= Math.max(...times)) { times = day(index + 1); base = 1440; }
      const k = times.map((t, i) => [t, i]).filter(([t]) => t && t + base > m).sort((a, b) => a[0] - b[0])[0][1];
      const left = times[k] + base - m; const h = Math.floor(left / 60);
      part('name').textContent = NAMES[k]; part('at').textContent = say(times[k]);
      part('left').textContent = 'in ' + (h ? h + (h > 1 ? ' hours' : ' hour') + (left % 60 ? ' ' : '') : '') + (left % 60 || !h ? (left % 60) + ' min' : '') + ', New York' + (base ? ', tomorrow' : '');
      live.textContent = '. Right now: ' + NAMES[k] + ', ' + say(times[k]) + (base ? ' tomorrow' : '');
      if (line.hidden) { line.hidden = false; lay(); }
      if (!rows.length) return;
      date.textContent = new Intl.DateTimeFormat('en-GB', { timeZone: 'UTC', weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' }).format(new Date(Date.UTC(now.year, now.month - 1, now.day) + (base ? 86400000 : 0))).replace(/^(\w+),? /, '$1, ');
      rows.forEach((row, i) => { row.hidden = !times[i]; row.firstElementChild.textContent = say(times[i]); row.classList.toggle('is-next', i === k); if (i === k) row.setAttribute('aria-current', 'time'); else row.removeAttribute('aria-current'); });
    }
    const get = () => { const script = document.createElement('script'); script.src = 'ny-zmanim.js?v=1'; script.onload = () => { tick(); setInterval(() => { if (!document.hidden) tick(); }, 5000); }; document.head.append(script); };
    if (document.readyState === 'complete') get(); else addEventListener('load', get, { once: true });
    const name = steps.length ? words(steps, film, steps.map((_, i) => [i / steps.length, (i + 1) / steps.length])) : () => {}; let put = '';
    // on a wide screen the phone starts where the words are, so the picture stands aside until the camera has come round
    const aside = (u) => { const v = u === null ? '' : Math.max(0, 1 - u / 0.65) ** 1.3; const now = v === '' ? '' : v.toFixed(3); if (now !== put) { put = now; box.style.setProperty('--aside', now); } };
    run(root, { film, tell: (u) => { name(u); aside(u); }, from: 0.5, to: 0.25, first: root.matches('header'), start: root.matches('header') ? 0.25 : 0 });
  })();

  // ---- The eight nights. A candle comes down into its cup, takes light, and the room is brighter by one.
  (function nights() {
    const root = document.querySelector('[data-nights]'); if (!root) return; const film = roll(root.querySelector('.reel'), 'nights'); const steps = all(root, '.zman--day p');
    run(root, { film, tell: words(steps, film, steps.map((_, i) => [i / 8, (i + 1) / 8])), from: 0.5, to: 0.05, first: true });
  })();

  // ---- The morning comes round over the seforim on the iPhone guide.
  (function morning() { const root = document.querySelector('[data-morning]'); if (root) run(root, { film: roll(root.querySelector('.reel'), 'morning'), from: 0.5, to: 0.1, first: true }); })();

  // ---- The phone goes dark in the next room, and the watch turns to you. At the end of the page the day begins again, and the phone wakes.
  [['[data-watch]', 'watch', 0.4, 0.1], ['[data-dawn]', 'dawn', 0.35, 0]].forEach(([where, name, from, to]) => {
    const root = document.querySelector(where); if (root) run(root, { film: roll(root.querySelector('.reel'), name, { rest: 1 }), from, to });
  });

  // ---- Along the shelf: the camera is beside the siddur and Tehillim while the page says what is free, and has come to the other books when it says Premium.
  (function shelf() {
    const root = document.querySelector('[data-shelf]'); if (!root) return;
    const stage = root.querySelector('.shelf-run__stage'); const more = root.querySelector('.shelf-run__more'); const film = roll(root.querySelector('.act__see'), 'shelf');
    const mid = (e, y) => { const r = e.getBoundingClientRect(); return r.top + y + r.height / 2; };
    run(stage, { watch: root, film, tell: words([root.querySelector('.shelf-run__in'), root.querySelector('.shelf-run__tag')], film, [[0, 0.4], [0.62, 1]]), from: 0.35, to: 0.1, hold: () => !tall.matches,
      way: (y, vh, one) => { if (one.pinned) return null; const r = root.getBoundingClientRect(); one.top = r.top + y; one.high = r.height; return tall.matches ? null : [r.top + y + (root.matches('.is-under') ? vh * 0.4 : -vh * 0.1), mid(more, y) - vh * 0.42]; } });
  })();
  lay();
})();
