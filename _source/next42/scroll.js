// Daven · davenapp.com: the scenes answer to the scroll. Nothing here moves by itself: where the page stands decides where the camera, the sun and the
// words stand, forwards and back, and when the scroll stops, everything stops. The page scrolls as any page does. Without this file, with reduced motion,
// or on a line too slow for it, every scene is a still picture with all its words.
(function scroll() {
  const { calm, near, onto, scale, EDGE } = window.DAVEN;
  const tall = matchMedia('(max-width: 40em), (max-aspect-ratio: 1/1)');
  const V = '142'; const link = navigator.connection;
  const thin = () => Boolean(link?.saveData) || /2g/.test(link?.effectiveType || '');
  const small = () => tall.matches && innerWidth * devicePixelRatio <= 640; // the smallest phones have a cut of their own, a third of the weight
  const cut = () => (tall.matches ? (small() ? 'mini' : 'port') : 'desk');
  const modest = (navigator.deviceMemory || 4) <= 2 || (navigator.hardwareConcurrency || 4) <= 4;
  const clamp = (v) => Math.min(1, Math.max(0, v)); const ease = (v) => { const u = clamp(v); return u * u * (3 - 2 * u); };
  const live = () => !calm.matches; const root = document.documentElement;
  const runs = [];

  // ---- Between two pictures. Each roll has a small companion that says how everything moves from one picture to the next (.flow, on a coarse grid). With it the
  // graphics chip draws the moment between: the first picture carried forward, the second carried back, so a book or a letter is one sharp thing on its way
  // and never two laid over each other. Without WebGL, or before the companion is here, the two are mixed, as film does.
  const SHADER = ['attribute vec2 p; varying vec2 u; void main(){ u = vec2(p.x, 1.0 - p.y); gl_Position = vec4(p * 2.0 - 1.0, 0.0, 1.0); }',
    'precision highp float; varying vec2 u; uniform sampler2D a, b, m; uniform float t; uniform vec2 s; uniform vec4 k; uniform mat3 g, ga, gb; '
    // On the glass of a phone the page slides (k.x = 1 upwards, 4 to the side, and the next one with it) or a new one comes across it behind an edge (2 upwards, 3 from side to side). Lines of text all look alike, so no search for movement can be trusted there; but the glass is flat and its corners
    // are known, so the moment between is worked out, not guessed: g takes a point of the picture to its place on the glass, ga and gb take it from there to the two pictures. off() is what lies beyond the round corners or under the camera, where nothing slides
    + 'vec2 at(mat3 q, vec2 z){ vec3 h = q * vec3(z, 1.0); return h.xy / h.z; } bool off(vec2 z){ vec2 p = abs(z - 0.5) * vec2(1.0, 2.168); vec2 c = p - vec2(0.345, 0.929); vec2 e = vec2(abs(z.x - 0.5) - 0.165, abs(z.y - 0.0345) - 0.0245); return p.x > 0.503 || p.y > 1.088 || (c.x > 0.0 && c.y > 0.0 && length(c) > 0.149) || (e.x < 0.0 && e.y < 0.0); } '
    + 'void main(){ vec2 v = (texture2D(m, u).ra - 0.50196) * s; vec2 p = u - v * t, q = u + v * (1.0 - t); float n = t; if (k.x > 0.5) { vec2 z = at(g, u); if (!off(z)) { vec2 y = z, x = z; if (k.x < 1.5 || k.x > 3.5) { vec2 d = k.x < 1.5 ? vec2(0.0, k.y) : vec2(k.y, 0.0); y += d * t; x -= d * (1.0 - t); bool i = off(y), j = off(x); if (i && j) { y = z; x = z; } else if (i) n = 1.0; else if (j) n = 0.0; } '
    + 'else { float c = ((k.x < 2.5 ? z.y : z.x) - k.y) / (k.z - k.y); if (c > 0.0 && c < 1.0) { c *= 1.0 - k.w; n = smoothstep(c, c + k.w, t); } } p = at(ga, y); q = at(gb, x); } } gl_FragColor = vec4(mix(texture2D(a, p), texture2D(b, q), n).rgb, 1.0); }'];
  // A device that cannot keep up at full size, or has no graphics chip at all, draws smaller while the page moves, where nobody can tell, and at full size the moment it rests.
  let pace = 16; let heavy = false; const keepsUp = (dt) => { if (dt < 250 && !('chip' in root.dataset)) pace += (dt - pace) * 0.08; if (pace > 29) heavy = true; };
  const chipless = (gl) => { const more = gl.getExtension('WEBGL_debug_renderer_info'); return !!more && /swiftshader|llvmpipe|software|basic render/i.test(gl.getParameter(more.UNMASKED_RENDERER_WEBGL)); };
  function lens(canvas) {
    const gl = canvas.getContext('webgl', { alpha: false, antialias: false, depth: false, stencil: false, desynchronized: false }); if (!gl) return null;
    const pane = { gl, held: [-1, -1], pair: -1, lost: false }; let at; heavy ||= !('chip' in root.dataset) && chipless(gl);
    pane.set = () => {
      const program = gl.createProgram(); SHADER.forEach((text, i) => { const one = gl.createShader(i ? gl.FRAGMENT_SHADER : gl.VERTEX_SHADER); gl.shaderSource(one, text); gl.compileShader(one); gl.attachShader(program, one); }); gl.linkProgram(program);
      if (!gl.getProgramParameter(program, gl.LINK_STATUS)) return false; gl.useProgram(program); at = (name) => gl.getUniformLocation(program, name);
      gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([0, 0, 1, 0, 0, 1, 1, 1]), gl.STATIC_DRAW); const place = gl.getAttribLocation(program, 'p'); gl.enableVertexAttribArray(place); gl.vertexAttribPointer(place, 2, gl.FLOAT, false, 0, 0);
      pane.maps = [0, 1, 2].map((i) => { const map = gl.createTexture(); gl.activeTexture(gl.TEXTURE0 + i); gl.bindTexture(gl.TEXTURE_2D, map); [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]].forEach(([k, v]) => gl.texParameteri(gl.TEXTURE_2D, k, v)); return map; });
      pane.where = { a: at('a'), b: at('b'), m: at('m'), t: at('t'), s: at('s'), k: at('k'), g: at('g'), ga: at('ga'), gb: at('gb') }; gl.uniform1i(pane.where.m, 2); gl.pixelStorei(gl.UNPACK_ALIGNMENT, 1); gl.texImage2D(gl.TEXTURE_2D, 0, gl.LUMINANCE_ALPHA, 1, 1, 0, gl.LUMINANCE_ALPHA, gl.UNSIGNED_BYTE, new Uint8Array([128, 128])); pane.held = [-1, -1]; pane.pair = -1; return true;
    };
    // the picture goes to whichever of the two places does not hold the other one
    const hold = (i, map, keep) => { let k = pane.held.indexOf(i); if (k >= 0) return k; k = pane.held[0] === keep ? 1 : 0; gl.activeTexture(gl.TEXTURE0 + k); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, map); pane.held[k] = i; return k; };
    pane.draw = (i, one, two, t, flow, glass) => {
      if (gl.isContextLost()) return false; if (canvas.width !== one.width) { canvas.width = one.width; canvas.height = one.height; } gl.viewport(0, 0, canvas.width, canvas.height);
      const a = hold(i, one, two ? i + 1 : -1); const b = two ? hold(i + 1, two, i) : a;
      if (two && flow && pane.pair !== i) { gl.activeTexture(gl.TEXTURE2); gl.texImage2D(gl.TEXTURE_2D, 0, gl.LUMINANCE_ALPHA, flow.w, flow.h, 0, gl.LUMINANCE_ALPHA, gl.UNSIGNED_BYTE, flow.map(i)); pane.pair = i; }
      const w = pane.where; gl.uniform1i(w.a, a); gl.uniform1i(w.b, b); gl.uniform1f(w.t, two ? t : 0); const k = two && flow ? flow.s[i] : 0; gl.uniform2f(w.s, k, k * canvas.width / canvas.height);
      const does = two && flow?.k?.[i]; const c = does && glass?.[i]; const d = does && glass?.[i + 1]; if (c && d) { const put = (to, q) => gl.uniformMatrix3fv(to, false, new Float32Array([q[0], q[3], q[6], q[1], q[4], q[7], q[2], q[5], q[8]])); put(w.ga, square(c)); put(w.gb, square(d)); put(w.g, back(square(c.map((v, n) => v + (d[n] - v) * t)))); const more = does[0] > 1 && does[0] < 4 ? 0.035 * Math.sign(does[2] - does[1]) : 0; gl.uniform4f(w.k, does[0], does[1] - more, (does[2] || 0) + more, Math.max(0.2, does[3] || 0)); } else gl.uniform4f(w.k, 0, 0, 1, 1);
      gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4); return true;
    };
    pane.forget = () => { pane.held = [-1, -1]; pane.pair = -1; };
    return pane.set() ? pane : null;
  }
  async function movement(address, stop) {
    if (!window.DecompressionStream) return null; const answer = await fetch(address, { signal: stop.signal }); if (!answer.ok) return null;
    const all = new Uint8Array(await new Response(answer.body.pipeThrough(new DecompressionStream('deflate'))).arrayBuffer()); const long = new DataView(all.buffer).getUint32(0); const head = JSON.parse(new TextDecoder().decode(all.subarray(4, 4 + long)));
    const [w, h] = head.g; const one = w * h; const from = 4 + long; const out = new Uint8Array(one * 2); let last = -1;
    const map = (i) => { if (i === last) return out; last = i; for (let c = 0; c < 2; c += 1) for (let y = 0, q = from + (i * 2 + c) * one; y < h; y += 1) for (let x = 0, row = 0; x < w; x += 1, q += 1) { row += all[q]; const k = (y * w + x) * 2 + c; out[k] = row + (y ? out[k - w * 2] : 128); } return out; };
    return { w, h, s: head.s, k: head.k, map };
  }

  // ---- A roll: the pictures of one camera move, a few first, then the ones between them, so it can be used before all of it is here. The first half is x.roll, the rest x.more: two plain files, because a filter on the way may compress a file anew, and then a part of it asked for by its bytes cannot be read.
  // The file: four bytes with the length of the heading, the heading (JSON: n, half, w, h, order, size, and what the page must know of each picture), the pictures.
  const QUIET = 9000;
  async function bring(address, stop, got, before = null) {
    let timer = 0; const wait = () => { clearTimeout(timer); timer = setTimeout(() => stop.abort(), QUIET); };
    try {
      wait(); const answer = await fetch(address, { signal: stop.signal }); if (!answer.ok) throw new Error('roll');
      const reader = answer.body.getReader(); let store = new Uint8Array(1 << 20); let have = 0; let at = 0; let { head, next } = before || { head: null, next: 0 }; const all = () => (before ? head.n : head.half);
      for (;;) {
        const { done, value } = await reader.read(); if (done) break; wait();
        if (have + value.length > store.length) { const more = new Uint8Array(Math.max(store.length * 2, have + value.length)); more.set(store.subarray(0, have)); store = more; }
        store.set(value, have); have += value.length;
        if (!head && have >= 4) { const long = new DataView(store.buffer).getUint32(0); if (have >= 4 + long) { head = JSON.parse(new TextDecoder().decode(store.subarray(4, 4 + long))); at = 4 + long; got(head); } }
        while (head && next < all() && have >= at + head.size[next]) { got(head, head.order[next], new Blob([store.slice(at, at + head.size[next])], { type: 'image/avif' }), next + 1); at += head.size[next]; next += 1; }
      }
      if (!head || next < all()) throw new Error('short'); return next < head.n ? { head, next } : null;
    } finally { clearTimeout(timer); }
  }
  const sharp = async (blob, less) => {
    if (window.createImageBitmap) { try { return await (less ? createImageBitmap(blob, { resizeWidth: less[0], resizeHeight: less[1], resizeQuality: 'low' }) : createImageBitmap(blob)); } catch { /* an older Safari: by way of an image */ } }
    const img = new Image(); img.src = URL.createObjectURL(blob); try { await img.decode(); } finally { URL.revokeObjectURL(img.src); } return img;
  };
  // one roll after another, and always the one nearest to where the visitor is
  // nobody pays for what they never come to see: until the page is moved for the first time there is only the first film and the opening half of the second
  const moved = new Promise((ok) => { const go = () => { if (scrollY > 2) { ok(); ['scroll', 'load'].forEach((name) => removeEventListener(name, go)); } }; ['scroll', 'load'].forEach((name) => addEventListener(name, go, { passive: true })); go(); });
  const waiting = []; let going = false; const inTurn = async (canvas, go, later = 0) => {
    waiting.push({ go, far: () => { const q = (canvas.by || canvas.parentElement).getBoundingClientRect(); return later * 3 * innerHeight + (q.bottom < 0 ? -2 * q.bottom : Math.max(0, q.top)); } }); if (going) return; going = true; await new Promise((ok) => { setTimeout(ok, 120); });
    while (waiting.length) { waiting.sort((a, b) => a.far() - b.far()); try { await waiting.shift().go(); } catch { /* the next one all the same */ } } going = false;
  };

  let read = false; let blind = false;
  // Between a and b lies something that cannot stand half way: half of one page beside half of the next. While the hand moves it stands where the page stands. When the hand has let go (settles) it goes to one end or
  // the other by the place alone, on past the first quarter and otherwise back, so the same place of the page always rests on the same picture, whichever way it was reached; and the next movement goes on from there. has is where it is now.
  const through = (p, a, b, has, settles) => { if (p <= a || p >= b) return p; const down = heading > 0; return settles ? (p < a + (b - a) * 0.25 ? a : b) : down ? Math.max(p, Math.min(b, has)) : Math.min(p, Math.max(a, has)); };
  function roll(box, name, { after = null, rest = 0 } = {}) {
    const canvas = document.createElement('canvas'); canvas.className = 'cine'; canvas.setAttribute('aria-hidden', 'true');
    const pane = 'nogl' in root.dataset ? null : lens(canvas); const pen = pane ? null : canvas.getContext('2d', { alpha: false });
    if (pane) { canvas.addEventListener('webglcontextlost', (e) => { e.preventDefault(); canvas.classList.remove('is-on'); }); canvas.addEventListener('webglcontextrestored', () => { if (pane.set()) { film.drawn = -1; film.on = false; wake(); } }); }
    if (after) after.after(canvas); else box.append(canvas);
    const film = { name, canvas, head: null, on: false, x: 0, goal: 0, drawn: -1, ready: false, seen: false, least: { friday: 1500, days: 2000, kedusha: 1100, window: 1500, compass: 1200, shelf: 2900, watch: 900, sink: 1500 }[name] || 700 };
    // where on the way each picture stands. Most films have them evenly; one that needs more of them where a page slides over the glass says it in its heading (at: a share of the whole way for every picture)
    film.last = () => (film.head.main || film.head.n) - 1; // beyond it lie the pictures of the passage into the next scene: from 1 to 2
    film.when = (x) => { const n = film.last(); if (x > n) return 1 + (x - n) / (film.head.n - 1 - n); const at = film.head.at; if (!at) return x / n; const i = Math.max(0, Math.min(n - 1, Math.floor(x))); return at[i] + (at[i + 1] - at[i]) * (x - i); };
    film.place = (u) => { const n = film.last(); if (u > 1 && film.head.n - 1 > n) return n + Math.min(1, u - 1) * (film.head.n - 1 - n); u = Math.min(1, u); const at = film.head.at; if (!at) return u * n; let a = 0; let b = n; while (b - a > 1) { const m = (a + b) >> 1; if (at[m] <= u) a = m; else b = m; } return a + clamp((u - at[a]) / (at[b] - at[a])); };
    let blobs = []; let clear = new Map(); let busy = new Set(); let set = ''; let way = 1; let fresh = 0; const KEEP = modest ? 12 : 22; const HANDS = 3; let stride = 1; /* how many pictures it goes on by at a time */
    const drop = (i) => { clear.get(i)?.close?.(); clear.delete(i); };
    film.due = () => set !== '' && set !== 'none' && performance.now() - sought < 8000; let sought = 0; // its pictures are on their way: until they are here the words stay with the still
    film.halt = () => { if (set === 'none') return; set = 'none'; film.stop?.abort(); film.ready = film.on = false; canvas.classList.remove('is-on'); film.lost?.(); };
    film.load = () => {
      const mine = cut(); if (set === mine) return; set = mine; film.stop?.abort(); const stop = film.stop = new AbortController();
      [...clear.keys()].forEach(drop); blobs = []; busy = new Set(); film.ready = false; film.head = null; film.drawn = -1; film.on = false; film.flow = null; pane?.forget(); canvas.classList.remove('is-on'); sought = performance.now();
      if (thin() || !live() || blind) { set = blind ? 'none' : ''; return; }
      higher(); const got = (head, i, blob, count) => {
        if (set !== mine) return;
        if (blob === undefined) { film.head = head; canvas.width = head.w; canvas.height = head.h; blobs = new Array(head.n); return; }
        blobs[i] = blob;
        // a browser that cannot read the pictures keeps the stills, and is not made to pay for the films
        if (!read) { read = true; sharp(blob).then((map) => map.close?.(), () => { blind = true; runs.forEach((one) => one.film?.halt?.()); }); }
        // every second picture is here: enough to follow the hand. It sets out from the still, so nothing jumps.
        if (!film.ready && count >= Math.min(head.half, head.n / 2)) { film.ready = true; const look = film.seen && !film.near; film.x = film.place(look ? rest : film.goal); fresh = look ? performance.now() : 0; wake();
          if (pane) movement('assets/roll/' + name + '-' + mine + '.flow?v=' + V, stop).then((flow) => { if (set === mine && flow) { film.flow = flow; wake(); } }).catch(() => {}); }
      };
      // half of it first, and the other half when the scenes near by have their first halves too
      const part = (before, later) => inTurn(canvas, () => Promise.resolve(set !== mine || stop.signal.aborted ? null : bring('assets/roll/' + name + '-' + mine + (before ? '.more' : '.roll') + '?v=' + V, stop, got, before)).then((left) => { if (left) (film.first ? Promise.resolve() : moved).then(() => part(left, 1)); }).catch(() => { if (!film.ready && set === mine) { set = 'none'; film.lost?.(); } }), later); part(null, 0);
    };
    // on a tall screen the sky, the wall and the leather go on above the picture: a strip of small pictures from the same camera, UP widths above it and IN into it
    const IN = 0.22; const ROOMS = { window: 19, dawn: 9, kedusha: 20, days: 36 }[name] || 0; const MORE = name === 'days' ? 20 : 0; /* those of the passage; on a wide screen the days need no others */ const broad = name === 'kedusha' || MORE; const rooms = ROOMS + MORE; const own = () => (MORE && !tall.matches ? 0 : ROOMS); const UP = () => (tall.matches ? 1.05 : 0.6); const airy = () => film.above === cut_(); const cut_ = () => (tall.matches ? 'tall' : 'wide'); let above = null; const sheet = document.createElement('canvas');
    const higher = () => { const which = cut_(); if (!rooms || above?.which === which || !(tall.matches || broad)) return; const strip = above = new Image(); above.which = which; film.above = ''; above.onload = () => { if (above !== strip) return; film.above = which; if (last_) film.sit(film.at); film.along?.(); }; above.onerror = () => {}; above.src = 'assets/room/' + name + (which === 'wide' ? '-desk' : '') + '.avif?v=' + V; };
    const BLUR = [[0, 0], ...[1.1, 2.3].flatMap((far, k) => Array.from({ length: 6 + k * 6 }, (_, i, n = 6 + k * 6) => [Math.cos((i / n) * 6.2832) * far, Math.sin((i / n) * 6.2832) * far]))];
    // The same room once more, small and out of focus, over the whole stage: on a tall screen it goes on above and below the picture, and it is what is left when the camera lets go of the focus.
    let wall = null; let lit = false; const rough = document.createElement('canvas'); rough.width = 40; let wallAt = -9; let last_ = null; const paint = (map, wide_, high) => {
      if (!wall) return; last_ = [map, wide_, high]; const at = film.at; if (!at) return; const ink = rough.getContext('2d'); const k = rough.width / at.W; const ratio = wide_ / high; const h = Math.max(at.h, at.w / ratio) * k; const w = h * ratio; const x = at.x * k + (at.w * k - w) * at.px; const y = at.y * k + (at.h * k - h) * at.py; const { width: W, height: H } = rough;
      ink.fillStyle = '#0d0a06'; ink.fillRect(0, 0, W, H); ink.drawImage(map, 0, 0, wide_, high, x, y, w, h);
      if (y > 0.5) { ink.save(); ink.translate(0, y); ink.scale(1, -1); ink.drawImage(map, 0, 0, wide_, high * 0.09, x, -1, w, y + 1); ink.restore(); }
      const low = y + h; if (low < H - 0.5 && lit) { ink.fillStyle = '#0b0d07'; ink.fillRect(0, low, W, H - low); } else if (low < H - 0.5) { ink.save(); ink.translate(0, H); ink.scale(1, -1); ink.drawImage(map, 0, high * 0.94, wide_, high * 0.06, x, 0, w, H - y - h + 1); ink.restore(); const fall = ink.createLinearGradient(0, low - 1, 0, Math.min(H, low + 9)); fall.addColorStop(0, 'rgba(13,10,6,0)'); fall.addColorStop(1, 'rgba(13,10,6,0.88)'); ink.fillStyle = fall; ink.fillRect(0, low - 1, W, H - low + 1); }
      // out of focus: the small picture laid over itself a little to every side, once for each picture of the film. A filter would do it again for every movement of the page, and a small phone cannot
      const soft = wall.getContext('2d'); const S = wall.width / W; soft.globalCompositeOperation = 'source-over'; BLUR.forEach(([dx, dy], i) => { soft.globalAlpha = 1 / (i + 1); soft.drawImage(rough, dx * S, dy * S, wall.width, wall.height); });
      const gone_ = film.drawn >= 0 && film.head ? film.when(film.drawn) : rest; const thick = own() ? 1 : clamp((gone_ - 1) * 6); // on a wide screen the small pictures of the room are those of the passage alone, and come in with it
      if (airy() && thick > 0) {
        const e = wall.width / at.W / 1.02; const wide = h / k * ratio; const left = at.x + (at.w - wide) * at.px; const roof = at.y + (at.h - h / k) * at.py; const cells = own() + MORE; const cell = above.naturalWidth / cells; const tallness = above.naturalHeight; const way_ = gone_; const place = way_ > 1 && MORE ? own() + (way_ - 1) * (MORE - 1) : clamp(way_) * Math.max(0, (own() || 1) - 1); const a = Math.floor(place); const pen_ = sheet.getContext('2d'); sheet.width = cell; sheet.height = tallness;
        const lead = film.head?.lead; const n_ = a - own(); const t_ = place - a; const [gx, gy] = lead && n_ >= 0 && lead[n_ + 1] ? [0, 1].map((c) => (lead[n_ + 1][c] - lead[n_][c]) * cell) : [0, 0]; /* on the way to the next scene the camera tilts: what stands in the room goes with it from one small picture to the next */
        const lay_ = (i, x, y) => pen_.drawImage(above, i * cell, 0, cell, tallness, x, y, cell, tallness); lay_(a, 0, 0); if (gx || gy) lay_(a, gx * t_, gy * t_); if (t_ > 0) { pen_.globalAlpha = t_; lay_(Math.min(cells - 1, a + 1), -gx * (1 - t_), -gy * (1 - t_)); pen_.globalAlpha = 1; }
        const out = pen_.createLinearGradient(0, tallness * (1 - 0.7 * IN / (UP() + IN)), 0, tallness); out.addColorStop(0, '#000'); out.addColorStop(1, 'transparent'); pen_.globalCompositeOperation = 'destination-in'; pen_.fillStyle = out; pen_.fillRect(0, 0, cell, tallness);
        soft.globalAlpha = thick; const y0 = (roof - UP() * wide) * e; if (y0 > 0) soft.drawImage(sheet, 0, 0, cell, 2, left * e, 0, wide * e, y0 + 1); soft.drawImage(sheet, left * e, y0, wide * e, (UP() + IN) * wide * e);
      } else if (lit) { soft.globalCompositeOperation = 'lighter'; soft.globalAlpha = 0.7; soft.drawImage(wall, 0, 0); } soft.globalAlpha = 1;
    };
    film.room = (act, see) => {
      wall = document.createElement('canvas'); wall.className = 'wall'; wall.width = 120; wall.height = 240; rough.height = 80; lit = act.matches('.act--gold'); wall.setAttribute('aria-hidden', 'true'); wall.act = act; wall.see = see; act.prepend(wall); const still = see.querySelector('img:not(.glass img)'); if (!still) return;
      const first = () => still.decode().then(() => { if (!film.on && still.naturalWidth > 64) paint(still, still.naturalWidth, still.naturalHeight); }).catch(() => {}); if (still.complete) first(); still.addEventListener('load', first);
    };
    film.sit = (at) => { film.at = at; if (!at) return; if (!wall) return; const h = Math.max(20, Math.round(40 * at.H / at.W)); const fine = airy() ? 320 : 120; if (rough.height !== h || wall.width !== fine) { rough.height = h; wall.width = fine; wall.height = Math.round(h * fine / 40); } wallAt = -9; if (last_) { const map = film.on ? clear.get(Math.round(film.drawn)) : last_[0].naturalWidth > 64 ? last_[0] : null; if (map) try { paint(map, map.naturalWidth || map.width, map.naturalHeight || map.height); } catch { /* the next picture paints it */ } } };
    film.wall = () => wall;
    const nearest = (i, reach) => { for (let d = 0; d <= reach; d += 1) { if (clear.has(i - d)) return i - d; if (clear.has(i + d)) return i + d; } return -1; };
    const have = (i) => { for (let d = 0; d < 4; d += 1) { if (blobs[i - d]) return i - d; if (blobs[i + d]) return i + d; } return -1; };
    const work = () => {
      const last = film.head.n - 1; const a = Math.floor(film.x); const to = Math.round(film.place(film.goal)); const want = [];
      const add = (i) => { const k = have(Math.max(0, Math.min(last, i))); if (k >= 0 && !want.includes(k)) want.push(k); };
      // where the film goes on by several pictures at a time, only those are opened it will stand on
      const step = Math.max(1, Math.min(4, Math.floor(stride)));
      add(a); if (step === 1) add(a + 1); const side = Math.sign(to - a); if (side) for (let i = a + side, d = 0; d < 9 && i >= 0 && i <= last; i += side, d += 1) if (blobs[i] && d + 1 >= step) { add(i); break; } for (let i = 1; i <= KEEP * 0.6; i += 1) add(a + (way > 0 ? 1 : 0) + way * i * step); add(to); for (let i = 1; i <= 3; i += 1) add(a - way * i);
      for (const i of want) { if (busy.size >= HANDS) break; if (clear.has(i) || busy.has(i)) continue; busy.add(i); const mine = set; const of = blobs;
        sharp(blobs[i], pane && heavy && film.head.w > 600 && [Math.round(film.head.w * 0.5), Math.round(film.head.h * 0.5)]).then((map) => { if (mine !== set || of !== blobs) { map.close?.(); return; } busy.delete(i); clear.set(i, map); wake(); }).catch(() => { busy.delete(i); }); }
      if (clear.size > KEEP) [...clear.keys()].filter((i) => !want.includes(i)).sort((p, q) => Math.abs(q - film.x) - Math.abs(p - film.x)).slice(0, clear.size - KEEP).forEach(drop);
    };
    // a slow phone cannot open every picture a fast hand passes. Then the scene follows a little later, through the pictures it has, and never leaps.
    const onward = (x) => {
      const from = film.drawn; if (from < 0) return x; const side = Math.sign(x - from); if (Math.abs(x - from) < 1.5) return x;
      const far = Math.min(Math.abs(x - from), Math.max(4, film.head.n * 0.06)); const at = from + side * far; const f = Math.floor(at);
      if (clear.has(f) && clear.has(f + 1)) return at;
      let best = from; for (const k of clear.keys()) if ((k - best) * side > 0 && (at - k) * side >= 0) best = k;
      if (best === from) { let next = Infinity; for (const k of clear.keys()) { const d = (k - from) * side; if (d > 0 && d < next) next = d; } if (next < 10 && (next <= Math.abs(x - from) + 1 || !busy.size)) best = from + side * next; }
      return best;
    };
    // where the moving pictures are small ones, the picture it comes to rest on is opened once more, whole
    let asked = -1; const whole = (i) => {
      if (asked === i || !blobs[i]) return; asked = i; const mine = set;
      sharp(blobs[i]).then((map) => { if (mine === set && film.drawn === i && Math.round(film.place(film.goal)) === i) pane.draw(i + 0.5, map, null, 0, null); else asked = -1; map.close?.(); }).catch(() => {});
    };
    // one step towards where the page stands. It rests on a whole picture, so a still page is a sharp page.
    film.step = (dt) => {
      if (!film.ready) return false; if (film.on && !film.near && Math.abs(film.x - film.place(film.goal)) > 0.5) keepsUp(dt);
      // the still is on screen and the scene is about to take over from it: it always sets out from the picture that matches the still, and waits for that one if it has to
      const from = Math.round(film.place(film.home ? film.home() : rest)); const wait = !film.on && film.seen && !film.near;
      if (wait && !clear.has(have(from))) { film.x = from; work(); return true; }
      if (wait && Math.abs(film.x - from) > 1) { film.x = from; fresh = performance.now(); }
      const way_ = film.place(film.goal); const to = rests ? Math.round(way_) : way_; const gap = to - film.x;
      if (!film.seen || film.under) film.x = to; /* nobody sees it under the scene that covers it: there it goes to its place at once */ else if (wait && film.drawn < 0) { /* this first picture is the still's own */ } else { const slow = fresh && performance.now() - fresh < 900 ? 320 : rests ? 130 : 55; const by = gap * (1 - Math.exp(-dt / slow)); const at_ = film.when(film.x); const [ga, gb, gt] = film.gentle?.find((g) => at_ >= g[0] && at_ < g[1]) || [2, 2, 1]; /* what is worth seeing slowly: from, to, and how long it takes */ const most = at_ >= ga && at_ < gb ? (dt * (gb - ga) * film.last()) / gt : (film.x > film.last() ? (dt * (film.head.n - 1 - film.last())) / 1050 : (dt * (film.last() + 1)) / film.least) * (1 + 0.8 * clamp((Math.abs(gap) / film.head.n - 0.3) / 0.35)); /* however the page is thrown, the whole of a scene takes about this long */ stride += (Math.min(most, Math.abs(by)) - stride) * 0.3; film.x = onward(film.x + Math.max(-most, Math.min(most, by))); if (rests && Math.abs(to - film.x) < 0.03) { film.x = to; fresh = 0; } }
      if (film.leapt && film.on && film.seen && film.drawn >= 0) { // after a true jump, to a link or by a key, it does not run through all that lies between. What is on screen stays, words and all, until the picture that is wanted is open
        film.x = to; way = Math.sign(to - film.drawn) || way; work(); if (Math.abs(to - film.drawn) < 2 || performance.now() - film.leapt > 4000) film.leapt = 0; else if (nearest(to, 4) < 0) return true; else film.leapt = 0;
      } else { if (film.on || !film.seen) film.leapt = 0; /* one that is not there yet jumps as soon as it is */ if (gap) way = Math.sign(gap); work(); }
      const a = Math.floor(film.x); const f = film.x - a;
      let i = a; let mix = 0;
      if (clear.has(a) && (f < 0.004 || clear.has(a + 1))) mix = f < 0.004 ? 0 : f; else i = nearest(Math.round(film.x), 10);
      if (mix && heavy && film.on && film.x !== to && Math.abs(film.x - film.drawn) > 0.9) { i = Math.round(film.x); mix = 0; } // where drawing is dear and the film runs, one picture whole and not two for the moment between them
      const faint = heavy && film.on && film.x !== to && Math.abs(i + mix - film.drawn) < 0.2; // where drawing is dear, a step nobody can see is not drawn
      if (i >= 0 && i + mix !== film.drawn && !faint) {
        if (!pane) { pen.globalAlpha = 1; pen.drawImage(clear.get(i), 0, 0, canvas.width, canvas.height); if (mix) { pen.globalAlpha = mix; pen.drawImage(clear.get(i + 1), 0, 0, canvas.width, canvas.height); } } else if (!pane.draw(i, clear.get(i), mix ? clear.get(i + 1) : null, mix, film.flow, film.head.c)) return false;
        film.drawn = i + mix; asked = -1; if (Math.abs(film.drawn - wallAt) >= 1) { wallAt = film.drawn; const map = clear.get(i); paint(map, map.width, map.height); }
        // it takes the place of the still in one go if nobody is looking yet; in view it only comes in where it shows what the still shows, so two moments are never seen through each other
        if (!film.on) { film.on = true; canvas.style.transition = film.near ? 'none' : ''; canvas.classList.add('is-on'); }
      }
      if (rests && film.x === to && film.drawn === to && clear.get(to)?.width < film.head.w) whole(to);
      return !rests || film.x !== to || film.drawn !== to;
    };
    film.sleep = () => { [...clear.keys()].forEach(drop); film.drawn = -1; pane?.forget(); };
    return film;
  }

  // ---- A run: a scene that stays while the page goes on under it. If its words and its picture do not fit one screen together, it is an ordinary part of the page.
  function run(element, { film = null, tell = () => {}, from = 0.7, to = 0.45, first = false, way = null, hold = null, watch = element, start = 0, pace = null, pics = null, then: after = null, soon = null, pass = [0.8, 0.25] }) {
    const act = element.querySelector('.act__stage') || element; const see = element.querySelector('.act__see'); if (see && film) film.room(act, see);
    const one = { element, act, see, film, tell, start, pics, after_all: after, u: -1, top: 0, high: 0, tall: 0, pinned: false };
    // on the smallest phones the words and the picture do not fit one screen. There the words go by first, and then the picture alone has the screen for as long as its film needs
    const line = act.matches('.act--open') && act.querySelector(':scope > .act__foot'); /* the hour under the candles stays with them */ let stay = null; one.stays = () => { const go = Boolean(act.dataset.stay && window.CSS?.supports?.('overflow', 'clip') && film && live() && !one.pinned && tall.matches && innerWidth < 500 && see.offsetHeight + (line ? line.offsetHeight : 0) <= innerHeight); if (go && !stay) { stay = document.createElement('div'); stay.className = 'stay'; stay.style.setProperty('--stay', act.dataset.stay); (line || see).after(stay); } element.classList.toggle('is-staying', go); one.stay = go ? stay : null; };
    const paced = (t) => (pace && one.pinned ? pace(t) : t); let gaps_ = null; let of_ = -1; // the gaps of the film (film.gaps) on the way of the page: before the pace
    const run_ = (t, L) => { if (!film?.gaps) return paced(t); if (of_ !== Boolean(one.pinned)) { of_ = Boolean(one.pinned); const find = (p) => { let a = 0; let b = 1; for (let i = 0; i < 24; i++) { const m = (a + b) / 2; if (start + (1 - start) * paced(m) < p) a = m; else b = m; } return (a + b) / 2; }; gaps_ = film.gaps.map((g) => g.map(find)).filter(([a, b]) => b > a + 1e-4); } return paced(tight(t, gaps_, L, film.stays?.length === gaps_.length + 1 ? film.stays : null)); }; // film.stays: how long each stop is to be beside the others
    one.fit = () => { one.fit_(); one.stays(); };
    one.fit_ = () => {
      element.classList.remove('is-pinned', 'is-staying'); element.classList.toggle('is-flow', live()); if (!live()) { one.pinned = false; return; }
      if (hold && hold()) { one.pinned = false; return; }
      element.classList.remove('is-flow'); const room = act.dataset.room ? Number(act.dataset.room) : 0; // measured as it would stand when pinned: the words, the line under the picture, and enough picture to be worth looking at
      element.classList.add('is-pinned'); act.style.setProperty('--under', (act.querySelector(':scope > .act__foot')?.offsetHeight || 0) + 'px'); /* the line under the picture as high as it is now, not as it was at the last look */ const words = [...act.querySelectorAll(':scope > .act__say, :scope > .act__foot, :scope > .tooled > .nusach')].filter((e) => getComputedStyle(e).display !== 'none');
      const need = words.reduce((sum, e) => sum + e.offsetHeight, 0) + 24 + (tall.matches ? Math.max(210, Math.min(innerWidth * (room || 0.72), 420)) : act.matches('.act--gold') ? 300 : -24);
      one.pinned = need <= Math.min(innerHeight, root.clientHeight) && !(tall.matches && act.dataset.full && see.offsetHeight < act.dataset.full * innerWidth * (innerWidth < 350 ? 1 : 0.8)); element.classList.toggle('is-pinned', one.pinned); element.classList.toggle('is-flow', !one.pinned);
      // a short screen is no stage: there the scene is a part of the page like any other, and its film goes on as it passes
    };
    one.measure = () => { const r = (one.pinned ? element : watch).getBoundingClientRect(); // where the picture stands beside a whole section, it is that section that is in view or not
      const spare = one.pinned ? lag : 0; /* the room it is given beyond its own stretch, before and after: see .is-under */ one.top = r.top + scrollY + (one.under ? spare : 0) + (one.early || 0) /* what it is there before its own time (evening) */; one.high = r.height - (one.under ? spare : 0) - (one.early || 0) - (one.lift ? spare : 0); one.tall = one.pinned ? act.offsetHeight : 0; const s = see.getBoundingClientRect(); one.seeHigh = s.height; if (one.stay) act.style.setProperty('--after', (line ? line.offsetHeight + 18 : Math.max(0, act.getBoundingClientRect().bottom - one.stay.getBoundingClientRect().bottom)).toFixed(1) + 'px'); /* what comes after it never slides over it: it lets go before */ one.seeTop = one.stay ? one.stay.getBoundingClientRect().top + scrollY - s.height - (line ? line.offsetHeight + 18 : 0) : s.top + scrollY; const under = act.querySelector(':scope > .act__foot'); act.style.setProperty('--under', (under ? under.offsetHeight : 0) + 'px'); act.style.setProperty('--room', Math.max(0, Math.round(s.top - act.getBoundingClientRect().top)) + 'px'); };
    one.step = (page, y, vh, dt) => {
      const at = one.top - page; if (soon && at < vh * 3) { soon(); soon = null; } const kept = joins.some((j) => (j.moving || j.due) && (j.one === one || j.two === one)); const seen = kept || (at < vh * 1.5 + (one.early || 0) /* it is there before its own time, and so it is minded before */ && at + one.high > -vh * 1.2); if (film) film.near = at > vh || at + one.high < 0; const was = one.seen; one.seen = seen;
      if (!seen) { if (film) { film.seen = false; if (was) film.sleep(); } if (was === undefined || was) { one.goal = at > 0 ? start : 1; tell(one.goal); if (film) film.goal = one.goal; one.off?.(at > 0); one.prelude?.(null, at > 0); } return false; }
      let a; let b; const own = way && way(page, vh, one, y, settles);
      if (own) [a, b] = own; else if (one.pinned) { a = first ? 0 : one.before ? one.top + one.before.long * (one.before.kind === 'lay' ? 0.38 : one.before.exact ? 0.97 : 0.88)  : one.top - (one.early ? 0 : vh * from); b = one.after_ ? one.after_.two.top + (one.after_.exact ? -vh * 0.05 : one.after_.long * 0.1) : one.top + one.high - one.tall + vh * to; } else if (one.stay) { a = one.seeTop - vh * 0.35; b = one.seeTop - (vh - one.seeHigh) / 2 + one.stay.offsetHeight; } else { a = first ? 0 : one.seeTop - vh * pass[0]; b = one.seeTop + one.seeHigh - vh * pass[1]; }
      const p = one.after_?.exact && one.after_.q > 0 && one.after_.q < 1 ? 1 : one.before && one.before.q > 0 && one.before.q < (one.before.kind === 'lay' ? 0.82 : 1) ? (one.before.exact ? 0 : start) : /* what a passage is still uncovering stands at its beginning, picture and words */ start + (1 - start) * (own?.[2] ?? run_(clamp((y - a) / Math.max(1, b - a)), b - a)); one.goal = p;
      let more = Boolean(one.prelude?.(y, dt, settles, page)); let u = p;
      if (film) { film.goal = one.after_?.kind === 'down' && one.after_.q > 0 ? 1 + (one.leaf_ = through(clamp(one.after_.q / DOWN), ...LEAF_(), one.leaf_ ?? one.after_.q, settles)) /* the page on its glass is the one or the other: nobody stops between them */ : film.whole_ ? film.whole_(p, calms) : p; film.seen = true; film.under = one.before?.q <= 0 || one.after_?.q >= 1; more = film.step(dt) || more; if (film.ready) u = film.when(film.on && film.drawn >= 0 && (film.leapt || Math.abs(film.drawn - film.x) > 2.5) ? film.drawn : film.x); else if (film.holds && film.due()) u = 0; }
      // the phone may have gone ahead over the still while the film was on its way. The film then comes after it from its beginning; the day on the phone waits for it there and never runs back
      if (first && film) { if (!film.ready) one.ahead = p; else if (one.ahead) { if (u >= Math.min(one.ahead, p) - 0.004 || !film.seen) one.ahead = 0; else { one.ahead = u = Math.min(one.ahead, p); } } }
      const only = Boolean(one.before && one.before.q > 0 && one.before.q < 1); if (u !== one.u || film?.drawn !== one.shows || only !== one.only) { one.u = u; one.shows = film?.drawn; one.only = only; one.told = only && !behind(one) ? 0 : u; tell(one.told); } // what lies on the picture goes by the picture that is really there
      // what moves without a film follows the scroll the same way: quickly, and never in steps
      if (one.also) { one.v ??= p; const gap = p - one.v; one.v = Math.abs(gap) < 0.0006 ? p : one.v + gap * (1 - Math.exp(-dt / 45)); if (one.v !== one.w || film?.drawn !== one.x || one.busy || one.calm !== settles) { one.w = one.v; one.x = film?.drawn; one.calm = settles; one.also(one.v, one, dt, settles); } if (one.v !== p || one.busy) more = true; }
      camera(one, u);
      // what goes on after the last picture, on the same screen
      if (after && one.pinned) { const far = clamp((y - a) / Math.max(1, b - a)); const go_ = after.way ? after.way(far) : far; const raw = after.gap ? through(go_, ...after.gap, one.on ?? go_, settles) : go_; one.on = one.on === undefined || !film.on ? raw : one.on + Math.max(-dt / 900, Math.min(dt / 900, (raw - one.on) * (1 - Math.exp(-dt / 95)))); if (Math.abs(raw - one.on) < 0.0008) one.on = raw; after(film.on && film.x >= film.last() - 0.01 ? one.on : 0, one); if (one.lens) camera(one, u); if (one.on !== raw) more = true; }
      return more;
    };
    runs.push(one); if (film) { const place = runs.length; film.first = place === 1; near(watch, first ? '0px' : '2600px', () => { (place < 3 ? Promise.resolve() : moved).then(() => { one.close = true; settled(film.load); }); }); }
    return one;
  }
  // a quick hand going up may be at the passage before a scene while its film is still far from its beginning: its words are those of the picture that is there
  const behind = (one) => Boolean(one.film?.on && one.film.drawn >= 0 && one.film.when(one.film.drawn) > one.start + 0.06);
  const settled = (go) => { const run_ = () => setTimeout(go, 60); if (document.readyState === 'complete') run_(); else addEventListener('load', run_, { once: true }); };

  // ---- From one scene to the next. Every passage has a cause of its own, one that a camera in a real house would meet: night falls round the lit phone and day comes up; the camera goes
  // into the page and out of it; the leather turns out to be the cover of the siddur on the sill; it goes past the wall into the next room; it lets go of the focus and finds the books. Two pictures
  // are never seen through each other, the words of one scene are gone before the words of the next are there, and like everything here it stands where the scroll stands.
  const SHORT = () => (tall.matches ? 110 : 150);
  // where on its way (t, 0 to 1, over L points of the page) a scene has to be for the gaps to take a short stretch each: the gaps are given in the same measure
  const tight = (t, gaps, L, stays, brief = SHORT()) => { // stays: how long each stop between them is to be beside the others; without it they keep their own shares
    if (t >= 1) return 1; const short = gaps.map(([a, b]) => Math.min(b - a, brief / Math.max(1, L))); const left = 1 - short.reduce((s, w) => s + w, 0); const free = gaps.map(([a], i) => a - (i ? gaps[i - 1][1] : 0)); free.push(1 - (gaps.length ? gaps[gaps.length - 1][1] : 0)); const share = stays || free; const sum = share.reduce((s, v) => s + v, 0);
    let from = 0; let at = 0; for (let i = 0; i <= gaps.length; i++) { const w = (left * share[i]) / sum; if (t <= from + w || i === gaps.length) return Math.min(1, at + (free[i] * (t - from)) / (w || 1)); from += w; at += free[i]; if (t < from + short[i]) return at + ((gaps[i][1] - gaps[i][0]) * (t - from)) / short[i]; from += short[i]; at = gaps[i][1]; } return 1; };
  const pacer = (points) => (p) => { let i = 1; while (i < points.length - 1 && p > points[i][0]) i += 1; const [a, u] = points[i - 1]; const [b, v] = points[i]; return u + (v - u) * clamp((p - a) / (b - a)); }; // where the visitor is given longer, and where less
  const joins = []; const made = (name) => { const e = document.createElement('div'); e.className = name; e.setAttribute('aria-hidden', 'true'); return e; }; const dusk = made('dusk'); const gleam = made('gleam'); const foil = made('foil'); const slab = made('slab'); slab.innerHTML = '<img alt="" width="402" height="874" data-src="assets/app/zman-a.avif" /><i></i>'; foil.append(document.createElement('i')); gleam.append(document.createElement('i'));
  const mix = (a, b, t) => a.map((v, i) => v + (b[i] - v) * t); const form = () => (tall.matches ? 'port' : 'desk');
  const spot = (one, points) => { const ratio = one.pics[form()][0]; const { x, y, w, h } = one.frame; const high = Math.max(h, w / ratio); const wide_ = high * ratio; const [px, py] = one.place; return points.map((v, i) => (i % 2 ? y + (h - high) * py + v * high : x + (w - wide_) * px + v * wide_)); }; // from parts of the picture to points of the stage
  // where the glass is in the picture that is really on the screen: behind a fast hand a film is not yet where it is going, and a passage takes hold of the phone where it is
  const glass = (one, spare) => { const f = one.film; const c = f?.head?.c; if (!c || !f.on || !(f.drawn >= 0)) return spare; const i = Math.min(c.length - 1, Math.floor(f.drawn)); return mix(c[i], c[Math.min(c.length - 1, i + 1)], f.drawn - i); };
  // the 3 x 3 that lays a square of one onto four corners, and its way back
  const square = ([x0, y0, x1, y1, x2, y2, x3, y3]) => { const dx1 = x1 - x2; const dx2 = x3 - x2; const sx = x0 - x1 + x2 - x3; const dy1 = y1 - y2; const dy2 = y3 - y2; const sy = y0 - y1 + y2 - y3; const d = dx1 * dy2 - dx2 * dy1; const g = (sx * dy2 - dx2 * sy) / d; const h = (dx1 * sy - sx * dy1) / d; return [x1 - x0 + g * x1, x3 - x0 + h * x3, x0, y1 - y0 + g * y1, y3 - y0 + h * y3, y0, g, h, 1]; };
  const back = ([a, b, c, d, e, f, g, h, i]) => [e * i - f * h, c * h - b * i, b * f - c * e, f * g - d * i, a * i - c * g, c * d - a * f, d * h - e * g, b * g - a * h, a * e - b * d];
  const times = (m, n) => [0, 1, 2].flatMap((r) => [0, 1, 2].map((c) => m[r * 3] * n[c] + m[r * 3 + 1] * n[c + 3] + m[r * 3 + 2] * n[c + 6]));
  const lay3 = (e, m) => { const [a, b, c, d, f, g, h, i, k] = m.map((v) => v / m[8]); e.style.transformOrigin = '0 0'; e.style.transform = 'matrix3d(' + [a, d, 0, h, b, f, 0, i, 0, 0, 1, 0, c, g, 0, k].map((v) => v.toFixed(8)).join(',') + ')'; };
  const carry = (one, from, here, full) => { const shift = (q) => q.map((v, i) => v - (i % 2 ? one.frame.y : one.frame.x)); let m = times(square(shift(here)), back(square(shift(from)))); if (full) { /* the right edge of the picture never comes into the screen: it moves over by what is missing */ const { w, h } = one.frame; const miss = w + 1 - Math.min(...[0, h].map((y) => (m[0] * w + m[1] * y + m[2]) / (m[6] * w + m[7] * y + m[8]))); if (miss > 0) { here.forEach((v, i) => { if (i % 2 === 0) here[i] = v + miss; }); m = times([1, 0, miss, 0, 1, 0, 0, 0, 1], m); } } one.layers.forEach((e) => lay3(e, m)); follow(one, m); }; // brings what stands on one set of corners onto another, and the room with it
  // the room above goes with the picture, about the same point; its box is 1.02 of the stage, which its drawing allows for
  const follow = (one, m) => { if (!one.film) return; one.film.along = () => follow(one, m); const wall = one.film.above && one.film.wall(); if (!wall) return; const { x, y } = one.frame; const S = 1.02; const put = (a, b, z) => [z, 0, a, 0, z, b, 0, 0, 1]; lay3(wall, times(put(0, 0, 1 / S), times(put(x, y, 1), times(m, times(put(-x, -y, 1), put(0, 0, S)))))); };
  const zoom = (one, [cx, cy], [tx, ty], k) => { const { x, y } = one.frame; one.layers.forEach((e) => { e.style.transformOrigin = '0 0'; e.style.transform = 'translate(' + (tx - x - (cx - x) * k).toFixed(2) + 'px,' + (ty - y - (cy - y) * k).toFixed(2) + 'px) scale(' + k.toFixed(5) + ')'; }); follow(one, [k, 0, tx - x - (cx - x) * k, 0, k, ty - y - (cy - y) * k, 0, 0, 1]); };
  // where a scene has a camera of its own, it is there whenever no passage has the scene in hand
  const camera = (one, u) => { const trails = Boolean(one.trail && one.lens && one.layers && one.after_?.q > 0); if (one.trail) one.act.classList.toggle('is-trailing', trails); if (trails) one.lens(one, 1); /* its page lies on the glass until the film has come to the passage's own pictures, which have it themselves */ if (!one.lens || !one.layers || one.before?.q < 1 || one.after_?.q > 0) { one.z = -1; return; } const [px_, py, z] = one.pinned ? one.lens(one, u) : [0, 0, 1]; const px = Math.min(one.frame.x + one.frame.w, Math.max(one.frame.x, px_)); /* a point outside the picture would draw its edge into the screen */ if (z !== one.z) { one.z = z; if (z > 1) zoom(one, [px, py], [px, py], z); else loose(one); } };
  // Where words stand above a picture its upper edge is soft (style.css). When the words have gone and the camera goes on into the picture, the edge opens: k = 1 as it stands, 0 whole
  const veil = (one, k) => { const cine = one.film?.canvas; if (!cine || !one.soft) return; const on = k < 1; if (!on && !one.veiled) return; one.veiled = on; one.see.style.maskImage = one.see.style.webkitMaskImage = on ? 'none' : ''; const { above, tall: h_, own } = one.soft; const m = on ? 'linear-gradient(transparent ' + Math.max(2, above * k).toFixed(1) + 'px, #000 ' + ((above + h_ * 0.09) * k + 26 * (1 - k)).toFixed(1) + 'px, #000 ' + (own * 0.94 * (1 - k) + (above + h_ * 0.93) * k).toFixed(1) + 'px, transparent ' + (own * (1 - k) + (above + h_) * k).toFixed(1) + 'px)' : ''; one.layers.forEach((e) => { if (!e.matches('.pane')) { e.style.maskImage = e.style.webkitMaskImage = m; e.style.maskRepeat = e.style.webkitMaskRepeat = on ? 'no-repeat' : ''; e.style.clipPath = on ? 'none' : ''; /* the mask is clear there itself; clip and mask ending on one line leave a bright hair between them */ } }); };
  const loose = (one) => { const room = one.film?.wall(); if (room) { room.style.transform = ''; one.film.along = null; } one.layers?.forEach((e) => { e.style.transform = ''; e.style.transformOrigin = ''; e.style.opacity = ''; e.style.removeProperty('--e'); }); ['--by', '--bare'].forEach((v) => one.see.style.removeProperty(v)); veil(one, 1); one.act.classList.remove('is-open', 'is-inside'); one.act.style.clipPath = one.act.style.opacity = one.act.style.transform = one.see.style.opacity = ''; };
  // the place a point of a picture is brought to, held so that the picture still covers the window from side to side
  const held = (one, [cx], to, k) => { const { x, w } = one.frame; return [Math.max(innerWidth - (x + w - cx) * k + 1, Math.min((cx - x) * k - 1, to[0])), to[1]]; };
  const night = (v) => { dusk.style.opacity = v.toFixed(3); dusk.style.background = ''; };
  // the outline of a phone's glass on four corners, or of the whole phone when it is let out by a part of its width
  const outline = (q, out = 0) => { const N = [0, 1, 2, 3]; const unit = (i, k) => { const dx = q[k * 2] - q[i * 2]; const dy = q[k * 2 + 1] - q[i * 2 + 1]; const l = Math.hypot(dx, dy); return [dx / l, dy / l]; }; const wide_ = Math.hypot(q[2] - q[0], q[3] - q[1]); const g = wide_ * out; const r = wide_ * (0.145 + out);
    return N.map((i) => { const p = unit(i, (i + 3) % 4); const n = unit(i, (i + 1) % 4); const x = q[i * 2] - (p[0] + n[0]) * g; const y = q[i * 2 + 1] - (p[1] + n[1]) * g; const at = (u) => (x + u[0] * r).toFixed(1) + ' ' + (y + u[1] * r).toFixed(1); return (i ? 'L' : 'M') + at(p) + 'Q' + x.toFixed(1) + ' ' + y.toFixed(1) + ' ' + at(n); }).join('') + 'Z'; };
  // the resh of the second wording on the leather, traced from the picture (ten-thousandths of it), where in it the camera goes, and how far in; and the lit windows: middle, size, and the part of the screen that each is made of
  const GOLD = { desk: [[0.3495, 0.5787], 42, [3259,5443,3252,5458,3240,5494,3227,5550,3204,5710,3203,5849,3205,5890,3214,5951,3219,5968,3228,5984,3243,5998,3262,6006,3322,6013,3380,6010,3454,6013,3493,6008,3637,6009,3662,6019,3694,6042,3712,6068,3726,6106,3733,6142,3738,6188,3742,6271,3741,6528,3735,6651,3735,6775,3737,6811,3735,6898,3737,6960,3732,7047,3732,7253,3725,7371,3712,7459,3711,7477,3713,7489,3717,7500,3724,7507,3736,7510,3766,7502,3789,7481,3800,7464,3809,7442,3822,7387,3829,7325,3833,7243,3831,7052,3833,6960,3830,6332,3833,6245,3833,6163,3820,5818,3812,5764,3797,5705,3783,5662,3764,5631,3734,5607,3697,5590,3678,5586,3646,5591,3551,5592,3470,5581,3419,5590,3387,5583,3347,5585,3336,5581,3313,5564,3298,5537,3290,5514,3274,5443,3268,5437].map((v) => v / 10000)], port: [[0.506, 0.2722], 104, [4711,2575,4700,2583,4682,2600,4660,2628,4624,2706,4622,2774,4625,2794,4639,2824,4647,2832,4661,2840,4686,2847,4715,2851,4811,2855,4902,2853,5020,2855,5083,2852,5311,2853,5351,2857,5402,2869,5431,2881,5452,2900,5463,2917,5472,2940,5478,2980,5476,3106,5467,3167,5467,3227,5470,3245,5467,3288,5470,3318,5463,3361,5463,3461,5451,3519,5430,3562,5429,3571,5431,3577,5438,3582,5450,3586,5469,3587,5516,3583,5553,3573,5570,3565,5585,3554,5605,3527,5616,3497,5623,3456,5620,3363,5623,3318,5617,3011,5623,2968,5623,2928,5602,2759,5589,2733,5566,2703,5543,2683,5513,2667,5465,2655,5406,2647,5377,2645,5325,2648,5174,2648,5046,2643,4965,2647,4914,2644,4851,2645,4833,2643,4797,2634,4773,2621,4761,2610,4735,2575,4725,2572].map((v) => v / 10000)] };
  const PANES = { desk: [[0.3145, 0.505, 0.0135, 0.036, -0.1, -0.1, 0.42, 0.501], [0.3147, 0.571, 0.0135, 0.036, -0.1, 0.499, 0.42, 1.1], [0.349, 0.512, 0.0115, 0.026, 0.419, -0.1, 1.1, 1.1]], port: [[0.428, 0.514, 0.031, 0.036, -0.1, -0.1, 0.44, 0.501], [0.427, 0.592, 0.029, 0.038, -0.1, 0.499, 0.44, 1.1], [0.471, 0.514, 0.033, 0.038, 0.438, -0.1, 1.1, 0.401], [0.471, 0.553, 0.031, 0.036, 0.438, 0.399, 1.1, 0.601], [0.472, 0.592, 0.033, 0.038, 0.438, 0.599, 1.1, 1.1]] };
  const LEAF_ = () => [20 / 48, (tall.matches ? 46.5 : 42) / 48]; /* from here to there the page on the glass turns, and the golden words come up whole, on a phone from behind it */ const DOWN = 0.93; // so far the camera goes; what is left of the way, the one picture gives way to the same picture
  const PASS = {
    // Shabbos goes out, and the sun comes in: one broad shaft of it goes over the whole room, from the window side to the words. Before it the candles burn low; behind it stands a weekday morning, the phone in the same place
    // with that day on its glass, and the words of that day. The room is never dark, there is a headline at every moment, and where the one room ends and the other begins there is nothing to see but sun
    night(j, q, { one, two, a, b, W, H }) {
      const here = mix(a, b, ease((q - 0.06) / 0.4)); carry(one, a, here); carry(two, b, here); one.layers.forEach((e) => e.style.setProperty('--e', (1 - 0.8 * ease(q / 0.2)).toFixed(3))); one.act.classList.add('is-open'); two.act.classList.add('is-open');
      const t = clamp((q - 0.3) / 0.5); const go = (t * t * (3 - 2 * t) * 0.35 + t * 0.65) * 1.2; /* the edge of the old room is out of the window before the sun over it thins out */ const wide_ = Math.max(W * 0.95, 430); const lean = H * 0.0615; const x = W + lean + wide_ * 0.2 - (W + 2 * lean + 4 + wide_ * 0.2) * go; // x: where the one room ends, at half the height
      one.act.style.clipPath = t <= 0 ? '' : go >= 1 ? 'inset(0 100% 0 0)' : 'polygon(0 0,' + (x + lean).toFixed(1) + 'px 0,' + (x - lean).toFixed(1) + 'px 100%,0 100%)';
      ahead_.style.clipPath = ''; /* no words in the light: those of the old day have gone before it, and those of the new one come when it has passed */ dusk.style.clipPath = ''; dusk.style.background = '#080604'; dusk.style.opacity = 0;
      const lit = Math.min(ease(t / 0.12), 1 - ease((t - 0.83) / 0.17)); gleam.classList.toggle('is-on', lit > 0); gleam.firstElementChild.style.cssText = 'width:' + wide_.toFixed(0) + 'px;opacity:' + lit.toFixed(3) + ';transform:translateX(' + (x - wide_ * 0.3).toFixed(1) + 'px) skewX(-7deg)';
    },
    // the phone is taken from its place by the menorah and laid down: the table goes on, and on it lies the siddur with the gold words. One take, rendered whole; here it only comes to stand where the next scene has it
    down(j, q, { one, two, W, H }) {
      const f = one.film; const at = f.on && f.head?.ked && f.drawn >= 0 ? clamp(f.when(f.drawn) - 1) : -1; const A = spot(one, [0, 0, 1, 1]); const T = spot(two, [0, 0, 1, 1]); const ked = f.head?.ked; dusk.style.clipPath = ''; dusk.style.background = '#080a06';
      // without its film the room goes dark, and there is light again over the leather
      if (at < 0) { dusk.style.opacity = Math.min(ease((q - 0.08) / 0.3), 1 - ease((q - 0.58) / 0.34)).toFixed(3); one.act.style.opacity = q < 0.48 ? 1 : 0; return; }
      const [kx, ky, kw] = ked; const e = ease(at); const w0 = A[2] - A[0]; const w1 = (T[2] - T[0]) / kw; const h1 = (w1 * (A[3] - A[1])) / w0; const k = (w1 / w0) ** e; /* the picture and its place on the stage are led by the same moment */ const x1 = T[0] - kx * w1; const y1 = T[1] - ky * h1;
      const t = w1 === w0 ? e : (k - 1) / (w1 / w0 - 1); const x = A[0] + (x1 - A[0]) * t; const y = A[1] + (y1 - A[1]) * t; zoom(one, [A[0], A[1]], [x, y], k);
      one.see.style.setProperty('--by', at.toFixed(3)); one.see.style.setProperty('--bare', clamp(x / 24).toFixed(3)); /* its left edge stays in the shade until it lies outside the window */ dusk.style.opacity = 0; /* the one picture gives way to the same picture, and to no other: behind a quick hand, while either film is still on its way, it stays whole until the passage is over */ const g = two.film; one.act.style.opacity = at > 0.985 && (!g.on || g.drawn < g.last() * 0.02) ? (1 - ease((q - DOWN - 0.01) / (0.99 - DOWN))).toFixed(3) : 1;
    },
    // the camera goes into one letter, a resh, until its gold is all there is; and the gold parts into the lit windows across the street. There is always something to see: gold in the shape of a letter, gold worked by hand, gold in the shape of windows
    cover(j, q, { one, two, W, H }) {
      const port = tall.matches; const [aim, far, ink] = port ? GOLD.port : GOLD.desk; const mid = [W * 0.5, H * 0.5]; const t = clamp((q - 0.12) / 0.37); const k = t * t * (1.5 - 0.5 * t); const c1 = spot(one, aim); const near_ = far ** k; const to = mix(c1, mid, ease(q / 0.36)); { const { y, h } = one.frame; to[1] = Math.max(to[1], y + h - (y + h - c1[1]) * near_); } /* the picture never lifts its lower edge into the window */ const last_ = near_ >= 6; zoom(one, c1, to, Math.min(6, near_)); one.act.style.opacity = last_ ? 0 : 1; /* never laid out larger than that: a browser paints so large a picture in tiles, and some come late */ dusk.style.background = '#050a05'; dusk.style.clipPath = ''; dusk.style.opacity = q < 0.47 ? ease(Math.log(near_) / Math.log(6)).toFixed(3) : 0; /* the leather goes dark about it: there is only so much to see in it from so near */
      const book = port ? [0.452, 0.545, 6.5] : [0.328, 0.535, 6]; const c = spot(two, book.slice(0, 2)); const [px, py, z] = two.lens ? two.lens(two, two.u) : [0, 0, 1]; const v = 1 - ease((q - 0.42) / 0.38); const s = q < 0.3 ? z : z * (book[2] / z) ** v; const go = mix([px + (c[0] - px) * z, py + (c[1] - py) * z], mid, clamp((s - z) / (book[2] - z))); zoom(two, c, go, s); [one, two].forEach((e) => e.act.classList.add('is-open'));
      const e = clamp((q - 0.47) / 0.33); let d = ''; if (e <= 0) { const pts = spot(one, ink).map((v, i) => (to[i % 2] + (v - c1[i % 2]) * near_).toFixed(1)); for (let i = 0; i < pts.length; i += 2) { const m = (i + 2) % pts.length; const half = ((+pts[i] + +pts[m]) / 2).toFixed(1) + ' ' + ((+pts[i + 1] + +pts[m + 1]) / 2).toFixed(1); d += i ? 'Q' + pts[i] + ' ' + pts[i + 1] + ' ' + half : 'M' + half; } d += 'Z'; } else {
        const f = 1 - (1 - e) ** 5; (port ? PANES.port : PANES.desk).forEach(([x, y, w, h, ...cell]) => { const [x0, y0, x1, y1] = spot(two, [x - w / 2, y - h / 2, x + w / 2, y + h / 2]).map((n, i) => go[i % 2] + (n - c[i % 2]) * s); const [a, b, a1, b1] = mix([cell[0] * W, cell[1] * H, cell[2] * W, cell[3] * H], [x0, y0, x1, y1], f); const r = Math.min(a1 - a, b1 - b) * 0.14 * ease(e / 0.4); const n = (u) => u.toFixed(1); d += 'M' + n(a + r) + ' ' + n(b) + 'H' + n(a1 - r) + 'Q' + n(a1) + ' ' + n(b) + ' ' + n(a1) + ' ' + n(b + r) + 'V' + n(b1 - r) + 'Q' + n(a1) + ' ' + n(b1) + ' ' + n(a1 - r) + ' ' + n(b1) + 'H' + n(a + r) + 'Q' + n(a) + ' ' + n(b1) + ' ' + n(a) + ' ' + n(b1 - r) + 'V' + n(b + r) + 'Q' + n(a) + ' ' + n(b) + ' ' + n(a + r) + ' ' + n(b) + 'Z'; }); }
      foil.classList.add('is-on'); foil.style.clipPath = 'path("' + d + '")'; foil.style.opacity = (ease((q - 0.06) / 0.16) * (1 - ease((e - 0.3) / 0.4))).toFixed(3); const size = Math.max(W, H) * 1.3; const g = (0.5 + 0.5 * k) * (1 + 0.16 * e); const at = q < 0.47 ? to : mid; foil.firstElementChild.style.cssText = 'width:' + size.toFixed(0) + 'px;height:' + size.toFixed(0) + 'px;transform:translate(' + (at[0] - size * g / 2 + size * 0.09 * (1 - 2 * q)).toFixed(1) + 'px,' + (at[1] - size * g / 2).toFixed(1) + 'px) scale(' + g.toFixed(4) + ')';
    },
    // the day is over: the camera goes to the phone on the sill, and its list makes way for the compass, as one page of the app does for another. But what stands behind the glass now is no page: it is the ring itself and the hand, and the camera goes on through the glass as through a window until it is there.
    // The phone is never dark, and nothing is seen through anything else: a hole of the shape of the glass is cut into the one scene, and the other lies behind it
    lay(j, q, { one, two, a, b, W, H }) {
      const [px, py, z0] = one.lens ? one.lens(one, one.u) : [0, 0, 1]; const from = a.map((v, i) => { const p = i % 2 ? py : px; return p + (v - p) * z0; }); const aim = (c, u, v) => { const m = square(c); const w = m[6] * u + m[7] * v + 1; return [(m[0] * u + m[1] * v + m[2]) / w, (m[3] * u + m[4] * v + m[5]) / w]; };
      const eye = aim(from, 0.5, 0.46); const wide_ = Math.min(from[2] - from[0], from[4] - from[6]); const tall_ = Math.min(from[7] - from[1], from[5] - from[3]); const full = Math.max((W * 1.2) / wide_, (H * 1.24) / tall_); const mid = [W * 0.5, H * 0.5];
      const t = clamp((q - 0.05) / (W > H ? 0.91 : 0.79)); const k = full ** (t < 1 ? t * t * (1.9 - 0.9 * t) : 1); const c1 = [px + (eye[0] - px) / z0, py + (eye[1] - py) / z0]; /* the lens of the scene is part of the way */ const way = mix(eye, mid, ease(q / 0.7)); const to = mix(held(one, c1, way, k * z0), way, ease((q - 0.14) / 0.4)); /* where the phone stands at the very edge of its picture (a small tablet) it has to leave that edge to fill the window */
      const at_ = () => from.map((v, i) => to[i % 2] + (v - eye[i % 2]) * k); let here = at_(); if (W > H) { /* lying down, the phone stands at the left side of the window and stays there: it grows over the room to the right, and its edge never goes through the words that come to stand at the left */ const left = Math.min(here[0], here[6]); const start = Math.min(from[0], from[6]); const over = left - (start + (Math.min(start, -W * 0.03) - start) * ease(q / 0.16)); if (over > 0) { to[0] -= over; here = at_(); } } const m = square(here).map((v, i) => v / (i % 3 === 0 ? 402 : i % 3 === 1 ? 874 : 1)); zoom(one, c1, to, Math.min(7, k * z0)); slab.classList.add('is-on'); lay3(slab, m);
      const gone = ease((q - 0.1) / 0.24); slab.style.opacity = clamp((q - 0.05) / 0.03).toFixed(3); slab.lastElementChild.style.opacity = ease((q - 0.06) / 0.05).toFixed(3); /* the camera in the glass is no part of the page: it stays */ slab.firstElementChild.style.transform = 'translateX(' + (-gone * 103).toFixed(2) + '%)';
      const xs = [0, 2, 4, 6].map((i) => here[i]); const ys = [1, 3, 5, 7].map((i) => here[i]); const x0 = Math.max(0, Math.min(...xs)); const x1 = Math.min(W, Math.max(...xs)); const y0 = Math.max(0, Math.min(...ys)); const y1 = Math.min(H, Math.max(...ys)); // what of the window the glass takes
      const s = Math.max((x1 - x0) / W, (y1 - y0) / H, 0.05); const dial = aim(b, 0.5, 0.46); const c = [(here[0] + here[2] + here[4] + here[6]) / 4, (here[1] + here[3] + here[5] + here[7]) / 4]; const put = [[x0, x1, W], [y0, y1, H]].map(([lo, hi, L], i) => Math.min(lo, Math.max(hi - L * s, c[i] - dial[i] * s))); zoom(two, [0, 0], put, s); [one, two].forEach((e) => e.act.classList.add('is-open'));
      // the words of the zmanim stay until the phone comes to them, and those of the compass are there as soon as nothing goes through their place any more: neither the edge of the phone nor the ring in it
      j.marks ??= [one, two].map((e) => { const o = e.act.getBoundingClientRect(); const w = e.act.querySelector(':scope > .act__say').getBoundingClientRect(); return { l: w.left - o.left, r: w.right - o.left, t: w.top - o.top, b: w.bottom - o.top }; }); const [was, next] = j.marks; const rim = wide_ * k * 0.035; j.parts = W > H ? [Math.max(here[2], here[4]) + rim > was.l - 12, Math.min(W, Math.max(here[2], here[4])) > next.r && put[0] + ring(b) * s > next.r] : [Math.min(here[1], here[3]) - rim < Math.min(was.b + 4, Math.min(from[1], from[3]) - H * 0.05), Math.max(here[0], here[6]) < next.l && Math.min(here[2], here[4]) > next.r && Math.max(here[1], here[3]) < Math.max(next.t, 56)];
      const open_ = q > 0.03 && gone > 0; const all = Math.max(here[0], here[6]) < -W * 0.02 && Math.min(here[2], here[4]) > W * 1.02 && Math.max(here[1], here[3]) < 0 && Math.min(here[5], here[7]) > H; veil(one, 1 - ease((q - 0.08) / 0.22)); veil(two, 0.9999); /* the small picture in the glass brings its soft edge with it */ one.act.style.clipPath = all ? 'inset(0 100% 0 0)' : open_ ? 'path(evenodd, "M-9 -9H' + (W + 9) + 'V' + (H + 9) + 'H-9Z' + outline(here) + '")' : ''; dusk.style.opacity = 0;
    },
  };
  const ZONES = { night: () => [0.29, 0.81], cover: () => (tall.matches ? [0.16, 0.64] : [0.16, 0.73]), lay: () => [0.03, 0.82] /* nobody is left with half a compass in a phone and no word about it: from the page on the glass it goes on until the ring is there, and its words */ }; const zoneOf = (j) => (ZONES[j.kind] ? ZONES[j.kind]() : null); const SLOW = { night: 2600, cover: 2700, lay: 2000 }; // the part that goes through by itself, and what the whole passage would take at its pace
  // when the words of the one scene go, and when those of the next are there: before the picture is, so that no passage is without them
  // both changes lie within the part where nobody can stop, so wherever the page rests one of the two has its words, and they are those of the picture that is there
  const SAY = { night: [0.5, 0.72], down: [0.43, 0.47], cover: [0.17, 0.62], lay: [0.031, 0.72] }; // a little beyond the place where a passage may come to rest: whoever stops there has the words
  // What cannot stand half way goes through by itself, so it needs only a short stretch of the page (SHORT, in points): whoever goes over it sees all of it, the stops before and after it lie near each other in both directions, and no swipe is spent on a picture that has long come to its end. The rest of the way is the hand's.
  const brisk = (j, g) => { const z = j.kind === 'down' ? LEAF_().map((v) => v * DOWN) : zoneOf(j); const p = z ? tight(g, [z], j.long * 0.95, null, j.kind === 'lay' ? j.long * 0.42 : tall.matches ? 230 : 400) : g; if (j.kind !== 'down' || p <= z[1]) return p; /* coming down, the camera is soon where both golden words are whole in the window: the long half of what is left belongs to them */ const s = (p - z[1]) / (1 - z[1]); return z[1] + (1 - z[1]) * (s < 0.36 ? (s / 0.36) * 0.6 : 0.6 + ((s - 0.36) / 0.64) * 0.4); };
  const ring = (g) => Math.min(g[0], g[6]); // the left edge of the phone in the picture of the compass
  const STILL = 0.0004; // a passage that has taken hold of both scenes and has not yet moved
  // The words of the next scene lie under everything a passage draws. While it runs, the same words stand above it in the same place, and are taken away when the scene itself is on the screen
  const ahead_ = made('ahead'); let said = null; let gone_ = 0;
  /* lying down, the words of the next scene stand where the flames of the menorah go by: they wait until those are out of the window */ const say_ = (j) => (j.kind === 'night' && tall.matches ? [0.4, 0.68] : j.kind === 'down' && !tall.matches ? [0.46, 0.49] : !tall.matches && j.kind === 'cover' ? [0.17, 0.72] : j.kind === 'lay' ? [0.031, tall.matches ? 0.24 : 0.42] /* the words of the compass are there before the camera has gone through the glass: as soon as the edge of the phone has passed their place, or in the dusk over it */ : SAY[j.kind]);
  const tellAhead = (j, on_) => {
    if (!j) { clearTimeout(gone_); ahead_.classList.remove('is-on'); ahead_.replaceChildren(); said = null; return; }
    if (said !== j) { said = j; /* a scene that is only coming has the words of its beginning; one that is going has those of the picture that is still there */ j.two.tell(behind(j.two) ? j.two.told || 0 : 0); j.two.u = NaN; const act = j.two.act.cloneNode(false); act.removeAttribute('id'); act.style.cssText = ''; act.style.setProperty('--room', j.two.act.style.getPropertyValue('--room')); const say = j.two.act.querySelector(':scope > .act__say').cloneNode(true); say.querySelectorAll('[id]').forEach((e) => e.removeAttribute('id')); say.querySelectorAll('a, button').forEach((e) => { e.tabIndex = -1; }); [...j.two.act.children].forEach((e) => { if (e.matches('.act__say')) act.append(say); else { const shell = e.cloneNode(false); shell.removeAttribute('id'); act.append(shell); } }); /* the others only keep their room */ ahead_.className = 'ahead is-pinned' + (j.q > 0.5 ? ' is-now' : ''); /* from below they stand there already */ ahead_.replaceChildren(act); ahead_.dataset.kind = j.kind; void ahead_.offsetWidth; }
    if (on_ && j.kind !== 'lay') { const now = j.two.act.querySelector(':scope > .act__say'); const copy = ahead_.querySelector('.act__say'); const said_ = [now, copy].map((e) => [...e.querySelectorAll('*')]); if (said_[0].length === said_[1].length) said_[0].forEach((e, i) => { const c = said_[1][i]; if (c.className !== e.className) c.className = e.className; if (!e.firstElementChild && c.textContent !== e.textContent) c.textContent = e.textContent; }); }
    ahead_.classList.toggle('is-on', on_);
  };
  const join = (j, page, y, dt, leap) => {
    const { one, two } = j; const part_ = clamp((y - two.top) / (j.long * 0.95)); let goal = brisk(j, part_); const f = one.film;
    // however fast the hand, a passage belongs to its own stretch of the page: it may come after by a part of a screen (j.slack) and no more, or the page would already be at another scene while this one still stands there. Pictures are left out then, never a scene
    const far = page < 2 || page < two.top - innerHeight * 4; if (far !== j.far) { j.far = far; two.element.classList.toggle('is-below', far); } /* on a slow phone the page moves before the script does: what stands under the scene that goes up is the next one, never the dark */
    const past = (page - two.top - j.long * 0.95) / j.slack; const ahead = (two.top - page) / j.slack; const least = clamp(past); const most = 1 - clamp(ahead); const late = past > 0 || ahead > 0;
    // behind a very fast hand the passage waits until the scene it takes away has come to its end
    if (!late && goal < 1 && goal > j.lead && f.on && f.seen && f.goal - f.when(f.x) > 0.15) goal = Math.max(j.lead, Math.min(goal, j.q || 0));
    j.goal = goal;
    const due = !leap && !late && ((j.q <= 0 && goal > 0 && j.prev?.q < 1) || (j.q >= 1 && goal < 1 && j.next?.q > 0)); if (j.due && !due) j.was = -1; j.due = due; if (due) return true;
    // A passage stands where the hand stops, words and all. Only its middle, where the light is half across the glass, or there is nothing but gold, goes on to the end of that stretch, the way the hand was going (through)
    const zone = zoneOf(j); const half = Boolean(zone && settles && !leap && !late && goal > zone[0] && goal < zone[1]); if (zone && !leap) goal = through(goal, zone[0], zone[1], j.q ?? goal, settles && !late);
    // going up, the scene comes back to its beginning before it is taken away; it is not waited for any longer than a picture can be looked at
    if (!leap && j.kind !== 'lay' && j.q >= 1 && goal < 1 && two.film?.seen && behind(two) && (j.late_ = (j.late_ || 0) + dt) < 1500) { goal = 1; j.wait_ = true; } else { j.wait_ = false; if (goal >= 1) j.late_ = 0; }
    // where the two phones have to lie on each other, neither scene sets out before it stands at that very place
    if (leap || late) { j.wait = false; j.held = 0; } else if (j.exact && j.q !== undefined) {
      const g = two.film; j.wait = false;
      if (j.q <= STILL && goal > 0 && f.on && f.seen && f.x < f.last() * 0.985) { goal = STILL; j.wait = true; }
      else if (j.kind !== 'lay' && j.q >= 1 - STILL && goal < 1 && g.on && g.seen && g.x > g.last() * 0.015) { goal = 1 - STILL; j.wait = true; }
      // it waits for a moment only: a picture that is late never holds the page
      if (j.wait) { j.held = (j.held || 0) + dt; if (j.held > 450) { j.wait = false; goal = goal === STILL ? 0.01 : 0.99; } } else j.held = 0;
    }
    // after a jump the passage waits too: what it lays on the phone belongs to the last day of the one scene or to the first of the other, and to no other picture
    if (leap && j.exact && goal > 0 && goal < 1) j.sure = performance.now(); if (j.sure) { const g = two.film; const there = (!f.on || !f.seen || f.drawn > f.last() * 0.94) && (j.kind === 'lay' || !g.on || !g.seen || g.drawn < g.last() * 0.06); if (!there && goal > 0 && goal < 1 && performance.now() - j.sure < 4200) { j.wait = true; goal = goal < 0.5 ? 0 : 1; leap = true; } else { if (there) leap = true; j.sure = 0; j.wait = false; } }
    if (leap || j.q === undefined) j.q = goal; else { const gap = goal - j.q; const slow = zone && j.q >= zone[0] - 1e-4 && j.q <= zone[1] + 1e-4 && !late ? SLOW[j.kind] : 0; const by = Math.min(dt / (slow || (half ? 1100 : 560)), Math.max(Math.abs(gap) * (1 - Math.exp(-dt / (half ? 260 : 45))), dt / 3000)); /* the eye has set the pace already (see gaze); a passage never takes less than half a second */ j.q = Math.abs(gap) <= by ? goal : j.q + Math.sign(gap) * by; }
    if (!j.sure) j.q = Math.max(least, Math.min(most, j.q));
    // coming back up, the page may be past this passage while the film of it is still on the screen: until that has gone back, its own words stay with it, and not those of the scene that is still to come
    if (j.kind === 'down') { const deep = j.q <= 0 && !leap && f.on && f.seen && one.pinned ? (f.when(f.drawn) - 1) * DOWN : 0; const [s0, s1] = say_(j); if (deep > s0) { j.behind = true; j.was = -1; one.act.style.setProperty('--say', 0); one.act.classList.add('is-hush'); tellAhead(j, deep > s1); return true; } if (j.behind) { j.behind = false; j.was = -1; one.act.classList.remove('is-hush'); } }
    const stand = (one.film?.drawn ?? 0) + ' ' + (two.film?.drawn ?? 0); const q = j.q; if (q === j.was && (stand === j.stand || !j.moving)) return Boolean(j.wait || j.wait_); j.stand = stand; /* the scroll may stand still while a film under the passage still comes to its place: what lies on its phone goes with it */ const moving = q > 0 && q < 1; const had = j.was === -1 || (j.was > 0 && j.was < 1); j.was = q;
    one.element.classList.toggle('is-gone', q >= 1); one.element.classList.toggle('is-past', q > 0.6); j.moving = moving; const held = (e) => joins.some((x) => (x.moving || x.due) && (x.one === e || x.two === e)); // a scene may be in the hands of two passages at once, when the page is flung
    [one, two].forEach((e) => { const yes = held(e); e.act.classList.toggle('is-joining', yes); e.see.classList.toggle('is-rolling', yes && e.film.on); });
    if (!moving) { j.marks = null; if (said === j) tellAhead(null, false, q >= 1); if (had || j.fresh) { ({ night: gleam, cover: foil, lay: slab })[j.kind]?.classList.remove('is-on'); [one, two].forEach((e) => { if (!joins.some((x) => x.moving && (x.one === e || x.two === e))) { /* one that is only waiting its turn has not set it anywhere yet */ loose(e); e.z = -1; if (e.u !== undefined) camera(e, e.u); } }); if (!joins.some((x) => x.moving)) [dusk, gleam, foil, slab].forEach((e) => e.classList.remove('is-on')); } j.fresh = false; if (j.kind === 'down' && q >= 1 && f.on) { /* its last picture is the next scene's own: the words that belong to the menorah have no place on it */ one.act.style.setProperty('--say', 0); one.act.classList.add('is-hush'); } else one.act.style.removeProperty('--say'); /* what has been passed stands whole behind the next, words and all: a page that comes back before the script does uncovers a scene, not a dark wall */ two.root.style.setProperty('--say', q >= 1 ? 1 : 0); return had; } // once more round, so both scenes go on from where the page now stands
    if (j.kind !== 'night') ahead_.style.clipPath = '';
    const room = { one, two, W: root.clientWidth, H: one.act.offsetHeight }; const [, , out] = one.pics[form()]; const [, into] = two.pics[form()]; if (out) room.a = spot(one, glass(one, out)); if (into) room.b = spot(two, glass(two, into)); PASS[j.kind](j, q, room);
    /* words are there or they are not: a hand that stops half way never leaves them half lit on the picture. The turn itself is a quarter of a second (film.css) */ const told_ = j.kind === 'down' && f.on && one.leaf_ !== undefined ? (f.drawn >= 0 && !leap ? Math.max(0, f.when(f.drawn) - 1) : one.leaf_) * DOWN : q; /* coming down, the words go by the picture that is there, not by the hand */ const [off_, on_] = j.kind === 'lay' ? j.parts : [told_ >= say_(j)[0], told_ > say_(j)[1]]; one.act.style.setProperty('--say', off_ ? 0 : 1); one.act.classList.toggle('is-hush', off_); /* they go quicker than they come: two headlines are never read through each other */ two.root.style.setProperty('--say', on_ ? 1 : 0); if (j.kind === 'lay') two.act.classList.toggle('is-inside', !on_); /* while it is only a picture in the glass its words are not in it, not even going out */ tellAhead(j, on_); dusk.classList.add('is-on');
    return q !== goal;
  };

  // ---- Where the eye is. A trackpad moves a page by half a screen in a fifth of a second, and a film tied to the page itself would be over before anybody had seen it. So the page goes as the hand moves it,
  // and the scenes come after it as a camera on a heavy head does: they set out at once, gather way, never go faster than can be followed, and come softly to rest. The harder the page is thrown, the further
  // the eye may stay behind, up to LAGS screens; from there on it is taken along. It goes back the same way. It never moves by itself: it only goes to where the page stands.
  // Which way the hand goes: 1 down, -1 up. A finger that gives a little as it is lifted does not turn it round
  let heading = 1; let turn = 0; const steer = (y) => { if (heading > 0 ? y > turn : y < turn) turn = y; else if (Math.abs(y - turn) > Math.min(48, innerHeight * 0.06)) { /* a hand that only trembles has not turned round */ heading = -heading; turn = y; } };
  const LAGS = 1.5; let gaze = 0; let speed = 0; let rests = true; let settles = true; let calms = true; /* the hand has let go, and not only between two movements: what is half done goes to one of its ends */ const LET_GO = 420; let stirred = -1e4;
  const look = (page, vh, dt) => {
    for (let left = dt; left > 0; left -= 8) { const t = Math.min(8, left); const gap = page - gaze; const far = Math.abs(gap) / vh; const most = vh * (1.05 + 3.4 * Math.max(0, far - 0.85) ** 1.5); const want = Math.max(-most, Math.min(most, gap * 0.0052 * 1000)); speed += (want - speed) * (1 - Math.exp(-t / 48)); const by = (speed * t) / 1000; gaze = Math.abs(by) >= Math.abs(gap) && by * gap >= 0 ? page : gaze + by; }
    if (Math.abs(page - gaze) > vh * LAGS) gaze = page - Math.sign(page - gaze) * vh * LAGS;
    if (Math.abs(page - gaze) < 0.4 && Math.abs(speed) < vh * 0.03) { gaze = page; speed = 0; }
  };
  let on = 0; let then = 0; let from = null;
  let hand = -1e4; ['wheel', 'touchmove'].forEach((name) => addEventListener(name, () => { hand = performance.now(); }, { passive: true })); // what moves the page without a hand on it, a link, a key or the bar at its side, is a jump, however long the picture before took
  function frame(now) {
    const gone = then ? now - then : 16; const dt = Math.min(100, gone || 16); then = now; const y = scrollY; const vh = innerHeight; let more = false;
    // no hand goes faster than some ten screens a second
    const leap = from === null || Math.abs(y - from) > vh * (now - hand > 3500 ? 0.6 : 1.3 + gone / 100); if (y !== from) stirred = now; from = y; steer(y);
    if (leap) { gaze = y; speed = 0; } else look(y, vh, dt); rests = gaze === y && now - stirred > 120; settles = gaze === y && now - stirred > LET_GO; calms = Math.abs(gaze - y) < 70 && now - stirred > LET_GO;
    if (leap) { runs.forEach((one) => { if (one.film) one.film.leapt = now; }); joins.forEach((j) => { j.q = clamp((y - j.two.top) / (j.long * 0.95)); }); } // where the films are to go is reckoned from where the passages will be, not from where they were
    if (live()) { runs.forEach((one) => { if (one.step(y, gaze, vh, dt)) more = true; }); joins.forEach((j) => { if (join(j, y, gaze, dt, leap)) more = true; });
      const passing = joins.some((j) => j.moving || j.due); if (passing !== frame.passing) { frame.passing = passing; root.classList.toggle('is-passing', passing); } if (!settles) more = true; }
    on = more ? requestAnimationFrame(frame) : 0; if (!more) then = 0;
  }
  function wake() { on ||= requestAnimationFrame(frame); }
  // whoever goes through the page by keyboard and comes to a button of a scene that already lies under the next one is brought back to that scene
  document.addEventListener('focusin', (event) => { const gone = event.target.closest?.('.is-pinned.is-gone'); if (gone) gone.scrollIntoView({ behavior: 'instant', block: 'start' });
    /* by keyboard: whatever has the focus is seen. While one scene goes over into the next its words are not there yet: the page goes on until they are */
    const at = event.target; const say = at.matches?.(':focus-visible') && at.closest('.is-pinned .act__say'); if (!say) return; let n = 0; const from = scrollY; const look = () => { if (document.activeElement !== at || +getComputedStyle(say).opacity > 0.5) return; if (n++ < 7) { scrollBy({ top: innerHeight * 0.9, behavior: 'instant' }); setTimeout(look, 380); } else scrollTo({ top: from, behavior: 'instant' }); }; setTimeout(look, 380); });
  // whoever came by a link to a place on the page is brought there again when the scenes above it have been measured, until they move by themselves
  // and whoever reads the page anew, or comes back to it, finds the place they left: the part of the page and how far they were in it, not a number of pixels, for the page is another height until the scenes have been measured.
  // The browser puts nobody anywhere itself on that one visit; in between, back and forward among the places of this page are its own affair
  let kept = performance.getEntriesByType('navigation')[0]?.type === 'navigate' ? null : history.state?.place ?? null; if (kept) { history.scrollRestoration = 'manual'; addEventListener('pageshow', () => { setTimeout(() => { history.scrollRestoration = 'auto'; }, 400); }, { once: true }); }
  const parts = () => [...document.querySelectorAll('main > *:not([aria-hidden])'), document.querySelector('.footer')].filter(Boolean);
  const keep = () => { if (kept) return; const at = innerHeight / 2; const all = parts(); let i = all.length - 1; while (i > 0 && !(all[i].offsetHeight && all[i].getBoundingClientRect().top <= at)) i -= 1; const r = all[i]?.getBoundingClientRect(); try { history.replaceState({ ...history.state, place: scrollY > 2 && r?.height ? [i, (at - r.top) / r.height] : null }, ''); } catch { /* a browser that counts these: the next one will do */ } };
  const settle = () => { const e = kept && parts()[kept[0]]; if (!e) return; const r = e.getBoundingClientRect(); scrollTo({ top: Math.round(r.top + scrollY + r.height * kept[1] - innerHeight / 2), behavior: 'instant' }); };
  let soon_ = 0; addEventListener('scroll', () => { clearTimeout(soon_); soon_ = setTimeout(keep, 350); }, { passive: true }); addEventListener('pagehide', keep);
  let bound = performance.getEntriesByType('navigation')[0]?.type === 'navigate' ? decodeURIComponent(location.hash.slice(1)) : ''; const free = () => { bound = ''; kept = null; }; ['wheel', 'touchstart', 'pointerdown', 'keydown'].forEach((name) => addEventListener(name, free, { once: true, passive: true }));
  const seat = (one) => { const f = one.film.canvas.parentElement; const q = f.getBoundingClientRect(); const s = one.see.getBoundingClientRect(); const g = one.pinned ? one.act.getBoundingClientRect() : s; one.frame = { x: q.left, y: q.top - g.top, w: q.width, h: q.height }; one.soft = (one.onward === 'lay' || one.element.id === 'compass') && getComputedStyle(one.see).maskImage !== 'none' ? { above: s.top - q.top, tall: s.height, own: q.height } : null; one.place = getComputedStyle(one.film.canvas).objectPosition.split(' ').map((v) => parseFloat(v) / 100); one.layers = f.matches('.set, .table__in, [data-words]') ? [f] : [...f.querySelectorAll('.cine, .reel__still, .pane')]; };
  let wide = 0; let lag = 0;
  const lay = () => {
    if (!window.DAVEN.roll.set) return; // a window that changes its size before film.js has put up the scenes: nothing is laid out by halves, film.js does it whole
    // whoever stands at an ordinary part of the page still stands there after the scenes above it have been measured again
    const here = scrollY > 2 ? [...document.querySelectorAll('main h2, main h3, main li, main p')].find((e) => { const y = e.getBoundingClientRect().top; return y >= -4 && y < innerHeight * 0.8 && e.offsetHeight && !e.closest('.run, .shelf-run'); }) : null; const stood = here?.getBoundingClientRect().top;
    if (wide !== innerWidth || !lag) { lag = Math.round(innerHeight * 1.9); /* a passage is over after no more than LAGS screens (j.slack); the rest is for the browser, which moves the page several pictures before it asks this script */ root.style.setProperty('--lag', lag + 'px'); }
    root.classList.toggle('is-live', live()); runs.forEach((one) => { one.fit(); one.element.classList.remove('is-lift', 'is-under'); one.lift = one.under = false; one.before = one.after_ = null; loose(one); one.act.classList.remove('is-joining'); one.element.classList.remove('is-gone', 'is-past', 'is-below'); (one.root || one.element).style.removeProperty('--say'); one.act.style.removeProperty('--say'); });
    joins.length = 0; tellAhead(null); [dusk, gleam, foil, slab, ahead_].forEach((e) => { e.classList.remove('is-on'); if (!e.parentElement) document.querySelector('main')?.append(e); }); if (runs.some((one) => one.onward === 'lay')) near(document.querySelector('[data-window]'), '1200px', () => { const img = slab.firstElementChild; img.src ||= img.dataset.src; }); runs.filter((one) => one.onward === 'cover').forEach((one) => near(one.element, '1600px', () => foil.classList.add('is-near')));
    runs.forEach((one, i) => { one.element.style.zIndex = 20 - i; const next = one.element.nextElementSibling; const two = runs.find((other) => other.element === next); if (!one.onward || !one.pinned || !two?.pinned) return;
      two.under = one.lift = true; two.element.classList.add('is-under'); if (scrollY < 2) two.element.classList.add('is-below'); one.element.classList.add('is-lift'); two.root = next; const j = { one, two, fresh: true, kind: one.onward, exact: one.onward !== 'cover', lead: one.lead || 0.14 }; one.after_ = two.before = j; joins.push(j); });
    // what comes after the last of these scenes lies over them: whatever a quick hand has left behind there, it is never painted across the next words
    runs.forEach((one) => { one.element.style.position = ''; }); const after_ = joins[joins.length - 1]?.two.element.nextElementSibling; document.querySelector('.is-after')?.classList.remove('is-after'); if (after_) { after_.classList.add('is-after'); after_.style.position = 'relative'; after_.style.zIndex = 27; }
    // the last scene keeps the foot of the page: the visit ends in full light, with the button
    const foot = document.querySelector('.footer'); const last = runs.find((one) => one.element.id === 'start'); const high = foot?.matches('.footer--home') ? foot.offsetHeight : 0; root.style.setProperty('--foot', high + 'px'); root.classList.add('is-final'); if (last) last.last = true;
    root.classList.toggle('is-final', Boolean(last?.pinned && high && (tall.matches ? last.see.offsetHeight > innerWidth * 0.82 : high < innerHeight * 0.24)));
    if (kept) settle(); else if (bound) document.getElementById(bound)?.scrollIntoView({ block: 'start', behavior: 'instant' }); else if (here) { const by = here.getBoundingClientRect().top - stood; if (Math.abs(by) > 1) scrollBy({ top: by, behavior: 'instant' }); }
    runs.forEach((one) => { one.measure(); const f = one.film?.canvas.parentElement; if (!f) return; const c = getComputedStyle(one.film.canvas).objectPosition.split(' ').map((v) => parseFloat(v) / 100); if (!one.pinned) { one.film.sit(null); return; } const box = one.act; const q = f.getBoundingClientRect(); const g = box.getBoundingClientRect(); if (g.width) one.film.sit({ W: g.width, H: g.height, x: q.left - g.left, y: q.top - g.top, w: q.width, h: q.height, px: c[0], py: c[1] }); });
    joins.forEach((j) => { j.long = Math.max(1, j.one.top + j.one.high - j.one.tall - j.two.top); j.end = j.two.element.getBoundingClientRect().bottom + scrollY; j.prev = joins.find((x) => x.two === j.one); j.next = joins.find((x) => x.one === j.two); seat(j.one); seat(j.two); });
    joins.forEach((j) => { j.slack = Math.max(60, Math.min(innerHeight * (LAGS + 0.05), (j.two.high - j.two.tall - j.long) * 0.95, ...[[j, j.next], [j.prev, j]].filter(([p, n]) => p && n).map(([p, n]) => (n.two.top - p.two.top - p.long) * 0.95))); }); // it has ended before the next one can begin
    from = null; runs.forEach((one) => { if (one.after_all && one.pinned) seat(one); });
    if (wide !== innerWidth) { wide = innerWidth; runs.forEach((one) => { if (one.film && one.close) one.film.load(); }); }
    if (!live()) runs.forEach((one) => { one.film?.canvas.classList.remove('is-on'); one.tell(null); }); wake();
  };
  addEventListener('scroll', wake, { passive: true }); addEventListener('resize', lay); addEventListener('load', lay); calm.addEventListener('change', () => { wide = 0; lay(); });

  // Words that belong to a stretch of the way stand there while the page is in it: [[from, to], ...], one for each, and they change half way between two, so there is always a caption. As a still, the first one stands.
  const cues = (list, spans, quiet) => { let was = -2; return (u) => { let k = 0; const g = u !== null && quiet?.find(([a, b]) => u > a && u < b); /* quiet: one day gives way to the next, and its name with it in the middle of that */ if (g) u = u < (g[0] + g[1]) / 2 ? g[0] - 0.01 : g[1]; if (u !== null) spans.forEach(([a], i) => { if (i && u >= (spans[i - 1][1] + a) / 2) k = i; }); if (k === was) return; was = k; list.forEach((one, i) => one.classList.toggle('is-on', i === k)); }; };

  window.DAVEN.roll = { get heavy() { return heavy; }, live, through, tight, gaze: () => gaze, calm, runs, carry, lay3, square, joins, roll, run, pacer, spot, lay, wake, ease, clamp, cues, tall, cut, thin, outline, onto, scale, EDGE };
})();
