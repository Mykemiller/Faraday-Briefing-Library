/* BL4-10 (FDY-581) US state profile figures: energy_posture, water_stress, footprint_timeline, momentum_matrix,
   jpas_profile. Inlined by scripts/bl4/render.mjs AFTER figures.client.js, for profile specs only (company pages
   never carry it). Self-contained: its own helpers, replay buttons and entry motion for the figures it draws,
   so figures.client.js stays untouched. Browser-only, no dependencies, no network. Row contracts:
   docs/bl4/profiles/jurisdiction-state.schema.json $defs. JPAS rows carry tier labels and 0-100 scores only. */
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
  /** Word-wrap into at most `max` lines of about `n` characters; the last line is truncated. */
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
  const svgOf = (plot, w, h, label) => el('svg', { viewBox: `0 0 ${w} ${h}`, width: '100%', role: 'img', 'aria-label': label || '' }, plot);
  const txt = (svg, x, y, s, o) => el('text', Object.assign({ x, y, 'font-size': 12, fill: INK2, 'font-family': SANS }, o || {}), svg, s);

  /* ---------- energy_posture: generation mix (stacked share), queue by type, posture metrics vs peer median ---------- */
  function energy(fig, plot, f) {
    const mix = f.rows.filter((r) => r.group === 'generation_mix');
    const queue = f.rows.filter((r) => r.group === 'queue');
    const metrics = f.rows.filter((r) => r.group === 'metric');
    const W = 720, L = 230, R = 140;
    const H = 70 + 26 + queue.length * 26 + 30 + metrics.length * 30 + 10;
    const svg = svgOf(plot, W, H, f.title);
    const PAL = [A, B, '#7F9C7A', '#D9B76A', '#9A8F80', GREY, AMBER, '#5E7A5C'];
    txt(svg, 0, 14, 'Generation mix, share of in-state output', { 'font-weight': 600, fill: INK });
    const total = mix.reduce((a, r) => a + (+r.value || 0), 0) || 100;
    let x = 0;
    mix.forEach((r, i) => {
      const w = (W * (+r.value || 0)) / Math.max(100, total);
      const g = el('g', {}, svg);
      const rect = el('rect', { x, y: 24, width: Math.max(0, w - 1), height: 28, fill: PAL[i % PAL.length] }, g);
      if (w > 54) el('text', { x: x + 6, y: 43, 'font-size': 11.5, fill: i === 0 ? SURF : INK, 'font-family': SANS }, g, `${trunc(r.label, Math.floor(w / 7))} ${r.value}%`);
      hover(rect, `<b>${esc(r.label)}</b><br>${esc(r.value)}${esc(r.unit)} of in-state generation${r.entity ? '<br>' + esc(r.entity) : ''} · ${esc(r.as_of)}`);
      grow(fig, g, 0, i * 60);
      x += w;
    });
    let y = 80;
    if (queue.length) {
      txt(svg, 0, y, 'Interconnection queue', { 'font-weight': 600, fill: INK }); y += 14;
      const max = Math.max.apply(null, queue.map((r) => +r.value || 0)) || 1;
      queue.forEach((r, i) => {
        const w = ((W - L - R) * (+r.value || 0)) / max;
        txt(svg, 0, y + 15, trunc(r.label, 32));
        const rect = el('rect', { x: L, y: y + 3, width: Math.max(1, w), height: 16, fill: B }, svg);
        txt(svg, L + w + 6, y + 15, `${fmt(r.value)} ${r.unit}`, { 'font-family': MONO, fill: INK });
        hover(rect, `<b>${esc(r.label)}</b><br>${fmt(r.value)} ${esc(r.unit)} in queue${r.entity ? '<br>' + esc(r.entity) : ''} · ${esc(r.as_of)}`);
        grow(fig, rect, L, 200 + i * 70);
        y += 26;
      });
    }
    if (metrics.length) {
      y += 12; txt(svg, 0, y, 'Posture metrics (tick = peer median)', { 'font-weight': 600, fill: INK }); y += 8;
      metrics.forEach((r, i) => {
        const ref = Math.max(+r.value || 0, +r.value_high || 0, +r.peer_median || 0) || 1;
        const sc = (W - L - R) / (ref * 1.1);
        txt(svg, 0, y + 17, trunc(r.label, 32));
        const rect = el('rect', { x: L, y: y + 6, width: r.peer_median != null || r.value_high != null ? Math.max(1, (+r.value || 0) * sc) : 4, height: 14, fill: A }, svg);
        if (r.value_high != null) el('rect', { x: L + (+r.value) * sc, y: y + 6, width: Math.max(0, (r.value_high - r.value) * sc), height: 14, fill: A, opacity: 0.35 }, svg);
        if (r.peer_median != null) el('line', { x1: L + r.peer_median * sc, x2: L + r.peer_median * sc, y1: y + 2, y2: y + 24, stroke: INK, 'stroke-width': 2 }, svg);
        txt(svg, r.peer_median != null || r.value_high != null ? W - R + 6 : L + 12, y + 17, `${fmt(r.value)}${r.value_high != null ? '–' + fmt(r.value_high) : ''} ${trunc(r.unit, 18)}${r.peer_median != null ? ' (peer ' + fmt(r.peer_median) + ')' : ''}`, { 'font-family': MONO, fill: INK, 'font-size': 11 });
        hover(rect, `<b>${esc(r.label)}</b><br>${esc(r.value)}${r.value_high != null ? '–' + esc(r.value_high) : ''} ${esc(r.unit)}${r.peer_median != null ? '<br>Peer median ' + esc(r.peer_median) : ''}${r.entity ? '<br>' + esc(r.entity) : ''} · ${esc(r.as_of)}`);
        grow(fig, rect, L, 500 + i * 80);
        y += 30;
      });
    }
  }

  /* ---------- water_stress: stress score by basin or cluster, with share of state data center capacity ---------- */
  const BAND = { low: ['Low', '#D9E4D3', 0.8], low_medium: ['Low-medium', '#E6E7BE', 1.6], medium_high: ['Medium-high', '#E9D59A', 2.5], high: ['High', '#D9A15A', 3.4], extremely_high: ['Extremely high', AMBER, 4.5], arid_low_water_use: ['Arid, low use', '#CFC6B8', 4.0] };
  function water(fig, plot, f) {
    const W = 720, L = 210, MID = 470, H = 34 + f.rows.length * 34;
    const svg = svgOf(plot, W, H, f.title);
    txt(svg, L, 14, 'Baseline water stress (0–5)', { 'font-weight': 600, fill: INK });
    txt(svg, MID + 20, 14, 'Share of state data center MW', { 'font-weight': 600, fill: INK });
    f.rows.forEach((r, i) => {
      const y = 26 + i * 34, b = BAND[r.stress_band] || ['', GREY, 0];
      const score = r.stress_score != null ? +r.stress_score : b[2];
      txt(svg, 0, y + 15, trunc(r.area, 30), { fill: INK });
      if (r.drought_status) txt(svg, 0, y + 28, trunc('Drought: ' + r.drought_status, 34), { 'font-size': 10.5 });
      const w = ((MID - L - 40) * score) / 5;
      const rect = el('rect', { x: L, y: y + 3, width: Math.max(1, w), height: 18, fill: b[1], stroke: '#00000022' }, svg);
      txt(svg, L + w + 6, y + 16, `${b[0]}${r.stress_score != null ? ' · ' + r.stress_score : ''}`, { 'font-family': MONO, 'font-size': 11, fill: INK });
      hover(rect, `<b>${esc(r.area)}</b><br>${esc(b[0])} stress${r.stress_score != null ? ' (' + esc(r.stress_score) + ' of 5)' : ''}${r.drought_status ? '<br>Drought: ' + esc(r.drought_status) : ''}${r.note ? '<br>' + esc(r.note) : ''} · ${esc(r.as_of)}`);
      grow(fig, rect, L, i * 90);
      if (r.share_of_state_capacity_pct != null) {
        const sw = ((W - MID - 90) * r.share_of_state_capacity_pct) / 100;
        const s2 = el('rect', { x: MID + 20, y: y + 3, width: Math.max(1, sw), height: 18, fill: A }, svg);
        txt(svg, MID + 26 + sw, y + 16, `${r.share_of_state_capacity_pct}%${r.dc_capacity_mw != null ? ' · ' + fmt(r.dc_capacity_mw) + ' MW' : ''}`, { 'font-family': MONO, 'font-size': 11, fill: INK });
        hover(s2, `<b>${esc(r.area)}</b><br>${esc(r.share_of_state_capacity_pct)}% of the state's data center capacity${r.dc_capacity_mw != null ? '<br>' + fmt(r.dc_capacity_mw) + ' MW' : ''}`);
        grow(fig, s2, MID + 20, 200 + i * 90);
      }
    });
    el('line', { x1: MID, x2: MID, y1: 22, y2: H - 4, stroke: HAIR }, svg);
  }

  /* ---------- footprint_timeline: stacked operating / under construction / announced by year, cancellations below ---------- */
  function footprint(fig, plot, f) {
    const W = 720, H = 300, L = 58, T = 18, base = 230, bottom = 280;
    const svg = svgOf(plot, W, H, f.title);
    const tot = (r) => (+r.operating_mw || 0) + (+r.under_construction_mw || 0) + (+r.announced_mw || 0);
    const max = Math.max.apply(null, f.rows.map(tot)) || 1;
    const maxC = Math.max.apply(null, f.rows.map((r) => +r.cancelled_mw || 0));
    const sc = (base - T) / max, scC = maxC ? Math.min(sc, (bottom - base - 12) / maxC) : 0;
    const n = f.rows.length, slot = (W - L - 10) / n, bw = Math.min(64, slot * 0.6);
    for (let k = 0; k <= 4; k++) {
      const v = (max * k) / 4, y = base - v * sc;
      el('line', { x1: L, x2: W, y1: y, y2: y, stroke: HAIR }, svg);
      txt(svg, L - 6, y + 4, fmt(Math.round(v)), { 'text-anchor': 'end', 'font-family': MONO, 'font-size': 10.5 });
    }
    txt(svg, 0, 12, `MW (${(f.rows[0] && f.rows[0].basis || '').replace(/_/g, ' ')})`, { 'font-size': 10.5 });
    f.rows.forEach((r, i) => {
      const x = L + i * slot + (slot - bw) / 2;
      let y = base;
      const g = el('g', {}, svg);
      [['operating_mw', A, 'Operating'], ['under_construction_mw', B, 'Under construction'], ['announced_mw', GREY, 'Announced']].forEach(([k, c, lab]) => {
        const v = +r[k] || 0; if (!v) return;
        const h = v * sc; y -= h;
        const rect = el('rect', { x, y, width: bw, height: h, fill: c, stroke: SURF, 'stroke-width': 0.5 }, g);
        hover(rect, `<b>${esc(r.period)} · ${lab}</b><br>${fmt(v)} MW${r.kind === 'estimate' ? ' (est.)' : ''}`);
      });
      rise(fig, g, base, i * 90);
      if (r.cancelled_mw) {
        const h = r.cancelled_mw * scC;
        const rc = el('rect', { x, y: base + 2, width: bw, height: h, fill: AMBER, opacity: 0.85 }, svg);
        hover(rc, `<b>${esc(r.period)} · Cancelled</b><br>${fmt(r.cancelled_mw)} MW`);
      }
      txt(svg, x + bw / 2, bottom + 14, r.period, { 'text-anchor': 'middle', 'font-family': MONO, 'font-size': 11, fill: INK });
      if (r.event) {
        const dot = el('circle', { cx: x + bw / 2, cy: y - 10, r: 5, fill: B, stroke: INK, 'stroke-width': 1 }, svg);
        hover(dot, `<b>${esc(r.period)}</b><br>${esc(r.event)}`);
      }
    });
    el('line', { x1: L, x2: W, y1: base, y2: base, stroke: INK2 }, svg);
  }

  /* ---------- momentum_matrix: local / state / federal x tailwind / mixed / headwind, dated events ---------- */
  function momentum(fig, plot, f) {
    const TIERS = [['local', 'Local'], ['state', 'State'], ['federal', 'Federal']];
    const EFF = [['tailwind', 'Tailwind', A], ['mixed', 'Mixed', B], ['headwind', 'Headwind', AMBER]];
    const calls = spec.momentum_call || {};
    const W = 720, L = 104, top = 26, cw = (W - L) / 3, line = 14, per = 3;
    const cell = (t, e) => f.rows.filter((r) => r.tier === t && r.effect === e).sort((a, b) => (a.date < b.date ? -1 : 1));
    const rowH = TIERS.map(([t]) => Math.max(46, 14 + Math.max.apply(null, EFF.map(([e]) => cell(t, e).length)) * line * per + 8));
    const H = top + rowH.reduce((a, b) => a + b, 0) + 6;
    const svg = svgOf(plot, W, H, f.title);
    EFF.forEach(([, lab, c], j) => { txt(svg, L + j * cw + 8, 16, lab, { 'font-weight': 600, fill: c }); });
    let y = top;
    TIERS.forEach(([t, tl], i) => {
      txt(svg, 0, y + 20, tl, { 'font-weight': 600, fill: INK });
      if (calls[t] && calls[t].call) txt(svg, 0, y + 36, 'Call: ' + calls[t].call, { 'font-size': 10, 'font-family': MONO });
      EFF.forEach(([e, , c], j) => {
        const x = L + j * cw;
        const isCall = calls[t] && calls[t].call === e;
        el('rect', { x: x + 2, y: y + 2, width: cw - 4, height: rowH[i] - 4, fill: isCall ? c + '1F' : SURF, stroke: isCall ? c : HAIR, 'stroke-width': isCall ? 2 : 1 }, svg);
        cell(t, e).forEach((r, k) => {
          const yy = y + 18 + k * line * per;
          const g = el('g', {}, svg);
          el('circle', { cx: x + 12, cy: yy - 4, r: 4, fill: c }, g);
          el('text', { x: x + 22, y: yy, 'font-size': 10.5, fill: INK2, 'font-family': MONO }, g, `${r.date}${r.instrument ? ' · ' + trunc(r.instrument, 14) : ''}`);
          wrap(r.event, Math.floor((cw - 30) / 6), per - 1).forEach((ln, q) => el('text', { x: x + 22, y: yy + (q + 1) * line - 1, 'font-size': 11, fill: INK, 'font-family': SANS }, g, ln));
          const hit = el('rect', { x: x + 4, y: yy - 12, width: cw - 8, height: line * per - 2, fill: 'transparent' }, g);
          hover(hit, `<b>${esc(r.date)} · ${esc(tl)}</b><br>${esc(r.event)}${r.instrument ? '<br>' + esc(r.instrument) : ''}${r.locality ? '<br>' + esc(r.locality) : ''}<br>Status: ${esc(String(r.status).replace(/_/g, ' '))} · ${esc(r.effect)}`);
          anim(fig, g, [{ opacity: 0, transform: 'translateY(6px)' }, { opacity: 1, transform: 'translateY(0)' }], { duration: 400, delay: 120 * (i * 3 + j) + 60 * k });
        });
      });
      y += rowH[i];
    });
  }

  /* ---------- jpas_profile: 0-100 tier readings, measured vs imputed, state median tick. Never weights. ---------- */
  function jpas(fig, plot, f) {
    const W = 720, L = 250, R = 70, rh = 26, H = 24 + f.rows.length * rh + 10;
    const svg = svgOf(plot, W, H, f.title);
    const sc = (W - L - R) / 100;
    [0, 25, 50, 75, 100].forEach((v) => {
      el('line', { x1: L + v * sc, x2: L + v * sc, y1: 16, y2: H - 6, stroke: HAIR }, svg);
      txt(svg, L + v * sc, 12, String(v), { 'text-anchor': 'middle', 'font-family': MONO, 'font-size': 10.5 });
    });
    f.rows.forEach((r, i) => {
      const y = 22 + i * rh, comp = r.tier_code === 'JPAS';
      txt(svg, 0, y + 15, trunc(r.tier_label, 36), { fill: INK, 'font-weight': comp ? 700 : 400 });
      const w = Math.max(0, Math.min(100, +r.score || 0)) * sc;
      const rect = el('rect', { x: L, y: y + 3, width: Math.max(1, w), height: 16, fill: r.measured ? (comp ? B : A) : GREY }, svg);
      if (r.state_median != null) el('line', { x1: L + r.state_median * sc, x2: L + r.state_median * sc, y1: y, y2: y + 22, stroke: INK, 'stroke-width': 2 }, svg);
      txt(svg, W - R + 8, y + 15, (+r.score).toFixed(1), { 'font-family': MONO, fill: INK });
      hover(rect, `<b>${esc(r.tier_label)}</b><br>${esc(r.score)} of 100${r.measured ? '' : ' (imputed)'}${r.state_median != null ? '<br>State median ' + esc(r.state_median) : ''}<br>Computed ${esc(r.computed_at)}`);
      grow(fig, rect, L, i * 60);
    });
  }

  const DRAW = { energy_posture: energy, water_stress: water, footprint_timeline: footprint, momentum_matrix: momentum, jpas_profile: jpas };
  const mine = [];
  document.querySelectorAll('figure[data-fig-index]').forEach((node) => {
    const i = node.getAttribute('data-fig-index'), f = spec.figures[+i], plot = node.querySelector('.plot');
    if (!f || !DRAW[f.type] || !plot) return;
    mine.push(node);
    try { DRAW[f.type](i, plot, f, node); } catch (e) { console.warn('BL4 state figure ' + f.type + ' failed: ' + e.message); }
    const b = node.querySelector('button.play');
    if (b) { b.addEventListener('click', () => play(i)); if (reduce) b.hidden = true; }
  });
  if ('IntersectionObserver' in window && !reduce && mine.length) {
    const seen = {};
    const io = new IntersectionObserver((es) => es.forEach((e) => { const fi = e.target.getAttribute('data-fig-index'); if (e.isIntersecting && !seen[fi]) { seen[fi] = 1; play(fi); } }), { threshold: 0.35 });
    mine.forEach((n) => io.observe(n));
  }
})();
