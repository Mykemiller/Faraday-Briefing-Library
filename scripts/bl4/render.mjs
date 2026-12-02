#!/usr/bin/env node
// BL4-03 (FDY-571) — render a BL4 brief spec into one self-contained web briefing.
//
//   node scripts/bl4/render.mjs --spec <spec.json> [--tier standard|profile] [--final] --out <file.html>
//
// No model call and no network call. The page reuses the approved Corning Optical template's stylesheet
// and Google Fonts link (docs/bl4/template/corning-optical.index.html: the look Myke approved), draws
// its five figure types in the browser from the embedded spec (scripts/bl4/figures.client.js), and
// prints every number in static HTML (tiles, prose, data tables behind each figure) so the text reads
// without JavaScript and in print.
//
// Figure placement: figure k follows section k (spec order). A figure type with fewer than 3 rows is
// skipped with a warning. Profile tier: cover, thesis, tiles, one figure (signal_velocity unless the
// spec has none, then the first), Take, three watch items, sources.

import { readFileSync, writeFileSync } from "node:fs";
import { dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const HERE = dirname(fileURLToPath(import.meta.url));
export const TEMPLATE_PATH = resolve(HERE, "../../docs/bl4/template/corning-optical.index.html");
export const CLIENT_PATH = resolve(HERE, "figures.client.js");
export const FIGURE_ROWS_MIN = 3;

export const esc = (s) =>
  String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);

/** Stylesheet and font link from the approved template, so the renderer cannot drift from its look. */
export function templateAssets(html = readFileSync(TEMPLATE_PATH, "utf8")) {
  const style = html.match(/<style>([\s\S]*?)<\/style>/);
  const fonts = html.match(/<link href="https:\/\/fonts\.googleapis\.com\/css2[^"]*" rel="stylesheet">/);
  if (!style || !fonts) throw new Error("template is missing its <style> block or Google Fonts link");
  return { css: style[1], fontsLink: fonts[0] };
}

// Additions for elements the template has no rule for (profile tier, empty figure note).
const EXTRA_CSS = `
.profile .tiles{margin-top:22px}
.thin{font:400 13px/1.5 var(--sans);color:var(--ink-2)}
.fig-skip{font-size:13px;color:var(--ink-2);border:1px dashed var(--rule);padding:10px 12px;margin:20px 0}
@media print{.profile main{padding-bottom:0}}
`;

const MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
export function longDate(iso) {
  const m = String(iso ?? "").match(/^(\d{4})-(\d{2})-(\d{2})$/);
  return m ? `${+m[3]} ${MONTHS[+m[2] - 1]} ${m[1]}` : String(iso ?? "");
}

export function cites(list) {
  const ids = (list ?? []).filter(Boolean);
  if (!ids.length) return "";
  return ` <sup class="c">${ids.map((id) => `<a href="#${esc(id.toLowerCase())}">${esc(id)}</a>`).join(" ")}</sup>`;
}

const TYPE_LABEL = {
  agreements_timeline: "agreements", financials: "financials", peers: "peers",
  signal_velocity: "signal velocity", where_they_play: "where they play",
};

const LEGENDS = {
  agreements_timeline: `<span><i style="background:var(--series-a)"></i>Customer agreement</span><span><i style="background:var(--series-b)"></i>Company's own capital</span><span><i style="background:linear-gradient(90deg,var(--series-a),transparent)"></i>Term not disclosed</span>`,
  financials: `<span><i style="background:var(--series-a)"></i>Net sales</span><span><i style="background:var(--series-b)"></i>Net income</span>`,
  peers: (name) => `<span><i style="background:var(--series-b)"></i>${esc(name)}</span><span><i style="background:var(--series-a)"></i>Peers</span>`,
  where_they_play: (name) => `<span><i style="background:var(--series-b)"></i>${esc(name)} plays here</span><span><i style="background:#C3C9BC"></i>Other vendors</span>`,
  signal_velocity: "",
};

