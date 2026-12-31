// Daven · davenapp.com: what each scene does with the scroll. scroll.js says how far along a scene the page stands, from 0 to 1; this file says what stands there.
(function film() {
  const { near } = window.DAVEN;
  document.documentElement.classList.toggle('is-live', !matchMedia('(prefers-reduced-motion: reduce)').matches); // here and not earlier: a page that is painted between two scripts must not be half of one layout and half of the next
  const { live, through, tight, calm, roll, run, runs, carry, lay3, square, spot, pacer, cues, clamp, ease, cut, tall, lay, thin, outline, onto, scale, EDGE } = window.DAVEN.roll;
  const all = (root, what) => [...root.querySelectorAll(what)];
  // a film may carry the stretches its words belong to; until it is here, these stand in for them
  const words = (list, film, spans, quiet) => { let mine = null; let of = null; return (u) => { const now = film.head?.cues || spans; if (now !== of) { of = now; mine = cues(list, now, quiet); } mine(u); }; };

  // where a light changes the page on the phone it goes the whole way across: nobody can stop with half of one page beside half of the next
  const BAR = 54; // on a tall screen the bar of the site stands over the picture: what is to be read lies below it
  const across = (film, gaps) => { film.gaps = gaps; film.whole_ = (p, rests) => { const g = gaps.find(([a, b]) => p > a && p < b); return g ? through(p, g[0], g[1], film.head ? film.when(film.x) : p, rests) : p; }; };

  // The shape of each picture, and the four corners of the phone's glass in the first and in the last one of a scene, in parts of the picture
  const AT = {
    friday: { desk: [1.7778, null, [0.5274, 0.2396, 0.7047, 0.2348, 0.6889, 0.9723, 0.5074, 0.959]], port: [0.6667, null, [0.306, 0.293, 0.7162, 0.2904, 0.6884, 0.9153, 0.267, 0.9076]] },
    days: { desk: [1.6, [0.6903, 0.1747, 0.8658, 0.1708, 0.8611, 0.8004, 0.682, 0.788], [0.6875, 0.1028, 0.9132, 0.0991, 0.9147, 0.8971, 0.6828, 0.8899]], port: [0.8, [0.5281, 0.1844, 0.8688, 0.1768, 0.859, 0.8139, 0.5048, 0.7889], [0.4933, 0.1013, 0.9463, 0.0936, 0.9466, 0.9243, 0.4678, 0.9085]] },
    kedusha: { desk: [2.2222, [0.6396, 0.1144, 0.8116, 0.0757, 0.9602, 0.7089, 0.749, 0.768], null], port: [0.8, [0.2932, 0.4381, 0.6764, 0.4164, 0.9537, 1.1586, 0.2926, 1.2230], null] },
    window: { desk: [1.7778, null, [0.1136, 0.1413, 0.3066, 0.1365, 0.2938, 0.9302, 0.0943, 0.9154]], port: [0.8, null, [0.5462, 0.2611, 0.9153, 0.2584, 0.914, 0.9252, 0.5287, 0.9126]] },
    compass: { desk: [1.7778, [0.4801, 0.2718, 1.0018, 0.2308, 2.2106, 1.6928, 0.4152, 2.2641], null], port: [0.6667, [-0.629, 0.4497, 0.5253, 0.3563, 3.8623, 1.0364, 2.1722, 1.9354], null] },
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
    run(root, { film, tell, first: true, to: -0.14, pass: [0, 0.5], pics: AT.friday, pace: pacer([[0, 0], [0.24, 0.345], [0.47, 0.69], [0.66, 0.8325], [0.88, 0.967], [1, 1]]) }).onward = 'night'; // Shabbos has a moment to itself
  })();

  // ---- The day changes. One long table: the camera travels along it, and the year goes by behind the phone.
  (function days() {
    const root = document.querySelector('[data-days]'); if (!root) return;
    const film = roll(root.querySelector('.table__in'), 'days', { after: root.querySelector('.table picture') }); across(film, [[0.078, 0.129], [0.276, 0.36], [0.527, 0.544], [0.69, 0.795], [0.943, 0.96]]); film.holds = true; film.lost = () => root.classList.add('is-told'); if (thin()) film.lost(); /* no film, so nothing says the days one by one: the list does */
    const name = words(all(root, '[data-take]'), film, [[0, 0.26], [0.33, 0.62], [0.7, 1]], [[0.27, 0.35], [0.685, 0.775]]); const mark = words(all(root, '[data-mark]'), film, [[0, 0.26], [0.33, 0.62], [0.7, 1]], [[0.27, 0.35], [0.685, 0.775]]); const says = words(all(root, '[data-say]'), film, [[0, 0.26], [0.33, 0.62], [0.7, 1]], [[0.27, 0.35], [0.685, 0.775]]); const day = all(root, '.daymark'); /* where the page cannot hold the scene, the picture says for itself which day it is */ const foot = root.querySelector('.hour--today'); // after three days of the year, the visitor's own
    const one = run(root, { film, tell: (u) => { const seen = u === null || film.on ? u : 0; /* until its film is here, or where it never comes, the words stay with the still */ name(seen); mark(seen); says(seen); day.forEach((e) => e.classList.toggle('is-on', film.on === true)); foot?.classList.toggle('is-on', u === null || u > 0.82); }, from: 0.2, to: 0.05, pass: tall ? [0.62, 0.3] : [0.45, 0.5], pics: AT.days, pace: pacer([[0, 0], [0.07, 0.09], [0.36, 0.255], [0.43, 0.335], [0.57, 0.527], [0.65, 0.69], [0.7, 0.795], [0.89, 0.943], [1, 1]]) }); one.onward = 'down';
    // On Purim the camera goes up to the page. There lies the Amidah of any weekday; the scroll parts its lines, and Al HaNissim takes the light in the place that opens. Every line is the app's own, and the page ends as the film has it, so nothing changes when the film goes on alone.
    const act = root.querySelector('.act__stage'); const pane = document.createElement('div'); pane.className = 'pane'; pane.setAttribute('aria-hidden', 'true');
    const pic = (k, w, h, ext = 'webp') => '<img class="add__' + k + '" alt="" width="' + w + '" height="' + h + '" style="width: ' + w + 'px; height: ' + h + 'px" data-src="assets/app/add-' + k + '.' + ext + '" />';
    pane.innerHTML = '<div class="add">' + pic('o', 402, 874, 'avif') + '<div class="add__page"><i class="add__lit"></i>' + pic('g', 402, 667) + '<i class="add__foil"></i><i class="add__shade"></i>' + pic('t', 402, 323) + '<div class="add__rest">' + pic('d', 402, 370) + '</div>' + pic('h', 402, 124, 'avif') + pic('c', 368, 71, 'avif') + pic('b', 368, 71, 'avif') + '</div>' + pic('av', 402, 874, 'avif') + pic('chan', 402, 874, 'avif') + '</div>'; film.canvas.after(pane);
    const glass = pane.firstElementChild; const pics = all(pane, 'img'); const page = glass.querySelector('.add__page'); let floor = 0; let was = 0; let shows = 0;
    one.lens = (o, u) => {
      const near_ = (from, to) => ease((u - from) / 0.045) * (1 - ease((u - to + 0.045) / 0.045)); /* on the two other days the camera goes up to the app's first page, where it says itself what the day adds, and back before the page turns */ const which = u < 0.3 ? 0 : u < 0.6 ? 1 : 2; const k = film.on && film.drawn >= 0 && film.head?.c ? (which === 1 ? near_(0.366, 0.523) : which ? near_(0.778, 0.94) : ease((u - 0.02) / 0.08) * (1 - ease((u - 0.215) / 0.055))) : 0; if (which !== shows) { shows = which; glass.dataset.day = which; } const on = k > 0 && pics.every((i) => i.naturalWidth);
      if (on !== was > 0) { pane.classList.toggle('is-on', on); if (on) { const say = act.querySelector('.act__say'); floor = say.offsetTop + say.offsetHeight; } } if (was && !on) act.style.setProperty('--near', 0); was = on ? k : 0; if (!on) return [0, 0, 1];
      const { x, y, w, h } = o.frame; const c = film.head.c; const n = Math.min(c.length - 2, Math.floor(film.drawn)); const f = film.drawn - n; const g = spot(o, c[n].map((v, i) => v + (c[n + 1][i] - v) * f));
      const wide = tall.matches ? Math.min(w * 0.9, 480) : Math.min(w * 0.37, h * 0.62, 600); const z = Math.max(1, wide / Math.hypot(g[2] - g[0], g[3] - g[1])) ** k; const at = [(g[0] + g[2]) / 2, (g[1] + g[3]) / 2]; const to = tall.matches ? [x + w / 2, floor + 30] : [x + w * 0.67, y + h * 0.08];
      glass.style.transform = onto(402, 874, g.map((v, i) => v - (i % 2 ? y : x)));
      const come = ease((u - 0.078) / 0.032); page.style.transform = 'translateX(' + ((1 - come) * 100).toFixed(2) + '%)'; const open = clamp((u - 0.129) / 0.081); const p = open * open * (3 - 2 * open); // the lines part about their middle: what stands before goes up as what comes after goes down
      glass.style.setProperty('--up', (-273 * p).toFixed(2) + 'px'); glass.style.setProperty('--down', (440 * p).toFixed(2) + 'px'); glass.style.setProperty('--p', p.toFixed(4)); glass.style.setProperty('--dim', Math.sin(Math.PI * Math.sqrt(open)).toFixed(3)); act.style.setProperty('--near', k.toFixed(3));
      return z > 1.0005 ? [...at.map((v, i) => (v + (to[i] - v) * k - v * z) / (1 - z)), z] : [0, 0, 1];
    }; near(root, '1400px', () => pics.forEach((i) => { i.src ||= i.dataset.src; }));
  })();

  // ---- Kedusha. The camera comes down to the leather; a light crosses it with the scroll: ahead of it lie the first words, and behind it the others catch.
  (function gold() {
    const root = document.querySelector('[data-gold]'); if (!root) return;
    const film = roll(root.querySelector('[data-words]'), 'kedusha', { rest: 0.379, after: root.querySelector('.words') });
    across(film, [[0.41, 0.655]]); film.gentle = [0.41, 0.655, 1700]; // the light goes the whole way over the letters: nobody comes to rest between two wordings
    // on a tall screen the leather goes on above the picture, and the window's light goes along it behind the words
    const lay = document.createElement('div'); lay.className = 'lay'; lay.setAttribute('aria-hidden', 'true'); root.querySelector('.act--gold').prepend(lay);
    const then = (p) => { if (tall.matches) lay.style.transform = 'translate3d(' + (14 - 30 * p).toFixed(2) + '%,' + (-6 + 10 * p).toFixed(2) + '%,0)'; };
    const name = cues(all(root, '[data-nusach] b'), [[0, 0.52], [0.54, 1]]); /* the caption turns when the light stands in the middle of the words: the page on the phone has turned by then */
    const lit_ = root.querySelector('.act--gold') || root; let shaft = -1; const shine = (u) => { const v = u === null || !film.on ? 1 : Math.round(ease(u / 0.2) * 50) / 50; if (v !== shaft) { shaft = v; lit_.style.setProperty('--shaft', v); } }; /* on a phone the light over the words comes in with the first of this scene, not all at once where the passage ends */
    const one = run(root, { film, tell: (u) => { shine(u); name(u === null || film.on ? u : 0); }, from: 0.22, to: 0.12, pass: [0.7, 0.42], pics: AT.kedusha, then, hold: () => !tall.matches && innerHeight < parseFloat(getComputedStyle(document.documentElement).fontSize) * 36 /* with very large type the caption would stand on the gold letters: there the scene is an ordinary part of the page and names both in a line */, pace: pacer([[0, 0], [0.1, 0.3], [0.36, 0.41], [0.64, 0.655], [0.9, 0.8], [1, 1]]) /* both wordings stand equally long, and the light takes its time over them */ }); one.onward = 'cover';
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
      if (index < 0 || (index + 2) * 26 > data.d.length) { line.hidden = true; line.textContent = ''; return; }
      const day = (i) => NAMES.map((_, k) => DIGITS.indexOf(data.d[(i * 13 + k) * 2]) * 64 + DIGITS.indexOf(data.d[(i * 13 + k) * 2 + 1]));
      const m = now.hour * 60 + now.minute; let times = day(index); let base = 0;
      if (m >= Math.max(...times)) { times = day(index + 1); base = 1440; }
      const k = times.map((t, i) => [t, i]).filter(([t]) => t && t + base > m).sort((a, b) => a[0] - b[0])[0][1];
      const left = times[k] + base - m; const h = Math.floor(left / 60);
      const room_ = line.hidden ? line.offsetHeight : 0; /* the longest it can say stood here, unseen: the page under it does not move when the hour comes */ part('name').textContent = NAMES[k]; part('at').textContent = say(times[k]);
      part('left').textContent = 'in ' + (h ? h + (h > 1 ? ' hours' : ' hour') + (left % 60 ? ' ' : '') : '') + (left % 60 || !h ? (left % 60) + ' min' : '') + ', New York' + (base ? ', tomorrow' : '');
      if (line.hidden) { if (room_) line.style.minHeight = room_ + 'px'; line.hidden = false; lay(); }
      if (!rows.length) return;
      date.textContent = new Intl.DateTimeFormat('en-GB', { timeZone: 'UTC', weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' }).format(new Date(Date.UTC(now.year, now.month - 1, now.day) + (base ? 86400000 : 0))).replace(/^(\w+),? /, '$1, ');
      rows.forEach((row, i) => { row.hidden = !times[i]; row.firstElementChild.textContent = say(times[i]); row.classList.toggle('is-next', i === k); if (i === k) row.setAttribute('aria-current', 'time'); else row.removeAttribute('aria-current'); });
    }
    const get = () => { const script = document.createElement('script'); script.src = 'ny-zmanim.js?v=1'; script.onload = () => { tick(); setInterval(() => { if (!document.hidden) tick(); }, 5000); }; document.head.append(script); };
    if (document.readyState === 'complete') get(); else addEventListener('load', get, { once: true });
    const TURNS = [8, 28, 48, 73, 90, 102].map((v) => v / 108); const spans_ = [0, ...TURNS].map((v, i) => [v && v + 0.016, TURNS[i] ? TURNS[i] + 0.016 : 1]); /* the new list comes from below: its first line, the next zman, is there a little after the middle of the turn */ const name_ = steps.length ? words(steps, film, spans_) : () => {};
    // where the page cannot hold the scene, the picture says for itself which zman its list has come to
    const said = document.createElement('p'); said.className = 'daymark daymark--say daymark--zman'; said.setAttribute('aria-hidden', 'true'); said.innerHTML = steps.map((e) => '<b><strong>' + e.querySelector('b').textContent + '</strong> ' + e.querySelector('span').textContent + '</b>').join(''); if (steps.length) box.append(said); const says = steps.length ? words([...said.children], film, spans_) : () => {}; const name = (u) => { name_(u); says(u); said.classList.toggle('is-on', film.on === true); };
    across(film, TURNS.map((v) => [v - 0.0296, v + 0.0296])); film.stays = [0.9, 1.1, 0.8, 0.7, 0.8, 1.6, 1]; /* the middle of the day is soon said; nightfall, when phone and room go dark together, has a rest of its own */ // nobody comes to rest between two lists: half of one and half of the next would be a wrong time
    run(root, { film, tell: name, from: 0.5, to: 0.25, pass: [0.85, 0.36], first: root.matches('header'), start: root.matches('header') ? 0.25 : 0, pics: AT.window }); if (!root.matches('header')) runs.at(-1).onward = 'lay';
    // on a phone the camera is nearer at first, so the phone on the sill is never a small thing
    // it never comes so near that the head of the phone goes up behind the words
    const HEAD = [0.485, 0.452, 0.379, 0.282, 0.241]; const head = (u) => { const v = clamp(u) * 3.6; const i = Math.min(3, Math.floor(v)); return HEAD[i] + (HEAD[i + 1] - HEAD[i]) * Math.min(1, v - i); };
    if (!root.matches('header')) { const rest = (one, u) => { const k = ease(u / 0.8); if (!tall.matches) { const [x, y] = spot(one, [0.6 - 0.58 * k, 0.93]); return [x, y, 1.42 - 0.36 * k]; } const [x, y, , top] = spot(one, [0.24 + 0.74 * k, 0.9, 0, head(u)]); const most = (y - one.frame.y - 6) / (y - top); return [x, y, Math.max(1, Math.min(1.7 - 0.46 * k, most))]; };
      // before noon the camera goes up to the phone until its list can be read, the opinion under every zman too, and then lets it go again. So near, the app's own page lies on the glass, as sharp as on a phone in the hand
      const pane = document.createElement('div'); pane.className = 'pane'; pane.setAttribute('aria-hidden', 'true'); pane.innerHTML = [...'aceikl'].map((k) => '<img alt="" width="402" height="874" data-src="assets/app/zman-' + k + '.avif" />').join(''); film.canvas.after(pane); const sheets = [...pane.children]; const act = root.querySelector('.act__stage') || root; const FROM = [0, 8, 28, 48, 73, 90, 102]; let floor = 0; let was = 0;
      runs.at(-1).lens = (one, u) => {
        const [rx, ry, z0] = rest(one, u); const near_ = tall.matches ? ease((u - 0.1) / 0.18) * (1 - ease((u - 0.58) / 0.2)) : ease((u - 0.03) / 0.15) /* on a wide screen the camera stays with the list to the end, and the next passage goes on from there into its glass */; const c = film.head?.c; const k = c && film.on && film.drawn >= 0 ? near_ : 0; if (k !== was) act.style.setProperty('--near', k.toFixed(3)); if (!k) { if (was) pane.classList.remove('is-on'); was = 0; return [rx, ry, z0]; }
        if (!was) { const say = act.querySelector('.act__say'); floor = say.offsetTop + say.offsetHeight; } was = k; const { x, y, w, h } = one.frame; const n = Math.min(c.length - 1, Math.floor(film.drawn)); const f = film.drawn - n; const g = spot(one, c[n].map((v, i) => v + (c[Math.min(c.length - 1, n + 1)][i] - v) * f));
        const wide = tall.matches ? Math.min(w * 0.92, 460) : Math.min(w * 0.3, 430); const z1 = Math.max(z0, wide / Math.hypot(g[2] - g[0], g[3] - g[1])); const z = z0 * (z1 / z0) ** k; const at = [(g[0] + g[2]) / 2, (g[1] + g[3]) / 2]; const to = tall.matches ? [x + w / 2, floor + 10] : [x + w * 0.35, y + h * 0.09];
        const go = at.map((v, i) => { const r = [rx, ry][i]; const from = v * z0 + r * (1 - z0); return (from + (to[i] - from) * k - v * z) / (1 - z); });
        const clear = clamp((z / z0 - 1.12) / 0.3); pane.classList.toggle('is-on', clear > 0); pane.style.opacity = clear.toFixed(3); const matrix = onto(402, 874, g.map((v, i) => v - (i % 2 ? y : x))); const on = FROM.filter((v) => film.drawn >= v - 3).length - 1; const m = on ? clamp((film.drawn - FROM[on] + 3) / 6) : 1; const edge = ((1 - m) * 1.04 - 0.02) * 100;
        /* the next list comes up over the last behind one clean edge, at the very height where the film has it */ sheets.forEach((img, i) => { const next = i === on % 6; const last = m < 1 && i === (on - 1) % 6; img.style.transform = matrix; img.classList.toggle('is-on', next || last); img.style.zIndex = next ? 1 : 0; img.style.clipPath = next && m < 1 ? 'inset(' + clamp(edge / 100).toFixed(4) * 100 + '% 0 0 0)' : ''; });
        return [go[0], go[1], z];
      }; near(root, '1800px', () => sheets.forEach((img) => { img.src ||= img.dataset.src; })); }
  })();

  // ---- The eight nights. A candle comes down into its cup, takes light, and the room is brighter by one.
  (function nights() {
    const root = document.querySelector('[data-nights]'); if (!root) return; const film = roll(root.querySelector('.reel'), 'nights'); const steps = all(root, '.zman--day p');
    run(root, { film, tell: words(steps, film, steps.map((_, i) => [i / 8, (i + 1) / 8])), from: 0.5, to: 0.05, first: true, pass: [0, 0.5] });
  })();

  // ---- The morning comes round over the seforim on the iPhone guide.
  (function morning() { const root = document.querySelector('[data-morning]'); if (root) run(root, { film: roll(root.querySelector('.reel'), 'morning'), from: 0.5, to: 0.1, first: true, pass: [0, 0.5] }); })();

  // ---- The sun comes over a wall of Jerusalem stone and goes across it, and the watch turns the way a wrist does. It faces you when it is in the middle of the screen.
  (function watch() {
    const root = document.querySelector('[data-watch]'); if (!root) return; const film = roll(root.querySelector('.reel'), 'watch', { rest: 40 / 60 }); const words_ = all(root, '[data-face]');
    // once it faces you, the scroll is the crown: the watch goes on through its own screens, one under the other, as the app does
    const glass = document.createElement('div'); glass.className = 'crown'; glass.setAttribute('aria-hidden', 'true'); glass.innerHTML = '<div>' + ['siddur', 'brachos', 'zmanim', 'now'].map((k) => '<img alt="" width="396" height="484" data-src="assets/app/watch-' + k + '.webp" />').join('') + '</div>'; film.canvas.after(glass); const strip = glass.firstElementChild; const faces = [...strip.children]; near(root, '1200px', () => faces.forEach((img) => { img.src ||= img.dataset.src; }));
    let lit = null; let dim = null;
    const box = root.closest('.beside-run'); let held = false;
    // where the picture and its words have one screen, they keep their place for as long as the crown is turned; on a smaller screen it all goes by as it passes
    const keep = () => { if (!box) return true; box.classList.remove('is-held'); held = false; if (!live() || thin()) return true; box.classList.add('is-held'); const high = root.offsetHeight; held = high <= innerHeight + 1; box.classList.toggle('is-held', held); if (held) box.style.setProperty('--stand', high + 'px'); return true; };
    const one = run(root, { film, watch: box || root, hold: keep, pass: tall.matches ? [0.95, 0.55] : [0.86, 0.66], way: box && ((page, vh, me, eye) => { if (!held) return null; const r = box.getBoundingClientRect(); const top = r.top + page - (vh - root.offsetHeight) / 2; const end = r.bottom + page - (vh + root.offsetHeight) / 2; return [0, 1, eye < top ? 0.36 * clamp((eye - top + vh * 0.8) / (vh * 0.8)) : eye < end ? 0.36 + 0.61 * tight((eye - top) / (end - top), [0, 1, 2].map((i) => [0.3, 0.92].map((v) => (0.04 + (0.52 * (i + v)) / 3) / 0.61)), end - top, [0.8, 1, 1, 0.8]) : 0.97 + 0.03 * clamp((eye - end) / (vh * 0.5))]; }) });
    let turned = 0; let has = null; // and it comes to rest on one of its screens, not between two
    one.also = (p, _, dt, rests) => {
      const c = film.head?.c; const shade = Boolean(film.on && film.drawn < 13); if (shade !== dim) { dim = shade; root.classList.toggle('is-dim', dim); } const at = clamp((p - 0.4) / 0.52) * 3; const i = Math.min(2, Math.floor(at)); const share = through(at - i, 0.3, 0.92, turned - i, rests); turned = i + share; const aim = i + ease((share - 0.3) / 0.62); const go = (has = has === null || Math.abs(aim - has) > 1.2 ? aim : has + Math.sign(aim - has) * Math.min(Math.abs(aim - has), dt / 420)); one.busy = go !== aim; const on = Boolean(c && film.on && film.drawn > film.head.n * 0.3 && go > 0);
      const said = film.drawn > (film.head?.n || 0) * 0.25 ? Math.round(go) : -1; if (said !== lit) { lit = said; words_.forEach((e, n) => e.classList.toggle('is-on', n === said)); }
      glass.classList.toggle('is-on', on); if (!on) return; const w = film.canvas.clientWidth; const h = film.canvas.clientHeight; const z = Math.max(w / film.head.w, h / film.head.h); const wide = film.head.w * z; const high = film.head.h * z; const [px, py] = getComputedStyle(film.canvas).objectPosition.split(' ').map((v) => parseFloat(v) / 100);
      glass.style.transform = onto(396, 484, c[Math.min(c.length - 1, Math.floor(film.drawn))].map((a, n) => { const v = a + (c[Math.min(c.length - 1, Math.floor(film.drawn) + 1)][n] - a) * (film.drawn % 1); return n % 2 ? (h - high) * py + v * high : (w - wide) * px + v * wide; })); strip.style.transform = 'translateY(' + (-go * 25).toFixed(3) + '%)';
    };
  })();
  // ---- Real pages under the glass of a phone that a film shows: they lie on the corners of the very picture on screen, and come up one after the other. In the pictures themselves the same page is on the phone, so nothing changes when they take over.
  function leaves(film, names, turns) {
    const W = 520; const H = 1130; const glass = document.createElement('div'); glass.className = 'crown crown--phone'; glass.setAttribute('aria-hidden', 'true'); glass.innerHTML = '<div>' + names.map((k) => '<img alt="" width="' + W + '" height="' + H + '" data-src="assets/app/leaf-' + k + '.webp" />').join('') + '</div><img class="crown__bar" alt="" />'; film.canvas.after(glass); const bar = glass.lastElementChild; const strip = glass.firstElementChild; const sheets = [...strip.children];
    let first = 0; let close = false; const me = { extra: 0, near: 0, first: (k) => { first = k; }, fetch: () => sheets.forEach((img) => { img.src ||= img.dataset.src; }),
      lay: () => {
        const c = film.head?.c; const at = film.drawn; const u = c ? film.when(Math.max(0, at)) : 0; const go = (u > turns[0][0] ? 1 : first) + turns.reduce((sum, [a, b]) => sum + ease((u - a) / (b - a)), 0); /* the first page comes to the phone when its volume goes back to the shelf */ const all_ = go + me.extra; const i = Math.floor(all_); const on = Boolean(c && film.on && at >= 0 && u > turns[0][0] - 0.16 && sheets[i]?.naturalWidth && sheets[Math.ceil(all_)]?.naturalWidth);
        glass.classList.toggle('is-on', on); if (!on || !me.near) { if (close) { close = false; film.canvas.style.transform = ''; } if (!on) return; } const w = film.canvas.clientWidth; const h = film.canvas.clientHeight; const z = Math.max(w / film.head.w, h / film.head.h); const wide = film.head.w * z; const high = film.head.h * z; const [px, py] = getComputedStyle(film.canvas).objectPosition.split(' ').map((v) => parseFloat(v) / 100);
        const f = Math.min(c.length - 2, Math.floor(at)); const t = at - f; const q = c[f].map((v, k) => { const m = v + (c[f + 1][k] - v) * t; return k % 2 ? film.canvas.offsetTop + (h - high) * py + m * high : (w - wide) * px + m * wide; });
        if (me.near > 0) { // where there is English to read, the camera goes to the phone until it can be read
          const see = film.canvas.parentElement; const X = see.clientWidth; const Y = see.clientHeight; const mid = [0, 1].map((n) => (q[n] + q[n + 2] + q[n + 4] + q[n + 6]) / 4); const tall_ = (q[5] + q[7] - q[1] - q[3]) / 2; const z = Math.max(1, (tall.matches ? (Y - BAR) * 0.92 : Y * 0.85) / tall_) ** me.near; const to = tall.matches ? [X * 0.5, (Y + BAR) / 2] : [X * 0.785, Y * 0.525]; const at_ = mid.map((v, n) => v + (to[n] - v) * me.near); /* and never so far to one side that the picture ends within the screen */ at_[0] = Math.min(mid[0] * z, Math.max(X - (w - mid[0]) * z, at_[0]));
          q.forEach((v, k) => { q[k] = at_[k % 2] + (v - mid[k % 2]) * z; }); close = true; film.canvas.style.transformOrigin = '0 0'; film.canvas.style.transform = 'translate(' + (at_[0] - mid[0] * z).toFixed(2) + 'px,' + (at_[1] - film.canvas.offsetTop - (mid[1] - film.canvas.offsetTop) * z).toFixed(2) + 'px) scale(' + z.toFixed(5) + ')'; }
        glass.style.transform = onto(W, H, q); strip.style.transform = 'translateY(' + (-all_ * 100 / sheets.length).toFixed(3) + '%)'; const top = sheets[Math.round(all_)].src; if (bar.src !== top) bar.src = top; /* the pages go by under one clock, as on any phone */
      } }; return me;
  }
  // ---- The visitor's own day. The night goes over the wall as the scroll goes on: before it stands the letter of the day that is over, and behind it, in the light, today's.
  (function today() {
    const root = document.querySelector('[data-today]'); if (!root) return; const day = root.querySelector('.day'); const [was, now] = ['was', 'now'].map((k) => day.querySelector('[data-day="' + k + '"]'));
    const one = run(root, { hold: () => true, pass: tall.matches ? [0.98, 0.82] : [0.8, 1.06] }); /* wherever a swipe ends here, the night has gone by and today's letters stand in the light */
    let at = 0; let turning = 0; const pose = (p) => {
      const x = 1.12 - 1.7 * clamp((p - 0.12) / 0.88); day.style.setProperty('--x', x.toFixed(4)); // where the middle of the night stands, in parts of the wall
      const cut_ = clamp((x - 0.525) / 0.4167); was.style.clipPath = 'inset(0 ' + ((1 - cut_) * 100).toFixed(2) + '% 0 0)'; now.style.clipPath = 'inset(0 0 0 ' + (cut_ * 100).toFixed(2) + '%)';
    };
    one.also = (p) => { at = p; if (!turning) pose(p); day.style.transform = 'scale(' + (1.09 - 0.09 * ease(p)).toFixed(4) + ')'; };
    // another day has been chosen: the night goes over the wall once more, and the letters of that day stand behind it
    root.addEventListener('turn', () => { lay(); if (!live()) { turning = 0; pose(1); return; } const mine = (turning = performance.now()); pose(0); now.decode().catch(() => 0).then(() => { const from = performance.now(); const step = (t) => { if (turning !== mine) return; const k = clamp((t - from) / 1300); pose(k * Math.max(at, 0.9)); if (k < 1) requestAnimationFrame(step); else turning = 0; }; requestAnimationFrame(step); }); });
  })();
  // ---- The Prayer Compass. The scroll turns the visitor, and the stones go round them; when the Wall stands ahead the light comes to rest in its cup and the glass goes gold.
  (function compass() { const root = document.querySelector('[data-compass]'); if (!root) return; const facing = cues(all(root, '[data-facing] b'), [[0, 0.55], [0.59, 1]]); /* it turns as the arrow comes into line and the gold sets out */ const film = roll(root.querySelector('.reel'), 'compass');
    // the picture that waits for the film is the one the film sets out from, so nobody who comes here by a link sees the end of the turn before its beginning. Where there is no film, it is the one with the gold
    const img = root.querySelector('.reel__still'); const other = root.querySelector('.reel source'); const gold = [img.getAttribute('src'), other.getAttribute('srcset')]; const put = (first) => { [img.src, other.srcset] = first ? gold.map((v) => v.replace('compass-', 'compass-first-')) : gold; }; if (live() && !thin()) { put(true); film.holds = true; film.lost = () => { put(false); film.holds = false; }; calm.addEventListener('change', () => put(live() && !thin())); }
    run(root, { film, tell: (u) => { if (u !== null) facing(film.on ? u : film.holds ? 0 : 1); }, from: 0.3, to: 0.08, pass: tall.matches ? [0.75, 0.2] : [0.6, 0.3], pics: AT.compass, pace: pacer([[0, 0], [0.24, 0.34], [0.76, 0.78], [1, 1]]) /* the gold has its time; after it there is little left to say */ }); })();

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
      wake.style.opacity = clamp((p - 0.36) / 0.04).toFixed(3); press.style.opacity = (clamp((p - 0.68) / 0.03) * (1 - clamp((p - 0.74) / 0.04))).toFixed(3); const s = ease((p - 0.72) / 0.18); page.style.transform = 'translateX(' + ((1 - s) * 101).toFixed(2) + '%)'; home.style.transform = 'translateX(' + (-s * 28).toFixed(2) + '%)';
    };
    then.gap = [0.7, 0.905]; // the first page has come in, or it has not
    const soon = () => [home, page].forEach((img) => { img.src ||= img.dataset.src; });
    run(root, { film, from: 0.58, to: 0, pass: [0.85, 0.7], then, soon, pace: pacer([[0, 0.11], [0.4, 1], [1, 1]]) /* the phone is already waking when it comes in: never a black slab */ });
  })();

  // ---- A volume that is taken off the shelf, opened to its page and put back. It sets out from the very place where the film has just drawn it forward, in the film's own perspective; the place it leaves is a
  // picture of the same shelf without it. It opens as a sefer does, from the right, and what lies between its covers is the app's own page.
  function volumes(film, see) {
    const U = 3; const FOCAL = 1.30556; // three points of the page to a millimetre of the book; and the length of the lens in widths of its picture
    const BOOKS = [['kol', 40, 56, 228, 128], ['selichos', 55, 42, 214, 120], ['kinnos', 70, 34, 206, 115], ['daf', 85, 58, 240, 134]]; // its page, the picture of the film in which it stands forward, and how thick, high and deep it is
    // where its spine stands in that picture, left, foot, right and head, and the point where everything that goes straight back would meet
    const PLACE = { desk: [[0.4249, 0.7285, 0.5174, 0.0586, 0.6101, 0.3589], [0.5139, 0.7252, 0.5832, 0.0966, 0.6107, 0.3607], [0.5732, 0.7281, 0.6301, 0.1144, 0.6119, 0.3622], [0.6198, 0.7254, 0.7173, 0.0072, 0.6137, 0.3641]], port: [[0.2097, 0.7523, 0.3574, 0.1025, 0.5, 0.4068], [0.3511, 0.7489, 0.4616, 0.1406, 0.5, 0.4075], [0.4434, 0.754, 0.5345, 0.1579, 0.5, 0.4088], [0.515, 0.751, 0.6704, 0.0551, 0.5, 0.4106]] };
    const made = (html) => { const e = document.createElement('div'); e.innerHTML = html; return [...e.children]; }; const [gap, slot, tome, front, dim] = made('<img class="gap" alt="" aria-hidden="true" /><img class="gap" alt="" aria-hidden="true" /><div class="tome" aria-hidden="true"><div class="tome__book"><s class="tome__back"></s><s class="tome__foot"></s><s class="tome__head"></s><s class="tome__edge"></s><s class="tome__spine"></s><div class="tome__page"><img alt="" /></div><div class="tome__lid"><s></s><s></s></div></div></div><img class="gap" alt="" aria-hidden="true" /><i class="tome__dim" aria-hidden="true"></i>');
    film.canvas.after(gap, slot, tome, front); see.append(dim); const book = tome.firstElementChild; const page = book.querySelector('.tome__page'); const lid = book.querySelector('.tome__lid'); const leaf = page.firstElementChild;
    let at = -1; let o = 0; let shape = ''; const art = {}; const form = () => (tall.matches ? 'port' : 'desk'); const need = (k) => ['gap-' + k + '-' + form(), 'spine-' + k, 'board-' + k, 'page-' + BOOKS[k][0], 'back-' + k].map((name) => { if (!art[name]) { art[name] = new Image(); art[name].src = 'assets/tome/' + name + '.webp'; } return art[name]; });
    const take = (k) => { // this volume, in its own leather and size
      const [, , T, H, D] = BOOKS[k]; const [g, spine, board, sheet, back] = need(k); [gap, slot, front].forEach((e) => { e.src = g.src; }); leaf.src = sheet.src; book.style.cssText = '--t:' + T * U + 'px;--h:' + H * U + 'px;--d:' + D * U + 'px;--spine:url(' + spine.src + ');--board:url(' + board.src + ');--back:url(' + back.src + ')'; shape = '';
    };
    const away = () => { [gap, slot, front, tome, dim].forEach((e) => e.classList.remove('is-on')); at = -1; o = 0; };
    const pose = (turn) => {
      const w = film.canvas.clientWidth; const h = film.canvas.clientHeight; const wide = Math.max(w, h * (tall.matches ? 1.08 : 1600 / 900)); const high = wide / (tall.matches ? 1.08 : 1600 / 900); const [px, py] = getComputedStyle(film.canvas).objectPosition.split(' ').map((v) => parseFloat(v) / 100); const X = (v) => (w - wide) * px + v * wide; const top = film.canvas.offsetTop; const Y = (v) => top + (h - high) * py + v * high;
      const [, , T, H, D] = BOOKS[at]; const [l, foot, r, head, vx, vy] = PLACE[form()][at]; const q = [X(l), Y(foot), X(r), Y(head)]; const mine = [w, h, top, at].join(); const all_ = h + top;
      if (shape !== mine) { shape = mine; tome.style.perspective = (FOCAL * wide).toFixed(1) + 'px'; tome.style.perspectiveOrigin = X(vx).toFixed(1) + 'px ' + Y(vy).toFixed(1) + 'px'; const m = (q[2] - q[0]) * 0.05; const f = high * 0.05; /* outside the volume's own place the picture without it goes over into the film softly: on the table lies what the volume mirrored there */
        const c = [q[3] - 4 - top, w - q[2] - 3 * m, h - (q[1] - top) - f, q[0] - 3 * m]; slot.style.clipPath = 'inset(' + c.map((v) => v.toFixed(1) + 'px').join(' ') + ')'; const px_ = (v) => v.toFixed(1) + 'px'; const mask = 'linear-gradient(#000 ' + px_(q[1] - top + high * 0.004) + ', transparent ' + px_(q[1] - top + f) + '), linear-gradient(90deg, transparent ' + px_(q[0] - 3 * m) + ', #000 ' + px_(q[0] - m) + ', #000 ' + px_(q[2] + m) + ', transparent ' + px_(q[2] + 3 * m) + ')';
        slot.style.webkitMaskImage = mask; slot.style.webkitMaskComposite = 'source-in'; slot.style.maskImage = mask; slot.style.maskComposite = 'intersect';
        if (at === 3) front.style.clipPath = 'path("' + outline((tall.matches ? [0.5996, 0.2919, 0.8729, 0.2881, 0.8739, 0.9457, 0.5891, 0.9281] : [0.6983, 0.2617, 0.8529, 0.2598, 0.8511, 0.8653, 0.6924, 0.856]).map((v, i) => (i % 2 ? Y(v) - top : X(v))), 0.045) + '")'; }
      const low = at === 3 && o < 0.3; // the last of them stands behind the phone: it goes up and to the side first, and only then comes forward
      const rise = ease(o / 0.3); const come = ease((o - (at === 3 ? 0.2 : 0.1)) / 0.5); const round = ease((o - (at === 3 ? 0.26 : 0.14)) / 0.44); const open = ease((o - 0.56) / 0.44);
      const small = (q[1] - q[3]) / (H * U); const big = Math.min(tall.matches ? (all_ - BAR) * 0.92 : all_ * 0.78, (w * (tall.matches ? 0.74 : 0.34) * H) / D) / (H * U); const size = small * (big / small) ** come;
      const x0 = (q[0] + q[2]) / 2 - (at === 3 ? rise * wide * (tall.matches ? 0.105 : 0.035) : 0); const y0 = (q[1] + q[3]) / 2 - rise * high * 0.05; const x1 = w * (tall.matches ? 0.47 : 0.625); const y1 = tall.matches ? (all_ + BAR) / 2 : all_ * 0.52;
      const x = x0 + (x1 - x0) * come; const y = y0 + (y1 - y0) * come; const deep = ((D + (T - D) * round) * U) / 2;
      book.style.transform = 'translate(' + x.toFixed(2) + 'px,' + y.toFixed(2) + 'px) scale3d(' + [size, size, size].map((v) => v.toFixed(5)).join() + ') translateZ(' + (-deep).toFixed(1) + 'px) rotateX(' + (Math.sin(Math.PI * clamp(o)) * 5).toFixed(2) + 'deg) rotateY(' + (-90 + 90 * round + open * (7 - 14 * turn)).toFixed(2) + 'deg)';
      lid.style.transform = 'rotateY(' + (open * 124).toFixed(2) + 'deg)'; book.style.setProperty('--lit', ease((o - 0.5) / 0.4).toFixed(3));
      tome.classList.toggle('is-near', !low); front.classList.toggle('is-on', low); dim.style.opacity = (0.62 * ease((o - 0.25) / 0.5)).toFixed(3); gap.style.opacity = film.on ? clamp(o / 0.12).toFixed(3) : 1;
    };
    return { fetch: () => BOOKS.forEach((_, k) => need(k)), get at() { return at; }, frame: (k) => BOOKS[k][1], away,
      // n: how far along the lines the scroll is. The first volume comes out, opens and goes back with the scroll; the others step forward as the camera goes by them
      step: (n, dt) => {
        const out = n < 0 || n > 1.75 ? 0 : Math.min(clamp((n - 0.06) / 0.58), 1 - clamp((n - 1.2) / 0.52)); const k = 0;
        if (at < 0 && out > 0.02 && (!film.on || Math.abs(film.when(film.drawn) * 110 - BOOKS[k][1]) < 0.3) && need(k).every((img) => img.complete && img.naturalWidth)) { at = k; o = 0.0001; take(k); [gap, slot, tome, dim].forEach((e) => e.classList.add('is-on')); }
        if (at < 0) return false; const left = out - o; const go = Math.min(Math.abs(left), Math.max(Math.abs(left) * (1 - Math.exp(-dt / 90)), dt * 0.0004), dt / (left > 0 ? 1200 : 760)); o += Math.sign(left) * go;
        if (out === 0 && o < 0.002) { away(); return false; } pose(clamp((n - 0.55) / 0.75)); return Math.abs(out - o) > 0.0005;
      } };
  }
  // ---- The siddur is taken off the shelf and opened, and its pages are turned: Shacharis, Mincha, Maariv, Tehillim, a megillah. Every page is the app's own, and the back of each goes on where its front ended. Everything
  // here hangs on the scroll alone: n goes from 0, where it stands on the shelf, to 1, where it lies open, by one for every page, and then back.
  function siddur(film, see) {
    const W = 486; const H = 708; const T = 150; const AT_ = 10; const PAGES = ['shach', 'min', 'maa', 'teh', 'est']; const LAST = PAGES.length; const FOCAL = 1.30556; const N = 7;
    // where its middle stands in picture AT_, the middle of the lens, how it is turned, and how large it is there (three points to a millimetre, in widths of the picture): all from the scene itself
    const FROM = { desk: [0.59818, 0.41589, 0.753161, 0.478667, -3.309, -32, 0.15523], port: [0.40993, 0.46111, 0.5, 0.5, -3.474, -32, 0.21075] };
    const strip = (i) => '<div class="turn__strip" style="width:' + 100 / (i ? 1 : N) + '%"><s><img alt="" /></s><s><img alt="" /></s>' + (i < N - 1 ? strip(i + 1) : '') + '</div>';
    const box = document.createElement('div'); box.innerHTML = '<img class="gap" alt="" aria-hidden="true" /><i class="tome__dim" aria-hidden="true"></i><div class="tome tome--open is-near" aria-hidden="true"><div class="tome__book"><s class="tome__back"></s><s class="tome__foot"></s><s class="tome__head"></s><s class="tome__edge"></s><s class="tome__spine"></s><div class="tome__page"><img alt="" /></div><div class="tome__lid"><s></s><s></s></div><div class="tome__page tome__page--right"><img alt="" /></div><div class="turn">' + strip(0) + '</div></div></div>';
    const [gap, dim, tome] = [...box.children]; film.canvas.after(gap, dim, tome); const book = tome.firstElementChild; const lid = book.querySelector('.tome__lid'); const [left, right] = book.querySelectorAll('.tome__page'); const turn = book.querySelector('.turn'); const strips = [...turn.querySelectorAll('.turn__strip')];
    strips.forEach((e, i) => { [...e.children].slice(0, 2).forEach((f, k) => { const img = f.firstElementChild; img.style.setProperty('--at', k ? i : N - 1 - i); }); });
    const art = {}; const get = (n) => { if (!art[n]) { art[n] = new Image(); art[n].src = 'assets/tome/' + n + '.webp'; } return art[n]; }; const form = () => (tall.matches ? 'port' : 'desk'); const need = () => ['gap-sid-' + form(), 'spine-sid', 'board-sid', 'clean-sid', 'back-sid', 'marble', ...PAGES.flatMap((k) => ['page-' + k, 'next-' + k])].map(get); const src = (img, n) => { const to = get(n).src; if (img.src !== to) img.src = to; };
    book.style.cssText = '--t:' + T + 'px;--h:' + H + 'px;--d:' + W + 'px;--spine:url(assets/tome/spine-sid.webp);--board:url(assets/tome/board-sid.webp);--back:url(assets/tome/back-sid.webp)';
    let on = false; let shape = ''; let of = -1; const show = (yes) => { if (on === yes) return; on = yes; tome.classList.toggle('is-plain', tall.matches); [gap, dim, tome].forEach((e) => e.classList.toggle('is-on', yes)); if (yes) gap.src = get('gap-sid-' + form()).src; shape = ''; };
    const pose = (o, page) => {
      const w = film.canvas.clientWidth; const h = film.canvas.clientHeight; const bar_ = tall.matches ? BAR : 0; const ratio = tall.matches ? 1.08 : 1600 / 900; const wide = Math.max(w, h * ratio); const high = wide / ratio; const [px, py] = getComputedStyle(film.canvas).objectPosition.split(' ').map((v) => parseFloat(v) / 100); const top = film.canvas.offsetTop; const X = (v) => (w - wide) * px + v * wide; const Y = (v) => top + (h - high) * py + v * high; const all_ = h + top;
      const [cx, cy, vx, vy, a, b, s] = FROM[form()]; const mine = [w, h, top].join(); if (shape !== mine) { shape = mine; tome.style.perspective = (FOCAL * wide).toFixed(1) + 'px'; tome.style.perspectiveOrigin = X(vx).toFixed(1) + 'px ' + Y(vy).toFixed(1) + 'px'; }
      const come = ease(o / 0.72); const open = ease((o - 0.3) / 0.7); const small = (s * wide) / 300; const port = tall.matches; const big = port ? Math.min((w * 0.76) / W, ((all_ - bar_) * 0.92) / H) : Math.min((all_ * 0.76) / H, (w * 0.6) / (2 * W)); const size = small * (big / small) ** come;
      // open it lies about its spine, and on a tall screen the page being read has the room
      const x1 = port ? w * 0.06 + (W * big) / 2 : w * 0.67 - (W * big) / 2; const y1 = port ? (all_ + bar_) / 2 : all_ * 0.51; const x = X(cx) + (x1 - X(cx)) * come; const y = Y(cy) + (y1 - Y(cy)) * come - Math.sin(Math.PI * come) * high * 0.03;
      const lean = clamp(page / LAST); book.style.transform = 'translate(' + x.toFixed(2) + 'px,' + y.toFixed(2) + 'px) scale3d(' + [size, size, size].map((v) => v.toFixed(5)).join() + ') rotateX(' + (a + (7 - a) * come).toFixed(2) + 'deg) rotateY(' + (b + (3 - 6 * lean - b) * come).toFixed(2) + 'deg)';
      lid.style.transform = 'rotateY(' + (open * 176).toFixed(2) + 'deg)'; right.style.transform = 'translateZ(' + (T / 2 + 3) + 'px) rotateY(' + (-5 - (1 - open) * 176).toFixed(2) + 'deg)'; /* the pages already read go back with the board they lie on */ book.style.setProperty('--lit', ease((o - 0.35) / 0.4).toFixed(3)); book.style.setProperty('--clean', ease(o / 0.4).toFixed(3)); dim.style.opacity = (0.55 * ease((o - 0.15) / 0.5)).toFixed(3); gap.style.opacity = clamp(o / 0.1).toFixed(3);
      const k = Math.min(LAST - 1, Math.floor(page)); const q = k >= LAST - 1 ? 0 : clamp((page - k - 0.16) / 0.68); const going = q > 0 && q < 1; const now = q >= 1 ? k + 1 : k;
      if (of !== k + (going ? 0.5 : q >= 1 ? 0.9 : 0)) { of = k + (going ? 0.5 : q >= 1 ? 0.9 : 0); src(left.firstElementChild, 'page-' + PAGES[going ? k + 1 : now]); const r = going ? k - 1 : now - 1; right.classList.toggle('is-on', r >= 0); if (r >= 0) src(right.firstElementChild, 'next-' + PAGES[r]); turn.classList.toggle('is-on', going); if (going) strips.forEach((e) => { src(e.children[0].firstElementChild, 'page-' + PAGES[k]); src(e.children[1].firstElementChild, 'next-' + PAGES[k]); }); }
      if (going) { // the free edge is lifted first and laid down first, and the paper between follows it
        const p = q * 1.34; let was = 0; const away = []; strips.forEach((e, i) => { const at = 175 * ease(p - 0.34 * (1 - i / (N - 1))); e.style.transform = 'rotateY(' + (at - was).toFixed(2) + 'deg)'; was = at; away.push(0.05 + 0.36 * Math.sin((at * Math.PI) / 180)); });
        strips.forEach((e, i) => { e.style.setProperty('--a', ((away[i] + (away[i - 1] ?? away[i])) / 2).toFixed(3)); e.style.setProperty('--b', ((away[i] + (away[i + 1] ?? away[i])) / 2).toFixed(3)); });
        left.style.setProperty('--shadow', (0.5 * (1 - ease(q / 0.75))).toFixed(3)); right.style.setProperty('--shadow', (0.4 * ease((q - 0.35) / 0.6) * (1 - ease((q - 0.86) / 0.14))).toFixed(3)); lid.style.setProperty('--shadow', (0.4 * ease((q - 0.35) / 0.6)).toFixed(3)); } else { left.style.setProperty('--shadow', 0); right.style.setProperty('--shadow', 0); }
      return going && q > 0.5 ? k + 1 : now; // the word is lit for the page that is seen
    };
    let o = 0; let pg = 0; let moving = false;
    return { fetch: need, picture: AT_, get on() { return on; }, get moving() { return moving; }, away: () => { show(false); o = 0; moving = false; },
      // to: how far it is to be out and open; at: how far along its pages; both by the scroll. A slow hand has it exactly; behind a quick one it still comes off the shelf and goes back to it, only faster. Says which page lies open, or -1
      step: (to, at, dt, rests) => { const leaf = Math.min(LAST - 2, Math.floor(at)); at = leaf + through(at - leaf, 0.16, 0.84, pg - leaf, rests); /* and no page is left standing in the air */ moving = false; if ((!on && to <= 0.001) || !need().every((i) => i.complete && i.naturalWidth)) { if (on) show(false); o = 0; return -1; }
        if (!on) { if (film.on && Math.abs(film.when(film.drawn) * 110 - AT_) > 0.3) return -2; o = 0.0001; pg = at; show(true); }
        const left = to - o; o += Math.sign(left) * Math.min(Math.abs(left), Math.max(Math.abs(left) * (1 - Math.exp(-dt / 60)), dt * 0.0004), dt / (left > 0 ? 1050 : 760)); const turn_ = at - pg; pg = Math.abs(turn_) < 0.002 ? at : pg + Math.sign(turn_) * Math.min(Math.abs(turn_) * (1 - Math.exp(-dt / 60)), dt / 760); /* no page turns faster than a hand turns it: whoever throws the page on still sees each one */
        if (to <= 0.001 && o < 0.002) { show(false); o = 0; return -1; } moving = Math.abs(to - o) > 0.0005 || pg !== at; const now = pose(o, pg); return o > 0.45 ? now : -1; } };
  }
  // ---- Along the shelf: the camera goes from the siddur and Tehillim to the other seforim, and one after the other they are taken down and opened while their lines stand beside them.
  (function shelf() {
    const root = document.querySelector('[data-shelf]'); if (!root) return;
    const items = all(root, '.shelf-run__more li'); const stage = root.querySelector('.shelf-run__stage'); const see = root.querySelector('.act__see'); const more = root.querySelector('.shelf-run__more'); const list = root.querySelector('.shelf-run__list'); const lines = root.querySelector('.shelf-run__lines'); const TURN = [0.365, 0.5, 0.64, 0.775, 0.862, 0.972, 1]; let spot_ = -1;
    const mark = (k) => { if (k === spot_) return; spot_ = k; items.forEach((e, i) => e.classList.toggle('is-on', i === k)); };
    const along = (P, y) => { let i = 1; while (i < P.length - 1 && y > P[i][0]) i += 1; const [a, u] = P[i - 1]; const [b, v] = P[i]; return u + (v - u) * clamp((y - a) / (b - a || 1)); };
    // a screen too low for the shelf and the lines together: the lines go by under the shelf, and each volume steps forward at its own
    const hand = (y, vh, eye) => { const s = stage.getBoundingClientRect(); const high = see.offsetHeight; if (getComputedStyle(stage).position !== 'sticky') { mark(-1); return null; }
      const line = high + (vh - high) * 0.26; const at = items.map((e) => e.getBoundingClientRect().top + y - line); const box = root.querySelector('.shelf-run__hold').getBoundingClientRect(); const go = Math.max(box.top, free.getBoundingClientRect().bottom) + y; /* the shelf as it comes up, before it holds */ mark(at.filter((x) => eye >= x - 26).length - 1);
      return along([[go - vh * 0.9, 0], [Math.min(go, at[0] - 60), 0.24], ...at.map((v, i) => [v, TURN[i]]), [Math.max(box.bottom + y - high, at[at.length - 1] + 60), 1]], eye); };
    const LEAF = [[0.4125, 0.4725], [0.55, 0.61], [0.6875, 0.7475], [0.85, 0.93]]; const film = roll(see, 'shelf'); const pages = leaves(film, ['home', 'kol', 'selichos', 'kinnos', 'daf', 'shalom', 'yahrzeit', 'cholim'], LEAF); const books = volumes(film, see); const open_ = siddur(film, see); near(root, '1400px', pages.fetch);
    const here = (e, yes) => e.classList.toggle('is-away', !yes);
    const free = root.querySelector('.shelf-run__free'); const said = free.firstElementChild; const words_ = all(free, '[data-leaf]'); let leaf_ = -3; const read = (k) => { if (k === leaf_) return; leaf_ = k; words_.forEach((e, i) => e.classList.toggle('is-on', i === k)); };
    // the way along the shelf, in parts. Up to IN the siddur comes into view; from there to OUT it is taken down, read and put back; by HEAD the camera has come to the other seforim, and then there is a part of the same length for every line
    const IN = 0.1; const OUT = 0.5; const HEAD = 0.62; const PART = 0.053; const FREE = open_.picture / 110; const WAY = [[0, 0], [IN, FREE], [OUT, FREE], [HEAD, 0.35], [HEAD + PART * 0.1, books.frame(0) / 110], [HEAD + PART * 1.75, books.frame(0) / 110], [HEAD + PART * 2.6, books.frame(1) / 110], [HEAD + PART * 3.4, books.frame(2) / 110], [HEAD + PART * 4.2, books.frame(3) / 110], [HEAD + PART * 4.9, 0.95], [1, 1]];
    // of the siddur's own stretch: a fifth to take it down and open it, then its pages, and the last eighth to close it and put it back
    const book_ = (v) => [v < 0.5 ? clamp((v - 0.02) / 0.2) : clamp((0.985 - v) / 0.115), clamp((v - 0.2) / 0.72) * 5];
    // what goes through by itself, in the same parts: the siddur taken down, each of its pages turned, and put back; of the lines, the volume opened and put back, and each page after it. All of it on a short stretch of the page
    const BOOK = [[0.02, 0.22], ...[0, 1, 2, 3].map((i) => [0.16, 0.84].map((v) => 0.2 + (0.72 * (i + v)) / 5)), [0.87, 0.985]]; const LINES = [[0.06, 0.64], [1.05, 1.72], [2.05, 2.43], [2.89, 3.25], [3.7, 4.06], [4.5, 4.83], [5.02, 5.34], [6.02, 6.34]].map((g) => g.map((n) => (n - 0.05) / 6.95));
    let early = 0; /* both lists hold their places longer than their own stretch, by as much as the picture may be behind the page: neither slides out from beside its picture */ let taken = false; let sid = 0; const fits = () => { early = Math.round(innerHeight * 1.6); root.style.setProperty('--early', early + 'px'); // the volumes are taken down where the shelf and the words have a screen between them
      root.classList.remove('is-taken'); root.style.removeProperty('--lines'); taken = !thin(); if (taken && tall.matches) { taken = getComputedStyle(stage).position === 'sticky'; if (taken) { root.classList.add('is-taken'); const high = Math.max(lines.firstElementChild.offsetHeight, said.offsetHeight); taken = innerHeight - high >= 290; root.style.setProperty('--lines', high + 'px'); } } root.classList.toggle('is-taken', taken); if (!taken) { here(free, true); here(more, true); books.away(); open_.away(); } else near(root, '1400px', () => { books.fetch(); open_.fetch(); }); return true; };
    const one = run(stage, { watch: root, film, hold: fits, pass: [0.66, 0.36],
      way: (y, vh, one, eye) => { const r = root.getBoundingClientRect(); one.top = r.top + y; one.high = r.height;
        if (taken) { const f = free.getBoundingClientRect(); const l = (tall.matches ? lines : more).getBoundingClientRect(); const pin = tall.matches ? see.offsetHeight : 0; const from = f.top + y - pin; const to = f.bottom + y - early - (tall.matches ? vh * 0.98 : said.offsetHeight); /* it is back on the shelf when its words go */ const top = l.top + y + early - pin; const end = l.bottom + y - (tall.matches ? vh : list.offsetHeight); if (eye > from && eye < to) return [0, 1, IN + (OUT - IN) * tight((eye - from) / (to - from), BOOK, to - from, [0.35, 1, 1, 1, 1, 1, 0.2])]; if (eye > top && eye < end) return [0, 1, HEAD + PART * (0.05 + 6.95 * tight((eye - top) / (end - top), LINES, end - top, [0.15, 1.3, 0.4, 1, 1, 1, 1, 1, 0.8]))]; return [0, 1, along([[from - vh * 0.8, 0], [from, IN], [to, OUT], [Math.max(to + 1, top - vh * (tall.matches ? 0.04 : 0.42)), HEAD], [Math.max(to + 2, top), HEAD + PART * 0.05], [end, HEAD + PART * 7], [end + vh * 0.5, 1]], eye)]; }
        if (tall.matches) { const u = hand(y, vh, eye); return u === null ? null : [0, 1, u]; }
        const m = more.getBoundingClientRect(); const top = m.top + y; const stays = Math.max(0, m.height - list.offsetHeight); const u = along([[one.top - vh * 0.5, 0], [top - vh * 0.5, 0.2], [top - vh * 0.06, TURN[0] - 0.02], [top + stays + vh * 0.02, 0.9], [top + stays + vh * 0.5, 1]], eye); mark(u < TURN[0] - 0.05 ? -1 : TURN.filter((t) => u >= t - 0.06).length - 1); return [0, 1, u]; } });
    // nobody comes to rest with half of one page and half of the next on the phone
    const still = (v, rests) => { const g = LEAF.find(([a, b]) => v > a && v < b); return g ? through(v, g[0], g[1], film.head ? film.when(film.x) : v, rests) : v; };
    let rest_ = true; let last = 0; const more_ = (n, dt) => { const a = Math.floor(n); const p = through(n - a, 0.02, 0.34, last - a, rest_); const to = n < 5 ? 0 : Math.min(2, a - 5 + ease((p - 0.02) / 0.32)); last = a + p; const has = pages.extra; pages.extra = Math.abs(to - has) < 0.002 ? to : has + Math.sign(to - has) * Math.min(Math.abs(to - has), dt / 420); return pages.extra !== to; }; /* two pages that no volume belongs to: they come up on the phone when their lines are reached */
    let far_ = 0; film.whole_ = (w, rests) => ((rest_ = rests), taken && w > OUT && w < HEAD + 0.004 ? (w = far_ = through(w, OUT, HEAD + 0.004, far_, rests)) : (far_ = w), !taken ? still(w, rests) : open_.on ? FREE : books.at >= 0 ? books.frame(books.at) / 110 : still(along(WAY, w), rests));
    let v_ = 0; let n_ = 0; let out_ = false; const whole = (v, gaps, has, rests) => { const g = gaps.find(([a, b]) => v > a && v < b); return g ? through(v, g[0], g[1], has, rests) : v; }; // a book is out and open or it is on the shelf: nobody who stops is left with it half way
    one.also = (w, _, dt, rests) => {
      if (!taken) { pages.extra = ease((w - 0.956) / 0.012) + ease((w - 0.982) / 0.014); pages.near = 0; pages.lay(); one.busy = false; return; }
      { const n = (w - HEAD) / PART; pages.busy = more_(n, dt); pages.near = ease((n - 3.3) / 0.75); pages.lay(); }
      v_ = whole((w - IN) / (OUT - IN), [[0.02, 0.22], [0.87, 0.985]], v_, rests); const [o, page] = book_(v_); sid = open_.step(o, page, dt, rests); read(sid); const n = (w - HEAD) / PART; n_ = whole(n, [[0.06, 0.64], [1.05, 1.72]], n_, rests); one.busy = books.step(n_, dt) || sid === -2 || open_.moving || pages.busy || out_ !== (open_.on || books.at >= 0); out_ = open_.on || books.at >= 0; /* a book has gone back: the film, which has waited for it, goes on although the hand is still */ pages.first(ease((n_ - 1.05) / 0.5)); const u = film.head ? film.when(film.drawn) : 0; const over = (far_ - OUT) / (HEAD - OUT); /* what is free stands beside the siddur and what is Premium beside the other seforim, in either direction and behind any hand */ here(free, over < 0.24 && (!film.on || u < 0.17)); here(more, over > 0.42 && !open_.on && (!film.on || u > 0.2)); mark(books.at >= 0 ? books.at : n < -0.15 || u < 0.3 ? -1 : [0.4425, 0.58, 0.7175, 0.89].filter((t) => u >= t).length + (pages.extra >= 0.5 ? 1 : 0) + (pages.extra >= 1.5 ? 1 : 0)); /* the line that is lit is the page that is on the phone, however fast the hand */
    };
  })();
  window.DAVEN.roll.set = true; lay();
})();
