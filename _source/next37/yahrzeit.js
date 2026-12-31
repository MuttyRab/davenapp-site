// A date you keep: from the day it happened to its day on the Hebrew calendar, and when that comes next. The rules are the app's own: a 30th that a short month does not have falls on its last day; "Adar" of a plain year is kept in Adar I of a leap year, and the page says that customs differ.
(function yahrzeit(root) {
  const leap = (y) => (7 * y + 1) % 19 < 7;
  const start = (y) => { // days before Rosh Hashanah of the year y, counted from the molad and its postponements
    const m = Math.floor((235 * y - 234) / 19); const parts = 12084 + 13753 * m; let d = 29 * m + Math.floor(parts / 25920); if ((3 * (d + 1)) % 7 < 3) d += 1; return d;
  };
  const rosh = (y) => { const [a, b, c] = [start(y - 1), start(y), start(y + 1)]; return b + (c - b === 356 ? 2 : b - a === 382 ? 1 : 0); };
  const EPOCH = -2092590; // the day number, from 1 January 1970, that these counts set out from
  const days = (y) => rosh(y + 1) - rosh(y);
  // months are counted as the app counts them: Nisan 1, Tishrei 7, Adar (or Adar I) 12, Adar II 13
  const long = (m, y) => (m === 8 ? days(y) % 10 === 5 : m === 9 ? days(y) % 10 !== 3 : m === 12 ? leap(y) : [1, 3, 5, 7, 11].includes(m)) ? 30 : 29;
  const order = (y) => (leap(y) ? [7, 8, 9, 10, 11, 12, 13, 1, 2, 3, 4, 5, 6] : [7, 8, 9, 10, 11, 12, 1, 2, 3, 4, 5, 6]);
  const toDay = (d, m, y) => { let n = EPOCH + rosh(y) + d - 1; for (const k of order(y)) { if (k === m) return n; n += long(k, y); } return n; };
  const toHebrew = (n) => { let y = Math.floor((n - EPOCH) / 365.2468) + 1; while (EPOCH + rosh(y + 1) <= n) y += 1; while (EPOCH + rosh(y) > n) y -= 1; let d = n - EPOCH - rosh(y); for (const m of order(y)) { const l = long(m, y); if (d < l) return { d: d + 1, m, y }; d -= l; } return null; };
  const kept = (d, m, y) => { const k = !leap(y) && m === 13 ? 12 : m; return toDay(Math.min(d, long(k, y)), k, y); };
  const next = (d, m, from) => { const { y } = toHebrew(from); const n = kept(d, m, y); return n < from ? kept(d, m, y + 1) : n; };
  if (typeof module !== 'undefined') { module.exports = { toHebrew, toDay, next, leap }; return; }
  if (!root) return;
  const NAMES = ['', 'Nisan', 'Iyar', 'Sivan', 'Tammuz', 'Av', 'Elul', 'Tishrei', 'Cheshvan', 'Kislev', 'Teves', 'Shevat', 'Adar', 'Adar II'];
  const field = root.querySelector('input[type="date"]'); const night = root.querySelector('input[type="checkbox"]'); const out = root.querySelector('output'); const say = (k) => out.querySelector('[data-' + k + ']');
  const today = () => { const t = new Date(); return Date.UTC(t.getFullYear(), t.getMonth(), t.getDate()) / 864e5; };
  const civil = (n) => new Intl.DateTimeFormat('en-US', { timeZone: 'UTC', weekday: 'long', month: 'long', day: 'numeric', year: 'numeric' }).format(n * 864e5);
  const eg = root.querySelector('[data-eg]'); if (eg) { /* until a day is chosen it shows what it does, on a day of its own */ const n = Date.UTC(2019, 2, 12) / 864e5; const h = toHebrew(n); const at = next(h.d, h.m, today()); const [b, s] = eg.children; b.textContent = h.d + ' ' + NAMES[h.m]; s.textContent = 'For example: a petirah on March 12, 2019. Next on ' + civil(at) + ', from sunset on ' + civil(at - 1).split(',')[0] + '.'; }
  const tell = () => {
    const n = field.valueAsNumber / 864e5; const ok = Number.isFinite(n) && n <= today() && n > -80000; out.hidden = !ok; if (eg) eg.hidden = ok; if (!ok) return;
    const h = toHebrew(n + (night.checked ? 1 : 0)); const name = h.m === 12 && leap(h.y) ? 'Adar I' : NAMES[h.m]; const at = next(h.d, h.m, today());
    say('hebrew').textContent = h.d + ' ' + name; say('next').textContent = civil(at); say('eve').textContent = civil(at - 1).split(',')[0]; say('adar').hidden = !(h.m === 12 && !leap(h.y));
    root.dispatchEvent(new CustomEvent('kept', { bubbles: true }));
  };
  field.max = new Date(today() * 864e5).toISOString().slice(0, 10); field.addEventListener('input', tell); night.addEventListener('change', tell); tell();
})(typeof document === 'undefined' ? null : document.querySelector('[data-yahrzeit]'));
