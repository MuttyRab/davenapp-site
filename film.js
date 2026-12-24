// Daven · davenapp.com: what each scene does with the scroll. scroll.js says how far along a scene the page stands, from 0 to 1; this file says what stands there.
(function film() {
  const { near } = window.DAVEN;
  const { roll, run, runs, carry, lay3, square, spot, pacer, cues, clamp, ease, cut, tall, lay, onto, scale, EDGE } = window.DAVEN.roll;
  const all = (root, what) => [...root.querySelectorAll(what)];
  // a film may carry the stretches its words belong to; until it is here, these stand in for them
  const words = (list, film, spans, quiet) => { let mine = null; let of = null; return (u) => { const now = film.head?.cues || spans; if (now !== of) { of = now; mine = cues(list, now, quiet); } mine(u); }; };

  // where a light changes the page on the phone it goes the whole way across: nobody can stop with half of one page beside half of the next
  const across = (film, gaps) => { film.whole_ = (p) => { const g = gaps.find(([a, b]) => p > a && p < b); return !g ? p : p < (g[0] + g[1]) / 2 ? g[0] : g[1]; }; };

  // The shape of each picture, and the four corners of the phone's glass in the first and in the last one of a scene, in parts of the picture
  const AT = {
    friday: { desk: [1.7778, null, [0.5274, 0.2396, 0.7047, 0.2348, 0.6889, 0.9723, 0.5074, 0.959]], port: [0.6667, null, [0.306, 0.293, 0.7162, 0.2904, 0.6884, 0.9153, 0.267, 0.9076]] },
    days: { desk: [1.6, [0.6903, 0.1747, 0.8658, 0.1708, 0.8611, 0.8004, 0.682, 0.788], [0.6875, 0.1028, 0.9132, 0.0991, 0.9147, 0.8971, 0.6828, 0.8899]], port: [0.8, [0.5281, 0.1844, 0.8688, 0.1768, 0.859, 0.8139, 0.5048, 0.7889], [0.4933, 0.1013, 0.9463, 0.0936, 0.9466, 0.9243, 0.4678, 0.9085]] },
    kedusha: { desk: [2.2222, [0.6396, 0.1144, 0.8116, 0.0757, 0.9602, 0.7089, 0.749, 0.768], null], port: [0.9362, [0.2932, 0.5127, 0.6764, 0.4873, 0.9537, 1.3558, 0.2926, 1.4312], null] },
    window: { desk: [1.7778], port: [0.8] }, watch: { desk: [1.7804], port: [1] }, shelf: { desk: [1.7804], port: [0.6286] },
  };

  // ---- One Friday. The sun goes round the room and the camera comes in between the candlesticks. Shabbos is on the screen when the candles burn.
  (function friday() {
    const root = document.querySelector('[data-friday]'); if (!root) return;
    const set = root.querySelector('.set'); const glass = set.querySelector('.glass'); const screens = all(glass, 'img'); const sheen = glass.querySelector('.sheen'); const sweep = glass.querySelector('.sweep');
    const TURN = [0, 0.33, 0.68, 0.94]; const WIDE = 0.05; const film = roll(set, 'friday', { after: set.querySelector('.set__still') }); across(film, TURN.slice(1).map((v) => [v, v + WIDE])); const dim = glass.querySelector('.dim');
    const hour = words(all(root, '[data-hour] span'), film, [[0, 0.345], [0.345, 0.69], [0.69, 0.83], [0.84, 0.965], [0.97, 1]]);
    let w = 0; let h = 0; let put = '';
    const size = () => { w = set.clientWidth; h = set.clientHeight; put = ''; };
    const place = (u) => {
      // the screen stands exactly on the glass in the picture that is being shown, and moves with it
      const c = film.head?.c; const own = film.on && c && film.drawn >= 0; let points;
      if (own) { const i = Math.min(c.length - 1, Math.floor(film.drawn)); const f = film.drawn - i; const next = c[Math.min(c.length - 1, i + 1)]; points = c[i].map((v, k) => v + (next[k] - v) * f); } else points = glass.dataset[tall.matches ? 'port' : 'desk'].split(' ').map(Number);
      const matrix = onto(402, 874, scale(points, w, h)); if (matrix !== put) { put = matrix; screens.forEach((img) => { img.style.transform = matrix + EDGE; }); sheen.style.transform = matrix; sweep.style.transform = matrix; }
      // a light crosses the glass with the scroll, and the next screen stands where it has passed
      let q = 1; screens.forEach((img, i) => { const last = i === screens.length - 1; const k = i ? ease((u - TURN[i]) / WIDE) : 1; const here = (last ? k >= 0.5 : k > 0) && (i === 0 || img.complete && img.naturalWidth); if (here && (k >= 1 || last)) screens.slice(0, i).forEach((under) => under.classList.remove('is-on')); /* nothing light may show at the rim of the one that covers it */ img.classList.toggle('is-on', Boolean(here)); img.style.clipPath = here && k < 1 && !last ? 'inset(0 0 0 ' + (100 - k * 108).toFixed(2) + '%)' : ''; if (here && k < 1 && !last) { q = k; if (i) screens[i - 1].style.clipPath = 'inset(0 ' + Math.max(0, k * 108 - 1).toFixed(2) + '% 0 0)'; } });
      // the last change has no such light: when both flames stand, the phone goes dark, and wakes to Shabbos
      const s = ease((u - TURN[3]) / WIDE); dim.style.opacity = (1 - Math.abs(s * 2 - 1)).toFixed(3); dim.style.transform = matrix + EDGE;
      sweep.firstElementChild.style.opacity = q < 1 ? 1 : 0; if (q < 1) sweep.firstElementChild.style.transform = 'translateX(' + (372 - q * 434).toFixed(1) + 'px)';
    };
    let at = 0; const tell = (u) => { at = u === null ? 0 : u; place(at); hour(u); };
    new ResizeObserver(() => { size(); place(at); }).observe(set); size(); screens[0].src ||= screens[0].dataset.src; place(0);
    addEventListener('load', () => screens.forEach((img) => { img.src ||= img.dataset.src; }), { once: true });
    const still = set.querySelector('.set__still img'); const ready = () => still.decode().catch(() => {}).then(() => root.classList.add('is-ready'));
    if (still.complete) ready(); else still.addEventListener('load', ready, { once: true });
    run(root, { film, tell, first: true, to: -0.14, pics: AT.friday, pace: pacer([[0, 0], [0.36, 0.69], [0.48, 0.83], [0.84, 0.96], [0.92, 0.995], [1, 1]]) }).onward = 'night'; // Shabbos has a moment to itself
  })();

  // ---- The day changes. One long table: the camera travels along it, and the year goes by behind the phone.
  (function days() {
    const root = document.querySelector('[data-days]'); if (!root) return;
    const film = roll(root.querySelector('.table__in'), 'days', { after: root.querySelector('.table picture') }); across(film, [[0.111, 0.128], [0.276, 0.318], [0.527, 0.544], [0.69, 0.734], [0.943, 0.96]]); film.holds = true;
    const name = words(all(root, '[data-take]'), film, [[0, 0.26], [0.33, 0.62], [0.7, 1]], [[0.276, 0.318], [0.69, 0.734]]); const foot = root.querySelector('.hour--today'); // after three days of the year, the visitor's own
    run(root, { film, tell: (u) => { name(u); foot?.classList.toggle('is-on', u === null || u > 0.82); }, from: 0.2, to: 0.05, pics: AT.days, pace: pacer([[0, 0], [0.34, 0.34], [0.52, 0.6], [1, 1]]) }).onward = 'page';
  })();

  // ---- Kedusha. The camera comes down to the leather; a light crosses it with the scroll: ahead of it lie the first words, and behind it the others catch.
  (function gold() {
    const root = document.querySelector('[data-gold]'); if (!root) return;
    const film = roll(root.querySelector('[data-words]'), 'kedusha', { rest: 0.379, after: root.querySelector('.words') });
    film.whole_ = (p) => { const c = film.head?.cues; const [a, b] = c ? [c[0][1], c[1][0]] : [0, 0]; return p > a && p < b ? (p < (a + b) / 2 ? a : b) : p; }; // the page on the phone is always one of the two
    // on a tall screen the leather goes on above the picture, and the window's light goes along it behind the words
    const lay = document.createElement('div'); lay.className = 'lay'; lay.setAttribute('aria-hidden', 'true'); root.querySelector('.act--gold').prepend(lay);
    const then = (p) => { if (tall.matches) lay.style.transform = 'translate3d(' + (14 - 30 * p).toFixed(2) + '%,' + (-6 + 10 * p).toFixed(2) + '%,0)'; };
    let one; const name = cues(all(root, '[data-nusach] b'), [[0, 0.56], [0.58, 1]]);
    one = run(root, { film, tell: (p) => { name(p); one?.asleep?.(); }, from: 0.22, to: 0.12, pics: AT.kedusha, then, pace: pacer([[0, 0], [0.16, 0.36], [0.84, 0.71], [1, 1]]) }); one.onward = 'cover';
    // on a wide screen the line with the Name is in the picture: before the camera leaves, the phone is put to sleep, so it is never cut by the edge or darkened. On a tall one it never shows
    const LID = [[0, 0.6396, 0.1144, 0.8116, 0.0757, 0.9602, 0.7089, 0.749, 0.768], [20, 0.6625, 0.0893, 0.8439, 0.0604, 0.9682, 0.7994, 0.7478, 0.8421], [36, 0.694, 0.0692, 0.8877, 0.0604, 0.9731, 0.9301, 0.7433, 0.9425], [50, 0.7176, 0.0652, 0.9199, 0.0758, 0.9721, 1.0285, 0.7377, 1.0144], [66, 0.7271, 0.0662, 0.9327, 0.0857, 0.9706, 1.0677, 0.735, 1.0423], [95, 0.7365, 0.0687, 0.9452, 0.0975, 0.9685, 1.1057, 0.7321, 1.069]];
    const lid = document.createElement('div'); lid.className = 'lid'; lid.setAttribute('aria-hidden', 'true'); one.see.append(lid);
    one.asleep = (q = one.gone || 0) => { one.gone = q; const on = q > 0 && !tall.matches; lid.classList.toggle('is-on', on); if (!on) return; const { x, y } = one.frame;
      const at = Math.max(0, film.drawn >= 0 ? film.drawn : 95); const n = Math.min(LID.length - 2, Math.max(0, LID.findIndex((l) => l[0] >= at) - 1)); const t = clamp((at - LID[n][0]) / (LID[n + 1][0] - LID[n][0])); /* it lies on the phone of the picture that is shown, also while a flick is still being caught up with */
      const m = square(spot(one, LID[n].slice(1).map((v, k) => v + (LID[n + 1][k + 1] - v) * t)).map((v, k) => v - (k % 2 ? y : x))); lay3(lid, [m[0] / 402, m[1] / 874, m[2], m[3] / 402, m[4] / 874, m[5], m[6] / 402, m[7] / 874, 1]); };
  })();

  // ---- The sill. One winter day passes over the city as the page goes by; the phone's own list and the words beside it move on with the light.
  (function zmanim() {
    const root = document.querySelector('[data-window]'); if (!root) return; const box = root.querySelector('.reel');
    const film = roll(box, 'window', { rest: root.matches('header') ? 0.25 : 0.78 }); const line = root.querySelector('[data-zman]'); const part = (n) => line.querySelector('[data-z="' + n + '"]');
    const NAMES = ['Alos', 'Earliest tallis and tefillin', 'Netz', 'Latest Shema, Magen Avraham', 'Latest Shema, Vilna Gaon', 'Latest Shacharis', 'Chatzos', 'Mincha Gedolah', 'Mincha Ketanah', 'Plag HaMincha', 'Candle lighting', 'Shkiah', 'Tzeis'];
    const DIGITS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_';
    const format = new Intl.DateTimeFormat('en-US', { timeZone: 'America/New_York', year: 'numeric', month: 'numeric', day: 'numeric', hour: 'numeric', minute: 'numeric', hourCycle: 'h23' });
    const say = (t) => ((Math.floor(t / 60) + 11) % 12) + 1 + ':' + String(t % 60).padStart(2, '0') + ' ' + (t < 720 ? 'AM' : 'PM');
    const rows = all(document, '[data-times] li'); const date = document.querySelector('[data-z-date]'); const day0 = root.querySelector('[data-zman-day]'); const steps = day0 ? all(day0, 'p') : [];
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
      if (line.hidden) { line.hidden = false; lay(); }
      if (!rows.length) return;
      date.textContent = new Intl.DateTimeFormat('en-GB', { timeZone: 'UTC', weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' }).format(new Date(Date.UTC(now.year, now.month - 1, now.day) + (base ? 86400000 : 0))).replace(/^(\w+),? /, '$1, ');
      rows.forEach((row, i) => { row.hidden = !times[i]; row.firstElementChild.textContent = say(times[i]); row.classList.toggle('is-next', i === k); if (i === k) row.setAttribute('aria-current', 'time'); else row.removeAttribute('aria-current'); });
    }
    const get = () => { const script = document.createElement('script'); script.src = 'ny-zmanim.js?v=1'; script.onload = () => { tick(); setInterval(() => { if (!document.hidden) tick(); }, 5000); }; document.head.append(script); };
    if (document.readyState === 'complete') get(); else addEventListener('load', get, { once: true });
    const TURNS = [9, 29, 49, 74, 91, 103].map((v) => v / 108); const name = steps.length ? words(steps, film, [0, ...TURNS].map((v, i) => [v, TURNS[i] ?? 1])) : () => {};
    across(film, TURNS.map((v) => [v - 0.0186, v + 0.0186]));
    run(root, { film, tell: name, from: 0.5, to: 0.25, first: root.matches('header'), start: root.matches('header') ? 0.25 : 0, pics: AT.window }).onward = 'wall';
    // on a phone the camera is nearer at first, so the phone on the sill is never a small thing
    // it never comes so near that the head of the phone goes up behind the words
    const HEAD = [0.485, 0.452, 0.379, 0.282, 0.241]; const head = (u) => { const v = clamp(u) * 3.6; const i = Math.min(3, Math.floor(v)); return HEAD[i] + (HEAD[i + 1] - HEAD[i]) * Math.min(1, v - i); };
    if (!root.matches('header')) runs.at(-1).lens = (one, u) => { const k = ease(u / 0.8); if (!tall.matches) { const [x, y] = spot(one, [0.6 - 0.58 * k, 0.93]); return [x, y, 1.42 - 0.36 * k]; } const [x, y, , top] = spot(one, [0.24 + 0.74 * k, 0.9, 0, head(u)]); const most = (y - one.frame.y - 6) / (y - top); return [x, y, Math.max(1, Math.min(1.7 - 0.46 * k, most))]; };
  })();

  // ---- The eight nights. A candle comes down into its cup, takes light, and the room is brighter by one.
  (function nights() {
    const root = document.querySelector('[data-nights]'); if (!root) return; const film = roll(root.querySelector('.reel'), 'nights'); const steps = all(root, '.zman--day p');
    run(root, { film, tell: words(steps, film, steps.map((_, i) => [i / 8, (i + 1) / 8])), from: 0.5, to: 0.05, first: true });
  })();

  // ---- The morning comes round over the seforim on the iPhone guide.
  (function morning() { const root = document.querySelector('[data-morning]'); if (root) run(root, { film: roll(root.querySelector('.reel'), 'morning'), from: 0.5, to: 0.1, first: true }); })();

  // ---- The phone goes dark in the next room, and the watch turns to you.
  (function watch() {
    const root = document.querySelector('[data-watch]'); if (!root) return; const film = roll(root.querySelector('.reel'), 'watch', { rest: 1 }); const wrist = root.querySelector('.crown'); const strip = wrist.firstElementChild; const screens = all(strip, 'img');
    // once it faces you, the scroll turns its pages as the crown would: siddur, brachos, zmanim. Where its glass is in the last picture:
    const GLASS = { desk: [0.6798, 0.2953, 0.8656, 0.2933, 0.8778, 0.708, 0.6917, 0.7233], port: [0.5716, 0.2963, 0.9015, 0.2935, 0.9246, 0.7096, 0.5919, 0.7228] };
    // the camera goes on coming nearer while its pages turn
    const near_ = (one) => { const k = ease(((one.on || 0) - 0.4) / 0.6); const [x, y] = spot(one, tall.matches ? [0.74, 0.5] : [0.8, 0.5]); return [x, y, 1 + (tall.matches ? 0.07 : 0.17) * k]; };
    const then = (p, one) => {
      const on = p > 0.42 && screens.every((img) => img.complete && img.naturalWidth); wrist.classList.toggle('is-on', on); if (!on) return; const { x, y } = one.frame;
      const [px, py, z] = near_(one); const m = square(spot(one, GLASS[tall.matches ? 'port' : 'desk']).map((v, i) => (i % 2 ? py + (v - py) * z - y : px + (v - px) * z - x))); lay3(wrist, [m[0] / 396, m[1] / 484, m[2], m[3] / 396, m[4] / 484, m[5], m[6] / 396, m[7] / 484, 1]);
      strip.style.transform = 'translateY(' + (-(ease((p - 0.46) / 0.14) + ease((p - 0.68) / 0.14)) * 500).toFixed(1) + 'px)';
    };
    const soon = () => screens.forEach((img) => { img.src ||= img.dataset.src; });
    run(root, { film, from: 0.4, to: 0, then, soon, pace: pacer([[0, 0], [0.4, 1], [1, 1]]), pics: AT.watch });
    runs.at(-1).lens = near_;
  })();

  // ---- At the end of the page the day begins again. The phone wakes, the sun comes over the roofs, Shacharis is opened as a thumb would open it, and the camera comes down to the first words of the day.
  (function dawn() {
    const root = document.querySelector('[data-dawn]'); if (!root) return; const box = root.querySelector('.reel'); const wake = root.querySelector('.wake'); const [home, page] = all(wake, 'img'); const press = wake.querySelector('i'); const sun = root.querySelector('.sunup');
    const film = roll(box, 'dawn', { rest: 1 }); const GLASS = { desk: [0.6328, 0.1777, 0.8357, 0.1733, 0.8323, 0.9875, 0.6226, 0.9656], port: [0.3988, 0.2539, 0.7327, 0.2513, 0.734, 0.8596, 0.384, 0.8448] };
    const SHOWN = 0.835; // how much of the page is in the picture at the end: Modeh Ani, whole, and nothing cut
    const then = (p, one) => {
      const on = p > 0.36; wake.classList.toggle('is-on', on); sun.style.opacity = ease((p - 0.3) / 0.55).toFixed(3); sun.style.setProperty('--up', ease((p - 0.3) / 0.6).toFixed(3)); if (!one.layers) return;
      if (!on) { if (one.moved) { one.moved = false; one.layers.forEach((e) => { e.style.transform = e.style.transformOrigin = ''; }); const room = film.wall?.(); if (room) { room.style.transform = ''; film.along = null; } } return; } one.moved = true;
      const { x, y, w, h } = one.frame; const c = getComputedStyle(film.canvas).objectPosition.split(' ').map((v) => parseFloat(v) / 100); const ratio = tall.matches ? 0.8 : 1.7778; const high = Math.max(h, w / ratio); const wide = high * ratio; const from = GLASS[tall.matches ? 'port' : 'desk'].map((v, i) => (i % 2 ? y + (h - high) * c[1] + v * high : x + (w - wide) * c[0] + v * wide));
      const under = document.documentElement.classList.contains('is-final') ? document.querySelector('.footer--home').offsetHeight + Math.max(0, one.act.offsetHeight - innerHeight) : 0; const top = tall.matches ? 10 : h * 0.12; const W = Math.max(wide * (tall.matches ? 0.425 : 0.223), Math.min(w * (tall.matches ? 0.9 : 0.38), (h - under - top) / (SHOWN * 2.1741))); /* and never so far off that the room ends inside the screen */ const H = W * 2.1741; const left = x + w * (tall.matches ? 0.5 : 0.715) - W / 2; const to = [left, y + top, left + W, y + top, left + W, y + top + H, left, y + top + H];
      const k = ease((p - 0.36) / 0.36); const here = from.map((v, i) => v + (to[i] - v) * k); carry(one, from, here, !tall.matches); const m = square(here.map((v, i) => v - (i % 2 ? y : x))); lay3(wake, [m[0] / 402, m[1] / 874, m[2], m[3] / 402, m[4] / 874, m[5], m[6] / 402, m[7] / 874, 1]);
      wake.style.opacity = clamp((p - 0.36) / 0.04).toFixed(3); press.style.opacity = (clamp((p - 0.68) / 0.03) * (1 - clamp((p - 0.74) / 0.04))).toFixed(3); const s = ease((p - 0.72) / 0.18); page.style.transform = 'translateX(' + ((1 - s) * 101).toFixed(2) + '%)'; home.style.transform = 'translateX(' + (-s * 28).toFixed(2) + '%)'; come = s; whole();
    };
    // the line with the Name is there whole or not at all: not while the page is still coming in, and not once the foot of the site would run over it
    const hush = document.createElement('s'); wake.append(hush); let come = 0; const foot = document.querySelector('.footer--home'); const whole = () => { if (!wake.classList.contains('is-on')) return; hush.style.transform = 'translateX(' + ((1 - come) * 101).toFixed(2) + '%)'; const r = wake.getBoundingClientRect(); wake.classList.toggle('is-hush', come < 1 || r.top + r.height * 0.806 > Math.min(innerHeight, foot ? foot.getBoundingClientRect().top - Math.min(96, Math.max(60, innerHeight * 0.1)) : innerHeight)); };
    addEventListener('scroll', whole, { passive: true });
    const soon = () => [home, page].forEach((img) => { img.src ||= img.dataset.src; });
    run(root, { film, from: 0.35, to: 0, then, soon, pace: pacer([[0, 0], [0.36, 1], [1, 1]]) });
  })();

  // ---- Along the shelf: the camera is beside the siddur and Tehillim while the page says what is free, and has come to the other books when it says Premium.
  (function shelf() {
    const root = document.querySelector('[data-shelf]'); if (!root) return;
    const stage = root.querySelector('.shelf-run__stage'); const more = root.querySelector('.shelf-run__more'); const film = roll(root.querySelector('.act__see'), 'shelf');
    const tags = [root.querySelector('.shelf-run__in'), ...all(root, '.shelf-run__tag')]; const lies = cues(tags, [[0, 0.32], [0.38, 0.59], [0.6, 0.69], [0.7, 0.83], [0.84, 1]]);
    const stands = cues(tags, [[0, 0.21], [0.27, 0.565], [0.575, 0.715], [0.725, 0.85], [0.905, 1]], [[0.872, 0.926]]); // held upright the shelf has a film of its own: one volume at a time
    // on a wide screen the shelf stays, and three sayings take turns beside it; the line of a benefit lights while its volume is out of the row
    const say = cues(all(root, ':scope > .act__say'), [[0, 0.25], [0.31, 0.885], [0.905, 1]]); const line = cues([null, ...all(root, '[data-told]')].map((e) => e || document.createElement('i')), [[0, 0.355], [0.37, 0.5], [0.51, 0.625], [0.65, 0.735], [0.76, 1]]); const own = () => runs.find((one) => one.element === stage); const head = root.querySelector('.shelf-run__head'); // each benefit is named as its book goes by
    const slim = pacer([[0, 0], [0.16, 0.14], [0.28, 0.33], [0.84, 0.8], [0.93, 0.96], [1, 1]]); const low = pacer([[0, 0], [0.4, 0.2], [0.56, 0.4], [0.84, 0.88], [1, 1]]); const wide_ = pacer([[0, 0], [0.2, 0.2], [0.3, 0.37], [0.8, 0.88], [0.86, 0.96], [1, 1]]);
    const mid = (e, y) => { const r = e.getBoundingClientRect(); return r.top + y + r.height / 2; };
    // on a phone the picture rises as the iPhone comes in, if the last caption would lie across its screen, and drifts to the side, if the screen would cut it. FOOT and SIDE: how far down and across the picture the iPhone reaches
    const FOOT = 0.898; const SIDE = 0.875; let size = ''; let up = 0; let over = 0; let y_ = '50%'; const lift = (u) => {
      const c = film.canvas; const W = c.offsetWidth; const H = c.offsetHeight; const now = tall.matches && stage.matches('.is-pinned') ? W + ' ' + H : ''; if (now !== size) { size = now; c.style.objectPosition = ''; const k = Math.max(W / 880, H / 1400); const free = 880 * k - W; y_ = getComputedStyle(c).objectPosition.split(' ')[1]; over = now && free > 1 ? clamp((880 * k * SIDE - W + 14) / free) - 0.5 : 0; up = now ? Math.max(0, (H - 1400 * k) * parseFloat(y_) / 100 + 1400 * k * FOOT + 12 - tags[4].offsetTop) : 0; }
      const t = clamp((u - 0.84) / 0.1); c.style.objectPosition = over > 0 && t ? (50 + over * 100 * t * t * (3 - 2 * t)).toFixed(2) + '% ' + y_ : ''; c.style.translate = up && t ? '0 ' + (-up * t * t * (3 - 2 * t)).toFixed(1) + 'px' : ''; const wall = film.wall(); if (wall) wall.style.opacity = up ? 1 - t : ''; c.style.maskImage = c.style.webkitMaskImage = up && t ? 'linear-gradient(0deg, transparent, #000 ' + (up * t * 2.2).toFixed(1) + 'px)' : '';
    };
    run(stage, { watch: root, film, tell: (u) => { lift(u); if (own()?.held) { say(u); line(u); return; } (tall.matches ? stands : lies)(u); head.classList.toggle('is-on', u > (tall.matches ? 0.27 : 0.37)); }, pace: (p) => (own()?.held ? wide_ : tall.matches ? slim : low)(p), from: 0.35, to: 0.1, pics: AT.shelf, hold: () => !tall.matches,
      way: (y, vh, one) => { if (one.pinned) return null; const r = root.getBoundingClientRect(); one.top = r.top + y; one.high = r.height; if (one.held) return [r.top + y + (root.matches('.is-under') ? vh * 0.9 : -vh * 0.1), r.top + y + r.height - vh * 1.02]; return tall.matches ? null : [r.top + y + (root.matches('.is-under') ? vh * 0.4 : -vh * 0.1), mid(more, y) - vh * 0.42]; } });
  })();
  lay();
})();
