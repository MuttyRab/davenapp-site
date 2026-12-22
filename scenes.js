// Daven · davenapp.com: the scenes. Every scene is complete without this file; this adds the movement.
(function scenes() {
  const calm = matchMedia('(prefers-reduced-motion: reduce)');
  const tall = matchMedia('(max-width: 860px), (max-aspect-ratio: 1/1)');
  const near = (element, margin, run) => {
    const watch = new IntersectionObserver((entries) => {
      if (!entries.some((entry) => entry.isIntersecting)) return;
      watch.disconnect();
      run();
    }, { rootMargin: margin });
    watch.observe(element);
  };
  const press = (buttons, chosen) => buttons.forEach((button) => button.setAttribute('aria-pressed', String(button === chosen)));
  const sharp = (img) => (img.decode ? img.decode().catch(() => {}) : Promise.resolve());

  // The CSS matrix that lays a w × h element onto four corners, given in px: top left, top right, bottom right, bottom left.
  function onto(w, h, p) {
    const [x0, y0, x1, y1, x2, y2, x3, y3] = p;
    const dx1 = x1 - x2; const dx2 = x3 - x2; const sx = x0 - x1 + x2 - x3;
    const dy1 = y1 - y2; const dy2 = y3 - y2; const sy = y0 - y1 + y2 - y3;
    const det = dx1 * dy2 - dx2 * dy1;
    const g = (sx * dy2 - dx2 * sy) / det;
    const k = (dx1 * sy - sx * dy1) / det;
    const m = [(x1 - x0 + g * x1) / w, (y1 - y0 + g * y1) / w, 0, g / w, (x3 - x0 + k * x3) / h, (y3 - y0 + k * y3) / h, 0, k / h, 0, 0, 1, 0, x0, y0, 0, 1];
    return 'matrix3d(' + m.map((v) => +v.toFixed(9)).join() + ')';
  }
  const scale = (points, w, h) => points.map((v, i) => v * (i % 2 ? h : w));

  // Screens are drawn 3px larger all round, with a clear edge, so the browser smooths them against the bezel.
  const EDGE = ' translate(-3px, -3px)';
  const points = (glass) => glass.dataset[tall.matches ? 'port' : 'desk'].split(' ').map(Number);

  // The pictures already hold their screens. Where the display can show more, the same screen is laid on sharper.
  document.querySelectorAll('[data-glass]').forEach((glass) => {
    const img = glass.firstElementChild;
    const art = glass.parentElement.querySelector('img');
    const place = () => {
      const w = glass.clientWidth;
      if (!w || w * devicePixelRatio < (tall.matches ? 1000 : 1920) * 1.15) { glass.hidden = Boolean(w); return; }
      glass.hidden = false;
      img.src ||= img.dataset.src;
      img.style.transform = onto(402, 874, scale(points(glass), w, glass.clientHeight)) + EDGE;
    };
    glass.style.opacity = 0;
    img.addEventListener('load', () => { glass.style.opacity = ''; });
    near(art, '700px', () => { place(); new ResizeObserver(place).observe(glass.parentElement); });
  });

  // Flames rest when nobody can see them.
  if ('IntersectionObserver' in window) {
    const watch = new IntersectionObserver((entries) => entries.forEach((entry) => entry.target.classList.toggle('is-off', !entry.isIntersecting)));
    document.querySelectorAll('.shot, .set').forEach((shot) => { if (shot.querySelector('.flames')) watch.observe(shot); });
  }

  // One Friday, inside the opening picture. It plays once by itself; the four times choose a moment. The headline and
  // the App Store link never move, and every moment is written out below whether or not anything plays.
  (function friday() {
    const root = document.querySelector('[data-friday]');
    const stage = root?.querySelector('[data-stage]');
    if (!stage || !('createImageBitmap' in window)) return;
    const set = stage.querySelector('.set');
    const canvas = stage.querySelector('.set__film');
    const context = canvas.getContext('2d');
    const glass = stage.querySelector('.glass');
    const screens = [...glass.querySelectorAll('img')];
    const sheen = glass.querySelector('.sheen');
    const rest = stage.querySelector('[data-rest]');
    const buttons = [...root.querySelectorAll('.hours [data-beat]')];
    const play = root.querySelector('[data-play]');
    const FRAMES = 44;
    const MOMENTS = [0, 17, 33, 43];
    const HOLD = 2600;
    const saver = navigator.connection?.saveData;
    let cut = '';
    let blobs = [];
    let bitmaps = new Map();
    let loading = '';
    let beat = 0;
    let at = 0;
    let run = 0;
    let playing = false;
    let seen = true;

    function place() {
      const next = tall.matches ? 'port' : 'desk';
      const box = set.getBoundingClientRect();
      const matrix = onto(402, 874, scale(glass.dataset[next].split(' ').map(Number), box.width, box.height));
      screens.forEach((img) => { img.style.transform = matrix + EDGE; });
      sheen.style.transform = matrix;
      if (next === cut) return;
      cut = next;
      blobs = []; bitmaps.forEach((bitmap) => bitmap.close?.()); bitmaps = new Map();
      canvas.width = cut === 'desk' ? 1600 : 900;
      canvas.height = cut === 'desk' ? 900 : 1350;
      canvas.classList.remove('is-on');
      rest.classList.remove('is-on'); rest.removeAttribute('src');
      if (loading) { load(); draw(at); if (at === FRAMES - 1) settle(); }
    }
    async function fetchFrame(i, mine) {
      if (blobs[i] || mine !== cut) return;
      try {
        const response = await fetch('assets/day/' + mine + '/' + String(i).padStart(2, '0') + '.avif');
        if (response.ok && mine === cut) blobs[i] = await response.blob();
      } catch { /* the still stays */ }
    }
    // The light, in the order it is needed: every second frame, then the rest.
    async function load() {
      if (loading === cut) return;
      loading = cut;
      const list = [];
      for (let i = 1; i < FRAMES; i += 2) list.push(i);
      for (let i = 2; i < FRAMES; i += 2) list.push(i);
      const mine = cut;
      const work = async () => { while (list.length && mine === cut) await fetchFrame(list.shift(), mine); };
      await Promise.all([work(), work(), work(), work()]);
    }
    // One candle, then the other.
    const light = (i) => { stage.dataset.lit = i >= 41 ? 2 : i >= 36 ? 1 : 0; };
    // The evening is where the picture comes to rest, so it gets the finest print of it.
    async function settle() {
      if (rest.classList.contains('is-on') || set.clientWidth * devicePixelRatio < canvas.width * 1.1) return;
      const mine = run; const size = cut;
      rest.src = 'assets/art/night-' + size + '-fine.avif';
      try { await rest.decode(); } catch { return; }
      if (mine === run && size === cut) rest.classList.add('is-on');
    }
    async function draw(i) {
      light(i);
      if (i < FRAMES - 1) rest.classList.remove('is-on');
      if (i <= 0) { canvas.classList.remove('is-on'); return true; }
      const mine = cut;
      let near = i;
      for (let d = 0; d < 6 && !blobs[near]; d += 1) near = blobs[i - d] ? i - d : i + d;
      if (!blobs[near]) return false;
      let image = bitmaps.get(near);
      if (!image) {
        image = await createImageBitmap(blobs[near]);
        if (mine !== cut) return false;
        bitmaps.set(near, image);
        if (bitmaps.size > 10) { const old = bitmaps.keys().next().value; bitmaps.get(old).close?.(); bitmaps.delete(old); }
      }
      context.drawImage(image, 0, 0, canvas.width, canvas.height);
      canvas.classList.add('is-on');
      return true;
    }
    function show(next) {
      beat = next;
      stage.dataset.beat = next;
      buttons.forEach((button, i) => (i === next ? button.setAttribute('aria-current', 'true') : button.removeAttribute('aria-current')));
      screens.forEach((img, i) => {
        if (i === next) img.src ||= img.dataset.src;
        img.classList.toggle('is-on', i === next);
      });
    }
    const wait = (ms, mine) => new Promise((done) => {
      const from = performance.now(); let spent = 0; let last = from;
      const step = (now) => {
        if (seen && !document.hidden) spent += Math.min(100, now - last);
        last = now;
        if (mine !== run || spent >= ms) done(); else requestAnimationFrame(step);
      };
      requestAnimationFrame(step);
    });
    // Move the light from where it is to the chosen moment.
    async function go(next) {
      const mine = run += 1;
      const from = at; const to = MOMENTS[next];
      screens[next].src ||= screens[next].dataset.src;
      if (calm.matches || saver) {
        await fetchFrame(to, cut);
        if (mine !== run) return;
        at = to; show(next); await draw(to);
        if (next === 3) settle();
        return;
      }
      load();
      // Going back to morning is a new day, so the picture dissolves rather than running the sun backwards.
      if (to < from) { at = to; show(next); await draw(to); return; }
      const time = next === 3 ? 3400 : 900 + (to - from) * 55;
      const start = performance.now();
      let shown = false;
      await new Promise((done) => {
        const step = (now) => {
          if (mine !== run) { done(); return; }
          const u = Math.min(1, (now - start) / time);
          at = Math.round(from + (to - from) * u * u * (3 - 2 * u));
          draw(at);
          if (!shown && u > (next === 3 ? 0.4 : 0.62)) { shown = true; show(next); }
          if (u < 1) requestAnimationFrame(step); else done();
        };
        requestAnimationFrame(step);
      });
      if (mine === run && next === 3) settle();
    }
    const label = () => { play.textContent = playing ? 'Pause' : beat === 3 ? 'Play the day again' : 'Play the day'; root.classList.toggle('is-playing', playing); };
    async function start() {
      playing = true; label();
      if (beat === 3) await go(0);
      while (playing) {
        const mine = run;
        await wait(HOLD, mine);
        if (!playing || mine !== run) return;
        await go(beat + 1);
        if (!playing) return;
        if (beat === 3) break; // candles are lit; the day rests here
      }
      playing = false; label();
    }
    const stop = () => { playing = false; label(); };

    buttons.forEach((button, i) => {
      button.disabled = false;
      button.addEventListener('click', () => { stop(); go(i).then(label); });
    });
    play.hidden = calm.matches || saver;
    play.addEventListener('click', () => { if (playing) { stop(); run += 1; } else start(); });
    // A sideways swipe across the picture turns the day too.
    let x = 0; let y = 0;
    stage.addEventListener('touchstart', (event) => { x = event.touches[0].clientX; y = event.touches[0].clientY; }, { passive: true });
    stage.addEventListener('touchend', (event) => {
      const dx = event.changedTouches[0].clientX - x; const dy = event.changedTouches[0].clientY - y;
      if (Math.abs(dx) < 56 || Math.abs(dx) < Math.abs(dy) * 1.6) return;
      stop(); go(Math.min(3, Math.max(0, beat + (dx < 0 ? 1 : -1))));
    }, { passive: true });
    new IntersectionObserver((entries) => { seen = entries[entries.length - 1].isIntersecting; }, { threshold: 0.35 }).observe(stage);
    new ResizeObserver(place).observe(set);
    place(); show(0); label();
    calm.addEventListener('change', () => { play.hidden = calm.matches; if (calm.matches) stop(); });
    // Nothing moves until the page itself has finished loading.
    const begin = () => setTimeout(async () => {
      if (calm.matches || saver || run) return;
      const mine = cut;
      load();
      for (let i = 0; i < 60 && blobs.filter(Boolean).length < 22; i += 1) await new Promise((done) => { setTimeout(done, 250); });
      if (!run && mine === cut && blobs.filter(Boolean).length >= 22) start();
    }, 900);
    if (document.readyState === 'complete') begin(); else addEventListener('load', begin, { once: true });
  })();

  // Any day. The room changes to that morning, and the screen turns over like a page: hinged on the right, as a siddur is.
  (function turn() {
    const root = document.querySelector('.turn');
    if (!root) return;
    const days = JSON.parse(document.getElementById('turn-data').textContent);
    const part = (name) => root.querySelector('[data-turn="' + name + '"]');
    const buttons = [...root.querySelectorAll('[data-day]')];
    const rooms = Object.fromEntries([...root.querySelectorAll('[data-room]')].map((room) => [room.dataset.room, room]));
    const box = part('room');
    const glass = part('screen');
    const page = part('page');
    const sharpScreen = glass.firstElementChild;
    const pageScreen = page.querySelector('img');
    const at = (key) => onto(402, 874, scale(days[key][tall.matches ? 'p' : 'd'], box.clientWidth, box.clientHeight));
    const file = (key) => 'assets/screens/' + key + '.avif';
    let current = 'chan';
    let run = 0;

    const lay = () => { sharpScreen.style.transform = at(current) + EDGE; };
    const words = (day) => {
      part('hebrew').textContent = day.h;
      part('civil').textContent = day.c;
      part('note').textContent = day.z;
      const list = part('adds');
      list.textContent = '';
      for (const [hebrew, english] of day.a) {
        const li = document.createElement('li');
        const he = document.createElement('b');
        const en = document.createElement('span');
        he.lang = 'he'; he.dir = 'rtl'; he.textContent = hebrew; en.textContent = english;
        li.append(he, en); list.append(li);
      }
    };
    async function open(key, button) {
      const mine = run += 1;
      press(buttons, button);
      if (key === current) return;
      const from = current;
      const room = rooms[key];
      room.hidden = false;
      room.classList.add('is-out');
      const next = new Image();
      next.src = file(key);
      await Promise.all([sharp(next), sharp(room.querySelector('.shot__art img'))]);
      if (mine !== run) { if (current !== key) room.hidden = true; return; }
      current = key;
      root.dataset.now = key;
      root.classList.add('is-turning');
      // the old page, on top of the new one
      page.classList.remove('is-moving');
      if (!calm.matches && sharpScreen.complete && sharpScreen.naturalWidth) {
        pageScreen.src = sharpScreen.src;
        page.firstElementChild.style.transform = at(from);
        page.hidden = false;
        void page.offsetWidth;
        page.classList.add('is-moving');
      }
      glass.style.opacity = 0;
      sharpScreen.src = next.src;
      lay();
      box.insertBefore(room, page);
      void room.offsetWidth;
      room.classList.remove('is-out');
      setTimeout(() => {
        if (mine !== run) return;
        words(days[key]);
        root.classList.remove('is-turning');
      }, calm.matches ? 0 : 300);
      setTimeout(() => {
        if (mine !== run) return;
        page.hidden = true;
        glass.style.opacity = '';
        Object.entries(rooms).forEach(([name, other]) => { if (name !== key) other.hidden = true; });
      }, calm.matches ? 0 : 950);
    }
    buttons.forEach((button) => button.addEventListener('click', () => open(button.dataset.day, button)));
    near(root, '500px', () => {
      sharpScreen.src = file(current);
      new ResizeObserver(lay).observe(box);
      lay();
    });
  })();

  // The words of Kedusha, tooled in gold.
  (function stone() {
    const root = document.querySelector('.stone');
    if (!root) return;
    const buttons = [...root.querySelectorAll('[data-nusach]')];
    buttons.forEach((button) => button.addEventListener('click', () => {
      press(buttons, button);
      root.dataset.stone = button.dataset.nusach;
      root.querySelectorAll('[data-nusach-text]').forEach((text) => { text.hidden = text.dataset.nusachText !== button.dataset.nusach; });
    }));
    if (calm.matches) return;
    // The light goes along the line right to left, the way it is read, as the page is scrolled. A mouse can carry it.
    let x = 95; let y = 40; let toX = x; let toY = y; let moving = 0; let held = 0;
    const step = () => {
      x += (toX - x) * 0.09; y += (toY - y) * 0.09;
      root.style.setProperty('--lx', x.toFixed(2) + '%'); root.style.setProperty('--ly', y.toFixed(2) + '%');
      moving = Math.abs(toX - x) + Math.abs(toY - y) > 0.1 ? requestAnimationFrame(step) : 0;
    };
    const to = (a, b) => { toX = a; toY = b; moving ||= requestAnimationFrame(step); };
    const follow = () => {
      if (performance.now() < held) return;
      const box = root.getBoundingClientRect();
      if (box.bottom < 0 || box.top > innerHeight) return;
      const u = Math.min(1, Math.max(0, (innerHeight * 0.6 - box.top) / (innerHeight * 0.6 + box.height * 0.6)));
      if (tall.matches) to(50 + 22 * Math.cos(u * 9), 42 + 46 * u); else to(100 - 88 * u, 64);
    };
    addEventListener('scroll', follow, { passive: true });
    root.addEventListener('pointermove', (event) => {
      if (event.pointerType !== 'mouse') return;
      held = performance.now() + 900;
      const box = root.getBoundingClientRect();
      to(((event.clientX - box.left) / box.width) * 100, ((event.clientY - box.top) / box.height) * 100);
    });
    follow();
  })();

  // The watch, on the homepage and in its own guide, where its screen follows the words.
  document.querySelectorAll('.wrist, [data-pin]').forEach((root) => {
    const glass = root.querySelector('.wrist__glass');
    const set = glass.parentElement;
    const faces = [...glass.children];
    const buttons = [...root.querySelectorAll('[data-face-pick]')];
    const place = () => {
      const box = set.querySelector('img').getBoundingClientRect();
      const matrix = onto(396, 484, scale(points(glass), box.width, box.height));
      faces.forEach((img) => { img.style.transform = matrix; });
      glass.classList.add('is-on');
    };
    const face = (name) => faces.forEach((img) => { img.hidden = img.dataset.face !== name; });
    buttons.forEach((button) => button.addEventListener('click', () => { press(buttons, button); face(button.dataset.facePick); }));
    const rows = [...root.querySelectorAll('[data-for]')];
    if (rows.length) {
      const follow = () => {
        const line = tall.matches ? innerHeight * 0.68 : innerHeight * 0.5;
        const row = rows.findLast((one) => one.getBoundingClientRect().top < line) || rows[0];
        if (row.classList.contains('is-on')) return;
        rows.forEach((one) => one.classList.toggle('is-on', one === row));
        face(row.dataset.for);
      };
      addEventListener('scroll', follow, { passive: true });
      follow();
    }
    new ResizeObserver(place).observe(set);
    place();
  });

  // The next zman in New York, from the app's own times, over the sky that goes with it.
  (function next() {
    const root = document.querySelector('.horizon');
    if (!root) return;
    const part = (name) => root.querySelector('[data-next="' + name + '"]');
    const rows = [...root.querySelectorAll('[data-zman]')];
    const DIGITS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_';
    const say = (t) => ((Math.floor(t / 60) + 11) % 12) + 1 + ':' + String(t % 60).padStart(2, '0') + ' ' + (t < 720 ? 'AM' : 'PM');
    const format = new Intl.DateTimeFormat('en-US', { timeZone: 'America/New_York', year: 'numeric', month: 'numeric', day: 'numeric', hour: 'numeric', minute: 'numeric', second: 'numeric', hourCycle: 'h23' });
    const clock = () => Object.fromEntries(format.formatToParts(new Date()).map((p) => [p.type, Number(p.value)]));
    const sky = (t, times, next) => {
      const [alos, , netz] = times; const shkiah = times[11]; const tzeis = times[12];
      return next || t < alos || t >= tzeis + 25 ? 'night' : t < netz - 8 ? 'dawn' : t < netz + 40 ? 'netz' : t < netz + 170 ? 'morning' : t < shkiah - 100 ? 'day' : t < shkiah - 12 ? 'late' : t < shkiah + 8 ? 'shkiah' : 'dusk';
    };
    let picked = -1;
    let over = -1;
    const names = rows.map((row) => ({ name: row.querySelector('span').firstChild.textContent, by: row.querySelector('small')?.textContent || '' }));
    let timer;
    function tick() {
      const data = window.DAVEN_NY;
      const now = clock();
      const civil = Date.UTC(now.year, now.month - 1, now.day);
      const index = Math.round((civil - Date.parse(data.start + 'T00:00:00Z')) / 86400000);
      const day = (i) => rows.map((_, k) => DIGITS.indexOf(data.d[(i * 13 + k) * 2]) * 64 + DIGITS.indexOf(data.d[(i * 13 + k) * 2 + 1]));
      if (index < 0 || (index + 2) * 26 > data.d.length) { clearInterval(timer); return; }
      const minutes = now.hour * 60 + now.minute;
      let times = day(index);
      let base = 0;
      let shown = civil;
      if (minutes >= Math.max(...times)) { times = day(index + 1); base = 1440; shown += 86400000; }
      const order = rows.map((_, k) => k).filter((k) => times[k]).sort((a, b) => times[a] - times[b]);
      if (!times[picked]) picked = -1;
      const coming = order.find((k) => times[k] + base > minutes);
      const chosen = picked < 0 ? coming : picked;
      const left = (times[chosen] + base) * 60 - (minutes * 60 + now.second);
      const h = Math.floor(left / 3600); const m = Math.floor((left % 3600) / 60); const s = left % 60;
      const past = left <= 0;
      part('left').textContent = picked >= 0 ? say(times[chosen]) : h ? h + 'h ' + String(m).padStart(2, '0') + 'm' : m + 'm ' + String(s).padStart(2, '0') + 's';
      part('name').textContent = names[chosen].name;
      part('by').textContent = names[chosen].by || 'in New York';
      const date = new Date(shown);
      const long = new Intl.DateTimeFormat('en-GB', { timeZone: 'UTC', weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' }).format(date).replace(' ', ', ').replace(',,', ',');
      const gap = Math.abs(left); const gh = Math.floor(gap / 3600); const gm = Math.floor((gap % 3600) / 60);
      const span = (gh ? gh + 'h ' : '') + gm + 'm';
      part('at').textContent = picked >= 0 ? (past ? span + ' ago in New York' : 'in ' + span + ', in New York') : say(times[chosen]) + (base ? ' tomorrow' : ' today') + ' in New York';
      part('now').hidden = picked < 0;
      part('tip').hidden = picked >= 0;
      part('title').textContent = 'New York, ' + long;
      rows.forEach((row, k) => {
        row.hidden = !times[k];
        row.querySelector('b').textContent = say(times[k]);
        row.classList.toggle('is-past', !base && times[k] <= minutes);
        row.classList.toggle('is-next', k === coming);
        row.firstElementChild.setAttribute('aria-pressed', String(k === picked));
        if (k === coming) row.setAttribute('aria-current', 'time'); else row.removeAttribute('aria-current');
      });
      const look = over >= 0 && times[over] ? over : picked;
      root.dataset.sky = look >= 0 ? sky(times[look] + 1, times) : sky(minutes, times, base);
    }
    near(root, '900px', () => {
      const script = document.createElement('script');
      script.src = 'ny-zmanim.js?v=1';
      script.onload = () => {
        root.classList.add('is-live');
        // Any time in the list can be opened, and the sky goes to that hour.
        rows.forEach((row, k) => {
          const button = row.firstElementChild;
          button.disabled = false;
          button.addEventListener('click', () => { picked = picked === k ? -1 : k; over = -1; tick(); });
          button.addEventListener('pointerenter', (event) => { if (event.pointerType === 'mouse') { over = k; tick(); } });
          button.addEventListener('pointerleave', () => { over = -1; tick(); });
        });
        part('now').addEventListener('click', () => { picked = -1; tick(); });
        tick(); timer = setInterval(() => { if (!document.hidden) tick(); }, 1000); };
      document.head.append(script);
    });
    document.addEventListener('visibilitychange', () => { if (!document.hidden && window.DAVEN_NY) tick(); });
  })();
})();
