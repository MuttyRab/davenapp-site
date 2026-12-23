// Daven · davenapp.com: the homepage's scenes. Each is a real film, played once it has fully arrived; one control stops them all.
// The page is complete without this file, and nothing starts by itself when reduced motion is asked for.
(function film() {
  const { calm, near, onto, scale, EDGE } = window.DAVEN;
  const tall = matchMedia('(max-width: 40em), (max-aspect-ratio: 1/1)');
  const saver = Boolean(navigator.connection?.saveData);
  document.documentElement.classList.toggle('is-live', !calm.matches);
  const V = '89'; const films = [];

  // ---- One pause for everything that moves by itself.
  const store = { get: () => { try { return sessionStorage.getItem('still') === '1'; } catch { return false; } }, set: (v) => { try { sessionStorage.setItem('still', v ? '1' : '0'); } catch { /* private window */ } } };
  let paused = store.get();
  const idle = () => paused || calm.matches || document.hidden;
  const hushes = [...document.querySelectorAll('[data-hush]')];
  const show = () => { films.forEach((film) => { film.sync(); if (idle()) film.halted(); }); hushes.forEach((button) => {
    button.hidden = calm.matches;
    button.setAttribute('aria-pressed', String(paused));
    document.documentElement.classList.toggle('is-paused', paused);
  }); };
  hushes.forEach((button) => button.addEventListener('click', () => { paused = !paused; store.set(paused); show(); }));
  calm.addEventListener('change', () => { document.documentElement.classList.toggle('is-live', !calm.matches); show(); });
  show(); document.addEventListener('visibilitychange', () => films.forEach((film) => film.sync()));

  // ---- A film: one small video. It is fetched whole before it starts, so nothing can stop it half way.
  // Until then, and wherever it cannot play smoothly, the still picture stays.
  const link = navigator.connection;
  const slow = () => saver || /2g/.test(link?.effectiveType || '');
  const cut = () => (tall.matches ? 'port' : 'desk');
  let weak = false; // set when this device drops too many pictures to show a film well
  // the smaller file, but only where the device plays it on its own graphics chip
  const format = (async () => {
    if (!document.createElement('video').canPlayType('video/mp4; codecs="avc1.640028"')) return 'webm';
    try {
      const can = await navigator.mediaCapabilities.decodingInfo({ type: 'file', video: { contentType: 'video/webm; codecs="vp09.00.40.08"', width: 1600, height: 1200, bitrate: 1200000, framerate: 30 } });
      return can.supported && can.smooth && can.powerEfficient ? 'webm' : 'mp4';
    } catch { return 'mp4'; }
  })();
  let line = Promise.resolve(); // films arrive one after another, never all at once
  // One that stops arriving gives up its place, so it can never hold back the ones after it. Its still stays.
  const QUIET = 8000; const ENOUGH = 40000;
  async function bring(address, stop) {
    let timer = 0; const late = () => stop.abort(); const wait = () => { clearTimeout(timer); timer = setTimeout(late, QUIET); }; const whole = setTimeout(late, ENOUGH);
    try {
      wait(); const answer = await fetch(address, { signal: stop.signal }); if (!answer.ok) throw new Error('film');
      const parts = []; const reader = answer.body.getReader();
      for (;;) { const { done, value } = await reader.read(); if (done) break; parts.push(value); wait(); }
      return new Blob(parts, { type: answer.headers.get('content-type') || '' });
    } finally { clearTimeout(timer); clearTimeout(whole); }
  }
  function cine(box, name, { loop = false, after = null, under = false } = {}) {
    const video = document.createElement('video');
    video.muted = true; video.loop = loop; video.playsInline = true; video.preload = 'auto'; video.disableRemotePlayback = true; video.tabIndex = -1;
    ['muted', 'playsinline'].forEach((a) => video.setAttribute(a, '')); video.setAttribute('aria-hidden', 'true'); video.className = 'cine';
    if (after) after.after(video); else if (under) box.prepend(video); else box.append(video);
    const film = { video, ready: false, on: false, seen: false, want: false, held: null, refused: () => {}, halted: () => {}, get at() { return video.currentTime; } };
    let set = ''; let url = '';
    const shown = (run) => { if (video.requestVideoFrameCallback) video.requestVideoFrameCallback(run); else setTimeout(run, 120); };
    film.load = () => {
      if (slow() || weak || calm.matches) return Promise.reject(new Error('still'));
      const mine = cut(); if (set === mine) return film.held; set = mine; film.ready = false; film.stop?.abort(); const stop = film.stop = new AbortController();
      film.held = line.then(async () => {
        const kind = await format;
        if (set !== mine) throw new Error('turned');
        const blob = await bring('assets/film/' + name + '-' + mine + '.' + kind + '?v=' + V, stop); if (set !== mine) throw new Error('turned');
        if (url) URL.revokeObjectURL(url); url = URL.createObjectURL(blob);
        await new Promise((done, fail) => { video.addEventListener('canplaythrough', done, { once: true }); video.addEventListener('error', fail, { once: true }); setTimeout(fail, QUIET); video.src = url; video.load(); });
        film.ready = true;
      });
      line = film.held.catch(() => {}); return film.held;
    };
    // lay the film over the still once its picture is really on the screen
    film.show = () => { if (film.on) return; film.on = true; shown(() => { if (film.on) video.classList.add('is-on'); }); };
    film.hide = () => { film.on = false; video.classList.remove('is-on'); };
    film.sync = () => {
      const go = film.want && film.seen && film.ready && !idle() && !video.ended;
      if (go && video.paused) { film.show(); video.play().catch((why) => { if (why.name === 'AbortError') return; film.want = false; film.ready = false; film.hide(); film.refused(); }); } // a phone saving its battery may refuse
      else if (!go && !video.paused) video.pause();
    };
    film.play = () => { film.want = true; film.sync(); };
    new IntersectionObserver((entries) => { film.seen = entries[entries.length - 1].isIntersecting; film.sync(); }, { threshold: 0.12 }).observe(box);
    // a device that cannot keep up keeps the stills instead
    let from = 0;
    video.addEventListener('playing', () => { from = performance.now(); });
    video.addEventListener('timeupdate', () => {
      const q = video.getVideoPlaybackQuality?.(); if (!q || performance.now() - from < 2500 || q.totalVideoFrames < 50) return;
      if (q.droppedVideoFrames / q.totalVideoFrames > 0.4) weak = true;
    });
    films.push(film); return film;
  }
  // What the words and the lights do is read off the film's own clock.
  function follow(film, tell) {
    let on = 0; const step = () => { on = film.video.paused ? 0 : requestAnimationFrame(step); tell(film.at); };
    ['playing', 'seeked', 'pause', 'ended'].forEach((name) => film.video.addEventListener(name, () => { on ||= requestAnimationFrame(step); }));
  }
  const settled = (run) => { const go = () => setTimeout(run, 300); if (document.readyState === 'complete') go(); else addEventListener('load', go, { once: true }); };
  const away = (box) => { const r = box.getBoundingClientRect(); return r.top > innerHeight || r.bottom < 0; };
  const quiet = () => {}; // a film that does not come leaves its still, which is complete

  // ---- One Friday, from Shacharis until Daven rests. The light never stops moving, and the candles burn before Shabbos is on the screen.
  (function friday() {
    const root = document.querySelector('[data-friday]'); if (!root) return;
    const set = root.querySelector('.set'); const glass = set.querySelector('.glass');
    const screens = [...glass.querySelectorAll('img')]; const sheen = glass.querySelector('.sheen');
    const hours = [...root.querySelectorAll('[data-hour] span')];
    const SCREEN = [0, 4.1, 7.9, 11.5]; const HOUR = [0, 4.1, 7.9, 10.05, 11.5]; const LIT = [10.2, 10.9];
    let screen = -1;
    const sweep = glass.querySelector('.sweep');
    const place = () => {
      const w = set.clientWidth; const h = set.clientHeight; if (!w) return;
      const matrix = onto(402, 874, scale(glass.dataset[cut()].split(' ').map(Number), w, h));
      screens.forEach((img) => { img.style.transform = matrix + EDGE; }); sheen.style.transform = matrix; sweep.style.transform = matrix;
    };
    const turn = (n) => {
      if (n === screen) return; const on = n > screen && screen >= 0; screen = n;
      screens.forEach((img, i) => { if (i <= n + 1) img.src ||= img.dataset.src; img.classList.toggle('is-on', i <= n); });
      // a light crosses the glass, and the next screen stands where it has passed
      if (on) { const how = { duration: 760, easing: 'cubic-bezier(0.45, 0, 0.3, 1)' }; screens[n].animate([{ clipPath: 'inset(0 0 0 100%)' }, { clipPath: 'inset(0 0 0 -8%)' }], how); sweep.firstElementChild.animate([{ transform: 'translateX(372px)', opacity: 1 }, { transform: 'translateX(-62px)', opacity: 1 }], how); }
    };
    const tell = (n) => hours.forEach((one, i) => one.classList.toggle('is-on', i === n));
    new ResizeObserver(place).observe(set);
    place(); turn(0);
    // the screen on the phone waits for the room it stands in
    const still = set.querySelector('.set__still img'); const ready = () => still.decode().catch(() => {}).then(() => root.classList.add('is-ready'));
    if (still.complete) ready(); else still.addEventListener('load', ready, { once: true });
    const film = cine(set, 'friday', { after: set.querySelector('.set__still') });
    // On a very short screen only the tips of the candles show under the words, so it waits until there is a picture to see.
    const start = () => film.load().then(() => {
      const see = new IntersectionObserver((entries) => {
        const e = entries[entries.length - 1]; if (e.intersectionRatio < 0.33 && e.intersectionRect.height < innerHeight * 0.6) return;
        see.disconnect(); film.play();
      }, { threshold: [0.1, 0.2, 0.33, 0.4, 0.5] }); see.observe(set);
    }).catch(quiet);
    settled(start);
    tall.addEventListener('change', () => { film.hide(); film.want = false; place(); turn(0); tell(0); delete root.dataset.lit; start(); });
    follow(film, (t) => {
      if (!film.want) return;
      root.dataset.lit = t > LIT[1] ? 2 : t > LIT[0] ? 1 : 0;
      turn(SCREEN.findLastIndex((from) => t >= from)); tell(HOUR.findLastIndex((from) => t >= from));
    });
  })();

  // ---- The day changes. One long table: the camera travels along it and the phone travels with the camera, so the year goes by behind it.
  (function days() {
    const root = document.querySelector('[data-days]'); if (!root) return;
    // one day: a wide look, the camera closes in, the day opens to its own prayer, then on along the table. The next day's screen comes in on the way.
    const takes = [...root.querySelectorAll('[data-take]')]; const DAY = 8.4; const OUT = 6.1; const IN = 7.5;
    const film = cine(root.querySelector('.table__in'), 'days', { loop: true, after: root.querySelector('.table picture') });
    let day = 0;
    const tell = (t) => { const now = t % DAY > OUT && t % DAY < IN ? -1 : Math.floor((t + DAY - IN) / DAY) % 3; if (now !== day) { day = now; takes.forEach((take, i) => take.classList.toggle('is-on', i === now)); } };
    follow(film, tell);
    const start = () => film.load().then(() => { film.video.currentTime = 0.64; film.play(); }).catch(quiet); // where the film and its still are the same picture
    near(root, '900px', () => settled(start));
    tall.addEventListener('change', () => { film.hide(); film.want = false; tell(0); start(); });
  })();

  // ---- Kedusha. A light crosses the cover, and where it has passed, the gold and the page on the phone carry the other opening. The nusach is named with it.
  (function gold() {
    const root = document.querySelector('[data-gold]'); if (!root) return;
    const film = cine(root.querySelector('[data-words]'), 'kedusha', { loop: true }); const names = [...root.querySelectorAll('[data-nusach] b')]; let on = 0;
    const HALF = 5.65; const TURN = 4.75; const tell = (t) => { const now = t >= TURN && t < TURN + HALF ? 1 : 0; if (now !== on) { on = now; names.forEach((one, i) => one.classList.toggle('is-on', i === now)); } };
    follow(film, tell);
    const start = () => film.load().then(() => film.play()).catch(quiet);
    near(root, '900px', () => settled(start));
    tall.addEventListener('change', () => { film.hide(); film.want = false; tell(0); start(); });
  })();

  // A film that is seen once: it waits on its first picture until enough of it is in view. If it comes too late, the finished picture stays.
  const once = (box, film, share, begin = () => { film.show(); film.video.currentTime = 0.001; }) => {
    if (!away(box)) return false;
    begin(); const see = new IntersectionObserver((entries) => { if (!entries.some((e) => e.isIntersecting)) return; see.disconnect(); film.play(); }, { threshold: share }); see.observe(box); return true;
  };
  // If the still was already being looked at when the film came, it is left alone, and the film waits until it is out of sight.
  const later = (box, run) => new IntersectionObserver((entries, eye) => { if (entries[entries.length - 1].isIntersecting) return; eye.disconnect(); run(); }).observe(box);

  // ---- The sill: it stands in this hour's light in New York, with the real next zman beside it. One winter day goes by, and the list on the phone
  // moves on with the light, as Daven's does. Then it is this hour again.
  (function zmanim() {
    const root = document.querySelector('[data-window]'); if (!root) return; const box = root.querySelector('.reel');
    const still = box.querySelector('.reel__still'); const film = cine(box, 'window', { loop: true }); const ROUND = 14; const STEPS = 41;
    const line = root.querySelector('[data-zman]'); const part = (n) => line.querySelector('[data-z="' + n + '"]');
    const NAMES = ['Alos', 'Earliest tallis and tefillin', 'Netz', 'Latest Shema, Magen Avraham', 'Latest Shema, Vilna Gaon', 'Latest Shacharis', 'Chatzos', 'Mincha Gedolah', 'Mincha Ketanah', 'Plag HaMincha', 'Candle lighting', 'Shkiah', 'Tzeis'];
    const DIGITS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_';
    const format = new Intl.DateTimeFormat('en-US', { timeZone: 'America/New_York', year: 'numeric', month: 'numeric', day: 'numeric', hour: 'numeric', minute: 'numeric', hourCycle: 'h23' });
    const say = (t) => ((Math.floor(t / 60) + 11) % 12) + 1 + ':' + String(t % 60).padStart(2, '0') + ' ' + (t < 720 ? 'AM' : 'PM');
    const rows = [...document.querySelectorAll('[data-times] li')]; const date = document.querySelector('[data-z-date]');
    let goal = 28; let known = false; let rest = 0; let was = 0;
    // where the light stands at a minute of the day: the film's own frames for first light, netz, midday, shkiah and tzeis
    const frame = (m, t) => {
      const keys = [[t[0] - 30, 0], [t[0], 2], [t[2], 8], [t[2] + 150, 13], [t[6], 18], [t[9], 25], [t[11], 30], [t[12], 34], [t[12] + 40, 36]];
      if (m <= keys[0][0] || m >= keys[8][0]) return m >= keys[8][0] ? 36 : 0;
      const k = keys.findLastIndex(([from]) => m >= from); const [a, x] = keys[k]; const [b, y] = keys[k + 1]; return x + (y - x) * ((m - a) / (b - a));
    };
    function tick() {
      const data = window.DAVEN_NY; if (!data) return;
      const now = Object.fromEntries(format.formatToParts(new Date()).map((p) => [p.type, Number(p.value)]));
      const index = Math.round((Date.UTC(now.year, now.month - 1, now.day) - Date.parse(data.start + 'T00:00:00Z')) / 86400000);
      if (index < 0 || (index + 2) * 26 > data.d.length) { line.hidden = true; return; }
      const day = (i) => NAMES.map((_, k) => DIGITS.indexOf(data.d[(i * 13 + k) * 2]) * 64 + DIGITS.indexOf(data.d[(i * 13 + k) * 2 + 1]));
      const m = now.hour * 60 + now.minute; let times = day(index); if (!rest) goal = Math.round(frame(m, times)); let base = 0;
      if (m >= Math.max(...times)) { times = day(index + 1); base = 1440; }
      const k = times.map((t, i) => [t, i]).filter(([t]) => t && t + base > m).sort((a, b) => a[0] - b[0])[0][1];
      const left = times[k] + base - m; const h = Math.floor(left / 60);
      part('name').textContent = NAMES[k]; part('at').textContent = say(times[k]);
      part('left').textContent = 'in ' + (h ? h + (h > 1 ? ' hours' : ' hour') + (left % 60 ? ' ' : '') : '') + (left % 60 || !h ? (left % 60) + ' min' : '') + ', New York' + (base ? ', tomorrow' : '');
      line.hidden = false; known = true;
      if (!rows.length) return;
      date.textContent = new Intl.DateTimeFormat('en-GB', { timeZone: 'UTC', weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' }).format(new Date(Date.UTC(now.year, now.month - 1, now.day) + (base ? 86400000 : 0))).replace(/^(\w+),? /, '$1, ');
      rows.forEach((row, i) => { row.hidden = !times[i]; row.firstElementChild.textContent = say(times[i]); row.classList.toggle('is-next', i === k); if (i === k) row.setAttribute('aria-current', 'time'); else row.removeAttribute('aria-current'); });
    }
    // the times are small: fetch them as soon as the page has settled, so they are never seen arriving
    const arrived = new Promise((done) => {
      const get = () => { const script = document.createElement('script'); script.src = 'ny-zmanim.js?v=1'; script.onload = done; document.head.append(script); };
      if (document.readyState === 'complete') get(); else addEventListener('load', get, { once: true });
    });
    arrived.then(() => { tick(); setInterval(() => { if (!document.hidden) tick(); }, 5000); });
    // the still is this hour's own light
    const now = () => { const n = String(goal).padStart(2, '0'); if (n === '28' && !still.dataset.at) return; still.dataset.at = n; box.querySelectorAll('source').forEach((one) => { one.srcset = 'assets/film/window-port/' + n + '.avif'; }); still.src = 'assets/film/window-desk/' + n + '.avif'; };
    film.refused = () => { rest = 0; now(); };
    const start = () => arrived.then(() => {
      if (!known) return; now();
      film.load().then(() => {
        const begin = () => { if (rest) return; rest = ROUND; was = (goal / STEPS) * ROUND; film.video.currentTime = was; film.video.playbackRate = 0.35; film.play(); };
        const see = new IntersectionObserver((entries) => { if (entries[entries.length - 1].intersectionRatio < 0.5) return; see.disconnect(); begin(); }, { threshold: 0.5 }); see.observe(box);
      }).catch(quiet);
    });
    near(root, '1100px', start);
    tall.addEventListener('change', () => { film.hide(); film.want = false; rest = 0; now(); start(); });
    follow(film, (t) => {
      if (!rest || !film.want) return;
      rest -= (t - was + ROUND * 1.5) % ROUND - ROUND / 2; was = t;
      if (rest <= 0.03) { rest = 0; film.want = false; film.video.pause(); tick(); now(); film.hide(); return; } // and the still takes over, with the zman that is next now
      film.video.playbackRate = Math.max(0.35, Math.min(1, rest / 0.9, 0.35 + (ROUND - rest) / 0.9));
    });
  })();

  // ---- The phone goes dark in the next room, and the watch turns to you. At the end of the page the day begins again, and the phone wakes.
  [['[data-watch]', 'watch', 0.45, '1300px'], ['[data-dawn]', 'dawn', 0.5, '3800px']].forEach(([where, name, share, from]) => {
    const root = document.querySelector(where); if (!root) return; const box = root.querySelector('.reel'); const film = cine(box, name);
    near(root, from, () => settled(() => film.load().then(() => { if (!once(box, film, share)) later(box, () => once(box, film, share)); }).catch(quiet)));
  });

  // ---- One camera move along the shelf. The words change only with the picture they belong to: free beside the siddur and Tehillim, Premium beside
  // the rest of the shelf, in both directions. A phone has a picture of its own for each, and the camera arrives at the second.
  (function shelf() {
    const root = document.querySelector('[data-shelf]'); if (!root) return;
    const box = root.querySelector('.act__see'); const film = cine(box, 'shelf', { under: true }); const { video } = film; const more = root.querySelector('.shelf-run__more'); const [first, last] = box.querySelectorAll('.reel__still');
    const END = 129.5 / 30; const BACK = 131 / 30; const HALF = 0.52; const SHELF = 2.4; let place = 0; let goal = 0; let moving = false; let from = 0;
    const words = (n) => { root.dataset.at = n === null ? 'between' : n ? 'more' : 'free'; };
    const rest = (n) => { place = n; moving = false; words(n); [first, last].forEach((img, i) => img.classList.toggle('is-rest', i === n)); };
    const stop = () => { film.want = false; video.pause(); rest(goal); };
    const move = () => {
      if (moving || place === goal) return;
      if (!film.ready || calm.matches || weak || paused || away(box)) { rest(goal); return; }
      moving = true; words(null); from = goal ? 0 : BACK; video.currentTime = from; video.playbackRate = 1.45; film.play(); [first, last].forEach((img) => img.classList.remove('is-rest'));
    };
    follow(film, (t) => {
      if (!moving) return; const to = from ? video.duration : END;
      if (t >= from + (to - from) * HALF && t <= to) words(from ? 0 : 1);
      if (video.ended || t >= to - 0.04) { film.want = false; video.pause(); rest(from ? 0 : 1); setTimeout(move, 60); }
    });
    film.refused = stop; film.halted = () => { if (moving) stop(); };
    const see = () => { if (tall.matches) return; goal = more.getBoundingClientRect().top < innerHeight * 0.8 ? 1 : 0; move(); };
    const start = () => {
      goal = tall.matches ? 1 : 0; rest(goal);
      film.load().then(() => { if (!tall.matches) { see(); return; } const begin = () => { film.show(); video.currentTime = SHELF; video.playbackRate = 0.8; }; if (!once(box, film, 0.4, begin)) later(box, () => once(box, film, 0.4, begin)); }).catch(see);
    };
    near(root, '1300px', () => settled(start)); addEventListener('scroll', see, { passive: true });
    tall.addEventListener('change', () => { film.hide(); film.want = false; moving = false; start(); });
  })();
})();
