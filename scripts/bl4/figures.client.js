/* BL4-03 (FDY-571) figure library. Inlined into every rendered briefing by scripts/bl4/render.mjs.
   Ported from the approved Corning Optical template (docs/bl4/template/corning-optical.index.html):
   same geometry, colours, motion and tooltips, generalised to read spec.figures[].rows.
   Browser-only, no dependencies, no network. Reads <script type="application/json" id="brief-spec">. */
(function () {
  const spec = JSON.parse(document.getElementById('brief-spec').textContent);
  const NS = 'http://www.w3.org/2000/svg';
  const css = (n) => getComputedStyle(document.documentElement).getPropertyValue(n).trim();
  const A = css('--series-a'), B = css('--series-b'), INK = css('--ink'), INK2 = css('--ink-2'), HAIR = css('--hair'),
    SURF = '#FCFAF6', FOREST = css('--forest'), RULEC = css('--rule');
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
  function financials(fig, plot, f) {
    const q = f.rows.map((d) => ({ p: d.period, s: money(d.sales), n: money(d.net_income) }));
    const W = 940, H = 380, L = 52, R = 16, T = 26, Bm = 64, max = niceMax(Math.max(...q.map((d) => d.s || 0)) * 1.05, 5);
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
      hover(hit, `<b>${esc(d.p)}</b><br>Net sales $${fmt(Math.round(d.s || 0))}M${d.n != null ? `<br>Net income $${fmt(Math.round(d.n))}M<br>Net income margin ${m}%` : ''}`);
      anim(fig, s, [{ transform: 'scaleY(0)' }, { transform: 'scaleY(1)' }], { duration: 800, delay: i * 110 });
      if (nodes[1]) anim(fig, nodes[1], [{ transform: 'scaleY(0)' }, { transform: 'scaleY(1)' }], { duration: 800, delay: i * 110 + 250 });
      anim(fig, val, [{ opacity: 0 }, { opacity: 1 }], { duration: 300, delay: i * 110 + 700 });
    });
    el('text', { x: L - 8, y: base + 36, 'font-size': 11, fill: INK2, 'text-anchor': 'end' }, svg, 'margin');
  }

  /* ---------- peers: {company, business, growth, revenue, period, note, self}; ranked bars ---------- */
  function peers(fig, plot, f) {
    const d = f.rows.map((p) => Object.assign({}, p, { g: num(p.growth) }))
      .sort((a, b) => (b.g == null ? -Infinity : b.g) - (a.g == null ? -Infinity : a.g));
    const W = 940, L = 250, R = 170, T = 30, rowH = 44, H = T + d.length * rowH + 34;
    const top = Math.max(10, ...d.map((p) => p.g || 0)), step = niceMax(top, 4) / 4, max = step * 4;
    const svg = el('svg', { viewBox: `0 0 ${W} ${H}`, role: 'img', 'aria-label': f.title }, plot);
    const x = (v) => L + v / max * (W - L - R);
    for (let k = 0; k <= 4; k++) { const t = step * k; el('line', { x1: x(t), x2: x(t), y1: T - 4, y2: H - 30, stroke: HAIR, 'stroke-width': 1 }, svg); el('text', { x: x(t), y: H - 12, 'font-size': 11.5, fill: INK2, 'text-anchor': 'middle', 'font-family': MONO }, svg, Math.round(t) + '%'); }
    el('text', { x: W - R + 24, y: T - 10, 'font-size': 11, fill: INK2 }, svg, 'Quarter revenue');
    d.forEach((p, i) => {
      const cy = T + i * rowH + rowH / 2 - 4, h = 18, r = 4;
      el('text', { x: 0, y: cy - 1, 'font-size': 14, 'font-weight': p.self ? 700 : 600, fill: INK }, svg, p.company);
      el('text', { x: 0, y: cy + 14, 'font-size': 11.5, fill: INK2 }, svg, p.business || '');
      let bar = null, lab;
      if (p.g != null) {
        const x1 = x(Math.max(0, p.g));
        bar = el('path', { d: `M${L},${cy - h / 2}H${x1 - r}Q${x1},${cy - h / 2} ${x1},${cy - h / 2 + r}V${cy + h / 2 - r}Q${x1},${cy + h / 2} ${x1 - r},${cy + h / 2}H${L}Z`, fill: p.self ? B : A }, svg);
        bar.style.transformOrigin = L + 'px ' + cy + 'px';
        lab = el('text', { x: x1 + 8, y: cy + 4.5, 'font-size': 12.5, 'font-weight': p.self ? 600 : 400, fill: INK, 'font-family': MONO }, svg, (p.g >= 0 ? '+' : '') + Math.round(p.g * 10) / 10 + '%');
      } else {
        lab = el('text', { x: L + 8, y: cy + 4.5, 'font-size': 12, fill: INK2, 'font-style': 'italic' }, svg, 'growth not reported');
      }
      el('text', { x: W - R + 24, y: cy + 4.5, 'font-size': 12.5, fill: INK, 'font-family': MONO }, svg, p.revenue || '—');
      const hit = el('rect', { x: 0, y: cy - rowH / 2 + 2, width: W, height: rowH - 4, fill: 'transparent' }, svg);
      hover(hit, `<b>${esc(p.company)}</b>${p.business ? ' · ' + esc(p.business) : ''}<br>${p.revenue ? 'Revenue ' + esc(p.revenue) : 'Revenue not reported'}${p.g != null ? ', up ' + esc(p.growth) + ' year over year' : ''}${p.period ? '<br>' + esc(p.period) : ''}${p.note ? '<br>' + esc(p.note) : ''}`);
      if (bar) anim(fig, bar, [{ transform: 'scaleX(0)' }, { transform: 'scaleX(1)' }], { duration: 800, delay: i * 110 });
      anim(fig, lab, [{ opacity: 0 }, { opacity: 1 }], { duration: 300, delay: i * 110 + 650 });
    });
    el('line', { x1: L, x2: L, y1: T - 4, y2: H - 30, stroke: RULEC, 'stroke-width': 1 }, svg);
  }

  /* ---------- signal_velocity: {month, n, event} ---------- */
  function velocity(fig, plot, f) {
    const v = f.rows.map((d) => ({ m: monthLabel(d.month), raw: d.month, n: num(d.n != null ? d.n : d.distinct_headlines) || 0, ev: d.event || '' }));
    const W = 940, H = 340, L = 44, R = 20, T = 58, Bm = 40, max = niceMax(Math.max(...v.map((d) => d.n)) * 1.05, 4);
    const svg = el('svg', { viewBox: `0 0 ${W} ${H}`, role: 'img', 'aria-label': f.title }, plot);
    const y = (n) => T + (1 - n / max) * (H - T - Bm), step = (W - L - R) / Math.max(1, v.length - 1), x = (i) => L + i * step;
    for (let k = 0; k <= 4; k++) { const t = max / 4 * k; el('line', { x1: L, x2: W - R, y1: y(t), y2: y(t), stroke: HAIR, 'stroke-width': 1 }, svg); el('text', { x: L - 8, y: y(t) + 4, 'font-size': 11.5, fill: INK2, 'text-anchor': 'end', 'font-family': MONO }, svg, Math.round(t)); }
    const pts = v.map((d, i) => [x(i), y(d.n)]);
    const line = 'M' + pts.map((p) => p.join(',')).join('L');
    const area = el('path', { d: line + `L${x(v.length - 1)},${y(0)}L${x(0)},${y(0)}Z`, fill: A, opacity: 0.1 }, svg);
    const path = el('path', { d: line, fill: 'none', stroke: A, 'stroke-width': 2, 'stroke-linejoin': 'round', 'stroke-linecap': 'round' }, svg);
    const len = path.getTotalLength ? path.getTotalLength() : 2000; path.setAttribute('stroke-dasharray', len);
    anim(fig, path, [{ strokeDashoffset: len }, { strokeDashoffset: 0 }], { duration: 2400, easing: 'linear' });
    anim(fig, area, [{ opacity: 0 }, { opacity: 0.1 }], { duration: 800, delay: 2000 });
    const labelled = [];
    v.forEach((d, i) => {
      el('text', { x: x(i), y: H - Bm + 20, 'font-size': 12, fill: INK, 'text-anchor': 'middle' }, svg, d.m);
      const c = el('circle', { cx: x(i), cy: y(d.n), r: d.ev ? 5 : 3.5, fill: A, stroke: SURF, 'stroke-width': 2 }, svg);
      c.style.transformOrigin = x(i) + 'px ' + y(d.n) + 'px';
      anim(fig, c, [{ transform: 'scale(0)' }, { transform: 'scale(1)' }], { duration: 300, delay: i * 230 });
      if (d.ev) {
        // Above the point, on the side away from the incoming segment: a point reached from a higher
        // neighbour gets its label to the right, otherwise to the left (template rule). Last two below.
        const below = i >= v.length - 2, fromHigher = i > 0 && v[i - 1].n > d.n;
        const anchor = i === 0 || (!below && fromHigher) ? 'start' : 'end';
        const lx = i === 0 ? x(i) - 6 : below ? x(i) - 8 : fromHigher ? x(i) + 8 : x(i) + 4;
        let ly = below ? y(d.n) + 18 : y(d.n) - 14;
        // nudge a label that would sit on top of the previous one (label-collision fix)
        const prev = labelled[labelled.length - 1];
        if (prev && Math.abs(prev.x - lx) < 150 && Math.abs(prev.y - ly) < 14) ly = prev.y - 16;
        labelled.push({ x: lx, y: ly });
        const t = el('text', { x: lx, y: Math.max(12, ly), 'font-size': 11.5, fill: INK2, 'text-anchor': anchor }, svg, d.ev);
        anim(fig, t, [{ opacity: 0 }, { opacity: 1 }], { duration: 300, delay: i * 230 + 200 });
      }
      const hit = el('rect', { x: x(i) - step / 2, y: T - 20, width: step, height: H - T - Bm + 24, fill: 'transparent' }, svg);
      hover(hit, `<b>${esc(d.raw)}</b><br>${d.n} distinct headlines${d.ev ? '<br>' + esc(d.ev) : ''}`);
    });
    const lp = pts[pts.length - 1];
    const pulse = el('circle', { r: 7, fill: 'none', stroke: B, 'stroke-width': 2, cx: lp[0], cy: lp[1] }, svg);
    pulse.style.transformOrigin = lp[0] + 'px ' + lp[1] + 'px';
    if (!reduce && pulse.animate) pulse.animate([{ transform: 'scale(.8)', opacity: 0.9 }, { transform: 'scale(2.2)', opacity: 0 }], { duration: 1800, iterations: Infinity }); else pulse.remove();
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

  const DRAW = { agreements_timeline: agreements, financials, peers, signal_velocity: velocity, where_they_play: campus };
  document.querySelectorAll('figure[data-fig-index]').forEach((node) => {
    const i = node.getAttribute('data-fig-index'), f = spec.figures[+i], plot = node.querySelector('.plot');
    if (!f || !DRAW[f.type] || !plot) return;
    try { DRAW[f.type](i, plot, f); } catch (e) { console.warn('BL4 figure ' + f.type + ' failed: ' + e.message); }
  });
  document.querySelectorAll('button.play').forEach((b) => b.addEventListener('click', () => play(b.dataset.fig)));
  if ('IntersectionObserver' in window && !reduce) {
    const seen = {};
    const io = new IntersectionObserver((es) => es.forEach((e) => { const fi = e.target.getAttribute('data-fig-index'); if (e.isIntersecting && !seen[fi]) { seen[fi] = 1; play(fi); } }), { threshold: 0.35 });
    document.querySelectorAll('figure[data-fig-index]').forEach((n) => io.observe(n));
  }
  if (reduce) document.querySelectorAll('button.play').forEach((b) => { b.hidden = true; });
  if (spec.logo && /^data:image\//.test(spec.logo.src || '')) {
    const slot = document.getElementById('cover-logo');
    if (slot && !slot.classList.contains('filled')) { const im = new Image(); im.src = spec.logo.src; im.alt = spec.logo.alt || ''; slot.textContent = ''; slot.appendChild(im); slot.classList.add('filled'); }
  }
})();