/** Static data table behind each figure: every row value as written in the spec. */
export function dataTable(f) {
  const cols = {
    agreements_timeline: [["who", "Counterparty"], ["date", "Announced"], ["value", "Headline value"], ["start", "Term start"], ["end", "Term end"], ["note", "Note"]],
    financials: [["period", "Period"], ["sales", "Net sales", 1], ["net_income", "Net income", 1]],
    peers: [["company", "Company"], ["business", "Business compared"], ["period", "Period"], ["revenue", "Revenue", 1], ["growth", "Growth YoY", 1], ["note", "Note"]],
    signal_velocity: [["month", "Month"], ["n", "Distinct headlines", 1], ["event", "Event"]],
    where_they_play: [["label", "Area"], ["role", "Role"], ["note", "Note"]],
  }[f.type];
  const val = (r, k) => (k === "n" && r.n == null ? r.distinct_headlines : k === "role" ? (r.role === "plays" ? "plays" : "adjacent") : r[k]);
  const head = cols.map(([, t, n]) => `<th${n ? ' class="num"' : ""}>${esc(t)}</th>`).join("");
  const body = f.rows.map((r) => `<tr>${cols.map(([k, , n]) => `<td${n ? ' class="num"' : ""}>${esc(val(r, k) ?? "")}</td>`).join("")}</tr>`).join("");
  return `<table><thead><tr>${head}</tr></thead><tbody>${body}</tbody></table>`;
}

/** Numbered key under the campus figure (template's "Where X plays / What sits around it"). */
function campusKey(f, name) {
  let np = 0, na = 0;
  const li = (r, tag, cls) => `<li><span class="tag ${cls}">${tag}</span><span><b>${esc(r.label)}.</b> ${esc(r.note ?? "")}</span></li>`;
  const plays = f.rows.filter((r) => r.role === "plays").map((r) => li(r, ++np, "c")).join("");
  const adj = f.rows.filter((r) => r.role !== "plays").map((r) => li(r, String.fromCharCode(65 + na++), "e")).join("");
  return `<div class="key">${plays ? `<div><h4>Where ${esc(name)} plays</h4><ol>${plays}</ol></div>` : ""}${adj ? `<div><h4>What sits around it</h4><ol>${adj}</ol></div>` : ""}</div>`;
}

export function figureHtml(f, index, number, name) {
  const legend = typeof LEGENDS[f.type] === "function" ? LEGENDS[f.type](name) : LEGENDS[f.type];
  return `
<figure id="fig-${index}" data-fig-index="${index}" data-fig-type="${esc(f.type)}">
  <div class="fig-head">
    <div><h3>Figure ${number}. ${esc(f.title)}</h3>
    ${f.caption ? `<p>${esc(f.caption)}</p>` : ""}</div>
    <button class="play" type="button" data-fig="${index}">▶ Replay motion</button>
  </div>
  ${legend ? `<div class="legend">${legend}</div>` : ""}
  <div class="plot" id="plot-${index}"></div>
  ${f.type === "where_they_play" ? campusKey(f, name) : ""}
  <details><summary>View data table</summary><div class="tw">${dataTable(f)}</div></details>
  <figcaption>Sources: ${(f.cites ?? []).map(esc).join(", ")}.</figcaption>
</figure>`;
}

/** Which figures render, in spec order, with warnings for those skipped. */
export function selectFigures(spec, tier) {
  const warnings = [];
  let figs = (spec.figures ?? []).map((f, i) => ({ f, i })).filter(({ f }) => {
    if ((f.rows ?? []).length < FIGURE_ROWS_MIN) { warnings.push(`skipped ${f.type} figure "${f.title}": ${f.rows?.length ?? 0} rows (minimum ${FIGURE_ROWS_MIN})`); return false; }
    return true;
  });
  if (tier === "profile") {
    const pick = figs.find(({ f }) => f.type === "signal_velocity") ?? figs[0];
    figs = pick ? [pick] : [];
  }
  return { figures: figs, warnings };
}

const companyName = (spec) => String(spec.title ?? "").split(/[:,]/)[0].trim() || "the company";

