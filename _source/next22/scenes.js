// Daven · davenapp.com: the scenes. Every scene is complete without this file; this adds the movement.
(function scenes() {
  const calm = matchMedia('(prefers-reduced-motion: reduce)');
  const tall = matchMedia(document.body.dataset.tall || '(max-width: 53.75em), (max-aspect-ratio: 1/1)');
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
})();
