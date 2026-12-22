// Daven · davenapp.com: the scenes. Every scene is complete without this file; this adds the movement.
(function scenes() {
  const calm = matchMedia('(prefers-reduced-motion: reduce)');
  const tall = matchMedia(document.body.dataset.tall || '(max-width: 860px), (max-aspect-ratio: 1/1)');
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

  window.DAVEN = { calm, tall, near, onto, scale, EDGE };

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
