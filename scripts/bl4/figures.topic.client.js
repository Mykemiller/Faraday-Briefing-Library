/* BL4-10 (FDY-581) Lane C topic profile figures (Theater and Sector): theater_map, capital_flows, market_size.
   Inlined by scripts/bl4/render.mjs AFTER figures.client.js, for the profiles whose x-render.client_files names
   this file (topic-theater, topic-sector); company and state pages never carry it. peers, signal_velocity and
   agreements_timeline are drawn by figures.client.js. Self-contained: its own helpers, replay buttons and entry
   motion. Browser-only, no dependencies, no network. Row contracts: docs/bl4/profiles/topic-*.schema.json $defs.
   Estimates and forecasts are drawn grey and labelled "est."; announced money is drawn apart from closed money. */
(function () {
  const specNode = document.getElementById('brief-spec');
  if (!specNode) return;
  const spec = JSON.parse(specNode.textContent);
  const NS = 'http://www.w3.org/2000/svg';
  const css = (n) => getComputedStyle(document.documentElement).getPropertyValue(n).trim();
  const A = css('--series-a') || '#2A7A50', B = css('--series-b') || '#C4922A', INK = css('--ink') || '#141210',
    INK2 = css('--ink-2') || '#4A4740', HAIR = css('--hair') || '#DDD5C8', AMBER = css('--amber') || '#B8710A', SURF = '#FCFAF6';
  const GREY = '#C3C9BC';
  const SANS = 'Inter, system-ui, sans-serif', MONO = 'IBM Plex Mono, monospace';
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const esc = (s) => String(s == null ? '' : s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const fmt = (n) => Number(n).toLocaleString('en-US');
  const trunc = (s, n) => { const t = String(s == null ? '' : s); return t.length > n ? t.slice(0, n - 1) + '…' : t; };
  const human = (s) => String(s == null ? '' : s).replace(/_/g, ' ');
  function wrap(s, n, max) {
    const out = []; let cur = '';
    String(s == null ? '' : s).split(/\s+/).forEach((w) => {
      if (!cur) cur = w; else if ((cur + ' ' + w).length <= n) cur += ' ' + w; else { out.push(cur); cur = w; }
    });
    if (cur) out.push(cur);
    if (out.length > max) { const keep = out.slice(0, max); keep[max - 1] = trunc(out.slice(max - 1).join(' '), n); return keep; }
    return out;
  }
  function el(tag, attrs, parent, text) {
    const e = document.createElementNS(NS, tag);
    for (const k in attrs) e.setAttribute(k, attrs[k]);
    if (text != null) e.textContent = text;
    if (parent) parent.appendChild(e);
    return e;
  }
  const tip = document.getElementById('tip');
  function hover(node, html) {
    if (!tip) return;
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
  const anims = {};
  const anim = (fig, node, frames, opts) => { (anims[fig] = anims[fig] || []).push({ node, frames, opts }); };
  function play(fig) {
    if (reduce) return;
    (anims[fig] || []).forEach((a) => { if (a.node.animate) a.node.animate(a.frames, Object.assign({ easing: 'cubic-bezier(.2,.7,.2,1)', fill: 'backwards' }, a.opts)); });
  }
  const grow = (fig, node, x, delay) => { node.style.transformOrigin = x + 'px 0'; anim(fig, node, [{ transform: 'scaleX(0)' }, { transform: 'scaleX(1)' }], { duration: 700, delay: delay || 0 }); };
  const rise = (fig, node, y, delay) => { node.style.transformOrigin = '0 ' + y + 'px'; anim(fig, node, [{ transform: 'scaleY(0)' }, { transform: 'scaleY(1)' }], { duration: 700, delay: delay || 0 }); };
  const fade = (fig, node, delay) => anim(fig, node, [{ opacity: 0, transform: 'translateX(-6px)' }, { opacity: 1, transform: 'translateX(0)' }], { duration: 450, delay: delay || 0 });
  const svgOf = (plot, w, h, label) => el('svg', { viewBox: `0 0 ${w} ${h}`, width: '100%', role: 'img', 'aria-label': label || '' }, plot);
  const txt = (svg, x, y, s, o) => el('text', Object.assign({ x, y, 'font-size': 12, fill: INK2, 'font-family': SANS }, o || {}), svg, s);

  /* ---------- theater_map: Theater -> Sectors -> Threads, three columns joined by curves ---------- */
  function theaterMap(fig, plot, f) {
    const rows = f.rows.filter(Boolean);
    const root = rows.find((r) => r.node_type === 'theater');
    const sectors = rows.filter((r) => r.node_type === 'sector');
    const threadsOf = (s) => rows.filter((r) => r.node_type === 'thread' && r.parent_id === s.node_id);
    const orphans = rows.filter((r) => r.node_type === 'thread' && !sectors.some((s) => s.node_id === r.parent_id));
    const lines = [];
    sectors.forEach((s) => { const th = threadsOf(s); lines.push({ s, th: th.length ? th : [null] }); });
    const slot = 40, W = 720, X0 = 0, X1 = 230, X2 = 470, BW = 200, BH = 30;
    const nThreads = lines.reduce((a, l) => a + l.th.length, 0) + orphans.length;
    const H = Math.max(120, nThreads * slot + 30);
    const svg = svgOf(plot, W, H, f.title);
    const EXP = { high: AMBER, medium: B, low: GREY };
    const box = (x, y, r, fill, ink, bold) => {
      const g = el('g', {}, svg);
      const rect = el('rect', { x, y: y - BH / 2, width: BW, height: BH, rx: 3, fill, stroke: r && r.exposure ? EXP[r.exposure] : HAIR, 'stroke-width': r && r.exposure ? 2 : 1 }, g);
      el('text', { x: x + 8, y: y + 4, 'font-size': 12, fill: ink, 'font-family': SANS, 'font-weight': bold ? 700 : 500 }, g, trunc(r ? r.label : '', 30));
      if (r && r.signal_count_90d != null) el('text', { x: x + BW - 6, y: y + 4, 'font-size': 10.5, fill: ink, 'font-family': MONO, 'text-anchor': 'end' }, g, fmt(r.signal_count_90d));
      if (r) hover(rect, `<b>${esc(r.label)}</b><br>${esc(human(r.node_type))}${r.force ? '<br>Force: ' + esc(r.force) : ''}${r.signal_count_90d != null ? '<br>' + fmt(r.signal_count_90d) + ' signals, last 90 days' : ''}${r.exposure ? '<br>Exposure: ' + esc(r.exposure) : ''}${r.companies && r.companies.length ? '<br>' + esc(r.companies.join(', ')) : ''}${r.note ? '<br>' + esc(r.note) : ''}`);
      return g;
    };
    const curve = (x1, y1, x2, y2) => el('path', { d: `M${x1},${y1} C${(x1 + x2) / 2},${y1} ${(x1 + x2) / 2},${y2} ${x2},${y2}`, fill: 'none', stroke: HAIR, 'stroke-width': 1.5 }, svg);
    txt(svg, X0, 12, 'Theater', { 'font-weight': 600, fill: INK });
    txt(svg, X1, 12, 'Sectors', { 'font-weight': 600, fill: INK });
    txt(svg, X2, 12, 'Threads (signals, 90 days)', { 'font-weight': 600, fill: INK });
    let y = 30 + slot / 2;
    const rootY = 30 + (nThreads * slot) / 2;
    lines.forEach((l, i) => {
      const sy = y + ((l.th.length - 1) * slot) / 2;
      curve(X0 + BW, rootY, X1, sy);
      const sg = box(X1, sy, l.s, A, SURF, true);
      fade(fig, sg, 150 + i * 90);
      l.th.forEach((t, k) => {
        const ty = y + k * slot;
        if (t) { curve(X1 + BW, sy, X2, ty); const tg = box(X2, ty, t, SURF, INK, false); fade(fig, tg, 350 + i * 90 + k * 50); }
      });
      y += l.th.length * slot;
    });
    orphans.forEach((t) => { const tg = box(X2, y, t, SURF, INK, false); fade(fig, tg, 600); y += slot; });
    const rg = box(X0, rootY, root || { label: spec.subject && spec.subject.name, node_type: 'theater' }, INK, SURF, true);
    fade(fig, rg, 0);
  }

  /* ---------- capital_flows: horizontal bars, from -> to, closed money solid, announced money hatched ---------- */
  function capitalFlows(fig, plot, f) {
    const rows = f.rows.filter(Boolean).slice().sort((a, b) => (+b.amount_usd_m || 0) - (+a.amount_usd_m || 0));
    const W = 720, L = 290, R = 120, rh = 34, H = 26 + rows.length * rh + 6;
    const svg = svgOf(plot, W, H, f.title);
    const defs = el('defs', {}, svg);
    const pat = el('pattern', { id: 'cf-hatch-' + fig, width: 6, height: 6, patternUnits: 'userSpaceOnUse', patternTransform: 'rotate(45)' }, defs);
    el('rect', { width: 6, height: 6, fill: B, opacity: 0.35 }, pat);
    el('line', { x1: 0, y1: 0, x2: 0, y2: 6, stroke: B, 'stroke-width': 3 }, pat);
    const max = Math.max.apply(null, rows.map((r) => +r.amount_usd_m || 0)) || 1;
    txt(svg, 0, 14, 'From → to', { 'font-weight': 600, fill: INK });
    txt(svg, L, 14, 'US$ millions', { 'font-weight': 600, fill: INK });
    rows.forEach((r, i) => {
      const y = 24 + i * rh, firm = ['closed', 'completed', 'reported'].indexOf(r.status) >= 0;
      txt(svg, 0, y + 13, trunc(r.from + ' → ' + r.to, 44), { fill: INK });
      txt(svg, 0, y + 26, trunc(human(r.flow_type) + ' · ' + human(r.status) + ' · ' + r.period, 48), { 'font-size': 10.5 });
      const w = ((W - L - R) * (+r.amount_usd_m || 0)) / max;
      const rect = el('rect', { x: L, y: y + 4, width: Math.max(1, w), height: 18, fill: firm ? A : 'url(#cf-hatch-' + fig + ')', stroke: firm ? 'none' : B }, svg);
      txt(svg, L + w + 6, y + 17, fmt(r.amount_usd_m) + (r.deal_count != null ? ' · ' + r.deal_count + ' deals' : ''), { 'font-family': MONO, 'font-size': 11, fill: INK });
      hover(rect, `<b>${esc(r.from)} → ${esc(r.to)}</b><br>US$ ${fmt(r.amount_usd_m)} million · ${esc(human(r.flow_type))}<br>Status: ${esc(human(r.status))} · ${esc(r.period)}${r.deal_count != null ? '<br>' + esc(r.deal_count) + ' deals' : ''}${r.note ? '<br>' + esc(r.note) : ''}`);
      grow(fig, rect, L, i * 80);
    });
  }

  /* ---------- market_size: bars by year per segment, range whiskers, estimates grey and labelled est. ---------- */
  function marketSize(fig, plot, f) {
    const rows = f.rows.filter(Boolean).slice().sort((a, b) => (a.segment === b.segment ? a.year - b.year : a.segment < b.segment ? -1 : 1));
    const segs = []; rows.forEach((r) => { if (segs.indexOf(r.segment) < 0) segs.push(r.segment); });
    const W = 720, H = 290, L = 56, T = 24, base = 236;
    const svg = svgOf(plot, W, H, f.title);
    const max = Math.max.apply(null, rows.map((r) => Math.max(+r.value_usd_bn || 0, +r.value_high || 0))) || 1;
    const sc = (base - T) / (max * 1.08);
    for (let k = 0; k <= 4; k++) {
      const v = (max * 1.08 * k) / 4, yy = base - v * sc;
      el('line', { x1: L, x2: W, y1: yy, y2: yy, stroke: HAIR }, svg);
      txt(svg, L - 6, yy + 4, (Math.round(v * 10) / 10).toString(), { 'text-anchor': 'end', 'font-family': MONO, 'font-size': 10.5 });
    }
    txt(svg, 0, 12, 'US$ billions', { 'font-size': 10.5 });
    const slot = (W - L - 10) / Math.max(1, rows.length), bw = Math.min(56, slot * 0.6);
    rows.forEach((r, i) => {
      const x = L + i * slot + (slot - bw) / 2, v = +r.value_usd_bn || 0, est = r.kind !== 'actual';
      const g = el('g', {}, svg);
      const rect = el('rect', { x, y: base - v * sc, width: bw, height: v * sc, fill: est ? GREY : A, stroke: est ? INK2 : 'none', 'stroke-dasharray': est ? '3 2' : '' }, g);
      if (r.value_low != null && r.value_high != null) {
        el('line', { x1: x + bw / 2, x2: x + bw / 2, y1: base - r.value_high * sc, y2: base - r.value_low * sc, stroke: INK, 'stroke-width': 1.5 }, g);
        el('line', { x1: x + bw / 2 - 6, x2: x + bw / 2 + 6, y1: base - r.value_high * sc, y2: base - r.value_high * sc, stroke: INK }, g);
        el('line', { x1: x + bw / 2 - 6, x2: x + bw / 2 + 6, y1: base - r.value_low * sc, y2: base - r.value_low * sc, stroke: INK }, g);
      }
      el('text', { x: x + bw / 2, y: base - v * sc - 6, 'font-size': 11, fill: INK, 'font-family': MONO, 'text-anchor': 'middle' }, g, v + (est ? ' est.' : ''));
      rise(fig, g, base, i * 80);
      txt(svg, x + bw / 2, base + 16, String(r.year), { 'text-anchor': 'middle', 'font-family': MONO, 'font-size': 11, fill: INK });
      if (segs.length > 1) wrap(r.segment, Math.max(8, Math.floor(slot / 6.5)), 2).forEach((ln, q) => txt(svg, x + bw / 2, base + 30 + q * 12, ln, { 'text-anchor': 'middle', 'font-size': 10 }));
      hover(rect, `<b>${esc(r.segment)} · ${esc(r.year)}</b><br>US$ ${esc(v)} billion${est ? ' (est., ' + esc(r.kind) + ')' : ''}${r.value_low != null ? '<br>Range ' + esc(r.value_low) + '–' + esc(r.value_high) : ''}${r.cagr_pct != null ? '<br>CAGR ' + esc(r.cagr_pct) + '% from ' + esc(r.base_year) : ''}${r.method ? '<br>Method: ' + esc(human(r.method)) : ''}${r.publisher ? '<br>' + esc(r.publisher) : ''}`);
    });
    el('line', { x1: L, x2: W, y1: base, y2: base, stroke: INK2 }, svg);
  }

  const DRAW = { theater_map: theaterMap, capital_flows: capitalFlows, market_size: marketSize };
  const mine = [];
  document.querySelectorAll('figure[data-fig-index]').forEach((node) => {
    const i = node.getAttribute('data-fig-index'), f = spec.figures[+i], plot = node.querySelector('.plot');
    if (!f || !DRAW[f.type] || !plot) return;
    mine.push(node);
    try { DRAW[f.type](i, plot, f, node); } catch (e) { console.warn('BL4 topic figure ' + f.type + ' failed: ' + e.message); }
    const b = node.querySelector('button.play');
    if (b) { b.addEventListener('click', () => play(i)); if (reduce) b.hidden = true; }
  });
  if ('IntersectionObserver' in window && !reduce && mine.length) {
    const seen = {};
    const io = new IntersectionObserver((es) => es.forEach((e) => { const fi = e.target.getAttribute('data-fig-index'); if (e.isIntersecting && !seen[fi]) { seen[fi] = 1; play(fi); } }), { threshold: 0.35 });
    mine.forEach((n) => io.observe(n));
  }
})();
