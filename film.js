// Daven · davenapp.com: what each scene does with the scroll. scroll.js says how far along a scene the page stands, from 0 to 1; this file says what stands there.
(function film() {
  const { near } = window.DAVEN;
  document.documentElement.classList.toggle('is-live', !matchMedia('(prefers-reduced-motion: reduce)').matches); // here and not earlier: a page that is painted between two scripts must not be half of one layout and half of the next
  const { live, through, tight, calm, roll, run, runs, carry, lay3, square, spot, pacer, cues, clamp, ease, cut, tall, lay, thin, outline, onto, scale, EDGE } = window.DAVEN.roll;
  const all = (root, what) => [...root.querySelectorAll(what)];
  // a film may carry the stretches its words belong to; until it is here, these stand in for them
  const words = (list, film, spans, quiet, own) => { let mine = null; let of = null; return (u) => { const now = (!own && film.head?.cues) || (typeof spans === 'function' ? spans() : spans); if (now !== of) { of = now; mine = cues(list, now, quiet); } if (u && film.on && film.drawn >= 0) { const there = film.when(film.drawn); if (Math.abs(there - u) < 0.25) u = there; } /* they go by the picture that is on the screen, not by the one that is wanted */ mine(u); }; };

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
    const TURN = [0, 0.33, 0.68, 0.94]; const WIDE = 0.05; const film = roll(set, 'friday', { after: set.querySelector('.set__still') }); across(film, TURN.slice(1).map((v) => [v, v + WIDE]));
    const hour = words(all(root, '[data-hour] span'), film, [[0, 0.345], [0.345, 0.69], [0.69, 0.83], [0.84, 0.965], [0.97, 1]]);
    let w = 0; let h = 0; let put = '';
    const size = () => { w = set.clientWidth; h = set.clientHeight; put = ''; };
    const place = (u) => {
      // the screen stands exactly on the glass in the picture that is being shown, and moves with it
      const c = film.head?.c; const own = film.on && c && film.drawn >= 0; let points;
      if (own) { const i = Math.min(c.length - 1, Math.floor(film.drawn)); const f = film.drawn - i; const next = c[Math.min(c.length - 1, i + 1)]; points = c[i].map((v, k) => v + (next[k] - v) * f); } else points = glass.dataset[tall.matches ? 'port' : 'desk'].split(' ').map(Number);
      const matrix = onto(402, 874, scale(points, w, h)); if (matrix !== put) { put = matrix; screens.forEach((img) => { img.style.transform = matrix + EDGE; }); sheen.style.transform = matrix; sweep.style.transform = matrix; }
      // a light crosses the glass with the scroll, and the next screen stands where it has passed
      let q = 1; screens.forEach((img, i) => { const k = i ? ease((u - TURN[i]) / WIDE) : 1; const here = k > 0 && (i === 0 || img.complete && img.naturalWidth); if (here && k >= 1) screens.slice(0, i).forEach((under) => under.classList.remove('is-on')); /* nothing light may show at the rim of the one that covers it */ img.classList.toggle('is-on', Boolean(here)); img.style.clipPath = here && k < 1 ? 'inset(0 0 0 ' + (100 - k * 108).toFixed(2) + '%)' : ''; if (here && k < 1) { q = k; if (i) screens[i - 1].style.clipPath = 'inset(0 ' + Math.max(0, k * 108 - 1).toFixed(2) + '% 0 0)'; } });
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
    const film = roll(root.querySelector('.table__in'), 'days', { after: root.querySelector('.table picture') }); across(film, [[0.078, 0.129], [0.276, 0.39], [0.5, 0.544], [0.69, 0.805], [0.908, 0.96]]); film.holds = true; film.lost = () => root.classList.add('is-told'); if (thin()) film.lost(); /* no film, so nothing says the days one by one: the list does */
    const QUIET_ = [[0.255, 0.339], [0.66, 0.772]]; /* the middle of each is the very picture in which the page on the phone turns */
    const name = words(all(root, '[data-take]'), film, [[0, 0.26], [0.33, 0.62], [0.7, 1]], QUIET_); const mark = words(all(root, '[data-mark]'), film, [[0, 0.26], [0.33, 0.62], [0.7, 1]], QUIET_); const says = words(all(root, '[data-say]'), film, [[0, 0.26], [0.33, 0.62], [0.7, 1]], QUIET_); const day = all(root, '.daymark'); /* where the page cannot hold the scene, the picture says for itself which day it is */ const foot = root.querySelector('.hour--today'); // after three days of the year, the visitor's own
    const WIDE = pacer([[0, 0], [0.08, 0.09], [0.37, 0.255], [0.46, 0.335], [0.6, 0.527], [0.7, 0.69], [0.76, 0.795], [0.9, 0.943], [1, 1]]); const HAND = pacer([[0, 0], [0.23, 0.1], [0.42, 0.25], [0.5, 0.335], [0.63, 0.527], [0.72, 0.69], [0.78, 0.795], [0.91, 0.943], [1, 1]]); /* on a phone the camera has further to go, so it is given a longer way */
    const one = run(root, { film, tell: (u) => { const seen = u === null || film.on ? u : 0; /* until its film is here, or where it never comes, the words stay with the still */ name(seen); mark(seen); says(seen); day.forEach((e) => e.classList.toggle('is-on', film.on === true)); foot?.classList.toggle('is-on', u === null || u > 0.82); }, from: 0.2, to: 0.05, pass: tall ? [0.62, 0.3] : [0.45, 0.5], pics: AT.days, pace: (p) => (tall.matches ? HAND : WIDE)(p) }); one.onward = 'down'; one.trail = true;
    // On Purim the camera goes up to the page. There lies the Amidah of any weekday; the scroll parts its lines, and Al HaNissim takes the light in the place that opens. Every line is the app's own, and the page ends as the film has it, so nothing changes when the film goes on alone.
    const act = root.querySelector('.act__stage'); const pane = document.createElement('div'); pane.className = 'pane'; pane.setAttribute('aria-hidden', 'true');
    const pic = (k, w, h, ext = 'webp') => '<img class="add__' + k + '" alt="" width="' + w + '" height="' + h + '" style="width: ' + w + 'px; height: ' + h + 'px" data-src="assets/app/add-' + k + '.' + ext + '" />';
    pane.innerHTML = '<div class="add">' + pic('o', 402, 874, 'avif') + '<div class="add__page"><i class="add__lit"></i>' + pic('g', 402, 667) + '<i class="add__foil"></i><i class="add__shade"></i>' + pic('t', 402, 323) + '<div class="add__rest">' + pic('d', 402, 370) + '</div>' + pic('h', 402, 124, 'avif') + pic('c', 368, 71, 'avif') + pic('b', 368, 71, 'avif') + '</div>' + pic('kin', 402, 874, 'avif') + pic('yaa', 402, 874, 'avif') + '<i class="add__isle"></i></div>'; film.canvas.after(pane);
    const glass = pane.firstElementChild; const pics = all(pane, 'img'); const page = glass.querySelector('.add__page'); const TURN_ = [0.297, 0.716]; const [kin, yaa] = ['kin', 'yaa'].map((k) => glass.querySelector('.add__' + k)); let floor = 0; let was = 0; let shows = 0;
    one.lens = (o, u) => {
      const near_ = (from, to) => ease((u - from) / 0.06) * (1 - ease((u - to + 0.06) / 0.06)); /* on the two other days the camera goes up to the app's first page, where it says itself what the day adds, and back before the page turns */ const which = u < 0.3 ? 0 : u < 0.6 ? 1 : 2; const k = film.on && film.drawn >= 0 && film.head?.c ? (which === 1 ? near_(0.35, 0.53) : which ? near_(0.76, 0.945) : ease((u - 0.02) / 0.08) * (1 - ease((u - 0.215) / 0.055))) : 0; if (which !== shows) { shows = which; glass.dataset.day = which; } /* from the moment Purim's page has come, a page lies on the glass until the scene ends: the film's own phone goes back to the app's first page between two days, and nobody needs to see that */ const on = film.on && film.drawn >= 0 && Boolean(film.head?.c) && (k > 0 || u > 0.1) && film.drawn < film.last() + 0.95 && pics.every((i) => i.naturalWidth);
      if (on !== was > 0) { pane.classList.toggle('is-on', on); if (on) { const say = act.querySelector('.act__say'); floor = say.offsetTop + say.offsetHeight; } } if (was && !on) act.style.setProperty('--near', 0); was = on ? Math.max(k, 1e-4) : 0; if (!on) return [0, 0, 1];
      const { x, y, w, h } = o.frame; const c = film.head.c; const n = Math.min(c.length - 2, Math.floor(film.drawn)); const f = film.drawn - n; const g = spot(o, c[n].map((v, i) => v + (c[n + 1][i] - v) * f));
      const on_ = which === 1 ? clamp((u - 0.35) / 0.18) : which ? clamp((u - 0.76) / 0.185) : clamp((u - 0.1) / 0.17); /* the camera never stands: it goes on towards the page all the while */ const wide = (tall.matches ? Math.min(w * 0.9, 480) * (which ? 0.7 : 1) : Math.min(w * 0.37, h * 0.62, 600) * (which ? 0.76 : 1)) * (0.955 + 0.09 * on_); /* on the two other days it stays far enough away for the candle, and for all eight lights */ const z = Math.max(1, wide / Math.hypot(g[2] - g[0], g[3] - g[1])) ** k; const at = [(g[0] + g[2]) / 2, (g[1] + g[3]) / 2]; const to = tall.matches ? [x + w / 2, floor + 30] : [x + w * (which ? 0.785 : 0.67), y + h * (which ? 0.13 : 0.08)];
      glass.style.transform = onto(402, 874, g.map((v, i) => v - (i % 2 ? y : x)));
      /* What each day adds is open on the phone when that day comes, and stays. Between two days the next page comes in from the side and takes the last one out with it, as in the app: both whole, never one through the other, never an empty glass */ const come = ease((u - 0.078) / 0.032); const [k1, k2] = TURN_.map((m) => ease((u - m + 0.02) / 0.04)); [[page, (1 - come) - k1, come > 0 && k1 < 1], [kin, 1 - k1 - k2, k1 > 0 && k2 < 1], [yaa, 1 - k2, k2 > 0]].forEach(([e, x, there]) => { e.style.transform = x ? 'translateX(' + (x * 100).toFixed(2) + '%)' : ''; e.style.visibility = there ? 'inherit' : 'hidden'; /* never 'visible': that would show through a pane that is put away */ });
      const open = clamp((u - 0.129) / 0.081); const p = open * open * (3 - 2 * open); // the lines part about their middle: what stands before goes up as what comes after goes down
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
    const TURNS = [8, 48, 90, 102].map((v) => [v / 108, v / 108]); /* five hours of the day, and the phone shows those and no others: what the words say and what the glass says is one thing */ const span_ = (T) => [0, ...T].map((v, i) => [v && v + 0.016, T[i] ? T[i] + 0.016 : 1]); const spans_ = [span_(TURNS.map((g) => g[0])), span_([28, 73, 90, 102].map((v) => v / 108))]; let one_ = null; const spans = () => spans_[one_ && !one_.pinned ? 1 : 0]; /* where the page lies on no glass of its own, the words wait for the list of the film */ /* the new list comes from below: its first line, the next zman, is there a little after the middle of the turn */ const name_ = steps.length ? words(steps, film, spans, null, true) : () => {};
    // where the page cannot hold the scene, the picture says for itself which zman its list has come to
    const said = document.createElement('p'); said.className = 'daymark daymark--say daymark--zman'; said.setAttribute('aria-hidden', 'true'); said.innerHTML = steps.map((e) => '<b><strong>' + e.querySelector('b').textContent + '</strong> ' + e.querySelector('span').textContent + '</b>').join(''); if (steps.length) box.append(said); const says = steps.length ? words([...said.children], film, spans, null, true) : () => {}; const name = (u) => { name_(u); says(u); said.classList.toggle('is-on', film.on === true); };
    across(film, TURNS.map(([a, b]) => [a - 0.0296, b + 0.0296])); film.stays = [0.9, 1.1, 1.1, 1.4, 0.8]; /* nightfall, when phone and room go dark together, has a rest of its own */ // nobody comes to rest between two lists: half of one and half of the next would be a wrong time
    run(root, { film, tell: name, from: 0.5, to: 0.25, pass: [0.85, 0.36], first: root.matches('header'), start: root.matches('header') ? 0.25 : 0, pics: AT.window }); if (!root.matches('header')) (one_ = runs.at(-1)).onward = 'lay';
    // on a phone the camera is nearer at first, so the phone on the sill is never a small thing
    // it never comes so near that the head of the phone goes up behind the words
    const HEAD = [0.485, 0.452, 0.379, 0.282, 0.241]; const head = (u) => { const v = clamp(u) * 3.6; const i = Math.min(3, Math.floor(v)); return HEAD[i] + (HEAD[i + 1] - HEAD[i]) * Math.min(1, v - i); };
    if (!root.matches('header')) { const rest = (one, u) => { const k = ease(u / 0.8); if (!tall.matches) { const [x, y] = spot(one, [0.6 - 0.58 * k, 0.93]); return [x, y, 1.42 - 0.36 * k]; } const [x, y, , top] = spot(one, [0.24 + 0.74 * k, 0.9, 0, head(u)]); const most = (y - one.frame.y - 6) / (y - top); return [x, y, Math.max(1, Math.min(1.7 - 0.46 * k, most))]; };
      // before noon the camera goes up to the phone until its list can be read, the opinion under every zman too, and then lets it go again. So near, the app's own page lies on the glass, as sharp as on a phone in the hand
      const pane = document.createElement('div'); pane.className = 'pane'; pane.setAttribute('aria-hidden', 'true'); pane.innerHTML = [...'aekl'].map((k) => '<img alt="" width="402" height="874" data-src="assets/app/zman-' + k + '.avif" />').join(''); film.canvas.after(pane); const sheets = [...pane.children]; const act = root.querySelector('.act__stage') || root; const FROM = [0, 8, 48, 90, 102]; const N_ = sheets.length; const over_ = (n) => Math.max(...[[8, 28], [48, 73]].map(([a, b]) => clamp((n - a + 6) / 2) * clamp((b + 6 - n) / 2))); /* sunrise and early afternoon go by in the film alone: there the page lies on the glass however far away the camera is */ let floor = 0; let was = 0;
      runs.at(-1).lens = (one, u) => {
        const [rx, ry, z0] = rest(one, u); const near_ = tall.matches ? ease((u - 0.1) / 0.18) * (1 - ease((u - 0.58) / 0.2)) : ease((u - 0.03) / 0.15) /* on a wide screen the camera stays with the list to the end, and the next passage goes on from there into its glass */; const c = film.head?.c; const k = c && film.on && film.drawn >= 0 ? near_ : 0; if (k !== was) act.style.setProperty('--near', k.toFixed(3)); const lies = c && film.on && film.drawn >= 0 ? over_(film.drawn) : 0; if (!k && !lies) { pane.classList.remove('is-on'); was = 0; return [rx, ry, z0]; }
        if (!was) { const say = act.querySelector('.act__say'); floor = say.offsetTop + say.offsetHeight; } was = k; const { x, y, w, h } = one.frame; const n = Math.min(c.length - 1, Math.floor(film.drawn)); const f = film.drawn - n; const g = spot(one, c[n].map((v, i) => v + (c[Math.min(c.length - 1, n + 1)][i] - v) * f));
        const wide = tall.matches ? Math.min(w * 0.92, 460) : Math.min(w * 0.3, 430); const z1 = Math.max(z0, wide / Math.hypot(g[2] - g[0], g[3] - g[1])); const z = z0 * (z1 / z0) ** k; const at = [(g[0] + g[2]) / 2, (g[1] + g[3]) / 2]; const to = tall.matches ? [x + w / 2, floor + 10] : [x + w * 0.35, y + h * 0.09];
        const go = at.map((v, i) => { const r = [rx, ry][i]; const from = v * z0 + r * (1 - z0); return (from + (to[i] - from) * k - v * z) / (1 - z); });
        const clear = Math.max(lies, clamp((z / z0 - 1.12) / 0.3)); pane.classList.toggle('is-on', clear > 0); pane.style.opacity = clear.toFixed(3); const matrix = onto(402, 874, g.map((v, i) => v - (i % 2 ? y : x))); const on = FROM.filter((v) => film.drawn >= v - 3).length - 1; const m = on ? clamp((film.drawn - FROM[on] + 3) / 6) : 1; const edge = ((1 - m) * 1.04 - 0.02) * 100;
        /* the next list comes up over the last behind one clean edge, at the very height where the film has it */ sheets.forEach((img, i) => { const next = i === on % N_; const last = m < 1 && i === (on - 1) % N_; img.style.transform = matrix; img.classList.toggle('is-on', next || last); img.style.zIndex = next ? 1 : 0; img.style.clipPath = next && m < 1 ? 'inset(' + clamp(edge / 100).toFixed(4) * 100 + '% 0 0 0)' : ''; });
        return k ? [go[0], go[1], z] : [rx, ry, z0];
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
    const box = root.closest('.beside-run'); let held = false; let quiet = false;
    // where the picture and its words have one screen, they keep their place for as long as the crown is turned; on a smaller screen it all goes by as it passes
    const keep = () => { if (!box) return true; box.classList.remove('is-held'); held = false; if (!live() || thin()) return true; box.classList.add('is-held'); const high = root.offsetHeight; held = high <= innerHeight + 1; box.classList.toggle('is-held', held); box.sunk = 0; if (held) box.style.setProperty('--stand', high + 'px'); return true; };
    const one = run(root, { film, watch: box || root, hold: keep, pass: tall.matches ? [0.95, 0.55] : [0.86, 0.66], way: box && ((page, vh, me, eye) => { if (!held) return null; const r = box.getBoundingClientRect(); const top = r.top + page - (vh - root.offsetHeight) / 2; const end = r.bottom + page - (box.sunk || 0) - (vh + root.offsetHeight) / 2; if (box.sunk) { /* the camera goes on from here down to the siddur: the Watch has come to its last picture, and its words are gone, before it sets out */ const hush = eye > end - vh * 0.1; if (hush !== quiet) { quiet = hush; root.classList.toggle('is-hush', quiet); } const from_ = end - vh * 0.14; if (eye >= from_) return [0, 1, 0.97 + 0.03 * clamp((eye - from_) / (vh * 0.12))]; if (eye >= top) return [0, 1, 0.36 + 0.61 * tight((eye - top) / (from_ - top), [0, 1, 2].map((i) => [0.3, 0.92].map((v) => (0.04 + (0.52 * (i + v)) / 3) / 0.61)), from_ - top, [0.8, 1, 1, 0.8])]; } return [0, 1, eye < top ? 0.36 * clamp((eye - top + vh * 0.8) / (vh * 0.8)) : eye < end ? 0.36 + 0.61 * tight((eye - top) / (end - top), [0, 1, 2].map((i) => [0.3, 0.92].map((v) => (0.04 + (0.52 * (i + v)) / 3) / 0.61)), end - top, [0.8, 1, 1, 0.8]) : 0.97 + 0.03 * clamp((eye - end) / (vh * 0.5))]; }) });
    if (box) box.one = one; let turned = 0; let has = null; // and it comes to rest on one of its screens, not between two
    one.also = (p, _, dt, rests) => {
      const c = film.head?.c; const shade = Boolean(film.on && film.drawn < 13); if (shade !== dim) { dim = shade; root.classList.toggle('is-dim', dim); } const at = clamp((p - 0.4) / 0.52) * 3; const i = Math.min(2, Math.floor(at)); const share = through(at - i, 0.3, 0.92, turned - i, rests); turned = i + share; const aim = i + ease((share - 0.3) / 0.62); const go = (has = has === null || Math.abs(aim - has) > 1.2 ? aim : has + Math.sign(aim - has) * Math.min(Math.abs(aim - has), dt / 420)); one.busy = go !== aim; const on = Boolean(c && film.on && film.drawn > film.head.n * 0.3 && go > 0);
      const said = film.drawn > (film.head?.n || 0) * 0.25 ? Math.round(go) : -1; if (said !== lit) { lit = said; words_.forEach((e, n) => e.classList.toggle('is-on', n === said)); }
      glass.classList.toggle('is-on', on); if (!on) return; const w = film.canvas.clientWidth; const h = film.canvas.clientHeight; const z = Math.max(w / film.head.w, h / film.head.h); const wide = film.head.w * z; const high = film.head.h * z; const [px, py] = getComputedStyle(film.canvas).objectPosition.split(' ').map((v) => parseFloat(v) / 100);
      glass.style.transform = onto(396, 484, c[Math.min(c.length - 1, Math.floor(film.drawn))].map((a, n) => { const v = a + (c[Math.min(c.length - 1, Math.floor(film.drawn) + 1)][n] - a) * (film.drawn % 1); return n % 2 ? (h - high) * py + v * high : (w - wide) * px + v * wide; })); strip.style.transform = 'translateY(' + (-go * 25).toFixed(3) + '%)';
    };
  })();
  // ---- Real pages under the glass of a phone that a film shows: they lie on the corners of the very picture on screen, and come up one after the other. In the pictures themselves the same page is on the phone, so nothing changes when they take over.
  const ROWS = [[238.0, 238.0, 188.0, 435.5, 532.0], [434.6, 547.2, 188.0, 746.0, 841.2], [631.2, 857.6, 189.2, 0, 0], [829.2, 1169.4, 188.0, 0, 0]]; const TOOLS = 1009.0; /* where the app's own row of buttons begins: the text goes under it */
  function leaves(film, names, turns, from = turns[0][0] - 0.16) {
    const W = 520; const H = 1130; const glass = document.createElement('div'); glass.className = 'crown crown--phone'; glass.setAttribute('aria-hidden', 'true'); glass.innerHTML = '<div>' + names.map((k) => '<img alt="" width="' + W + '" height="' + H + '" data-src="assets/app/leaf-' + k + '.webp" />').join('') + '</div><img class="crown__bar" alt="" />'; film.canvas.after(glass); const bar = glass.lastElementChild; const strip = glass.firstElementChild; const sheets = [...strip.children];
    // English line by line: the Hebrew stands alone, and under each of its lines the English is written, while the lines below make room, as the app sets the same page in either way. ROWS: for every line where its Hebrew stands alone, where it stands with English, how high it is, and the English under it
    const last = sheets.findIndex((e) => e.dataset.src.includes('leaf-shalom')); let only = null; let write = null; let wrote = -1; const english = (v) => {
      if (last < 0 || !only?.naturalWidth || !sheets[last].naturalWidth) return; if (!write) { write = document.createElement('canvas'); write.width = W; write.height = H; write.className = 'crown__write'; write.style.top = (last * 100) / sheets.length + '%'; strip.append(write); } if (Math.abs(v - wrote) < 0.0008) return; wrote = v; write.style.visibility = v >= 1 ? 'hidden' : ''; if (v >= 1) return;
      const g = write.getContext('2d'); const both = sheets[last]; const go = v * ROWS.length; g.drawImage(only, 0, 0, W, H);
      // first the app's own button for English lights up, then the lines come
      const lit = W * ease(clamp(go / 0.45)); if (lit > 0) { const r = both.naturalWidth / W; g.drawImage(both, 0, TOOLS * r, lit * r, (H - TOOLS) * r, 0, TOOLS, lit, H - TOOLS); }
      const top = ROWS[0][0]; g.save(); g.beginPath(); g.rect(0, top, W, TOOLS - top); g.clip(); { const r = both.naturalWidth / W; g.drawImage(both, 4 * r, 0, 1, both.naturalHeight, 0, 0, W, H); } /* the paper as the page itself has it, from its margin */ g.globalCompositeOperation = 'darken'; let down = 0; const put = (img, y, w, high, to) => { const r = img.naturalWidth / W; if (w > 0 && high > 0) g.drawImage(img, 0, y * r, w * r, high * r, 0, to, w, high); };
      ROWS.forEach(([a, b, high, e0, e1], i) => { put(only, a, W, high, a + down); const e = clamp(go - 0.5 - i); if (!ROWS[i + 1]) return; const more = ROWS[i + 1][1] - ROWS[i + 1][0] - (b - a); if (e1) for (let l = 0, one = (e1 - e0) / 3; l < 3; l++) put(both, e0 + l * one, W * clamp(((e - 0.25) / 0.75) * 3 - l), one, a + down + (e0 - b) + l * one); /* three lines, one after the other */ down += more * ease(e / 0.4); }); g.restore();
    };
    let first = 0; let close = false; const me = { english, extra: 0, near: 0, first: (k) => { first = k; }, fetch: () => { sheets.forEach((img) => { img.src ||= img.dataset.src; }); if (last >= 0 && !only) { only = new Image(); only.src = 'assets/app/leaf-shalom-he.webp'; } },
      lay: () => {
        const c = film.head?.c; const at = film.drawn; const u = c ? film.when(Math.max(0, at)) : 0; const go = (u > turns[0][0] ? 1 : first) + turns.reduce((sum, [a, b]) => sum + ease((u - a) / (b - a)), 0); /* the first page comes to the phone when its volume goes back to the shelf */ const all_ = go + me.extra; const i = Math.floor(all_); const on = Boolean(c && film.on && at >= 0 && u > from && sheets[i]?.naturalWidth && sheets[Math.ceil(all_)]?.naturalWidth);
        glass.classList.toggle('is-on', on); if (!on || !me.near) { if (close) { close = false; film.canvas.style.transform = film.canvas.style.transformOrigin = ''; } if (!on) return; } const w = film.canvas.parentElement.clientWidth; const h = film.canvas.clientHeight; const z = Math.max(w / film.head.w, h / film.head.h); const wide = film.head.w * z; const high = film.head.h * z; const [px, py] = getComputedStyle(film.canvas).objectPosition.split(' ').map((v) => parseFloat(v) / 100);
        const f = Math.min(c.length - 2, Math.floor(at)); const t = at - f; const q = c[f].map((v, k) => { const m = v + (c[f + 1][k] - v) * t; return k % 2 ? film.canvas.offsetTop + (h - high) * py + m * high : (w - wide) * px + m * wide; });
        if (me.near > 0) { // where there is English to read, the camera goes to the phone until it can be read
          const see = film.canvas.parentElement; const X = see.clientWidth; const Y = see.clientHeight; const mid = [0, 1].map((n) => (q[n] + q[n + 2] + q[n + 4] + q[n + 6]) / 4); const tall_ = (q[5] + q[7] - q[1] - q[3]) / 2; const z = Math.max(1, (tall.matches ? (Y - BAR) * 0.92 : Y * 0.85) / tall_) ** me.near; const to = tall.matches ? [X * 0.5, (Y + BAR) / 2] : [X * 0.785, Y * 0.525]; const at_ = mid.map((v, n) => v + (to[n] - v) * me.near); /* and never so far to one side that the picture ends within the screen */ at_[0] = Math.min(mid[0] * z, Math.max(X - (w - mid[0]) * z, at_[0]));
          q.forEach((v, k) => { q[k] = at_[k % 2] + (v - mid[k % 2]) * z; }); close = true; film.canvas.style.transformOrigin = '0 0'; const off = (w - film.canvas.offsetWidth) * px; /* the canvas may be wider than the window */ film.canvas.style.transform = 'translate(' + (at_[0] - off - (mid[0] - off) * z).toFixed(2) + 'px,' + (at_[1] - film.canvas.offsetTop - (mid[1] - film.canvas.offsetTop) * z).toFixed(2) + 'px) scale(' + z.toFixed(5) + ')'; }
        glass.style.transform = onto(W, H, q); strip.style.transform = 'translateY(' + (-all_ * 100 / sheets.length).toFixed(3) + '%)'; const top = sheets[Math.round(all_)].src; if (bar.src !== top) bar.src = top; /* the pages go by under one clock, as on any phone */
      } }; return me;
  }
  // ---- The visitor's own day. The night goes over the wall as the scroll goes on: before it stands the letter of the day that is over, and behind it, in the light, today's.
  (function today() {
    const root = document.querySelector('[data-today]'); if (!root) return; const day = root.querySelector('.day'); const [was, now] = ['was', 'now'].map((k) => day.querySelector('[data-day="' + k + '"]'));
    const one = run(root, { hold: () => true, pass: tall.matches ? [0.98, 0.82] : [0.8, 1.06] }); /* wherever a swipe ends here, the night has gone by and today's letters stand in the light */
    // the words about the Kosel have gone before the date comes up under them: they are two things, and never read as one
    const kosel = document.querySelector('.act--compass .act__say'); if (kosel) new IntersectionObserver(([e]) => kosel.classList.toggle('is-past', e.isIntersecting || e.boundingClientRect.top < 0), { rootMargin: '0px 0px -10% 0px' }).observe(root.querySelector('h2'));
    let at = 0; let turning = 0; const pose = (p) => {
      const x = 1.12 - 1.7 * clamp((p - 0.12) / 0.88); day.style.setProperty('--x', x.toFixed(4)); // where the middle of the night stands, in parts of the wall
      const cut_ = clamp((x - 0.525) / 0.4167); was.style.opacity = turning ? 1 : 0; /* no other day's letters beside today's date: as the page comes by, the night leaves today's on a bare wall */ was.style.clipPath = 'inset(0 ' + ((1 - cut_) * 100).toFixed(2) + '% 0 0)'; now.style.clipPath = 'inset(0 0 0 ' + (cut_ * 100).toFixed(2) + '%)';
    };
    one.also = (p) => { at = p; if (!turning) pose(p); day.style.transform = 'scale(' + (1.09 - 0.09 * ease(p)).toFixed(4) + ')'; };
    // another day has been chosen: the night goes over the wall once more, and the letters of that day stand behind it
    root.addEventListener('turn', () => { lay(); if (!live()) { turning = 0; pose(1); return; } const mine = (turning = performance.now()); pose(0); now.decode().catch(() => 0).then(() => { const from = performance.now(); const step = (t) => { if (turning !== mine) return; const k = clamp((t - from) / 1300); pose(k * Math.max(at, 0.9)); if (k < 1) requestAnimationFrame(step); else turning = 0; }; requestAnimationFrame(step); }); });
  })();
  // ---- The Prayer Compass. The scroll turns the visitor, and the stones go round them; when the Wall stands ahead the light comes to rest in its cup and the glass goes gold.
  (function compass() { const root = document.querySelector('[data-compass]'); if (!root) return; const facing = cues(all(root, '[data-facing] b'), [[0, 0.52], [0.525, 0.615], [0.635, 1]]); /* the last is there when the gold has gone over the ring, and not before */ const film = roll(root.querySelector('.reel'), 'compass');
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

  // ---- Along the shelf: the siddur comes down, opens and its leaves turn; the camera goes along the table to the machzor that lies open beside it; the machzor closes and goes back to its place, and one after the other the seforim step forward while their lines stand beside them.
  (function shelf() {
    const root = document.querySelector('[data-shelf]'); if (!root) return;
    const items = all(root, '.shelf-run__more li'); const stage = root.querySelector('.shelf-run__stage'); const see = root.querySelector('.act__see'); const more = root.querySelector('.shelf-run__more'); const list = root.querySelector('.shelf-run__list'); const lines = root.querySelector('.shelf-run__lines'); const TURN = [0.365, 0.5, 0.64, 0.775, 0.95]; let spot_ = -1;
    const mark = (k) => { if (k === spot_) return; spot_ = k; items.forEach((e, i) => e.classList.toggle('is-on', i === k)); };
    const along = (P, y) => { let i = 1; while (i < P.length - 1 && y > P[i][0]) i += 1; const [a, u] = P[i - 1]; const [b, v] = P[i]; return u + (v - u) * clamp((y - a) / (b - a || 1)); };
    // a screen too low for the shelf and the lines together: the lines go by under the shelf, and each volume steps forward at its own
    const hand = (y, vh, eye) => { const s = stage.getBoundingClientRect(); const high = see.offsetHeight; if (getComputedStyle(stage).position !== 'sticky') { mark(-1); return null; }
      const line = high + (vh - high) * 0.26; const at = items.map((e) => e.getBoundingClientRect().top + y - line); const box = root.querySelector('.shelf-run__hold').getBoundingClientRect(); const go = Math.max(box.top, free.getBoundingClientRect().bottom) + y; /* the shelf as it comes up, before it holds */ mark(at.filter((x) => eye >= x - 26).length - 1);
      return along([[go - vh * 0.9, P(91)], [Math.min(go, at[0] - 60), P(98)], ...at.map((v, i) => [v, TURN[i]]), [Math.max(box.bottom + y - high, at[at.length - 1] + 60), 1]], eye); };
    const LEAF = [[0.4125, 0.4725], [0.55, 0.61], [0.6875, 0.7475], [0.85, 0.93]]; const film = roll(see, 'shelf'); const pages = leaves(film, ['home', 'kol', 'selichos', 'kinnos', 'daf', 'shalom'], LEAF); near(root, '1400px', pages.fetch);
    const here = (e, yes) => e.classList.toggle('is-away', !yes);
    const free = root.querySelector('.shelf-run__free'); const said = free.firstElementChild; const words_ = all(free, '[data-leaf]'); let leaf_ = -3; const read = (k) => { if (k === leaf_) return; leaf_ = k; words_.forEach((e, i) => e.classList.toggle('is-on', i === k)); };
    // the way along the shelf, in parts. Up to IN the siddur comes into view; from there to OUT it is taken down, read and put back; by HEAD the camera has come to the other seforim, and then there is a part of the same length for every line
    const IN = 0.1; const OUT = 0.5; const HEAD = 0.62; const PART = 0.0618; 
    // The film between its pictures 10 and 40, in its own units (siddur3d/film.py): up to 31 the siddur comes down, lies on the table and opens; three of its leaves go over, 12 each; from 67 to 91 the camera goes along the table to the open machzor; by 131 that has closed and stands at its place
    const P = (i) => (10 + (30 * i) / 131) / 110; const LAST = 3; const SPREAD = (k) => P(31 + 12 * k); const LIE = [0.5, 0.6, 0.7, 0.8, 1]; /* it rests open at Shacharis and at the Haggadah; Tehillim and the megillos go by under one movement of the hand */ const at_ = (v) => IN + (OUT - IN) * v;
    const WAY = [[0, 0], [IN, P(0)], [at_(LIE[0] - 0.02), P(31)], [at_(LIE[0] + 0.03), SPREAD(0)], [at_(LIE[LAST] - 0.03), SPREAD(LAST)], [OUT, SPREAD(LAST)], [HEAD, P(91)], [HEAD + PART * 0.35, P(92)], [HEAD + PART * 1.75, P(131)], [HEAD + PART * 2.6, 0.5], [HEAD + PART * 3.4, 70 / 110], [HEAD + PART * 4.2, 85 / 110], [HEAD + PART * 4.9, 0.95], [1, 1]];
    // what goes through by itself, in the same parts: each leaf of the siddur, and each new page on the phone. All of it on a short stretch of the page
    const BOOK = [[LIE[0] + 0.03, LIE[LAST] - 0.03]]; const LINES = [[2.05, 2.43], [2.89, 3.25], [3.7, 4.06], [4.5, 4.83]].map((g) => g.map((n) => (n - 0.05) / 6.05));
    // the picture says for itself which sefer lies open
    const told = document.createElement('p'); told.className = 'leafmark'; told.setAttribute('aria-hidden', 'true'); told.innerHTML = ['The Shema, in Shacharis', 'Tehillim', 'Megillas Esther', 'The Pesach Haggadah', 'Kol Nidrei, in the machzor'].map((n) => '<b>' + n + '</b>').join(''); see.append(told); const names_ = [...told.children]; let name_ = -1; const tell_ = (k) => { if (k === name_) return; name_ = k; names_.forEach((e, i) => e.classList.toggle('is-on', i === k)); };
    let early = 0; /* both lists hold their places longer than their own stretch, by as much as the picture may be behind the page: neither slides out from beside its picture */ let taken = false; const fits = () => { early = Math.round(innerHeight * 1.6); root.style.setProperty('--early', early + 'px'); // the volumes are taken down where the shelf and the words have a screen between them
      root.classList.remove('is-taken'); root.style.removeProperty('--lines'); taken = !thin(); if (taken && tall.matches) { taken = getComputedStyle(stage).position === 'sticky'; if (taken) { root.classList.add('is-taken'); const high = Math.max(lines.firstElementChild.offsetHeight, said.offsetHeight); taken = innerHeight - high >= 236; root.style.setProperty('--lines', high + 'px'); } } root.classList.toggle('is-taken', taken); if (!taken) { here(free, true); here(more, true); tell_(-1); } return true; };
    const one = run(stage, { watch: root, film, hold: fits, pass: [0.66, 0.36],
      way: (y, vh, one, eye) => { const r = root.getBoundingClientRect(); one.top = r.top + y; one.high = r.height;
        if (taken) { const f = free.getBoundingClientRect(); const l = (tall.matches ? lines : more).getBoundingClientRect(); const pin = tall.matches ? see.offsetHeight : 0; const from = f.top + y - pin; const to = f.bottom + y - early - (tall.matches ? vh * 0.98 : said.offsetHeight); /* it is back on the shelf when its words go */ const top = l.top + y + early - pin; const end = l.bottom + y - (tall.matches ? vh : list.offsetHeight); if (eye > from && eye < to) return [0, 1, IN + (OUT - IN) * tight((eye - from) / (to - from), BOOK, to - from, [2, 1])]; if (eye > top && eye < end) return [0, 1, HEAD + PART * (0.05 + 6.05 * tight((eye - top) / (end - top), LINES, end - top, [1.9, 1.1, 1.1, 1.1, 2.4]))]; if (root.sunk && eye <= from) return [0, 1, IN]; return [0, 1, along([[from - vh * 0.8, 0], [from, IN], [to, OUT], [Math.max(to + 1, top - vh * (tall.matches ? 0.04 : 0.2)), HEAD], [Math.max(to + 2, top), HEAD + PART * 0.05], [end, HEAD + PART * 6.1], [end + vh * 0.5, 1]], eye)]; }
        if (tall.matches) { const u = hand(y, vh, eye); return u === null ? null : [0, 1, u]; }
        const m = more.getBoundingClientRect(); const top = m.top + y; const stays = Math.max(0, m.height - list.offsetHeight); const u = along([[top - vh * 0.5, P(91)], [top - vh * 0.06, TURN[0] - 0.02], [top + stays + vh * 0.02, 0.9], [top + stays + vh * 0.5, 1]], eye); mark(u < TURN[0] - 0.05 ? -1 : TURN.filter((t) => u >= t - 0.06).length - 1); return [0, 1, u]; } });
    // nobody comes to rest with half of one page and half of the next on the phone
    const GAPS = [[P(68), P(91)], ...LEAF, [SPREAD(0), SPREAD(LAST)]]; const still = (v, rests) => { const g = GAPS.find(([a, b]) => v > a && v < b); return g ? through(v, g[0], g[1], film.head ? film.when(film.x) : v, rests) : v; };
    let far_ = 0; film.whole_ = (w, rests) => ((far_ = w), still(taken ? along(WAY, w) : w, rests));
    root.one = one; root.first_ = P(0); root.is = () => taken;
    // On an upright phone the window is narrower than the picture. The open siddur is seen whole all the same: the camera stands back while it lies there, and comes near again for the shelf. (The picture is then only as high as it is; above and below it goes over into the dark.)
    // The canvas always has the picture's whole width there (film.css), so that nothing but a transform ever changes and the page never shifts.
    let back_ = 1; let wide = 0; let room = 0; let sat = ''; const canvas = film.canvas; const stand = (i) => { let z = 1; if (canvas.offsetHeight && sat !== innerWidth + ' ' + innerHeight) { sat = innerWidth + ' ' + innerHeight; room = see.clientWidth; wide = canvas.offsetWidth; back_ = -1; } const least = wide ? room / wide : 1; if (taken && tall.matches && film.on && least < 0.997) z = 1 - (1 - least) * ease((i - 21) / 9) * (1 - ease((i - 104) / 20)); if (Math.abs(z - back_) < 0.0004) return; back_ = z; const s = canvas.style;
      if (z > 0.9995) { back_ = 1; ['transform', 'webkitMaskImage', 'maskImage'].forEach((k) => (s[k] = '')); return; } s.transform = `scale(${z.toFixed(5)})`; const edge = ((z - least) / (1 - least)).toFixed(3); s.webkitMaskImage = s.maskImage = `linear-gradient(rgb(0 0 0 / ${edge}), #000 12%, #000 88%, rgb(0 0 0 / ${edge}))`; };
    one.also = (w, _, dt, rests) => {
      if (!taken) { stand(0); pages.english(clamp((w - 0.945) / 0.05)); pages.near = 0; pages.first(1); pages.lay(); return; }
      { const n = (w - HEAD) / PART; pages.english(clamp((n - 4.9) / 1.0)); pages.near = ease((n - 3.3) / 0.75); pages.first(1); pages.lay(); }
      const n = (w - HEAD) / PART; const u = film.head ? film.when(film.drawn) : 0; const over = (far_ - OUT) / (HEAD - OUT); const i_ = (u * 110 - 10) * 131 / 30; /* where the picture is, not the hand: the word that is lit is the page that is seen */
      stand(i_); const open_ = u && i_ > 22 && i_ < 72 ? Math.min(LAST, Math.max(0, Math.round((i_ - 31) / 12))) : -1; read(open_); tell_(film.on ? (open_ >= 0 ? open_ : i_ > 82 && i_ < 99 ? 4 : -1) : -1);
      here(free, (film.on ? over < 0.97 && i_ < 77 : over < 0.45) && !root.wait); here(more, film.on ? over > 0.03 && i_ > 86 : over > 0.55); /* what is free stands beside the siddur and what is Premium beside the machzor, in either direction and behind any hand: the one has gone before the other comes */ mark((film.on ? i_ < 86 : over < 0.55) ? -1 : [0.4425, 0.58, 0.7175, 0.89].filter((t) => u >= t).length);
    };
  })();
  // ---- From the Watch down to the siddur. The stone the Watch stands on is the sill over the table of the seforim: the camera draws back from it, sinks past its edge, and comes to the books in the light of the same window. The film begins on the last picture of the Watch and ends on the first one of the siddur,
  // so it lies over both of them while it runs (sink3d); under it the Watch keeps its place at the one end and the shelf at the other, for longer than any hand can be ahead of the picture.
  (function sink() {
    const box = document.getElementById('watch'); const shelf = document.querySelector('[data-shelf]'); if (!box?.one || !shelf?.one || box.nextElementSibling !== shelf) return;
    const over = document.createElement('div'); over.className = 'sink'; over.setAttribute('aria-hidden', 'true'); over.innerHTML = '<div class="act__see"></div><i></i><i></i>'; document.querySelector('main').append(over); const see = over.firstElementChild; const [first, last] = over.querySelectorAll('i');
    const film = roll(see, 'sink'); const canvas = film.canvas; canvas.by = box; film.room = () => {}; const html = document.documentElement; let sunk = false; let lag = 0; let wide = 0; let A = null; let B = null; let q = 0; let held = 0; let state = ''; let stood = '';
    const fits = () => { if (wide !== innerWidth) { wide = innerWidth; lag = Math.round(innerHeight * 1.75); } sunk = live() && !thin() && box.classList.contains('is-held') && shelf.is(); html.classList.toggle('is-sunk', sunk); html.style.setProperty('--sunk', lag + 'px'); box.sunk = shelf.sunk = sunk ? lag : 0; shelf.wait = false; stood = ''; A = null; if (!sunk) { set('off'); box.querySelector('.beside').classList.remove('is-hush'); } return true; };
    const set = (now) => { if (now === state) return; state = now; html.classList.toggle('is-sinking', now === 'on'); html.classList.toggle('is-sunken', now === 'after' || now === 'late'); shelf.wait = sunk && now !== 'after'; };
    // where the whole picture of each neighbour stands in the window while it keeps its place
    const whole = (r, ratio, place) => { const [px, py] = place.split(' ').map((v) => parseFloat(v) / 100); const h = Math.max(r.h, r.w / ratio); const w = h * ratio; return [r.x + (r.w - w) * px, r.y + (r.h - h) * py, w, h]; };
    const inside = (one, top) => { const c = one.film.canvas; const was = c.style.transform; c.style.transform = ''; const s = one.see.getBoundingClientRect(); const r = c.getBoundingClientRect(); c.style.transform = was; return { see: [s.left, top, s.width, s.height], r: { x: r.left, y: top + r.top - s.top, w: r.width, h: r.height }, place: getComputedStyle(c).objectPosition }; };
    const measure = () => { const ratio = tall.matches ? 1.08 : 16 / 9; const beside = box.querySelector('.beside'); const a = inside(box.one, (innerHeight - beside.offsetHeight) / 2 + box.one.see.getBoundingClientRect().top - beside.getBoundingClientRect().top); A = whole(a.r, ratio, a.place);
      const t = shelf.one.see; const own = getComputedStyle(t); const b = inside(shelf.one, own.position === 'sticky' ? parseFloat(own.top) || 0 : t.getBoundingClientRect().top - t.closest('.shelf-run__stage').getBoundingClientRect().top); B = whole(b.r, ratio, b.place);
      first.style.setProperty('--top', a.see[1].toFixed(1) + 'px'); first.style.setProperty('--high', a.see[3].toFixed(1) + 'px'); const [x, y, w, h] = b.see; last.style.cssText = `left:${x}px;top:${y}px;width:${w}px;height:${h}px;background:${getComputedStyle(t, '::after').backgroundImage}`; };
    const place = (u) => { const head = film.head; const at = film.drawn; const i = Math.min(head.n - 2, Math.floor(at)); const f = at - i; const y = head.base[i] + (head.base[i + 1] - head.base[i]) * f; const y0 = head.base[0]; const y1 = head.base[head.n - 1]; const e = y0 === y1 ? ease(u) : (y0 - y) / (y0 - y1); const [X, Y, W] = A.map((v, k) => v + (B[k] - v) * e); const s = W / head.of; const big = Math.max(A[2], B[2]); const w = big.toFixed(2) + 'px'; if (canvas.style.width !== w) { canvas.style.width = w; canvas.style.height = (big * head.h / head.w).toFixed(2) + 'px'; }
      canvas.style.transform = `translate3d(${X.toFixed(2)}px,${(Y - y * s).toFixed(2)}px,0) scale(${(W / big).toFixed(5)})`; const low = B[1] + (head.tall - y1) * (B[2] / head.of) < innerHeight - 1; const high = B[1] - y1 * (B[2] / head.of) > 1; const m = (12 * ease((u - 0.3) / 0.5)).toFixed(2); canvas.style.maskImage = canvas.style.webkitMaskImage = (low || high) && m > 0 ? `linear-gradient(${high ? 'transparent' : '#000'}, #000 ${m}%, #000 ${100 - m}%, ${low ? 'transparent' : '#000'})` : ''; };
    const ends = (page) => { const from = box.getBoundingClientRect().bottom + page - lag - (innerHeight + box.firstElementChild.offsetHeight) / 2; return [from, shelf.getBoundingClientRect().top + page + lag]; };
    film.home = () => (film.goal < 0.5 ? 0 : 1); film.lost = () => { canvas.classList.remove('is-on'); };
    let then = 0; const one = run(over, { film, watch: box, hold: fits, way: (page, vh, me, eye) => {
      if (!sunk) { me.top = -1e7; me.high = 1; return [0, 1, 0]; } const [from, to] = ends(page); me.top = from; me.high = to - from + vh; q = clamp((eye - from) / (to - from)); const now = performance.now(); const dt = Math.min(100, now - then); then = now;
      // it sets out from either end when the picture there is the one it begins with, and waits for that no longer than a moment
      const w = box.one; const s = shelf.one; const still = state === 'before' || state === 'after'; const ready = state === 'before' ? !w.film.on || (w.film.drawn > w.film.last() - 0.4 && !w.busy) : !s.film.on || Math.abs(s.film.when(s.film.drawn) - shelf.first_) < 0.004;
      if (still && q > 0 && q < 1 && !ready && held < 450) { held += dt; me.waits = true; return [0, 1, state === 'before' ? 0 : 1]; } me.waits = false; if (q <= 0 || q >= 1 || !still) held = 0;
      me.far = page < from - vh || page > to + vh * 1.45 ? (page < from ? -1 : 1) : 0; return [0, 1, q]; } });
    one.also = () => {
      if (!sunk) return; const shows = film.on && film.head ? film.when(film.drawn) : -1; const p = one.goal; const now = p <= 0 && shows < 0.004 || one.far < 0 ? 'before' : p >= 1 && (shows < 0 || shows > 0.996) || one.far > 0 ? 'after' : 'on';
      if (now !== 'on') { if (state !== now) { set(now); over.classList.remove('is-on'); stood = ''; } return; }
      if (!A) measure(); const key = film.drawn + ' ' + p.toFixed(4) + film.on; over.classList.add('is-on'); if (key === stood) return; stood = key;
      if (shows < 0) { /* without its film the light goes, and comes again over the books */ set(p < 0.5 ? 'on' : 'late'); over.style.opacity = (p < 0.5 ? ease(p / 0.42) : 1 - ease((p - 0.58) / 0.42)).toFixed(3); first.style.opacity = last.style.opacity = 0; return; }
      set('on'); over.style.opacity = 1; place(shows); first.style.opacity = (1 - ease(shows / 0.13)).toFixed(3); last.style.opacity = ease((shows - 0.7) / 0.3).toFixed(3);
    };
    // whoever goes through the page by keyboard is brought to the one of the two that has what they come to
    document.addEventListener('focusin', (event) => { if (!sunk) return; const [from, to] = ends(scrollY); if (box.contains(event.target) && scrollY > from) scrollTo({ top: from - innerHeight * 0.16, behavior: 'instant' }); else if (shelf.contains(event.target) && scrollY < to && scrollY > from - innerHeight) scrollTo({ top: to + 4, behavior: 'instant' }); });
    addEventListener('resize', () => { A = null; stood = ''; });
  })();
  // ---- The evening. A yahrzeit candle burns on the table; the camera goes from its flame to the phone beside it, where the day is marked in the calendar, and then to the names of those who are ill.
  (function evening() {
    const root = document.querySelector('[data-evening]'); if (!root) return; const film = roll(root.querySelector('.reel'), 'evening'); const pages = leaves(film, ['eve-yahrzeit', 'eve-cholim'], [[2, 3]], 0.3); near(root, '1400px', pages.fetch);
    const items = all(root, '[data-eve] > li'); let at = 0; let lit = -1; const mark = (k) => { if (k !== lit) { lit = k; items.forEach((e, i) => e.classList.toggle('is-on', i === k)); } }; mark(0);
    const one = run(root, { film, from: 0.3, to: 0.08, pass: tall.matches ? [0.75, 0.2] : [0.6, 0.3] }); // the camera has come to the phone by 0.6 (the film's own places); then the calendar is read, the page turns, and the names are read, while the camera still goes nearer
    one.also = (p, _, dt, rests) => { at = through(p, 0.72, 0.84, at, rests); pages.extra = ease((at - 0.72) / 0.12); mark(pages.extra > 0.5 ? 1 : 0); pages.near = clamp((p - 0.45) / 0.55) * (tall.matches ? 0.7 : 1); pages.lay(); };
  })();
  window.DAVEN.roll.set = true; lay();
})();
