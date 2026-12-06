/* BL4-03 (FDY-571) figure library. Inlined into every rendered briefing by scripts/bl4/render.mjs.
   Ported from the approved Corning Optical template (docs/bl4/template/corning-optical.index.html):
   same geometry, colours, motion and tooltips, generalised to read spec.figures[].rows (template v2: seven
   figure types incl. unit_economics_bridge and profit_pool; the cover logo is rendered server-side).
   Browser-only, no dependencies, no network. Reads <script type="application/json" id="brief-spec">. */
(function () {
  const spec = JSON.parse(document.getElementById('brief-spec').textContent);
  const NS = 'http://www.w3.org/2000/svg';
  const css = (n) => getComputedStyle(document.documentElement).getPropertyValue(n).trim();
  const A = css('--series-a'), B = css('--series-b'), INK = css('--ink'), INK2 = css('--ink-2'), HAIR = css('--hair'),
    SURF = '#FCFAF6', FOREST = css('--forest'), RULEC = css('--rule'), AMBER = css('--amber');
  const MONO = 'IBM Plex Mono, monospace';
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const esc = (s) => String(s == null ? '' : s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  function el(tag, attrs, parent, text) {
    const e = document.createElementNS(NS, tag);
    for (const k in attrs) e.setAttribute(k, attrs[k]);
    if (text != null) e.textContent = text;
    if (parent) parent.appendChild(e);
    return e;
  }
  const tip = document.getElementById('tip');
  function hover(node, html) {
    node.classList.add('hit'); node.setAttribute('tabindex', '0');
    const show = (ev) => {
      tip.innerHTML = html; tip.style.opacity = 1;
      const r = node.getBoundingClientRect();
      const x = (ev && ev.clientX) || r.left + r.width / 2, y = (ev && ev.clientY) || r.top;
      tip.style.left = Math.max(8, Math.min(innerWidth - 290, x + 12)) + 'px';
      tip.style.top = Math.max(8, y - tip.offsetHeight - 12) + 'px';
    };
    const hide = () => { tip.style.opacity = 0; };
    node.addEventListener('mousemove', show); node.addEventListener('mouseleave', hide);
    node.addEventListener('focus', () => show()); node.addEventListener('blur', hide);
  }
  const fmt = (n) => Number(n).toLocaleString('en-US');
  const anims = {};
  const anim = (fig, node, frames, opts) => { (anims[fig] = anims[fig] || []).push({ node, frames, opts }); };
  function play(fig) {
    if (reduce) return;
    (anims[fig] || []).forEach((a) => { if (a.node.animate) a.node.animate(a.frames, Object.assign({ easing: 'cubic-bezier(.2,.7,.2,1)', fill: 'backwards' }, a.opts)); });
  }

  /* ---------- value parsing (rows may hold numbers or sourced strings such as "$2.38 billion") ---------- */
  function num(v) {
    if (v == null || v === '') return null;
    if (typeof v === 'number') return v;
    const m = String(v).replace(/,/g, '').match(/-?\d+(?:\.\d+)?/);
    return m ? Number(m[0]) : null;
  }
  /** Money in $ millions: "$2.38 billion" -> 2380, "$532 million" -> 532, 1355 -> 1355. */
  function money(v) {
    if (v == null || v === '') return null;
    if (typeof v === 'number') return v;
    const s = String(v).toLowerCase(), n = num(s);
    if (n == null) return null;
    if (/\b(trillion|tn)\b|\dt\b/.test(s)) return n * 1e6;
    if (/billion|\bbn\b|\db\b/.test(s)) return n * 1000;
    if (/thousand|\dk\b/.test(s)) return n / 1000;
    return n;
  }
  /** A count with an optional scale word: "~1 million" -> 1000000, "2.5k" -> 2500 (mirrors render.mjs scaled()). */
  function scaled(v) {
    if (v == null || v === '') return null;
    if (typeof v === 'number') return v;
    const s = String(v).replace(/,/g, '');
    const m = s.match(/(-?\d+(?:\.\d+)?)\s*(trillion|billion|million|thousand)\b/i) || s.match(/(-?\d+(?:\.\d+)?)(tn|bn|mn|k|m|b|t)\b/i);
    if (!m) return num(s);
    const f = { trillion: 1e12, tn: 1e12, t: 1e12, billion: 1e9, bn: 1e9, b: 1e9, million: 1e6, mn: 1e6, m: 1e6, thousand: 1e3, k: 1e3 }[m[2].toLowerCase()];
    return Number(m[1]) * f;
  }
  const unitLabel = (v) => String(v == null ? '' : v).replace(/\s*\([^)]*\)\s*$/, '').trim() || String(v == null ? '' : v);
  /* Figure wording: resolved server-side from spec figures[].labels over neutral defaults (data-labels). */
  const DEFAULT_LABELS = { layers: { passive: 'Passive layer', active_system: 'Active / system layer', compute: 'Compute' }, shift: 'Architecture shift', funding: 'Funding', capital_head: 'Capital: capex vs funding', absorption_head: 'Absorption: margin if demand lags', series: { sales: 'Net sales', net_income: 'Net income' }, margin: 'net income margin', per_unit_head: null };
  const cap1 = (s) => String(s || '').charAt(0).toUpperCase() + String(s || '').slice(1);
  function labelsOf(node) {
    let l = {}; try { l = JSON.parse(node.getAttribute('data-labels') || '{}') || {}; } catch (e) { l = {}; }
    return Object.assign({}, DEFAULT_LABELS, l, { layers: Object.assign({}, DEFAULT_LABELS.layers, l.layers || {}), series: Object.assign({}, DEFAULT_LABELS.series, l.series || {}) });
  }
  /** Decimal year from "YYYY-MM-DD", "YYYY-MM", "YYYY-Qn" or "YYYY"; edge 'start'|'mid'|'end'. */
  function yr(s, edge) {
    if (s == null || s === '') return null;
    const t = String(s);
    let m;
    const frac = (y, a, b) => { const A0 = Date.UTC(y, 0, 1), B0 = Date.UTC(y + 1, 0, 1); return y + (a - A0) / (B0 - A0) + (b || 0); };
    if ((m = t.match(/^(\d{4})-(\d{2})-(\d{2})/))) return frac(+m[1], Date.UTC(+m[1], +m[2] - 1, +m[3]));
    if ((m = t.match(/^(\d{4})-(\d{2})$/))) { const y = +m[1], mo = +m[2] - 1; const a = Date.UTC(y, mo, 1), b = Date.UTC(y, mo + 1, 1); return frac(y, edge === 'start' ? a : edge === 'end' ? b : (a + b) / 2); }
    if ((m = t.match(/^(\d{4})-Q([1-4])$/i))) { const y = +m[1], q = +m[2] - 1; const a = Date.UTC(y, q * 3, 1), b = Date.UTC(y, q * 3 + 3, 1); return frac(y, edge === 'start' ? a : edge === 'end' ? b : (a + b) / 2); }
    if ((m = t.match(/^(\d{4})$/))) { const y = +m[1]; return edge === 'start' ? y : edge === 'end' ? y + 1 : y + 0.5; }
    return null;
  }
  const niceMax = (v, steps) => { const raw = v / steps, p = Math.pow(10, Math.floor(Math.log10(raw || 1))); const f = [1, 2, 2.5, 5, 10].find((k) => k * p >= raw) * p; return f * steps; };
  const MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
  const monthLabel = (m) => { const x = String(m).match(/^\d{4}-(\d{2})/); return x ? MONTHS[+x[1] - 1] : String(m); };

  /* ---------- agreements_timeline: {who, date, value, note, start, end, kind} ---------- */
  function agreements(fig, plot, f) {
    const rowsIn = f.rows, W = 940, L = 150, R = 24, T = 34, rowH = 46, H = T + rowsIn.length * rowH + 16;
    const svg = el('svg', { viewBox: `0 0 ${W} ${H}`, role: 'img', 'aria-label': f.title }, plot);
    const defs = el('defs', {}, svg);
    const g1 = el('linearGradient', { id: 'fade-' + fig, x1: 0, x2: 1, y1: 0, y2: 0 }, defs);
    el('stop', { offset: '0', 'stop-color': A, 'stop-opacity': 0.9 }, g1); el('stop', { offset: '1', 'stop-color': A, 'stop-opacity': 0 }, g1);
    const asOf = yr(spec.as_of);
    const starts = rowsIn.map((d) => yr(d.date)).filter((v) => v != null);
    const ends = rowsIn.map((d) => yr(d.end, 'end')).filter((v) => v != null);
    const x0 = Math.floor(Math.min(asOf, ...starts)), x1 = Math.max(x0 + 7, Math.ceil(Math.max(asOf, ...ends)));
    const x = (v) => L + (v - x0) / (x1 - x0) * (W - L - R);
    for (let y = x0; y <= x1; y++) {
      el('line', { x1: x(y), x2: x(y), y1: T - 6, y2: H - 12, stroke: HAIR, 'stroke-width': 1 }, svg);
      if (y < x1) el('text', { x: x(y) + 4, y: T - 12, 'font-size': 11.5, fill: INK2, 'font-family': MONO }, svg, String(y));
    }
    el('line', { x1: x(asOf), x2: x(asOf), y1: T - 6, y2: H - 12, stroke: FOREST, 'stroke-width': 1.5 }, svg);
    el('text', { x: x(asOf) + 5, y: H - 2, 'font-size': 11, fill: INK2 }, svg, 'Evidence cut-off');
    rowsIn.forEach((d, i) => {
      const cy = T + i * rowH + rowH / 2 - 4, a = yr(d.date) ?? asOf, col = d.kind === 'capex' ? B : A;
      el('text', { x: 0, y: cy - 2, 'font-size': 14, 'font-weight': 600, fill: INK }, svg, d.who);
      el('text', { x: 0, y: cy + 14, 'font-size': 11.5, fill: INK2 }, svg, d.value || '');
      const s = d.start ? yr(d.start, 'start') : a, known = d.end != null && d.end !== '', e = known ? yr(d.end, 'end') : Math.min(a + 2.2, x1);
      if (d.start && s > a) el('line', { x1: x(a), x2: x(s), y1: cy, y2: cy, stroke: col, 'stroke-width': 2 }, svg);
      const bar = el('rect', { x: x(s), y: cy - 7, width: Math.max(2, x(e) - x(s)), height: 14, rx: 4, fill: known ? col : `url(#fade-${fig})` }, svg);
      bar.style.transformOrigin = x(s) + 'px ' + cy + 'px';
      const dot = el('circle', { cx: x(a), cy, r: 6, fill: col, stroke: SURF, 'stroke-width': 2 }, svg);
      dot.style.transformOrigin = x(a) + 'px ' + cy + 'px';
      const endYear = known ? String(d.end).slice(0, 4) : '';
      const inside = known && x(e) > W - R - 110;
      const lab = el('text', { x: x(e) + (inside ? -8 : 8), y: cy + 4, 'font-size': 11.5, fill: inside ? '#fff' : INK2, 'text-anchor': inside ? 'end' : 'start' }, svg,
        known ? (d.kind === 'capex' ? 'programme to ' + endYear : 'through ' + endYear) : 'term not disclosed');
      const hit = el('rect', { x: L - 4, y: cy - 20, width: W - L - R + 8, height: 40, fill: 'transparent' }, svg);
      hover(hit, `<b>${esc(d.who)}</b> · announced ${esc(d.date)}<br>${esc(d.value)}${d.note ? '<br>' + esc(d.note) : ''}`);
      const delay = 250 + i * 380;
      anim(fig, dot, [{ transform: 'scale(0)' }, { transform: 'scale(1)' }], { duration: 350, delay });
      anim(fig, bar, [{ transform: 'scaleX(0)' }, { transform: 'scaleX(1)' }], { duration: 900, delay: delay + 150 });
      anim(fig, lab, [{ opacity: 0 }, { opacity: 1 }], { duration: 300, delay: delay + 800 });
    });
  }

  /* ---------- financials: {period, sales, net_income} in $ millions or sourced strings ---------- */
  function financials(fig, plot, f, node) {
    const lab = labelsOf(node), mLines = wrap(lab.margin, 12).slice(0, 2);
    const q = f.rows.map((d) => ({ p: d.period, s: money(d.sales), n: money(d.net_income) }));
    const W = 940, H = 380, R = 16, T = 26, Bm = 64, max = niceMax(Math.max(...q.map((d) => d.s || 0)) * 1.05, 5);
    const L = Math.max(52, 16 + Math.max(...[0, 1, 2, 3, 4, 5].map((k) => fmt(Math.round(max / 5 * k)).length)) * 7.2, 14 + Math.max(...mLines.map((s) => s.length)) * 6);
    const svg = el('svg', { viewBox: `0 0 ${W} ${H}`, role: 'img', 'aria-label': f.title }, plot);
    const y = (v) => T + (1 - v / max) * (H - T - Bm), base = y(0), band = (W - L - R) / q.length;
    for (let k = 0; k <= 5; k++) { const t = max / 5 * k; el('line', { x1: L, x2: W - R, y1: y(t), y2: y(t), stroke: HAIR, 'stroke-width': 1 }, svg); el('text', { x: L - 8, y: y(t) + 4, 'font-size': 11.5, fill: INK2, 'text-anchor': 'end', 'font-family': MONO }, svg, fmt(Math.round(t))); }
    q.forEach((d, i) => {
      const cx = L + band * i + band / 2, w = Math.min(24, band * 0.5), m = d.s && d.n != null ? (d.n / d.s * 100).toFixed(1) : null;
      const path = (v, ww) => { const top = y(v), x0 = cx - ww / 2, r = 4; return `M${x0},${base}V${top + r}Q${x0},${top} ${x0 + r},${top}H${x0 + ww - r}Q${x0 + ww},${top} ${x0 + ww},${top + r}V${base}Z`; };
      const s = el('path', { d: path(d.s || 0, w), fill: A }, svg);
      const nodes = [s];
      if (d.n != null) nodes.push(el('path', { d: path(d.n, w - 10), fill: B, stroke: SURF, 'stroke-width': 2 }, svg));
      nodes.forEach((p) => { p.style.transformOrigin = cx + 'px ' + base + 'px'; });
      const strong = i === 0 || i === q.length - 1;
      const val = el('text', { x: cx, y: y(d.s || 0) - 8, 'font-size': 12.5, 'font-weight': strong ? 600 : 400, fill: INK, 'text-anchor': 'middle', 'font-family': MONO }, svg, fmt(Math.round(d.s || 0)));
      el('text', { x: cx, y: base + 18, 'font-size': 12, fill: INK, 'text-anchor': 'middle' }, svg, d.p);
      el('text', { x: cx, y: base + 36, 'font-size': 11.5, fill: INK2, 'text-anchor': 'middle', 'font-family': MONO }, svg, m != null ? m + '%' : '');
      const hit = el('rect', { x: cx - band / 2 + 4, y: T, width: band - 8, height: H - T - Bm + 40, fill: 'transparent' }, svg);
      hover(hit, `<b>${esc(d.p)}</b><br>${esc(lab.series.sales)} $${fmt(Math.round(d.s || 0))}M${d.n != null ? `<br>${esc(lab.series.net_income)} $${fmt(Math.round(d.n))}M<br>${esc(cap1(lab.margin))} ${m}%` : ''}`);
      anim(fig, s, [{ transform: 'scaleY(0)' }, { transform: 'scaleY(1)' }], { duration: 800, delay: i * 110 });
      if (nodes[1]) anim(fig, nodes[1], [{ transform: 'scaleY(0)' }, { transform: 'scaleY(1)' }], { duration: 800, delay: i * 110 + 250 });
      anim(fig, val, [{ opacity: 0 }, { opacity: 1 }], { duration: 300, delay: i * 110 + 700 });
    });
    mLines.forEach((ln, li) => el('text', { x: L - 8, y: base + 36 + li * 12, 'font-size': 11, fill: INK2, 'text-anchor': 'end' }, svg, ln));
  }

  /* ---------- peers (v2): {company, segment, layer, currency, growth, growth_basis, revenue, note}; grouped by layer ---------- */
  const reportedOf = (p) => { if (p.growth_basis !== 'organic') return num(p.growth); const m = String(p.note || '').match(/(-?\d+(?:\.\d+)?)%\s*reported/i); return m ? Number(m[1]) : null; };
  /* ---------- peers (rulings 5 Dec 2026): 3 to 6 comparatives with cited revenue and market share; grouped by layer ---------- */
  const NOT_DISC = /^not disclosed\b/i;
  const shareOf = (p) => { const s = String(p.market_share == null ? '' : p.market_share); if (NOT_DISC.test(s)) return null; const m = s.replace(/,/g, '').match(/-?\d+(?:\.\d+)?/); return m ? Number(m[0]) : null; };
  function layerOrderOf(rows) {
    const seen = []; rows.forEach((r) => { if (r.layer != null && r.layer !== '' && seen.indexOf(r.layer) < 0) seen.push(r.layer); });
    const fixed = ['passive', 'active_system', 'compute'].filter((k) => seen.indexOf(k) >= 0);
    return fixed.concat(seen.filter((k) => fixed.indexOf(k) < 0));
  }
  const LAYER_NAMES = { passive: 'Passive layer', active_system: 'Active / system layer', compute: 'Compute' };
  function peersShare(fig, plot, f, node) {
    const selfName = (node.getAttribute('data-self') || '').toLowerCase();
    const lab = labelsOf(node);
    const d = f.rows.map((p) => Object.assign({}, p, { share: shareOf(p), isSelf: p.self === true || (p.self == null && selfName && String(p.company).toLowerCase().split(/\s+/)[0] === selfName) }));
    const groups = layerOrderOf(d).map((k) => [k, (lab.layers && lab.layers[k]) || LAYER_NAMES[k] || k]);
    // Revenue sits in a right column; a long period wraps onto a second line rather than running off the figure.
    const W = 940, L = 250, R = 250, T = 30, groupH = 30, PERIOD_CHARS = 40;
    const wrap = (t) => { const s = String(t || ''); if (s.length <= PERIOD_CHARS) return [s]; const cut = s.lastIndexOf(' ', PERIOD_CHARS); const k = cut > 10 ? cut : PERIOD_CHARS; return [s.slice(0, k), s.slice(k).trim()]; };
    const rowH = d.some((p) => wrap(p.revenue_period).length > 1) ? 54 : 44;
    const anyShare = d.some((p) => p.share != null);
    const H = T + groups.length * groupH + d.length * rowH + 30;
    const top = Math.max(10, ...d.map((p) => p.share || 0)), step = niceMax(top, 4) / 4, max = step * 4;
    const svg = el('svg', { viewBox: `0 0 ${W} ${H}`, role: 'img', 'aria-label': f.title }, plot);
    const x = (v) => L + Math.max(0, v) / max * (W - L - R);
    // no cited share at all: no share axis to read, only the per-row "not disclosed" boxes
    if (anyShare) for (let k = 0; k <= 4; k++) { const t = step * k; el('line', { x1: x(t), x2: x(t), y1: T - 4, y2: H - 26, stroke: HAIR, 'stroke-width': 1 }, svg); el('text', { x: x(t), y: H - 10, 'font-size': 11.5, fill: INK2, 'text-anchor': 'middle', 'font-family': MONO }, svg, Math.round(t) + '%'); }
    el('text', { x: L, y: T - 10, 'font-size': 11, fill: INK2 }, svg, 'Market share, market named');
    el('text', { x: W - R + 20, y: T - 10, 'font-size': 11, fill: INK2 }, svg, 'Revenue, latest quarter, own currency');
    let cy = T, i = 0;
    groups.forEach(([key, label]) => {
      const rows = d.filter((p) => p.layer === key).sort((a, b) => (b.isSelf - a.isSelf) || ((b.share == null ? -1 : b.share) - (a.share == null ? -1 : a.share)));
      el('text', { x: 0, y: cy + 18, 'font-size': 11.5, 'font-weight': 600, fill: FOREST, 'font-family': MONO, 'letter-spacing': '.04em' }, svg, String(label).toUpperCase());
      cy += groupH;
      rows.forEach((p) => {
        const ry = cy + rowH / 2 - 6, h = 16, r = 4;
        el('text', { x: 0, y: ry - 1, 'font-size': 14, 'font-weight': p.isSelf ? 700 : 600, fill: INK }, svg, p.company);
        el('text', { x: 0, y: ry + 14, 'font-size': 11.5, fill: INK2 }, svg, p.market || p.segment || '');
        let bar, txt;
        if (p.share != null) {
          const x1 = x(p.share);
          bar = el('path', { d: `M${L},${ry - h / 2}H${x1 - r}Q${x1},${ry - h / 2} ${x1},${ry - h / 2 + r}V${ry + h / 2 - r}Q${x1},${ry + h / 2} ${x1 - r},${ry + h / 2}H${L}Z`, fill: p.isSelf ? B : A }, svg);
          bar.style.transformOrigin = L + 'px ' + ry + 'px';
          txt = el('text', { x: x1 + 8, y: ry + 4.5, 'font-size': 12.5, 'font-weight': p.isSelf ? 600 : 400, fill: INK, 'font-family': MONO }, svg, String(p.market_share) + (p.share_period ? ' · ' + p.share_period : ''));
        } else {
          bar = el('rect', { x: L, y: ry - h / 2, width: 150, height: h, rx: r, fill: 'transparent', stroke: RULEC, 'stroke-width': 1.5, 'stroke-dasharray': '4 3' }, svg);
          txt = el('text', { x: L + 8, y: ry + 4.5, 'font-size': 11.5, fill: INK2, 'font-family': MONO }, svg, 'Share not disclosed');
        }
        const rev = String(p.revenue || '—');
        el('text', { x: W - R + 20, y: ry - 1, 'font-size': 12.5, fill: INK, 'font-family': MONO }, svg, /\b[A-Z]{3}\b/.test(rev) ? rev : rev + ' ' + (p.currency || ''));
        wrap(p.revenue_period).forEach((line, li) => el('text', { x: W - R + 20, y: ry + 14 + li * 13, 'font-size': 10.5, fill: INK2 }, svg, line));
        const hit = el('rect', { x: 0, y: ry - rowH / 2 + 4, width: W, height: rowH - 4, fill: 'transparent' }, svg);
        hover(hit, `<b>${esc(p.company)}</b>${p.segment ? ' · ' + esc(p.segment) : ''}<br>Market: ${esc(p.market || '')}<br>Share: ${esc(p.market_share || 'not disclosed')}${p.share_period ? ' (' + esc(p.share_period) + ')' : ''}<br>Revenue ${esc(p.revenue || '')} ${esc(p.currency || '')} (${esc(p.revenue_period || '')}, not converted)${p.note ? '<br>' + esc(p.note) : ''}`);
        anim(fig, bar, [{ transform: 'scaleX(0)' }, { transform: 'scaleX(1)' }], { duration: 800, delay: i * 110 });
        anim(fig, txt, [{ opacity: 0 }, { opacity: 1 }], { duration: 300, delay: i * 110 + 650 });
        cy += rowH; i++;
      });
    });
    el('line', { x1: L, x2: L, y1: T - 4, y2: H - 26, stroke: RULEC, 'stroke-width': 1 }, svg);
  }
  function peers(fig, plot, f, node) {
    if (f.rows.some((r) => typeof r.market_share === 'string')) return peersShare(fig, plot, f, node);
    const self = (node.getAttribute('data-self') || '').toLowerCase();
    let medians = {}; try { medians = JSON.parse(node.getAttribute('data-medians') || '{}'); } catch (e) { medians = {}; }
    const d = f.rows.map((p) => {
      const g = num(p.growth), rep = reportedOf(p);
      return Object.assign({}, p, { g, organic: p.growth_basis === 'organic' ? g : null, bar: rep != null ? rep : g, self: self && String(p.company).toLowerCase().split(/\s+/)[0] === self });
    });
    const lab = labelsOf(node);
    const groups = [['passive', lab.layers.passive], ['active_system', lab.layers.active_system]].filter(([k]) => d.some((p) => p.layer === k));
    const W = 940, L = 250, R = 190, T = 30, rowH = 40, groupH = 30;
    const H = T + groups.length * groupH + d.filter((p) => groups.some(([k]) => k === p.layer)).length * rowH + 30;
    const top = Math.max(10, ...d.map((p) => p.bar || 0)), step = niceMax(top, 4) / 4, max = step * 4;
    const svg = el('svg', { viewBox: `0 0 ${W} ${H}`, role: 'img', 'aria-label': f.title }, plot);
    const x = (v) => L + Math.max(0, v) / max * (W - L - R);
    for (let k = 0; k <= 4; k++) { const t = step * k; el('line', { x1: x(t), x2: x(t), y1: T - 4, y2: H - 26, stroke: HAIR, 'stroke-width': 1 }, svg); el('text', { x: x(t), y: H - 10, 'font-size': 11.5, fill: INK2, 'text-anchor': 'middle', 'font-family': MONO }, svg, Math.round(t) + '%'); }
    el('text', { x: W - R + 20, y: T - 10, 'font-size': 11, fill: INK2 }, svg, 'Revenue, own currency');
    let cy = T, i = 0;
    groups.forEach(([key, label]) => {
      const rows = d.filter((p) => p.layer === key).sort((a, b) => (b.g ?? -Infinity) - (a.g ?? -Infinity));
      el('text', { x: 0, y: cy + 18, 'font-size': 11.5, 'font-weight': 600, fill: FOREST, 'font-family': MONO, 'letter-spacing': '.04em' }, svg, label.toUpperCase());
      const top0 = cy + groupH - 6; cy += groupH;
      rows.forEach((p) => {
        const ry = cy + rowH / 2 - 4, h = 16, r = 4, x1 = x(p.bar ?? 0);
        el('text', { x: 0, y: ry - 1, 'font-size': 14, 'font-weight': p.self ? 700 : 600, fill: INK }, svg, p.company);
        el('text', { x: 0, y: ry + 14, 'font-size': 11.5, fill: INK2 }, svg, p.segment || '');
        const bar = el('path', { d: `M${L},${ry - h / 2}H${x1 - r}Q${x1},${ry - h / 2} ${x1},${ry - h / 2 + r}V${ry + h / 2 - r}Q${x1},${ry + h / 2} ${x1 - r},${ry + h / 2}H${L}Z`, fill: p.self ? B : A }, svg);
        bar.style.transformOrigin = L + 'px ' + ry + 'px';
        if (p.organic != null) el('line', { x1: x(p.organic), x2: x(p.organic), y1: ry - h / 2 - 3, y2: ry + h / 2 + 3, stroke: INK, 'stroke-width': 2.5 }, svg);
        const txt = p.organic != null ? (p.bar !== p.organic ? `+${p.bar}% (org. ${p.organic}%)` : `+${p.organic}% organic`) : `+${p.g}%`;
        const lab = el('text', { x: x1 + 8, y: ry + 4.5, 'font-size': 12.5, 'font-weight': p.self ? 600 : 400, fill: INK, 'font-family': MONO }, svg, txt);
        el('text', { x: W - R + 20, y: ry + 4.5, 'font-size': 12.5, fill: INK, 'font-family': MONO }, svg, (p.revenue || '—') + ' ' + (p.currency || ''));
        const hit = el('rect', { x: 0, y: ry - rowH / 2 + 2, width: W, height: rowH - 4, fill: 'transparent' }, svg);
        hover(hit, `<b>${esc(p.company)}</b>${p.segment ? ' · ' + esc(p.segment) : ''}<br>Revenue ${esc(p.revenue || 'not reported')} (${esc(p.currency)}, not converted)<br>Growth ${esc(p.growth)}% year over year, ${esc(p.growth_basis)}${p.note ? '<br>' + esc(p.note) : ''}`);
        anim(fig, bar, [{ transform: 'scaleX(0)' }, { transform: 'scaleX(1)' }], { duration: 800, delay: i * 110 });
        anim(fig, lab, [{ opacity: 0 }, { opacity: 1 }], { duration: 300, delay: i * 110 + 650 });
        cy += rowH; i++;
      });
      const med = medians[key];
      if (med != null) {
        el('line', { x1: x(med), x2: x(med), y1: top0, y2: cy - 4, stroke: FOREST, 'stroke-width': 1.5, 'stroke-dasharray': '5 4' }, svg);
        el('text', { x: x(med) + 4, y: top0 + 10, 'font-size': 10.5, fill: FOREST, 'font-family': MONO }, svg, 'median ' + med + '%');
      }
    });
    el('line', { x1: L, x2: L, y1: T - 4, y2: H - 26, stroke: RULEC, 'stroke-width': 1 }, svg);
  }

  /* ---------- signal_velocity (v2): {month, raw, weighted, by_theme{operating, market, other}, event} ---------- */
  function velocity(fig, plot, f) {
    const v = f.rows.map((d) => ({ m: monthLabel(d.month), raw: d.month, n: num(d.raw != null ? d.raw : d.n), op: num(d.by_theme ? d.by_theme.operating : d.n) || 0, mkt: num(d.by_theme ? d.by_theme.market : 0) || 0, oth: d.by_theme ? num(d.by_theme.other) : null, ev: d.event || '' }));
    const peak = Math.max(1, ...v.map((d) => Math.max(d.op, d.mkt))), max = Math.ceil(peak * 1.15 / 2) * 2;
    const W = 940, H = 340, L = 44, R = 20, T = 58, Bm = 40;
    const tickStep = (() => { const raw = max / 4, p10 = Math.pow(10, Math.floor(Math.log10(raw))); return [1, 2, 4, 5, 10].find((k) => k * p10 >= raw) * p10; })();
    const svg = el('svg', { viewBox: `0 0 ${W} ${H}`, role: 'img', 'aria-label': f.title }, plot);
    const y = (n) => T + (1 - n / max) * (H - T - Bm), step = (W - L - R) / Math.max(1, v.length - 1), x = (i) => L + i * step;
    for (let t = 0; t <= max + 1e-9; t += tickStep) { el('line', { x1: L, x2: W - R, y1: y(t), y2: y(t), stroke: HAIR, 'stroke-width': 1 }, svg); el('text', { x: L - 8, y: y(t) + 4, 'font-size': 11.5, fill: INK2, 'text-anchor': 'end', 'font-family': MONO }, svg, Math.round(t * 10) / 10); }
    el('text', { x: L - 8, y: T - 14, 'font-size': 10.5, fill: INK2, 'text-anchor': 'start' }, svg, 'weighted headlines');
    function series(key, col, width, delay) {
      const pts = v.map((d, i) => [x(i), y(d[key])]);
      const path = el('path', { d: 'M' + pts.map((p) => p.join(',')).join('L'), fill: 'none', stroke: col, 'stroke-width': width, 'stroke-linejoin': 'round', 'stroke-linecap': 'round' }, svg);
      const len = path.getTotalLength ? path.getTotalLength() : 2000; path.setAttribute('stroke-dasharray', len);
      anim(fig, path, [{ strokeDashoffset: len }, { strokeDashoffset: 0 }], { duration: 2200, delay, easing: 'linear' });
      v.forEach((d, i) => { const c = el('circle', { cx: x(i), cy: y(d[key]), r: 3.5, fill: col, stroke: SURF, 'stroke-width': 2 }, svg); c.style.transformOrigin = x(i) + 'px ' + y(d[key]) + 'px'; anim(fig, c, [{ transform: 'scale(0)' }, { transform: 'scale(1)' }], { duration: 300, delay: delay + i * 200 }); });
    }
    series('op', A, 2.5, 0); series('mkt', AMBER, 2, 300);
    v.forEach((d, i) => {
      el('text', { x: x(i), y: H - Bm + 20, 'font-size': 12, fill: INK, 'text-anchor': 'middle' }, svg, d.m);
      if (d.ev) {
        const last = i === v.length - 1, first = i === 0, yy = Math.min(y(d.op), y(d.mkt));
        const t = el('text', { x: last || first ? x(i) - 6 : x(i), y: Math.max(12, yy - 12), 'font-size': 11.5, fill: INK2, 'text-anchor': last ? 'end' : first ? 'start' : 'middle' }, svg, d.ev);
        anim(fig, t, [{ opacity: 0 }, { opacity: 1 }], { duration: 300, delay: i * 200 + 400 });
      }
      const hit = el('rect', { x: x(i) - step / 2, y: T - 20, width: step, height: H - T - Bm + 24, fill: 'transparent' }, svg);
      hover(hit, `<b>${esc(d.raw)}</b><br>Operating news ${d.op.toFixed(2)} · market commentary ${d.mkt.toFixed(2)} (weighted)${d.oth != null ? '<br>Other ' + d.oth.toFixed(2) : ''}${d.n != null ? '<br>' + d.n + ' distinct headlines, unweighted' : ''}${d.ev ? '<br>' + esc(d.ev) : ''}`);
    });
  }

  /* ---------- word wrap for SVG labels ---------- */
  const wrap = (s, n) => String(s || '').split(/\s+/).reduce((lines, w) => { const l = lines[lines.length - 1]; if ((l + ' ' + w).trim().length > n && l) lines.push(w); else lines[lines.length - 1] = (l + ' ' + w).trim(); return lines; }, ['']);

  /* ---------- unit_economics_bridge: rows {panel: margin|capital|absorption, label, value|margin, kind, role}; absorption panel adds spec.unit_economics.absorption ---------- */
  function bridge(fig, plot, f, node) {
    const lab = labelsOf(node);
    const W = 940, H = 340, T = 40, Bm = 66, pw = 280, gap = 50, base = H - Bm;
    const svg = el('svg', { viewBox: `0 0 ${W} ${H}`, role: 'img', 'aria-label': f.title }, plot);
    const panelX = (i) => i * (pw + gap);
    const head = (i, t) => el('text', { x: panelX(i), y: 16, 'font-size': 12.5, 'font-weight': 600, fill: INK }, svg, t);
    head(0, 'Margin: base vs increment'); head(1, lab.capital_head); head(2, lab.absorption_head);
    const kindFill = (k) => k === 'estimate' ? AMBER : k === 'reported' ? A : B;
    const margin = f.rows.filter((r) => r.panel === 'margin').map((r) => ({ k: r.label, v: num(r.value), kind: r.kind }));
    const absorption = f.rows.filter((r) => r.panel === 'absorption').map((r) => ({ k: r.label, v: num(r.margin != null ? r.margin : r.value), kind: r.kind, ni: r.net_income, sales: r.sales }))
      .concat(((spec.unit_economics && spec.unit_economics.absorption) || []).map((a) => ({ k: a.scenario, v: num(a.margin), kind: a.kind, ni: a.net_income, sales: a.sales })));
    const pmax = niceMax(Math.max(10, ...margin.concat(absorption).map((r) => r.v || 0)) * 1.1, 2);
    function bars(i, rows) {
      const y = (v) => base - (v / pmax) * (base - T), step = pw / Math.max(1, rows.length), bw = Math.min(56, step * 0.7);
      [0, pmax / 2, pmax].forEach((t) => el('line', { x1: panelX(i), x2: panelX(i) + pw, y1: y(t), y2: y(t), stroke: HAIR }, svg));
      rows.forEach((r, j) => {
        const cx = panelX(i) + step * j + step / 2, top = y(r.v || 0);
        const rect = el('rect', { x: cx - bw / 2, y: top, width: bw, height: base - top, rx: 3, fill: kindFill(r.kind), opacity: r.kind === 'estimate' ? 0.85 : 1 }, svg);
        if (r.kind === 'estimate') { rect.setAttribute('stroke-dasharray', '4 3'); rect.setAttribute('stroke', INK2); }
        rect.style.transformOrigin = cx + 'px ' + base + 'px';
        el('text', { x: cx, y: top - 7, 'font-size': 13, 'font-weight': 600, fill: INK, 'text-anchor': 'middle', 'font-family': MONO }, svg, r.v + '%' + (r.kind === 'estimate' ? ' est.' : ''));
        const short = String(r.k).replace(/:.*$/, '');
        wrap(short, Math.max(10, Math.floor(step / 7))).slice(0, 3).forEach((ln, li) => el('text', { x: cx, y: base + 16 + li * 13, 'font-size': 11, fill: INK2, 'text-anchor': 'middle' }, svg, ln));
        const hit = el('rect', { x: cx - step / 2, y: T, width: step, height: base - T, fill: 'transparent' }, svg);
        hover(hit, `<b>${esc(r.k)}</b><br>${r.v}% ${esc(lab.margin)}${r.ni ? `<br>${esc(lab.series.net_income)} ${esc(r.ni)} on ${esc(lab.series.sales.toLowerCase())} ${esc(r.sales)}` : ''}<br><span style="opacity:.75">${r.kind === 'estimate' ? 'Faraday estimate' : r.kind === 'derived' ? 'Derived' : 'Reported'}</span>`);
        anim(fig, rect, [{ transform: 'scaleY(0)' }, { transform: 'scaleY(1)' }], { duration: 700, delay: i * 500 + j * 140 });
      });
    }
    bars(0, margin); bars(2, absorption);
    const cap = f.rows.filter((r) => r.panel === 'capital');
    const capex = cap.filter((r) => r.role === 'capex'), fund = cap.filter((r) => r.role !== 'capex');
    const capexV = capex.reduce((a, r) => a + (money(r.value) || 0), 0), fundV = fund.reduce((a, r) => a + (money(r.value) || 0), 0);
    if (capex.length || fund.length) {
      const cmax = niceMax(Math.max(capexV, fundV) * 1.05, 2), y2 = (v) => base - (v / cmax) * (base - T), x0 = panelX(1), bw = 70;
      [0, cmax / 2, cmax].forEach((t) => el('line', { x1: x0, x2: x0 + pw, y1: y2(t), y2: y2(t), stroke: HAIR }, svg));
      const capR = el('rect', { x: x0 + 40, y: y2(capexV), width: bw, height: base - y2(capexV), rx: 3, fill: B }, svg); capR.style.transformOrigin = (x0 + 40) + 'px ' + base + 'px';
      el('text', { x: x0 + 40 + bw / 2, y: y2(capexV) - 7, 'font-size': 13, 'font-weight': 600, fill: INK, 'text-anchor': 'middle', 'font-family': MONO }, svg, '$' + fmt(Math.round(capexV)) + 'M');
      el('text', { x: x0 + 40 + bw / 2, y: base + 16, 'font-size': 11, fill: INK2, 'text-anchor': 'middle' }, svg, 'Capex');
      hover(capR, capex.map((r) => `<b>${esc(r.label)}</b><br>${esc(r.value)}`).join('<br>'));
      anim(fig, capR, [{ transform: 'scaleY(0)' }, { transform: 'scaleY(1)' }], { duration: 700, delay: 600 });
      const fx = x0 + 150; let acc = 0;
      fund.forEach((r, j) => {
        const v = money(r.value) || 0, y0 = y2(acc), y1 = y2(acc + v);
        const rr = el('rect', { x: fx, y: y1, width: bw, height: y0 - y1, rx: 3, fill: A, opacity: j ? 0.6 : 1 }, svg); rr.style.transformOrigin = fx + 'px ' + base + 'px';
        el('text', { x: fx + bw + 6, y: (y0 + y1) / 2 + 4, 'font-size': 10.5, fill: INK2 }, svg, '$' + fmt(Math.round(v)) + 'M');
        hover(rr, `<b>${esc(r.label)}</b><br>${esc(r.value)}`);
        anim(fig, rr, [{ transform: 'scaleY(0)' }, { transform: 'scaleY(1)' }], { duration: 600, delay: 800 + j * 400 });
        acc += v;
      });
      if (capexV && fund.length) el('text', { x: fx + bw / 2, y: y2(fundV) - 7, 'font-size': 13, 'font-weight': 600, fill: INK, 'text-anchor': 'middle', 'font-family': MONO }, svg, (fundV / capexV * 100).toFixed(1) + '%');
      el('text', { x: fx + bw / 2, y: base + 16, 'font-size': 11, fill: INK2, 'text-anchor': 'middle' }, svg, lab.funding);
    }
    el('text', { x: panelX(2), y: H - 6, 'font-size': 10.5, fill: INK2 }, svg, 'Dashed bars are Faraday estimates.');
  }

  /* ---------- profit_pool: rows {layer, item, value, unit, kind, cpo_effect}; left = reported currency pools by layer, right = per-unit content ---------- */
  function pool(fig, plot, f, node) {
    const lab = labelsOf(node);
    const idx = (a) => (node.getAttribute(a) || '').split(',').filter((s) => s !== '').map(Number);
    const left = idx('data-pool-left').map((i) => f.rows[i]), right = idx('data-pool-right').map((i) => f.rows[i]);
    const unsized = f.rows.filter((r) => r.kind === 'unsized');
    const lorder = layerOrderOf(f.rows), known = ['passive', 'active_system', 'compute'];
    const fixedLayers = lorder.every((l) => known.indexOf(l) >= 0);
    const colOf = (l) => fixedLayers ? (l === 'passive' ? B : l === 'active_system' ? A : '#C3C9BC') : ([B, A][lorder.indexOf(l)] || '#C3C9BC');
    const order = {}; lorder.forEach((l, k) => { order[l] = fixedLayers ? known.indexOf(l) : k; });
    const eff = (r) => typeof r.shift_effect === 'string' ? r.shift_effect : (r.cpo_effect || '');
    const L1 = left.slice().sort((a, b) => (order[a.layer] - order[b.layer]) || (money(b.value) - money(a.value)));
    const rowH = 40, T = 36, H = Math.max(T + 18 + L1.length * rowH, 300);
    const svg = el('svg', { viewBox: `0 0 940 ${H}`, role: 'img', 'aria-label': f.title }, plot);
    const Wl = right.length || unsized.length ? 540 : 900;
    if (L1.length) {
      const unit = L1[0].unit || 'USD';
      el('text', { x: 0, y: 16, 'font-size': 12.5, 'font-weight': 600, fill: INK }, svg, `Revenue pools, ${unit} billions (named companies only)`);
      const vmax = niceMax(Math.max(...L1.map((r) => money(r.value) / 1000)) * 1.08, 4), Lx = 0, x = (v) => Lx + v / vmax * (Wl - 90);
      L1.forEach((r, i) => {
        const cy = T + 18 + i * rowH, v = money(r.value) / 1000, self = (node.getAttribute('data-self') || '').toLowerCase();
        el('text', { x: 0, y: cy - 6, 'font-size': 12.5, 'font-weight': self && r.item.toLowerCase().startsWith(self) ? 700 : 500, fill: INK }, svg, r.item.length > 70 ? r.item.slice(0, 68) + '…' : r.item);
        const bar = el('rect', { x: Lx, y: cy, width: Math.max(2, x(v) - Lx), height: 14, rx: 3, fill: colOf(r.layer) }, svg); bar.style.transformOrigin = Lx + 'px ' + cy + 'px';
        el('text', { x: x(v) + 6, y: cy + 11, 'font-size': 12, fill: INK, 'font-family': MONO }, svg, r.value);
        const hit = el('rect', { x: 0, y: cy - rowH + 16, width: Wl, height: rowH, fill: 'transparent' }, svg);
        hover(hit, `<b>${esc(r.item)}</b><br>${esc(r.value)} · ${esc((lab.layers && lab.layers[r.layer]) || LAYER_NAMES[r.layer] || r.layer)}${eff(r) ? '<br>' + esc(lab.shift) + ': ' + esc(eff(r)) : ''}`);
        anim(fig, bar, [{ transform: 'scaleX(0)' }, { transform: 'scaleX(1)' }], { duration: 700, delay: i * 120 });
      });
    }
    const X0 = 600;
    if (right.length) {
      const unit = right[0].unit;
      el('text', { x: X0, y: 16, 'font-size': 12.5, 'font-weight': 600, fill: INK }, svg, lab.per_unit_head || (unit ? unit.charAt(0).toUpperCase() + unit.slice(1) + ' per unit' : 'Per unit'));
      const vmax = Math.max(...right.map((r) => scaled(r.value))) * 1.06, yv = (v) => H - 50 - (v / vmax) * (H - 50 - T - 30), bw = 64;
      right.forEach((r, i) => {
        const cx = X0 + 62 + i * 115, v = scaled(r.value), top = yv(v);
        const rect = el('rect', { x: cx - bw / 2, y: top, width: bw, height: H - 50 - top, rx: 3, fill: colOf(r.layer === 'compute' && fixedLayers ? 'passive' : r.layer), opacity: i ? 1 : 0.7 }, svg);
        if (r.kind === 'estimate') { rect.setAttribute('stroke-dasharray', '4 3'); rect.setAttribute('stroke', INK2); }
        rect.style.transformOrigin = cx + 'px ' + (H - 50) + 'px';
        el('text', { x: cx, y: top - 7, 'font-size': 14, 'font-weight': 600, fill: INK, 'text-anchor': 'middle', 'font-family': MONO }, svg, unitLabel(r.value));
        wrap(r.item, 18).slice(0, 3).forEach((ln, li) => el('text', { x: cx, y: H - 34 + li * 13, 'font-size': 11, fill: INK2, 'text-anchor': 'middle' }, svg, ln));
        hover(rect, `<b>${esc(r.value)}</b><br>${esc(r.item)}${eff(r) ? '<br>' + esc(lab.shift) + ': ' + esc(eff(r)) : ''}`);
        anim(fig, rect, [{ transform: 'scaleY(0)' }, { transform: 'scaleY(1)' }], { duration: 800, delay: 500 + i * 300 });
      });
    }
    unsized.slice(0, 2).forEach((r, i) => {
      const bx = Math.min(X0 + 32 + right.length * 115 + i * 132, 940 - 128), by = T + 8;
      const g = el('g', {}, svg);
      el('rect', { x: bx, y: by, width: 126, height: 62, rx: 4, fill: 'none', stroke: RULEC, 'stroke-dasharray': '4 3' }, g);
      el('text', { x: bx + 10, y: by + 20, 'font-size': 11.5, 'font-weight': 600, fill: INK2 }, g, r.item.length > 19 ? r.item.slice(0, 18) + '…' : r.item);
      wrap('not sized' + (r.value && !/^not sized$/i.test(r.value) ? ': ' + r.value.replace(/^not sized:?\s*/i, '') : ''), 20).slice(0, 2).forEach((ln, li) => el('text', { x: bx + 10, y: by + 36 + li * 13, 'font-size': 11, fill: INK2 }, g, ln));
    });
  }


  /* ---------- where_they_play: isometric campus; rows {area, role, label, note} ---------- */
  function campus(fig, plot, f) {
    const W = 940, H = 535, ox = 350, oy = 186, cx = 22.5, cy = 13, cz = 26, GOLD = B, GREY = '#C3C9BC';
    const rows = f.rows;
    const roleOf = (area) => { const r = rows.find((d) => d.area === area); return r ? r.role : null; };
    const has = (area) => roleOf(area) != null;
    const svg = el('svg', { viewBox: `0 0 ${W} ${H}`, role: 'img', 'aria-label': f.title }, plot);
    const P = (x, y, z) => [ox + (x - y) * cx, oy + (x + y) * cy - (z || 0) * cz];
    const pts = (a) => a.map((p) => P(p[0], p[1], p[2]).map((n) => n.toFixed(1)).join(',')).join(' ');
    const poly = (a, attrs) => el('polygon', Object.assign({ points: pts(a) }, attrs), svg);
    function box(x0, y0, x1, y1, z0, z1, c, o) {
      o = o || {};
      const st = { stroke: o.stroke || 'none', 'stroke-width': 1, 'fill-opacity': o.op || 1 };
      poly([[x0, y1, z1], [x1, y1, z1], [x1, y1, z0], [x0, y1, z0]], Object.assign({ fill: c[1] }, st));
      poly([[x1, y0, z1], [x1, y1, z1], [x1, y1, z0], [x1, y0, z0]], Object.assign({ fill: c[2] }, st));
      poly([[x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1]], Object.assign({ fill: c[0] }, st));
    }
    const fibers = [];
    function fiber(a, w, dash, plays) {
      const colr = plays ? GOLD : GREY;
      const d = 'M' + a.map((p) => P(p[0], p[1], p[2]).map((n) => n.toFixed(1)).join(',')).join('L');
      const baseP = el('path', { d, fill: 'none', stroke: colr, 'stroke-width': w, 'stroke-linejoin': 'round', 'stroke-linecap': 'round' }, svg);
      if (dash) baseP.setAttribute('stroke-dasharray', dash);
      const glow = plays ? el('path', { d, fill: 'none', stroke: '#FFF8E6', 'stroke-width': Math.max(1, w - 1.5), 'stroke-linecap': 'round', 'stroke-dasharray': '2 26', opacity: reduce ? 0 : 0.95 }, svg) : null;
      fibers.push({ base: baseP, glow });
      return baseP;
    }
    const EQ = ['#DADED4', '#B7BEAF', '#A2AA9A'], EQG = [GOLD, '#B08224', '#9C7420'], HALL = ['#325638', '#325638', '#325638'];
    const eq = (area) => roleOf(area) === 'plays' ? EQG : EQ;
    const text = (p, t, o) => el('text', Object.assign({ x: p[0], y: p[1], 'font-size': 12, 'font-weight': 600, fill: INK, 'text-anchor': 'middle' }, o || {}), svg, t);
    const plays = (area) => roleOf(area) === 'plays';

    /* remote halls (campus context) */
    [[-7.5, 2.75, 'DC2'], [-2, -7.5, 'DC3'], [8.5, -8, 'DC4']].forEach((h) => {
      box(h[0], h[1], h[0] + 5, h[1] + 3.5, 0, 1.2, HALL, { op: 0.14, stroke: '#325638' });
      const p = P(h[0] + 2.5, h[1] + 1.75, 1.2); text([p[0], p[1] + 4], h[2]);
    });
    if (has('campus_backbone')) {
      fiber([[16, 6.25, 0], [16, -2.5, 0], [-1, -2.5, 0], [-1, 4.5, 0], [-2.5, 4.5, 0]], 4, null, plays('campus_backbone'));
      fiber([[11, -2.5, 0], [11, -4.5, 0]], 4, null, plays('campus_backbone'));
      fiber([[0.5, -2.5, 0], [0.5, -4, 0]], 4, null, plays('campus_backbone'));
    }
    if (has('carrier_longhaul')) {
      fiber([[16, 2, 0], [21, 2, 0]], 4, '10 6', plays('carrier_longhaul'));
      const a = P(21, 2, 0); el('path', { d: `M${a[0] + 12},${a[1] + 7}l-14,-1.5l5.5,-9.5z`, fill: plays('carrier_longhaul') ? GOLD : GREY }, svg);
      text([a[0] + 18, a[1] + 3], 'Carrier and', { 'text-anchor': 'start', 'font-weight': 400, fill: INK2 });
      text([a[0] + 18, a[1] + 18], 'long-haul networks', { 'text-anchor': 'start', 'font-weight': 400, fill: INK2 });
    }
    if (has('power_train')) { box(15, 8.5, 17, 10, 0, 1, eq('power_train')); text(P(16, 10.6, 0), 'Power', { 'font-weight': 400, fill: INK2 }); }

    /* DC1 cutaway: back walls and floor (building shell) */
    const shell = plays('building_shell');
    poly([[0, 0, 1], [14, 0, 1], [14, 0, 0], [0, 0, 0]], { fill: shell ? '#E8D29E' : '#E6DFD2', stroke: shell ? GOLD : RULEC, 'stroke-width': 1 });
    poly([[0, 0, 1], [0, 9, 1], [0, 9, 0], [0, 0, 0]], { fill: shell ? '#DDC388' : '#DCD4C5', stroke: shell ? GOLD : RULEC, 'stroke-width': 1 });
    poly([[0, 0, 0], [14, 0, 0], [14, 9, 0], [0, 9, 0]], { fill: '#F1ECE2', stroke: shell ? GOLD : RULEC, 'stroke-width': 1.25 });
    if (has('cooling')) { box(1, -1.6, 4, -0.4, 0, 1.4, eq('cooling')); text(P(2.5, -2.2, 1.4), 'Cooling', { 'font-weight': 400, fill: INK2 }); }

    /* equipment, back to front */
    function rackRow(x0, y0, n, wd, c) {
      box(x0, y0, x0 + n * wd, y0 + 0.9, 0, 2, c);
      for (let i = 1; i < n; i++) { const xx = x0 + i * wd; el('polyline', { points: pts([[xx, y0, 2], [xx, y0 + 0.9, 2], [xx, y0 + 0.9, 0]]), fill: 'none', stroke: '#8E9787', 'stroke-width': 0.8 }, svg); }
    }
    const computeRows = has('compute') || has('rack_row');
    if (computeRows) { rackRow(1, 1, 6, 0.75, eq('compute')); rackRow(1, 3, 6, 0.75, eq('compute')); rackRow(1, 5, 6, 0.75, eq('compute')); }
    if (has('storage')) { rackRow(8.6, 1.2, 4, 0.7, eq('storage')); rackRow(8.6, 3.2, 4, 0.7, eq('storage')); }
    const mda = has('main_distribution') || has('indoor_trunks');
    if (mda) rackRow(6.8, 7.2, 2, 0.9, eq('main_distribution'));
    if (has('meet_me')) {
      const mm = rows.some((d) => d.area === 'meet_me' && d.role === 'plays');
      box(13, 6, 13.5, 6.5, 0, 1.2, mm ? EQG : EQ);
      box(11.4, 5.6, 14, 9, 0, 2.4, mm ? [GOLD, GOLD, GOLD] : EQ, { op: 0.13, stroke: mm ? GOLD : '#8E9787' });
    }
    /* overhead fiber inside the hall */
    const rowY = [1, 3, 5];
    if (has('rack_row')) rowY.forEach((yy) => fiber([[1.3, yy + 0.45, 2.03], [5.3, yy + 0.45, 2.03]], 2, null, plays('rack_row')));
    if (has('indoor_trunks')) {
      const p = plays('indoor_trunks');
      if (computeRows) { fiber([[7.25, 7.65, 2], [7.25, 7.65, 2.4], [7.25, 6.5, 2.4], [6.2, 6.5, 2.4], [6.2, 1.45, 2.4]], 3, null, p); rowY.forEach((yy) => fiber([[6.2, yy + 0.45, 2.4], [5.5, yy + 0.45, 2.4], [5.3, yy + 0.45, 2.03]], 3, null, p)); }
      if (has('storage')) { fiber([[8.15, 7.65, 2], [8.15, 7.65, 2.4], [8.15, 6.5, 2.4], [10, 6.5, 2.4], [10, 1.65, 2.4]], 3, null, p); fiber([[10, 3.65, 2.4], [10, 3.65, 2.03]], 3, null, p); fiber([[10, 1.65, 2.4], [10, 1.65, 2.03]], 3, null, p); }
      if (has('meet_me')) fiber([[8.6, 7.9, 2], [8.9, 7.9, 2.4], [13.25, 7.9, 2.4], [13.25, 6.25, 2.4], [13.25, 6.25, 1.2]], 3, null, p);
    }
    if (has('meet_me') && has('campus_backbone')) fiber([[13.5, 6.25, 0.6], [14, 6.25, 0.6], [16, 6.25, 0]], 4, null, plays('campus_backbone'));
    const d1 = P(9.9, 8.5, 0); text([d1[0], d1[1]], 'DC1');

    /* numbered tags: plays 1..n, adjacent A..; order follows rows */
    const POS = {
      'rack_row:plays': [3.4, 3.45, 2.03], 'rack_row:adjacent': [3.4, 3.45, 2.03],
      'indoor_trunks:plays': [6.2, 4.6, 2.4], 'indoor_trunks:adjacent': [6.2, 4.6, 2.4],
      'meet_me:plays': [13.25, 6.25, 1.95], 'meet_me:adjacent': [12.6, 9, 1.2],
      'campus_backbone:plays': [6.5, -2.5, 0], 'campus_backbone:adjacent': [6.5, -2.5, 0],
      'carrier_longhaul:plays': [18.6, 2, 0], 'carrier_longhaul:adjacent': [18.6, 2, 0],
      'compute:plays': [1.7, 5.45, 2.03], 'compute:adjacent': [1.7, 5.45, 2.03],
      'main_distribution:plays': [7.7, 8.1, 1], 'main_distribution:adjacent': [7.7, 8.1, 1],
      'storage:plays': [11.4, 3.65, 1], 'storage:adjacent': [11.4, 3.65, 1],
      'power_train:plays': [16, 9.25, 1], 'power_train:adjacent': [16, 9.25, 1],
      'cooling:plays': [2.5, -1, 1.4], 'cooling:adjacent': [2.5, -1, 1.4],
      'building_shell:plays': [0, 4.5, 1], 'building_shell:adjacent': [0, 4.5, 1],
    };
    const tags = [];
    let np = 0, na = 0;
    rows.forEach((r) => {
      const p = POS[r.area + ':' + r.role];
      if (!p) return;
      const isPlay = r.role === 'plays';
      const label = isPlay ? String(++np) : String.fromCharCode(65 + na++);
      const g = el('g', {}, svg), q = P(p[0], p[1], p[2]);
      el('circle', { cx: q[0], cy: q[1], r: 10, fill: isPlay ? GOLD : GREY, stroke: SURF, 'stroke-width': 2 }, g);
      el('text', { x: q[0], y: q[1] + 4, 'font-size': 11.5, 'font-weight': 600, fill: INK, 'text-anchor': 'middle', 'font-family': MONO }, g, label);
      const hit = el('circle', { cx: q[0], cy: q[1], r: 16, fill: 'transparent' }, g);
      hover(hit, `<b>${esc(r.label)}</b>${r.note ? '<br>' + esc(r.note) : ''}`);
      g.style.transformOrigin = q[0] + 'px ' + q[1] + 'px';
      tags.push(g);
    });
    if (!reduce) fibers.forEach((fb) => { if (fb.glow && fb.glow.animate) fb.glow.animate([{ strokeDashoffset: 28 }, { strokeDashoffset: 0 }], { duration: 1100, iterations: Infinity, easing: 'linear' }); });
    fibers.forEach((fb, i) => {
      const len = fb.base.getTotalLength ? fb.base.getTotalLength() : 400;
      if (!fb.base.getAttribute('stroke-dasharray')) anim(fig, fb.base, [{ strokeDasharray: len, strokeDashoffset: len }, { strokeDasharray: len, strokeDashoffset: 0 }], { duration: 900, delay: 120 + i * 90, easing: 'ease-out' });
    });
    tags.forEach((g, i) => anim(fig, g, [{ transform: 'scale(0)' }, { transform: 'scale(1)' }], { duration: 300, delay: 600 + i * 120 }));
  }

  const DRAW = { agreements_timeline: agreements, financials, peers, signal_velocity: velocity, where_they_play: campus, unit_economics_bridge: bridge, profit_pool: pool };
  document.querySelectorAll('figure[data-fig-index]').forEach((node) => {
    const i = node.getAttribute('data-fig-index'), f = spec.figures[+i], plot = node.querySelector('.plot');
    if (!f || !DRAW[f.type] || !plot) return;
    try { DRAW[f.type](i, plot, f, node); } catch (e) { console.warn('BL4 figure ' + f.type + ' failed: ' + e.message); }
  });
  document.querySelectorAll('button.play').forEach((b) => b.addEventListener('click', () => play(b.dataset.fig)));
  if ('IntersectionObserver' in window && !reduce) {
    const seen = {};
    const io = new IntersectionObserver((es) => es.forEach((e) => { const fi = e.target.getAttribute('data-fig-index'); if (e.isIntersecting && !seen[fi]) { seen[fi] = 1; play(fi); } }), { threshold: 0.35 });
    document.querySelectorAll('figure[data-fig-index]').forEach((n) => io.observe(n));
  }
  if (reduce) document.querySelectorAll('button.play').forEach((b) => { b.hidden = true; });
})();
