// Daven · davenapp.com: the homepage's scenes. They play by themselves; one control stops them all.
// The page is complete without this file, and nothing starts by itself when reduced motion is asked for.
(function film() {
  const { calm, near, onto, scale, EDGE } = window.DAVEN;
  const tall = matchMedia('(max-width: 40em), (max-aspect-ratio: 1/1)');
  const saver = Boolean(navigator.connection?.saveData);
  const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
  const ease = (u) => u * u * (3 - 2 * u);
  document.documentElement.classList.toggle('is-live', !calm.matches);

  // ---- One pause for everything that moves by itself.
  const store = { get: () => { try { return sessionStorage.getItem('still') === '1'; } catch { return false; } }, set: (v) => { try { sessionStorage.setItem('still', v ? '1' : '0'); } catch { /* private window */ } } };
  let paused = store.get();
  const idle = () => paused || calm.matches || document.hidden;
  const hushes = [...document.querySelectorAll('[data-hush]')];
  const show = () => hushes.forEach((button) => {
    button.hidden = calm.matches;
    button.setAttribute('aria-pressed', String(paused));
    document.documentElement.classList.toggle('is-paused', paused);
  });
  hushes.forEach((button) => button.addEventListener('click', () => { paused = !paused; store.set(paused); show(); }));
  calm.addEventListener('change', () => { document.documentElement.classList.toggle('is-live', !calm.matches); show(); });
  show();

  // Time that only passes while a scene is on screen and nothing is paused.
  function live(root, tick) {
    let seen = false; let last = 0; let on = 0;
    const step = (now) => {
      if (!seen) { on = 0; return; }
      if (!idle()) tick(Math.min(64, now - last));
      last = now;
      on = requestAnimationFrame(step);
    };
    new IntersectionObserver((entries) => {
      seen = entries[entries.length - 1].isIntersecting;
      if (seen && !on) { last = performance.now(); on = requestAnimationFrame(step); }
    }, { threshold: 0.3 }).observe(root);
  }

  // ---- A film: numbered pictures drawn on a canvas, blended so that few pictures make one smooth move.
  // Where the camera travels, `slide` says how far the things in view move sideways between two pictures, and both are laid in line first.
  function reel(canvas, count, path, slide, loop) {
    const context = canvas.getContext('2d');
    let blobs = []; let maps = new Map(); let set = ''; let want = -1; let busy = false; let shown = -1;
    const best = (i) => { for (let d = 0; d < count; d += 1) { if (blobs[i - d]) return i - d; if (blobs[i + d]) return i + d; } return -1; };
    async function map(i) {
      let image = maps.get(i);
      if (!image) {
        image = await createImageBitmap(blobs[i]);
        maps.set(i, image);
        if (maps.size > 12) { const old = maps.keys().next().value; maps.get(old).close?.(); maps.delete(old); }
      }
      return image;
    }
    async function paint() {
      if (busy) return;
      busy = true;
      while (want >= 0 && want !== shown) {
        const at = want; const mine = set;
        const i = Math.floor(at) % count; const a = best(i);
        if (a < 0) break;
        const after = loop ? (i + 1) % count : i + 1; const b = after < count && blobs[after] && a === i ? after : -1; const mix = at - Math.floor(at);
        try {
          const one = await map(a); const two = b >= 0 && mix > 0.02 ? await map(b) : null;
          if (mine !== set) continue;
          if (canvas.width !== one.width) { canvas.width = one.width; canvas.height = one.height; }
          context.globalAlpha = 1; context.drawImage(one, 0, 0);
          if (two && slide) {
            const far = slide[i] * one.width; const over = ease(clamp((mix - 0.38) / 0.24));
            context.drawImage(one, -mix * far, 0);
            context.drawImage(two, (1 - mix) * far, 0, one.width, one.height);
            context.globalAlpha = 1 - over; context.drawImage(one, -mix * far, 0);
          } else if (two) { context.globalAlpha = mix; context.drawImage(two, 0, 0, one.width, one.height); }
          canvas.classList.add('is-on');
        } catch { /* the still picture stays */ }
        shown = at;
      }
      busy = false;
    }
    async function load(first = 0) {
      const mine = path(''); if (set === mine) return;
      set = mine; blobs = []; maps.forEach((m) => m.close?.()); maps = new Map(); shown = -1;
      // the frame in view, then every fourth, then the rest
      const order = [first]; for (const gap of [4, 2, 1]) for (let i = 0; i < count; i += gap) if (!order.includes(i)) order.push(i);
      const work = async () => {
        while (order.length && mine === set) {
          const i = order.shift();
          try { const r = await fetch(path(String(i).padStart(2, '0'))); if (r.ok) { const blob = await r.blob(); if (mine === set) { blobs[i] = blob; if (want >= 0 && Math.abs(want - i) < 4) { shown = -1; paint(); } } } } catch { /* offline */ }
        }
      };
      await Promise.all([work(), work(), work(), work()]);
    }
    return { load, ready: (n) => blobs.filter(Boolean).length >= n, draw: (at) => { want = clamp(at, 0, loop ? count : count - 1); paint(); }, hide: () => canvas.classList.remove('is-on') };
  }
  const cut = () => (tall.matches ? 'port' : 'desk');

  // ---- One Friday, from Shacharis until Daven rests. The light never stops moving, and the candles burn before Shabbos is on the screen.
  (function friday() {
    const root = document.querySelector('[data-friday]'); if (!root) return;
    const set = root.querySelector('.set'); const glass = set.querySelector('.glass');
    const screens = [...glass.querySelectorAll('img')]; const sheen = glass.querySelector('.sheen');
    const hours = [...root.querySelectorAll('[data-hour] span')];
    const FRAMES = 44; const LENGTH = 15500;
    // seconds as a share of the film, and the frame the light has reached
    const KEYS = [[0, 0], [0.2, 9], [0.42, 22], [0.62, 32], [0.72, 35.4], [0.76, 36], [0.86, 41], [1, 43]];
    const SCREEN = [[0, 0], [0.27, 1], [0.54, 2], [0.93, 3]];
    const film = reel(set.querySelector('.set__film'), FRAMES, (n) => 'assets/day/' + cut() + '/' + n + '.avif');
    let time = 0; let screen = -1;
    const place = () => {
      const w = set.clientWidth; const h = set.clientHeight; if (!w) return;
      const matrix = onto(402, 874, scale(glass.dataset[cut()].split(' ').map(Number), w, h));
      screens.forEach((img) => { img.style.transform = matrix + EDGE; }); sheen.style.transform = matrix;
    };
    const turn = (n) => {
      if (n === screen) return; screen = n;
      screens.forEach((img, i) => { if (i === n || i === n + 1) img.src ||= img.dataset.src; img.classList.toggle('is-on', i === n); });
      hours.forEach((line, i) => line.classList.toggle('is-on', i === n));
    };
    const at = (u) => {
      let k = 0; while (k < KEYS.length - 2 && u > KEYS[k + 1][0]) k += 1;
      const [a, x] = KEYS[k]; const [b, y] = KEYS[k + 1]; const frame = x + (y - x) * clamp((u - a) / (b - a));
      root.dataset.lit = u > 0.87 ? 2 : u > 0.775 ? 1 : 0;
      if (frame < 0.02) film.hide(); else film.draw(frame);
      set.style.transform = 'scale(' + (1 + 0.028 * ease(clamp(u))).toFixed(5) + ')';
      turn(SCREEN.findLast(([from]) => u >= from)[1]);
    };
    new ResizeObserver(place).observe(set);
    place(); turn(0);
    // the screen on the phone waits for the room it stands in
    const still = set.querySelector('.set__still img'); const ready = () => still.decode().catch(() => {}).then(() => root.classList.add('is-ready'));
    if (still.complete) ready(); else still.addEventListener('load', ready, { once: true });
    if (saver) return;
    let begun = false;
    const begin = () => setTimeout(() => { if (!calm.matches) film.load(); }, 500);
    if (document.readyState === 'complete') begin(); else addEventListener('load', begin, { once: true });
    tall.addEventListener('change', () => { place(); if (begun) { film.load(); at(time); } });
    live(root, (dt) => {
      if (time >= 1 || !film.ready(20)) return;
      begun = true;
      time = Math.min(1, time + dt / LENGTH);
      at(time);
    });
  })();

  // ---- The day changes. A shadow crosses the room, and it is another morning.
  (function days() {
    const root = document.querySelector('[data-days]'); if (!root) return;
    const see = root.querySelector('.act__see');
    const rooms = [...root.querySelectorAll('[data-room]')]; const takes = [...root.querySelectorAll('[data-take]')];
    let now = 0; let spent = 0; let busy = false;
    async function next() {
      busy = true;
      const to = (now + 1) % rooms.length; const room = rooms[to]; const img = room.querySelector('img');
      img.loading = 'eager';
      try { await img.decode(); } catch { busy = false; spent = 0; return; }
      const veil = document.createElement('div'); veil.className = 'veil';
      room.classList.add('is-next'); see.append(veil);
      takes.forEach((take, i) => take.classList.toggle('is-on', i === to));
      setTimeout(() => {
        rooms[now].classList.remove('is-on'); room.classList.add('is-on'); room.classList.remove('is-next'); veil.remove();
        now = to; spent = 0; busy = false;
        rooms[(now + 1) % rooms.length].querySelector('img').loading = 'eager';
      }, 1520);
    }
    live(root, (dt) => { spent += dt; if (spent > 4600 && !busy) next(); });
  })();

  // ---- Kedusha. A light crosses the line from right to left, and where it has passed the other wording stands.
  (function gold() {
    const root = document.querySelector('[data-gold]'); if (!root) return;
    const box = root.querySelector('[data-words]'); const sheets = [...box.querySelectorAll('canvas')]; const shuls = [...root.querySelectorAll('[data-shul]')];
    const LAST = 8; const PASS = 3600; const REST = 4600;
    const films = ['ash', 'sef'].map((name, i) => reel(sheets[i], LAST + 1, (n) => 'assets/film/gold/' + name + '-' + cut() + '-' + Number(n) + '.avif', null, true));
    if (saver) return;
    const plays = () => root.classList.toggle('plays', !calm.matches); plays(); calm.addEventListener('change', plays);
    // the film starts where the still picture stands, with the light over the middle of the first wording
    let now = 0; let spent = PASS / 2; let first = true;
    near(root, '1200px', () => films.forEach((film) => film.load(LAST / 2)));
    tall.addEventListener('change', () => films.forEach((film) => { film.load(); film.draw(LAST / 2); }));
    const say = (n) => shuls.forEach((name) => name.classList.toggle('is-on', Number(name.dataset.shul) === n));
    live(root, (dt) => {
      if (!films.every((film) => film.ready(LAST + 1))) return;
      spent += dt;
      // it crosses, comes back to rest on the finished line, then leaves for the next one
      const u = clamp(spent / PASS); const back = ease(clamp((spent - PASS) / 1700)); const off = ease(clamp((spent - PASS - REST + 1100) / 1100));
      const at = u * 7.6 - back * 3 + off * 4.4;
      films[now].draw(at); if (!first) films[1 - now].draw(at);
      // how much of the line the light has crossed, from the right
      sheets[now].style.setProperty('--seam', first ? '-12%' : (110 - 122 * u).toFixed(2) + '%');
      if (u > 0.5) say(now);
      if (spent > PASS + REST) { now = 1 - now; spent = 0; first = false; sheets[now].style.zIndex = 1; sheets[1 - now].style.zIndex = 0; sheets[now].style.setProperty('--seam', '112%'); sheets[1 - now].style.setProperty('--seam', '-12%'); }
    });
  })();

  // ---- The window: the day runs from first light to this hour in New York, then keeps time.
  (function zmanim() {
    const root = document.querySelector('[data-window]'); if (!root) return; const box = root.querySelector('.reel');
    const film = reel(box.querySelector('canvas'), 37, (n) => 'assets/film/window-' + cut() + '/' + n + '.avif');
    const line = root.querySelector('[data-zman]'); const part = (n) => line.querySelector('[data-z="' + n + '"]');
    const NAMES = ['Alos', 'Earliest tallis and tefillin', 'Netz', 'Latest Shema, Magen Avraham', 'Latest Shema, Vilna Gaon', 'Latest Shacharis', 'Chatzos', 'Mincha Gedolah', 'Mincha Ketanah', 'Plag HaMincha', 'Candle lighting', 'Shkiah', 'Tzeis'];
    const DIGITS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_';
    const format = new Intl.DateTimeFormat('en-US', { timeZone: 'America/New_York', year: 'numeric', month: 'numeric', day: 'numeric', hour: 'numeric', minute: 'numeric', hourCycle: 'h23' });
    const say = (t) => ((Math.floor(t / 60) + 11) % 12) + 1 + ':' + String(t % 60).padStart(2, '0') + ' ' + (t < 720 ? 'AM' : 'PM');
    const rows = [...document.querySelectorAll('[data-times] li')]; const date = document.querySelector('[data-z-date]');
    let goal = 28; let at = 0; let known = false;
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
      const m = now.hour * 60 + now.minute; let times = day(index); goal = frame(m, times); let base = 0;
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
    near(root, '1200px', () => {
      arrived.then(() => { if (calm.matches || saver) film.load(Math.round(goal)); film.draw(calm.matches || saver ? goal : 0); });
      if (!saver) film.load();
    });
    tall.addEventListener('change', () => { film.load(); film.draw(at); });
    live(root, (dt) => {
      if (saver || !known || !film.ready(10) || Math.abs(at - goal) < 0.01) return;
      at = Math.min(goal, at + (dt / 4600) * Math.max(goal, 12) * (0.35 + 1.3 * Math.min(1, (goal - at) / 6)));
      film.draw(at);
    });
  })();

  // ---- Two moves carried by the scroll: the watch turns to face you, and the camera travels along the shelf.
  function carried(root, count, folder, along, slide) {
    if (!root) return;
    const box = root.querySelector('.reel'); const film = reel(box.querySelector('canvas'), count, (n) => 'assets/film/' + folder + '/' + n + '.avif', slide);
    if (saver) return;
    let now = -1; let moving = 0; let scrolled = 0;
    const step = () => {
      // once the scrolling stops, the film comes to rest on a whole picture
      const still = performance.now() - scrolled > 160;
      const free = along(root, box) * (count - 1); const to = still ? Math.round(free) : free;
      if (now < 0) now = to;
      now += (to - now) * 0.16;
      if (still && Math.abs(to - now) < 0.02) now = to;
      const at = calm.matches ? Math.round(to / (count - 1)) * (count - 1) : now;
      film.draw(at); box.style.setProperty('--at', (at / (count - 1)).toFixed(4));
      moving = !calm.matches && (!still || now !== to) ? requestAnimationFrame(step) : 0;
    };
    const wake = () => { const r = root.getBoundingClientRect(); if (r.bottom > -200 && r.top < innerHeight + 200) moving ||= requestAnimationFrame(step); };
    near(root, '1200px', () => { film.load(); wake(); });
    addEventListener('scroll', () => { scrolled = performance.now(); wake(); }, { passive: true }); addEventListener('resize', wake);
  }
  carried(document.querySelector('[data-watch]'), 28, 'watch', (root, box) => { const r = box.getBoundingClientRect(); const from = innerHeight * 0.9 - r.height * 0.35; const to = innerHeight * 0.48 - r.height * 0.5; return clamp((from - r.top) / (from - to)); });
  carried(document.querySelector('[data-shelf]'), 40, 'shelf', (root, box) => {
    const r = root.getBoundingClientRect();
    if (!tall.matches) return clamp(-r.top / (r.height - innerHeight));
    const b = box.getBoundingClientRect(); // it waits until the whole picture is in view, and arrives before the picture leaves
    const from = innerHeight - b.height * 0.95; return clamp((from - b.top) / Math.max(innerHeight * 0.25, from - innerHeight * 0.1));
  }, [121, 139, 154, 167, 178, 186, 192, 197, 200, 203, 205, 208, 210, 214, 218, 224, 231, 239, 249, 185, 194, 206, 218, 231, 244, 256, 268, 279, 287, 284, 286, 285, 279, 258, 290, 263, 229, 189, 142].map((v) => v / 1e4));
})();