export function renderBriefing(spec, { tier = spec.tier || "standard", draft = true, assets = templateAssets(), client = readFileSync(CLIENT_PATH, "utf8") } = {}) {
  const name = companyName(spec);
  const profile = tier === "profile";
  const { figures, warnings } = selectFigures(spec, tier);
  const vrf = (spec.sources ?? []).filter((s) => s.tier === "VRF").length;
  const src = (spec.sources ?? []).length;
  const tierLabel = profile ? "Profile" : "Standard tier";
  const dateLong = longDate(spec.as_of);

  const logo = spec.logo && /^data:image\//.test(spec.logo.src ?? "")
    ? `<div class="logo-slot filled" id="cover-logo" data-logo-slot="company"><img src="${esc(spec.logo.src)}" alt="${esc(spec.logo.alt ?? name)}"></div>`
    : `<div class="logo-slot" id="cover-logo" data-logo-slot="company" role="img" aria-label="${esc(name)} logo, 3.5 inches wide"><span>${esc(name)}</span></div>`;

  const cover = `
<section class="cover" aria-label="Cover">
 <div class="cover-in">
  <div class="cover-top"><div class="wordmark"><span>F</span>ARADAY</div><div class="lib">Briefing Library</div></div>
  <div class="cover-main">
   <div>
    <p class="ctype">Company Briefing · ${esc(tierLabel)}</p>
    <h1>${esc(spec.title)}</h1>
    ${spec.subtitle ? `<p class="csub">${esc(spec.subtitle)}</p>` : ""}
   </div>
   ${logo}
  </div>
  <div class="cover-foot"><span><b>${esc(dateLong)}</b></span><span>Faraday Intelligence, LLC</span><span>Evidence cut-off ${esc(spec.as_of)}</span></div>
 </div>
</section>`;

  const lead = `
<header class="lead col">
  <p class="kicker">Company Briefing · ${esc(name)}</p>
  <p class="thesis">${esc(spec.thesis)}</p>
  <p class="byline">${esc(spec.byline)} desk · Faraday Intelligence · Evidence cut-off ${esc(spec.as_of)} · ${src} sources: ${vrf} primary, ${src - vrf} secondary</p>
</header>`;

  const tiles = `
<section class="tiles" aria-label="At a glance">
${(spec.tiles ?? []).map((t) => `  <div class="tile"><b>${esc(t.value)}</b><span>${esc(t.label)}${cites(t.cites)}</span></div>`).join("\n")}
</section>`;

  const figByAfter = new Map();
  figures.forEach(({ f, i }, k) => figByAfter.set(k, { f, i, number: k + 1 }));
  let body = "";
  if (!profile) {
    (spec.sections ?? []).forEach((s, k) => {
      const n = String(k + 1).padStart(2, "0");
      body += `
<div class="dbl"></div>
<section class="col">
  <h2><span class="n">${n} · ${esc(s.heading)}</span>${esc(s.kicker || s.heading)}</h2>
${(s.paragraphs ?? []).map((p) => `  <p>${esc(p.text)}${cites(p.cites)}</p>`).join("\n")}
</section>`;
      const fig = figByAfter.get(k);
      if (fig) body += figureHtml(fig.f, fig.i, fig.number, name);
    });
    // figures beyond the section count follow the last section
    for (let k = (spec.sections ?? []).length; k < figures.length; k++) { const fig = figByAfter.get(k); body += figureHtml(fig.f, fig.i, fig.number, name); }
  } else if (figures[0]) {
    body += figureHtml(figures[0].f, figures[0].i, 1, name);
  }

  const changeView = profile ? "" : `
<div class="dbl"></div>
<section class="col">
  <h2><span class="n">${String((spec.sections ?? []).length + 1).padStart(2, "0")} · What would change this view</span>${(spec.change_view ?? []).length === 3 ? "Three ways the thesis fails" : "Ways the thesis fails"}</h2>
${(spec.change_view ?? []).map((c) => `  <p><b>${esc(c.title)}.</b> ${esc(c.text)}</p>`).join("\n")}
</section>`;

  const take = `
<div class="dbl"></div>
<section class="take col">
  <h2>Faraday's Take</h2>
  <p>${esc(spec.take?.position)}</p>
  <p class="basis">${esc(spec.take?.basis)} Confidence: ${esc(spec.take?.confidence)}. This is market intelligence, not investment advice.</p>
</section>`;

  const watchItems = profile ? (spec.watch ?? []).slice(0, 3) : (spec.watch ?? []);
  const watchNo = profile ? "" : `${String((spec.sections ?? []).length + 2).padStart(2, "0")} · `;
  const watch = `
<div class="dbl"></div>
<section>
  <h2 class="col"><span class="n">${watchNo}What to watch</span>Dated triggers</h2>
  <ul class="watch">
${watchItems.map((w) => `    <li><span class="when">${esc(w.when)}${w.estimated ? " (est.)" : ""}</span><div>${esc(w.trigger)}${cites(w.cites)}</div></li>`).join("\n")}
  </ul>
</section>`;

  const sources = `
<div class="dbl"></div>
<section>
  <h2 class="col"><span class="n">Sources &amp; method</span>Every figure, traced</h2>
  <p class="col">Tiers follow Faraday convention. <span class="tier v">VRF</span> means checked against the issuer's own filing or release. <span class="tier">SRC</span> means sourced to a named secondary publisher and not independently verified.</p>
  <div class="tw"><table id="sources">
    <thead><tr><th>ID</th><th>Source</th><th>Date</th><th>Tier</th><th>Used for</th></tr></thead>
    <tbody>
${(spec.sources ?? []).map((s) => {
    const url = /^https?:\/\//.test(s.url ?? "") ? `<a href="${esc(s.url)}">${esc(s.title)}</a>` : esc(s.title);
    return `    <tr id="${esc(s.id.toLowerCase())}"><td>${esc(s.id)}</td><td>${url}</td><td>${esc(s.date)}</td><td><span class="tier${s.tier === "VRF" ? " v" : ""}">${esc(s.tier)}</span></td><td>${esc(s.used_for)}</td></tr>`;
  }).join("\n")}
    </tbody>
  </table></div>
${profile ? "" : `
  <h3>How this briefing was built</h3>
  <div class="built">
    <div><b>${src}</b><span>sources cited</span></div>
    <div><b>${vrf}</b><span>primary filings and releases (VRF)</span></div>
    <div><b>${src - vrf}</b><span>secondary publishers (SRC)</span></div>
    <div><b>${figures.length}</b><span>figures drawn by code from the data in this page</span></div>
  </div>`}
  ${(spec.derived ?? []).length ? `<p class="col thin">Calculated figures: ${spec.derived.map((d) => `${esc(d.value)} = ${esc(d.formula)}`).join("; ")}.</p>` : ""}
</section>`;

  const json = JSON.stringify(spec).replace(/</g, "\\u003c").replace(/\u2028/g, "\\u2028").replace(/\u2029/g, "\\u2029");

  const html = `<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${esc(spec.title)} · Faraday Company Briefing</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
${assets.fontsLink}
<style>${assets.css}${EXTRA_CSS}</style>
</head>
<body class="${profile ? "profile" : "standard"}">
${cover}
${draft ? `<div class="draft"><div>Draft · not signed off · not for distribution</div></div>` : ""}
<main>
${lead}
${tiles}
${body}
${changeView}
${take}
${watch}
${sources}
<footer>Faraday Intelligence, LLC. Figures are as reported by the issuers and publishers named; forward-looking items are those parties' statements or Faraday estimates marked "est." Not investment advice.</footer>
</main>
<div id="tip" role="status"></div>
<script type="application/json" id="brief-spec">${json}</script>
<script>
${client}
</script>
</body>
</html>
`;
  return { html, warnings, figures: figures.map(({ f }) => f.type) };
}

function parseArgs(argv) {
  const a = { tier: null, draft: true };
  for (let i = 0; i < argv.length; i++) {
    const k = argv[i];
    if (k === "--spec") a.spec = argv[++i];
    else if (k === "--out") a.out = argv[++i];
    else if (k === "--tier") a.tier = argv[++i];
    else if (k === "--final") a.draft = false;
  }
  return a;
}

function main(argv) {
  const a = parseArgs(argv);
  if (!a.spec || !a.out || (a.tier && !["standard", "profile"].includes(a.tier))) {
    console.error("usage: node scripts/bl4/render.mjs --spec <spec.json> [--tier standard|profile] [--final] --out <file.html>");
    return 2;
  }
  const spec = JSON.parse(readFileSync(a.spec, "utf8"));
  const { html, warnings, figures } = renderBriefing(spec, { tier: a.tier || spec.tier || "standard", draft: a.draft });
  for (const w of warnings) console.warn(`warning: ${w}`);
  writeFileSync(a.out, html);
  console.log(`rendered ${a.out} (${html.length} bytes; figures: ${figures.join(", ") || "none"})`);
  return 0;
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  process.exitCode = main(process.argv.slice(2));
}
