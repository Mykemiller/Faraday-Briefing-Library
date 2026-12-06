#!/usr/bin/env node
// BL4-03 (FDY-571) — render a BL4 brief spec into one self-contained web briefing (template v2).
//
//   node scripts/bl4/render.mjs --spec <spec.json> [--tier standard|profile] [--final] --out <file.html>
//
// No model call and no network call. The page reuses the approved template's stylesheet and Google Fonts
// link (docs/bl4/template/corning-optical.index.html, template v2, FDY-577), draws its seven figure types
// in the browser from the embedded spec (scripts/bl4/figures.client.js), and prints every number in static
// HTML (tiles, prose, the unit economics table, a data table behind every figure) so the page reads
// without JavaScript and in print. Page structure and row contract: docs/bl4/render.md.

import { existsSync, readFileSync, readdirSync, writeFileSync } from "node:fs";
import { dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const HERE = dirname(fileURLToPath(import.meta.url));
export const TEMPLATE_PATH = resolve(HERE, "../../docs/bl4/template/corning-optical.index.html");
export const CLIENT_PATH = resolve(HERE, "figures.client.js");
export const FIGURE_ROWS_MIN = 3;
// BL4-10 (FDY-581): profile specs (US state, Theme, Domain) carry spec.profile. Their render config is the
// profile schema's "x-render" block, and their figure drawers are every scripts/bl4/figures.<name>.client.js,
// inlined after figures.client.js. Company specs (no profile) render exactly as before.
export const PROFILE_SCHEMA_DIR = resolve(HERE, "../../docs/bl4/profiles");

/** The x-render block of spec.profile's schema, or null for a company spec. */
export function profileRender(spec) {
  const name = spec?.profile;
  if (typeof name !== "string" || !/^[a-z][a-z0-9-]*$/.test(name)) return null;
  const path = resolve(PROFILE_SCHEMA_DIR, `${name}.schema.json`);
  if (!existsSync(path)) throw new Error(`unknown profile ${name}: no ${path}`);
  const xr = JSON.parse(readFileSync(path, "utf8"))["x-render"];
  if (!xr) throw new Error(`${path} has no x-render block`);
  return xr;
}
/** Extra figure libraries for profiles: scripts/bl4/figures.<name>.client.js, sorted by file name. When the
 *  profile's x-render names its own `client_files`, only those are inlined (so adding a profile's drawer never
 *  changes another profile's page); without it, every figures.<name>.client.js is inlined. */
export function extraClientFiles(dir = HERE, only = null) {
  const all = readdirSync(dir).filter((f) => /^figures\.[a-z0-9-]+\.client\.js$/.test(f)).sort();
  const pick = Array.isArray(only) ? all.filter((f) => only.includes(f)) : all;
  return pick.map((f) => resolve(dir, f));
}

export const esc = (s) =>
  String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);

/** Stylesheet and font link from the approved template, so the renderer cannot drift from its look. */
export function templateAssets(html = readFileSync(TEMPLATE_PATH, "utf8")) {
  const style = html.match(/<style>([\s\S]*?)<\/style>/);
  const fonts = html.match(/<link href="https:\/\/fonts\.googleapis\.com\/css2[^"]*" rel="stylesheet">/);
  if (!style || !fonts) throw new Error("template is missing its <style> block or Google Fonts link");
  return { css: style[1], fontsLink: fonts[0] };
}

// Additions for elements the template has no rule for. `.logo-slot[hidden]` is needed because the
// template's `.logo-slot{display:grid}` would otherwise override the hidden attribute and keep a 3.5 in box.
const EXTRA_CSS = `
.logo-slot[hidden]{display:none}
.cover .csub{font:400 15px/1.45 var(--sans);color:#C9D6C7;margin:0 0 18px;max-width:52ch}
.signoff{background:var(--cream);border-bottom:1px solid var(--hair);font:500 11.5px/1.4 var(--mono);letter-spacing:.06em;text-transform:uppercase;color:var(--ink-2)}
.signoff div{max-width:1000px;margin:0 auto;padding:7px 20px}
.profile .tiles{margin-top:22px}
.thin{font:400 13px/1.5 var(--sans);color:var(--ink-2)}
.fig-skip{font-size:13px;color:var(--ink-2);border:1px dashed var(--rule);padding:10px 12px;margin:20px 0}
.medians{font:500 12px/1.5 var(--mono);color:var(--forest);margin:6px 0 0}
.cells{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:10px;margin:12px 0 4px}
.cell{border:1px solid var(--hair);background:var(--surface);padding:10px 12px;font-size:13px}
.cell b{display:block;font:600 17px/1.25 var(--serif);margin:6px 0 2px}
.cell span.it{display:block;color:var(--ink-2)}
.cell span.cpo{display:block;margin-top:6px;font-size:12.5px}
.cell.unsized{background:transparent;border:1.5px dashed var(--rule)}
.cell.unsized b{color:var(--ink-2);font-style:italic}
.cpo-key{font-size:13px;margin:10px 0 0;padding:0;list-style:none}
.cpo-key li{padding:4px 0;border-top:1px solid var(--hair)}
@media print{.profile main{padding-bottom:0}.signoff{display:none}}
/* BL4-08: a Profile prints as a two-page teaser. The cover becomes a band instead of a full page, and the
   body is set tighter. Standard-tier print is unchanged (every rule is scoped to .profile). */
@media print{
.profile .cover{min-height:0;break-after:auto}
.profile .cover-in{gap:8px;padding:10px 20px 12px}
.profile .cover-main{gap:8px}
.profile .cover h1{font-size:26px;margin:2px 0 6px}
.profile .cover .csub{font-size:12px;margin:0 0 6px}
.profile .punch{font-size:13.5px;line-height:1.35;padding-left:12px}
.profile main{zoom:.7}
.profile .lead{padding:16px 0 4px}
.profile .tiles{margin:12px 0 2px}
.profile .dbl{margin:16px 0 12px}
.profile figure{margin:12px 0;padding:12px 14px 8px}
.profile .plot svg{min-width:0;width:78%;margin:0 auto}
.profile figure details{display:none}
.profile #sources th,.profile #sources td{padding:3px 8px 3px 0;line-height:1.35}
}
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

/* ---------- value parsing ---------- */
export function num(v) {
  if (v == null || v === "") return null;
  if (typeof v === "number") return v;
  const m = String(v).replace(/,/g, "").match(/-?\d+(?:\.\d+)?/);
  return m ? Number(m[0]) : null;
}
/** Money in millions: "$2.38 billion" -> 2380, "$532 million" -> 532, "$6.58B" -> 6580. */
export function money(v) {
  if (v == null || v === "") return null;
  if (typeof v === "number") return v;
  const s = String(v).toLowerCase(), n = num(s);
  if (n == null) return null;
  if (/billion|\bbn\b|\db\b/.test(s)) return n * 1000;
  if (/thousand|\dk\b/.test(s)) return n / 1000;
  return n;
}
/** A count with an optional scale word: "~1 million" -> 1000000, "2.5k" -> 2500, "about 16" -> 16. */
export function scaled(v) {
  if (v == null || v === "") return null;
  if (typeof v === "number") return v;
  const s = String(v).replace(/,/g, "");
  const m = s.match(/(-?\d+(?:\.\d+)?)\s*(trillion|billion|million|thousand)\b/i) || s.match(/(-?\d+(?:\.\d+)?)(tn|bn|mn|k|m|b|t)\b/i);
  if (!m) return num(s);
  const k = m[2].toLowerCase();
  const f = { trillion: 1e12, tn: 1e12, t: 1e12, billion: 1e9, bn: 1e9, b: 1e9, million: 1e6, mn: 1e6, m: 1e6, thousand: 1e3, k: 1e3 }[k];
  return Number(m[1]) * f;
}
/** The per-unit bar label: the value as written, without a trailing parenthetical ("~1 million (company est.)" -> "~1 million"). */
export const unitLabel = (v) => String(v ?? "").replace(/\s*\([^)]*\)\s*$/, "").trim() || String(v ?? "");
const median = (xs) => { const a = xs.filter((x) => typeof x === "number").sort((p, q) => p - q); if (!a.length) return null; const m = a.length >> 1; return a.length % 2 ? a[m] : (a[m - 1] + a[m]) / 2; };
const round1 = (x) => Math.round(x * 10) / 10;

/* ---------- labels ---------- */
export const KIND_LABEL = { reported: ["r", "Reported"], derived: ["d", "Derived"], estimate: ["e", "Estimate"], company_estimate: ["e", "Company estimate"], unsized: ["u", "Not sized"], not_disclosed: ["u", "Not disclosed"] };
export const kindBadge = (k) => { const [c, t] = KIND_LABEL[k] ?? ["u", k ?? ""]; return `<span class="kind ${c}">${esc(t)}</span>`; };
export const LAYER_LABEL = { passive: "Passive", active_system: "Active / system", compute: "Compute" };
/** P1 (rulings 5 Dec 2026): layer is a free label; the three stored keys keep their display names. */
export const layerLabel = (l) => LAYER_LABEL[l] ?? String(l ?? "");
/** Distinct layers in row order, the stored keys first in their fixed order. */
export function layerOrder(rows) {
  const seen = [];
  for (const r of rows ?? []) { const l = r?.layer; if (l != null && l !== "" && !seen.includes(l)) seen.push(l); }
  const fixed = ["passive", "active_system", "compute"].filter((k) => seen.includes(k));
  return fixed.concat(seen.filter((k) => !fixed.includes(k)));
}
/** Profit pool rows carry shift_effect; cpo_effect is the stored alias. */
export const shiftEffect = (r) => (typeof r?.shift_effect === "string" ? r.shift_effect : typeof r?.cpo_effect === "string" ? r.cpo_effect : "");
/** A peers figure in the 5 Dec 2026 contract carries market_share on its rows. */
export const peersHaveShare = (rows) => (rows ?? []).some((r) => r && typeof r.market_share === "string");
/* Figure wording comes from the spec (figures[].labels, FDY-571); these are the company-neutral defaults. */
export const DEFAULT_LABELS = Object.freeze({
  layers: Object.freeze({ passive: "Passive layer", active_system: "Active / system layer", compute: "Compute" }),
  shift: "Architecture shift",
  funding: "Funding",
  capital_head: "Capital: capex vs funding",
  absorption_head: "Absorption: margin if demand lags",
  series: Object.freeze({ sales: "Net sales", net_income: "Net income" }),
  margin: "net income margin",
});
export const cap1 = (s) => { const t = String(s ?? ""); return t.charAt(0).toUpperCase() + t.slice(1); };
const str = (v) => (typeof v === "string" && v.trim() ? v.trim() : null);
export const perUnitHead = (unit) => { const u = String(unit ?? "").trim(); return u ? `${u.charAt(0).toUpperCase()}${u.slice(1)} per unit` : "Per unit"; };
/** Resolved labels for one figure: spec `labels` over the neutral defaults. `per_unit_head` defaults to "<Unit> per unit"
 *  from the profit pool's right-hand (count) group, or null when the figure has none. */
export function figureLabels(f) {
  const l = (f && typeof f.labels === "object" && f.labels) || {};
  const ly = (typeof l.layers === "object" && l.layers) || {};
  const se = (typeof l.series === "object" && l.series) || {};
  const D = DEFAULT_LABELS;
  let perUnit = str(l.per_unit_head);
  if (!perUnit && f?.type === "profit_pool") {
    const { right } = poolPartition(f.rows ?? []);
    if (right.length) perUnit = perUnitHead(f.rows[right[0]].unit);
  }
  return {
    layers: { ...Object.fromEntries(Object.entries(ly).filter(([, v]) => str(v)).map(([k, v]) => [k, str(v)])), passive: str(ly.passive) ?? D.layers.passive, active_system: str(ly.active_system) ?? D.layers.active_system, compute: str(ly.compute) ?? D.layers.compute },
    shift: str(l.shift) ?? D.shift,
    funding: str(l.funding) ?? D.funding,
    capital_head: str(l.capital_head) ?? D.capital_head,
    absorption_head: str(l.absorption_head) ?? D.absorption_head,
    series: { sales: str(se.sales) ?? D.series.sales, net_income: str(se.net_income) ?? D.series.net_income },
    margin: str(l.margin) ?? D.margin,
    per_unit_head: perUnit ?? null,
  };
}
export const PERSONAS = [
  ["hyperscale_procurement", "take-procurement", "Hyperscale procurement"],
  ["institutional_investors", "take-investors", "Institutional investors"],
  ["competing_vendors", "take-vendors", "Competing equipment and cable vendors"],
];

const LEGENDS = {
  agreements_timeline: () => `<span><i style="background:var(--series-a)"></i>Customer agreement</span><span><i style="background:var(--series-b)"></i>Company's own capital</span><span><i style="background:linear-gradient(90deg,var(--series-a),transparent)"></i>Term not disclosed</span>`,
  financials: (_n, lab = DEFAULT_LABELS) => `<span><i style="background:var(--series-a)"></i>${esc(lab.series.sales)}</span><span><i style="background:var(--series-b)"></i>${esc(lab.series.net_income)}</span>`,
  unit_economics_bridge: () => `<span><i style="background:var(--series-a)"></i>Reported</span><span><i style="background:var(--series-b)"></i>Derived</span><span><i style="background:var(--amber);outline:1px dashed var(--ink-2)"></i>Estimate</span>`,
  where_they_play: (name) => `<span><i style="background:var(--series-b)"></i>${esc(name)} plays here</span><span><i style="background:#C3C9BC"></i>Other vendors</span>`,
  profit_pool: (_n, lab = DEFAULT_LABELS, f = null) => {
    const layers = f ? layerOrder(f.rows) : ["passive", "active_system", "compute"];
    const known = ["passive", "active_system", "compute"];
    const fixed = layers.every((l) => known.includes(l));
    const items = fixed ? known.map((k) => [k, DEFAULT_LABELS.layers[k]]) : layers.map((k) => [k, lab.layers?.[k] ?? layerLabel(k)]);
    return items.map(([k, t], i) => `<span><i style="background:${layerColor(k, i, fixed)}"></i>${esc(t)}</span>`).join("") + `<span><i style="background:transparent;outline:1.5px dashed var(--rule)"></i>Not sized</span>`;
  },
  peers: (name, _lab, f = null) => f && peersHaveShare(f.rows)
    ? `<span><i style="background:var(--series-b)"></i>${esc(name)}</span><span><i style="background:var(--series-a)"></i>Peers</span><span><i style="background:transparent;outline:1.5px dashed var(--rule)"></i>Share not disclosed</span><span>Bar: market share in the market named, for the period given · Right: revenue, latest reported quarter of the segment, reporting currency, not converted</span>`
    : `<span><i style="background:var(--series-b)"></i>${esc(name)}</span><span><i style="background:var(--series-a)"></i>Peers</span><span><i style="background:var(--ink)"></i>Organic growth</span><span><i style="background:transparent;border-top:2px dashed var(--forest);height:0"></i>Layer median</span>`,
  signal_velocity: () => `<span><i style="background:var(--series-a)"></i>Operating news, weighted</span><span><i style="background:var(--amber)"></i>Market commentary, weighted</span>`,
};

/** Layer colour: the stored keys keep their colours; free labels take gold, green, then grey in layer order. */
export function layerColor(layer, i, fixed = true) {
  const C = { passive: "var(--series-b)", active_system: "var(--series-a)", compute: "#C3C9BC" };
  if (fixed && C[layer]) return C[layer];
  return ["var(--series-b)", "var(--series-a)", "#C3C9BC"][i] ?? "#C3C9BC";
}

/* ---------- peers: reported growth recoverable from the note ("99% reported") for the organic tick ---------- */
export function peerReported(r) {
  if (r.growth_basis !== "organic") return r.growth;
  const m = String(r.note ?? "").match(/(-?\d+(?:\.\d+)?)%\s*reported/i);
  return m ? Number(m[1]) : null;
}
/** Layer medians of the row growth, which is organic where the company gives it (growth_basis). */
export function layerMedians(rows) {
  const out = {};
  for (const layer of ["passive", "active_system"]) {
    const g = rows.filter((r) => r.layer === layer).map((r) => num(r.growth));
    const m = median(g);
    if (m != null) out[layer] = round1(m);
  }
  return out;
}

/* ---------- profit pool partition: left = reported currency pools; right = the largest same-unit count group ---------- */
export function poolPartition(rows) {
  const isCur = (u) => /^[A-Z]{3}$/.test(u ?? "");
  const left = [], right = [], cells = [];
  rows.forEach((r, i) => { if (r.kind === "reported" && isCur(r.unit) && money(r.value) != null) left.push(i); });
  const groups = {};
  rows.forEach((r, i) => { if (!left.includes(i) && r.kind !== "unsized" && !isCur(r.unit) && r.unit && num(r.value) != null) (groups[r.unit] = groups[r.unit] || []).push(i); });
  const best = Object.values(groups).sort((a, b) => b.length - a.length)[0] ?? [];
  right.push(...best);
  rows.forEach((r, i) => { if (!left.includes(i) && !right.includes(i)) cells.push(i); });
  return { left, right, cells };
}

/** Static data table behind each figure: every row value as written in the spec. */
export function dataTable(f, spec, tables = null) {
  const t = (cols, rows) => {
    const head = cols.map(([, h, n]) => `<th${n ? ' class="num"' : ""}>${esc(h)}</th>`).join("");
    const body = rows.map((r) => `<tr>${cols.map(([k, , n]) => `<td${n ? ' class="num"' : ""}>${r[k] ?? ""}</td>`).join("")}</tr>`).join("");
    return `<table><thead><tr>${head}</tr></thead><tbody>${body}</tbody></table>`;
  };
  const E = (r, keys) => Object.fromEntries(keys.map((k) => [k, esc(r[k] ?? "")]));
  switch (f.type) {
    case "agreements_timeline":
      return t([["who", "Counterparty"], ["date", "Announced"], ["value", "Headline value"], ["start", "Term start"], ["end", "Term end"], ["note", "Note"]],
        f.rows.map((r) => E(r, ["who", "date", "value", "start", "end", "note"])));
    case "financials":
    {
      const lab = figureLabels(f);
      return t([["period", "Period"], ["sales", lab.series.sales, 1], ["net_income", lab.series.net_income, 1], ["margin", cap1(lab.margin), 1]],
        f.rows.map((r) => { const s = money(r.sales), n = money(r.net_income); return { ...E(r, ["period", "sales", "net_income"]), margin: s && n != null ? `${(n / s * 100).toFixed(1)}%` : "" }; }));
    }
    case "where_they_play":
      return t([["label", "Area"], ["role", "Role"], ["note", "Note"]], f.rows.map((r) => ({ label: esc(r.label), role: r.role === "plays" ? "plays" : "adjacent", note: esc(r.note) })));
    case "peers": {
      if (peersHaveShare(f.rows)) {
        const growth = f.rows.some((r) => r.growth != null);
        const cols = [["layer", "Layer"], ["company", "Company"], ["segment", "Business compared"], ["market", "Market"], ["market_share", "Market share", 1], ["share_period", "Share period"], ["revenue", "Revenue", 1], ["currency", "Currency"], ["revenue_period", "Revenue period"]]
          .concat(growth ? [["growth", "Growth YoY", 1], ["growth_basis", "Basis"]] : []).concat([["note", "Note"]]);
        return t(cols, f.rows.map((r) => ({
          ...E(r, ["segment", "market", "market_share", "share_period", "revenue", "currency", "revenue_period", "growth_basis", "note"]),
          company: `${esc(r.company)}${r.self ? " (subject)" : ""}${cites([...(r.revenue_cites ?? []), ...(r.share_cites ?? [])].filter((c, i, a) => a.indexOf(c) === i))}`,
          layer: esc(layerLabel(r.layer)), growth: r.growth != null ? `${esc(r.growth)}%` : "",
        })));
      }
      const tab = t([["layer", "Layer"], ["company", "Company"], ["segment", "Business compared"], ["revenue", "Revenue"], ["currency", "Currency"], ["growth", "Growth YoY", 1], ["growth_basis", "Basis"], ["note", "Note"]],
        f.rows.map((r) => ({ ...E(r, ["company", "segment", "revenue", "currency", "growth_basis", "note"]), layer: esc(layerLabel(r.layer)), growth: `${esc(r.growth)}%` })));
      return tab;
    }
    case "signal_velocity":
      return t([["month", "Month"], ["raw", "Raw headlines", 1], ["weighted", "Weighted total", 1], ["operating", "Operating, weighted", 1], ["market", "Market, weighted", 1], ["other", "Other, weighted", 1], ["event", "Event"]],
        f.rows.map((r) => ({ month: esc(r.month), raw: esc(r.raw ?? r.n), weighted: esc(r.weighted), operating: esc(r.by_theme?.operating), market: esc(r.by_theme?.market), other: esc(r.by_theme?.other), event: esc(r.event) })));
    case "profit_pool":
      return t([["layer", "Layer"], ["item", "Item"], ["value", "Value", 1], ["unit", "Unit"], ["kind", "Kind"], ["cpo_effect", `${figureLabels(f).shift} effect`]],
        f.rows.map((r) => ({ ...E(r, ["item", "value", "unit"]), cpo_effect: esc(shiftEffect(r)), layer: esc(layerLabel(r.layer)), kind: kindBadge(r.kind) })));
    case "unit_economics_bridge": {
      const PANEL = { margin: "Margin", capital: "Capital", absorption: "Absorption" };
      const rows = f.rows.map((r) => ({ panel: PANEL[r.panel] ?? esc(r.panel), item: esc(r.label), value: esc(r.value ?? r.margin), sales: esc(r.sales), ni: esc(r.net_income), kind: kindBadge(r.kind) }))
        .concat((spec.unit_economics?.absorption ?? []).map((a) => ({ panel: "Absorption", item: esc(a.scenario), value: esc(a.margin), sales: esc(a.sales), ni: esc(a.net_income), kind: kindBadge(a.kind) })));
      const lab = figureLabels(f);
      return t([["panel", "Panel"], ["item", "Item"], ["value", "Value", 1], ["sales", lab.series.sales, 1], ["ni", lab.series.net_income, 1], ["kind", "Kind"]], rows);
    }
    default:
      return tables?.[f.type] ? genericTable(tables[f.type], f.rows) : "";
  }
}

/** Profile figure data table from x-render.tables[type] = [[key, header, numeric?], ...]. */
export function genericTable(cols, rows) {
  const head = cols.map(([, hd, n]) => `<th${n ? ' class="num"' : ""}>${esc(hd)}</th>`).join("");
  const cell = (v) => (v == null ? "" : typeof v === "boolean" ? (v ? "yes" : "no") : esc(v));
  const body = (rows ?? []).map((r) => `<tr>${cols.map(([k, , n]) => `<td${n ? ' class="num"' : ""}>${cell(r?.[k])}</td>`).join("")}</tr>`).join("");
  return `<table><thead><tr>${head}</tr></thead><tbody>${body}</tbody></table>`;
}
const SAFE_COLOR_RE = /^[#a-zA-Z0-9(),.\-\s%]+$/;
/** Profile legend from x-render.legends[type] = [{label, color}]. */
export function profileLegend(items) {
  return (items ?? []).map((it) => `<span><i style="background:${SAFE_COLOR_RE.test(it.color ?? "") ? it.color : "var(--ink-2)"}"></i>${esc(it.label)}</span>`).join("");
}

/** Unit economics metrics table with kind badges (template `.ue`). */
export function ueTable(ue) {
  return `<div class="tw"><table class="ue" id="ueTable">
    <thead><tr><th>Metric</th><th class="num">Value</th><th>How it is worked out</th><th>Kind</th></tr></thead>
    <tbody>
${(ue.metrics ?? []).map((m) => `    <tr><td>${esc(m.label)}${cites(m.cites)}</td><td class="num">${esc(m.value)}${m.kind === "estimate" && !/est/i.test(m.value) ? " est." : ""}</td><td>${esc(m.kind === "not_disclosed" ? (m.reason || "Not disclosed") : (m.formula || "As reported"))}</td><td>${kindBadge(m.kind)}</td></tr>`).join("\n")}
    </tbody>
  </table></div>`;
}

/** Numbered key under the campus figure (template's "Where X plays / What sits around it"). */
function campusKey(f, name) {
  let np = 0, na = 0;
  const li = (r, tag, cls) => `<li><span class="tag ${cls}">${tag}</span><span><b>${esc(r.label)}.</b> ${esc(r.note ?? "")}</span></li>`;
  const plays = f.rows.filter((r) => r.role === "plays").map((r) => li(r, ++np, "c")).join("");
  const adj = f.rows.filter((r) => r.role !== "plays").map((r) => li(r, String.fromCharCode(65 + na++), "e")).join("");
  return `<div class="key">${plays ? `<div><h4>Where ${esc(name)} plays</h4><ol>${plays}</ol></div>` : ""}${adj ? `<div><h4>What sits around it</h4><ol>${adj}</ol></div>` : ""}</div>`;
}

/** Static cells under the profit pool chart: rows not drawn as bars (unsized rows dashed), and the architecture-shift key. */
function poolExtras(f) {
  const { left, right, cells } = poolPartition(f.rows);
  const shift = esc(figureLabels(f).shift);
  const cell = (r) => r.kind === "unsized"
    ? `<div class="cell unsized">${kindBadge(r.kind)}<b>Not sized</b><span class="it">${esc(r.item)}: ${esc(r.value)}</span>${shiftEffect(r) ? `<span class="cpo">${esc(shiftEffect(r))}</span>` : ""}</div>`
    : `<div class="cell">${kindBadge(r.kind)}<b>${esc(r.value)}</b><span class="it">${esc(r.item)} · ${esc(layerLabel(r.layer))}</span>${shiftEffect(r) ? `<span class="cpo"><b style="display:inline;font:600 12.5px var(--sans)">${shift}:</b> ${esc(shiftEffect(r))}</span>` : ""}</div>`;
  const key = [...left, ...right].map((i) => f.rows[i]).filter((r) => shiftEffect(r));
  return `${cells.length ? `<div class="cells">${cells.map((i) => cell(f.rows[i])).join("")}</div>` : ""}${key.length ? `<ul class="cpo-key">${key.map((r) => `<li><b>${esc(r.item)}.</b> ${shift}: ${esc(shiftEffect(r))}</li>`).join("")}</ul>` : ""}`;
}

export function figureHtml(f, index, number, name, spec, pr = null) {
  const legend = LEGENDS[f.type] ? LEGENDS[f.type](name, figureLabels(f), f) : pr?.legends?.[f.type] ? profileLegend(pr.legends[f.type]) : "";
  const self = name.split(/\s+/)[0];
  const labels = figureLabels(f);
  let extra = "", attrs = ` data-labels='${esc(JSON.stringify(labels))}'`;
  if (f.type === "where_they_play") extra = campusKey(f, name);
  if (f.type === "unit_economics_bridge" && spec.unit_economics) extra = ueTable(spec.unit_economics);
  if (f.type === "profit_pool") { const p = poolPartition(f.rows); attrs += ` data-pool-left="${p.left.join(",")}" data-pool-right="${p.right.join(",")}"`; extra = poolExtras(f); }
  if (f.type === "peers" && peersHaveShare(f.rows)) {
    extra = `<p class="medians">Comparatives chosen for fit. Market share is shown as cited for the market and period named, and as "not disclosed" where no source gives it; revenue is the latest reported quarter of the segment that sells into the same layer, in its reporting currency.</p>`;
  } else if (f.type === "peers") {
    const m = layerMedians(f.rows);
    attrs += ` data-medians='${esc(JSON.stringify(m))}'`;
    extra = `<p class="medians">Layer medians, organic growth where given: ${Object.entries(m).map(([k, v]) => `${esc(LAYER_LABEL[k])} ${v}%`).join(" · ")}</p>`;
  }
  const caption = `Sources: ${(f.cites ?? []).map(esc).join(", ")}.${f.method ? ` Method: ${esc(f.method)}` : ""}`;
  return `
<figure id="fig-${index}" data-fig-index="${index}" data-fig-type="${esc(f.type)}" data-self="${esc(self)}"${attrs}>
  <div class="fig-head">
    <div><h3>Figure ${number}. ${esc(f.title)}</h3>
    ${f.caption ? `<p>${esc(f.caption)}</p>` : ""}</div>
    <button class="play" type="button" data-fig="${index}">▶ Replay motion</button>
  </div>
  ${legend ? `<div class="legend">${legend}</div>` : ""}
  <div class="plot" id="plot-${index}"></div>
  ${extra}
  <details><summary>View data table</summary><div class="tw">${dataTable(f, spec, pr?.tables)}</div></details>
  <figcaption>${caption}</figcaption>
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

/* Figure placement: each figure follows the first section whose heading (then kicker) matches its
   type, trying the patterns in priority order; a figure with no match follows the last section. */
export const AFFINITY = {
  agreements_timeline: [/order book|agreement|contract|demand/i],
  financials: [/numbers|financ|results|engine/i],
  unit_economics_bridge: [/unit economics/i],
  where_they_play: [/\bwhere\b.*\bplays?\b/i, /value chain|capacity|campus/i],
  profit_pool: [/wallet|profit pool/i, /co-packaged|photonics|value chain/i],
  peers: [/peer|compet/i],
  signal_velocity: [/market dynamics|signal/i, /market|share price/i],
};
export function placeFigures(sections, figures) {
  const at = new Map();
  for (const fig of figures) {
    let idx = -1;
    for (const re of AFFINITY[fig.f.type] ?? []) {
      idx = sections.findIndex((s) => re.test(s.heading ?? ""));
      if (idx < 0) idx = sections.findIndex((s) => re.test(s.kicker ?? ""));
      if (idx >= 0) break;
    }
    if (idx < 0) idx = sections.length - 1;
    if (!at.has(idx)) at.set(idx, []);
    at.get(idx).push(fig);
  }
  return at;
}

/** The byline, then " · Faraday Intelligence" unless it already names the publisher. No suffix is added ("desk" is the spec's to write). */
export function bylineText(byline) {
  const b = String(byline ?? "").trim();
  if (/faraday intelligence/i.test(b)) return b;
  return b ? `${b} · Faraday Intelligence` : "Faraday Intelligence";
}
export const NOT_ADVICE = "This is market intelligence, not investment advice.";
/** Take basis + confidence + the not-advice line, which appears exactly once. */
export function basisText(take) {
  const basis = String(take?.basis ?? "").trim();
  const has = basis.toLowerCase().includes(NOT_ADVICE.toLowerCase());
  const body = has ? basis.replace(new RegExp(`\\s*${NOT_ADVICE.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")}`, "i"), "").trim() : basis;
  return `${body} Confidence: ${String(take?.confidence ?? "")}. ${NOT_ADVICE}`.trim();
}
const isContinuation = (s, k) => k > 0 && (s.kicker ?? "") === "";
const companyName = (spec) => String(spec.title ?? "").split(/[:,]/)[0].trim() || "the company";
const firstSentenceBold = (t) => { const m = String(t ?? "").match(/^(.+?[.!?])(\s+[\s\S]*)?$/); return m ? `<b>${esc(m[1])}</b>${esc(m[2] ?? "")}` : esc(t); };
const lastSentenceBold = (t) => { const m = String(t ?? "").match(/^([\s\S]*[.!?])\s+([^.!?]+[.!?])$/); return m ? `${esc(m[1])} <b>${esc(m[2])}</b>` : esc(t); };

export function renderBriefing(spec, { tier = spec.tier || "standard", draft = true, assets = templateAssets(), client = readFileSync(CLIENT_PATH, "utf8") } = {}) {
  const pr = profileRender(spec);
  if (pr) return renderProfileBriefing(spec, pr, { draft, assets, client });
  const name = companyName(spec);
  const profile = tier === "profile";
  const { figures, warnings } = selectFigures(spec, tier);
  const vrf = (spec.sources ?? []).filter((s) => s.tier === "VRF").length;
  const src = (spec.sources ?? []).length;
  const tierLabel = profile ? "Profile" : "Standard tier";
  const dateLong = longDate(spec.as_of);

  // Logo: shown only with a data-URI logo; otherwise an empty, hidden container (no box, no text).
  const logo = spec.logo && /^data:image\//.test(spec.logo.src ?? "")
    ? `<div class="logo-slot" id="cover-logo"><img src="${esc(spec.logo.src)}" alt="${esc(spec.logo.alt ?? name)}"></div>`
    : `<div class="logo-slot" id="cover-logo" hidden></div>`;
  const punch = spec.punchline || "";
  const deck = spec.subtitle && spec.subtitle.trim().toLowerCase() !== punch.trim().toLowerCase() ? `<p class="csub">${esc(spec.subtitle)}</p>` : "";

  const cover = `
<section class="cover" aria-label="Cover">
 <div class="cover-in">
  <div class="cover-top"><div class="wordmark"><span>F</span>ARADAY</div><div class="lib">Briefing Library</div></div>
  <div class="cover-main">
   <div>
    <p class="ctype">Company Briefing · ${esc(tierLabel)}</p>
    <h1>${esc(spec.title)}</h1>
    ${deck}
    ${punch ? `<p class="punch">${lastSentenceBold(punch)}</p>` : ""}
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
  <p class="byline">${esc(bylineText(spec.byline))} · Evidence cut-off ${esc(spec.as_of)} · ${src} sources: ${vrf} primary, ${src - vrf} secondary · Estimates are labelled</p>
</header>`;

  const tiles = `
<section class="tiles" aria-label="At a glance">
${(spec.tiles ?? []).map((t) => `  <div class="tile"><b>${esc(t.value)}</b><span>${esc(t.label)}${cites(t.cites)}</span></div>`).join("\n")}
</section>`;

  let body = "";
  let figNo = 0;
  let mainCount = 0;
  const pageFigures = [];
  const ue = !profile ? spec.unit_economics : null;
  if (!profile) {
    const sections = (spec.sections ?? []).map((s) => ({ ...s }));
    // Unit economics: the section whose heading names it, or a generated one after the second section.
    let ueIdx = sections.findIndex((s) => /unit economics/i.test(s.heading ?? ""));
    if (ue && ueIdx < 0) {
      ueIdx = Math.min(2, sections.length);
      sections.splice(ueIdx, 0, { heading: "Unit economics", kicker: "Is the build paying for itself?", paragraphs: [], generated: true });
    }
    let ueEnd = ueIdx;
    while (ueIdx >= 0 && ueEnd + 1 < sections.length && isContinuation(sections[ueEnd + 1], ueEnd + 1)) ueEnd++;
    const placed = placeFigures(sections, figures);
    const hasBridge = figures.some(({ f }) => f.type === "unit_economics_bridge");
    sections.forEach((s, k) => {
      const paras = (s.paragraphs ?? []).map((p) => `  <p>${esc(p.text)}${cites(p.cites)}</p>`).join("\n");
      if (isContinuation(s, k)) {
        body += `
<section class="col">
  <h3>${esc(s.heading)}</h3>
${paras}
</section>`;
      } else {
        mainCount++;
        body += `
<div class="dbl"></div>
<section class="col">
  <h2><span class="n">${String(mainCount).padStart(2, "0")} · ${esc(s.heading)}</span>${esc(s.kicker || s.heading)}</h2>
${paras}
</section>`;
      }
      for (const fig of placed.get(k) ?? []) { figNo++; pageFigures.push(fig.f.type); body += figureHtml(fig.f, fig.i, figNo, name, spec); }
      if (ue && k === ueEnd) {
        if (!hasBridge) body += `\n<section class="col"><h3>Unit economics at a glance</h3></section>\n${ueTable(ue)}`;
        body += `\n<section class="col">\n  <p class="verdict">${firstSentenceBold(ue.verdict)}${cites(ue.cites)}</p>\n</section>`;
      }
    });
  } else if (figures[0]) {
    figNo = 1; pageFigures.push(figures[0].f.type);
    body += figureHtml(figures[0].f, figures[0].i, 1, name, spec);
  }

  const changeView = profile ? "" : `
<div class="dbl"></div>
<section class="col">
  <h2><span class="n">${String(mainCount + 1).padStart(2, "0")} · What would change this view</span>${(spec.change_view ?? []).length === 3 ? "Three ways the thesis fails" : "Ways the thesis fails"}</h2>
${(spec.change_view ?? []).map((c) => `  <p><b>${esc(c.title)}.</b> ${esc(c.text)}</p>`).join("\n")}
</section>`;

  const personas = PERSONAS.map(([key, id, label]) => {
    const p = (spec.take?.personas ?? []).find((x) => x.persona === key);
    return p ? `    <div class="persona" id="${id}" data-persona="${key}"><h3>${esc(label)}</h3><p>${esc(p.implication)}${cites(p.cites)}</p></div>` : "";
  }).filter(Boolean);
  const take = `
<div class="dbl"></div>
<section class="take">
  <h2>Faraday's Take</h2>
  <p class="col">${esc(spec.take?.position)}</p>
${personas.length ? `  <div class="personas">\n${personas.join("\n")}\n  </div>` : ""}
  <p class="basis col">${esc(basisText(spec.take))}</p>
</section>`;

  const watchItems = profile ? (spec.watch ?? []).slice(0, 3) : (spec.watch ?? []);
  const watchNo = profile ? "" : `${String(mainCount + 2).padStart(2, "0")} · `;
  const watch = `
<div class="dbl"></div>
<section>
  <h2 class="col"><span class="n">${watchNo}What to watch</span>Dated triggers</h2>
  <ul class="watch">
${watchItems.map((w) => `    <li><span class="when">${esc(w.when)}${w.estimated && !/\best\b/i.test(w.when) ? " (est.)" : ""}</span><div>${/[.!?]\s+\S/.test(w.trigger) ? firstSentenceBold(w.trigger) : esc(w.trigger)}${cites(w.cites)}</div></li>`).join("\n")}
  </ul>
</section>`;

  const vel = (spec.figures ?? []).find((f) => f.type === "signal_velocity" && (f.rows ?? []).length);
  const velRaw = vel ? vel.rows.reduce((a, r) => a + (num(r.raw ?? r.n) ?? 0), 0) : null;
  const method = profile ? "" : `
  <h3>Method</h3>
  <div class="built">
    <div><b>${src}</b><span>sources cited</span></div>
    <div><b>${vrf}</b><span>primary releases and filings (VRF)</span></div>
    ${velRaw != null ? `<div><b>${velRaw}</b><span>distinct headlines, ${esc(vel.rows[0].month)} to ${esc(vel.rows[vel.rows.length - 1].month)}, weighted by source tier</span></div>` : `<div><b>${src - vrf}</b><span>secondary publishers (SRC)</span></div>`}
    <div><b>${figNo}</b><span>figures drawn by code from the data embedded in this page</span></div>
  </div>
  <p class="col thin">Figures marked ${kindBadge("derived")} are Faraday arithmetic on reported numbers, with the formula shown. Figures marked ${kindBadge("estimate")} rest on a stated assumption as well as arithmetic. "Up to" values are ceilings, not take-or-pay floors.</p>
  ${(spec.derived ?? []).length ? `<details class="col"><summary>Calculated figures</summary><p class="thin">${spec.derived.map((d) => `${esc(d.value)} = ${esc(d.formula)} (inputs: ${(d.inputs ?? []).map((x) => `${esc(x.value)} ${esc(x.source)}`).join(", ")})`).join("; ")}.</p></details>` : ""}`;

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
${method}
</section>`;

  const json = JSON.stringify(spec).replace(/</g, "\\u003c").replace(/\u2028/g, "\\u2028").replace(/\u2029/g, "\\u2029");

  const html = `<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${esc(spec.title)} · Faraday Briefing Library</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
${assets.fontsLink}
<style>${assets.css}${EXTRA_CSS}</style>
</head>
<body class="${profile ? "profile" : "standard"}">
${cover}
${draft ? `<div class="signoff"><div>Not yet signed off · not for distribution</div></div>` : ""}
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
  return { html, warnings, figures: pageFigures };
}

/* ------------------------------------------------------------------ profile briefings (BL4-10, FDY-581) */

// Profile-only additions; never emitted for a company spec.
const PROFILE_CSS = `
.cover-mark{width:3.5in;max-width:100%;display:grid;align-content:center;justify-items:start;gap:6px;border-left:3px solid var(--gold);padding:10px 0 10px 18px}
.cover-mark .mk-code{font:600 64px/1 var(--serif);letter-spacing:.06em;color:var(--gold-light)}
.cover-mark .mk-name{font:500 14px/1.3 var(--mono);letter-spacing:.12em;text-transform:uppercase;color:#C9D6C7}
.calls{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:10px;margin:14px 0 6px}
.call{border:1px solid var(--hair);background:var(--surface);padding:12px 14px;font-size:14px}
.call h4{margin:0 0 4px;font:500 11.5px/1.4 var(--mono);letter-spacing:.08em;text-transform:uppercase;color:var(--ink-2)}
.call b{display:block;font:600 20px/1.2 var(--serif);margin-bottom:6px;text-transform:capitalize}
.call.tailwind b{color:var(--series-a)}.call.mixed b{color:var(--series-b)}.call.headwind b{color:var(--amber)}
`;

/** Static block for an x-render callout of kind "tier_calls" ({tier: {call, because, cites}}). */
export function tierCallsHtml(callout, value) {
  if (!value || typeof value !== "object") return "";
  const cells = Object.entries(callout.labels ?? {}).map(([k, label]) => {
    const c = value[k];
    if (!c) return "";
    const call = ["tailwind", "mixed", "headwind"].includes(c.call) ? c.call : "mixed";
    return `<div class="call ${call}" data-tier="${esc(k)}"><h4>${esc(label)}</h4><b>${esc(call)}</b><span>${esc(c.because)}${cites(c.cites)}</span></div>`;
  }).join("");
  return `\n<section class="col" data-callout="${esc(callout.field)}">\n  <h3>${esc(callout.title)}</h3>\n  <div class="calls">${cells}</div>\n</section>`;
}

/** Static block for an x-render callout of kind "call" (one {call, because, cites}); callout.classes maps the
 *  call to a .call colour class (tailwind / mixed / headwind). Topic profiles (BL4-10 Lane C). */
export function singleCallHtml(callout, value) {
  if (!value || typeof value !== "object" || !value.call) return "";
  const cls = ["tailwind", "mixed", "headwind"].includes(callout.classes?.[value.call]) ? callout.classes[value.call] : "mixed";
  return `\n<section class="col" data-callout="${esc(callout.field)}">\n  <h3>${esc(callout.title)}</h3>\n  <div class="calls"><div class="call ${cls}" data-call="${esc(value.call)}"><h4>${esc(callout.label ?? callout.title)}</h4><b>${esc(value.call)}</b><span>${esc(value.because)}${cites(value.cites)}</span></div></div>\n</section>`;
}

/** Static table for an x-render callout of kind "table" (rows = spec[field], columns = [[key, header], ...]),
 *  with each row's cites in a last column. Topic profiles (BL4-10 Lane C). */
export function calloutTableHtml(callout, rows) {
  if (!Array.isArray(rows) || !rows.length) return "";
  const head = (callout.columns ?? []).map(([, hd]) => `<th>${esc(hd)}</th>`).join("") + "<th>Source</th>";
  const body = rows.map((x) => `<tr>${(callout.columns ?? []).map(([k]) => `<td>${esc(k === "stance" ? String(x?.[k] ?? "").replace(/_/g, " ") : x?.[k])}</td>`).join("")}<td>${cites(x?.cites ?? [])}</td></tr>`).join("\n");
  return `\n<section class="col" data-callout="${esc(callout.field)}">\n  <h3>${esc(callout.title)}</h3>\n  <div class="tw"><table data-callout-table="${esc(callout.field)}"><thead><tr>${head}</tr></thead><tbody>\n${body}\n</tbody></table></div>\n</section>`;
}

/** A profile briefing: same template, stylesheet, figures and Take as a company page, with the profile's cover
 *  mark (subject name + code, never a logo), section numbering, figure placement by section key, personas,
 *  callouts and registries from the profile schema's x-render block. */
export function renderProfileBriefing(spec, pr, { draft = true, assets = templateAssets(), client = readFileSync(CLIENT_PATH, "utf8") } = {}) {
  const subj = spec.subject ?? {};
  const name = subj.name || companyName(spec);
  const mark = {
    primary: spec.cover_mark?.primary || subj.name || name,
    secondary: spec.cover_mark?.secondary || subj.code || "",
  };
  const extras = extraClientFiles(HERE, pr.client_files ?? null).map((f) => readFileSync(f, "utf8")).join("\n");
  const { figures, warnings } = selectFigures(spec, "standard");
  const vrf = (spec.sources ?? []).filter((s) => s.tier === "VRF").length;
  const src = (spec.sources ?? []).length;
  const typeLabel = pr.type_label ?? "Briefing";
  const tierLabel = pr.cover_tier_label ?? "Standard tier";
  const dateLong = longDate(spec.as_of);
  const punch = spec.punchline || "";
  const deck = spec.subtitle && spec.subtitle.trim().toLowerCase() !== punch.trim().toLowerCase() ? `<p class="csub">${esc(spec.subtitle)}</p>` : "";

  const cover = `
<section class="cover" aria-label="Cover">
 <div class="cover-in">
  <div class="cover-top"><div class="wordmark"><span>F</span>ARADAY</div><div class="lib">Briefing Library</div></div>
  <div class="cover-main">
   <div>
    <p class="ctype">${esc(typeLabel)} · ${esc(tierLabel)}</p>
    <h1>${esc(spec.title)}</h1>
    ${deck}
    ${punch ? `<p class="punch">${lastSentenceBold(punch)}</p>` : ""}
   </div>
   <div class="cover-mark" id="cover-mark" aria-label="${esc(mark.primary)}">${mark.secondary ? `<span class="mk-code">${esc(mark.secondary)}</span>` : ""}<span class="mk-name">${esc(mark.primary)}</span></div>
  </div>
  <div class="cover-foot"><span><b>${esc(dateLong)}</b></span><span>Faraday Intelligence, LLC</span><span>Evidence cut-off ${esc(spec.as_of)}</span></div>
 </div>
</section>`;

  // Figure placement by section key: after the last section of that key; "lead" = after the tiles.
  const sections = spec.sections ?? [];
  const lastOfKey = (k) => { let at = -1; sections.forEach((s, i) => { if (s.key === k) at = i; }); return at; };
  const placed = new Map();
  const leadFigs = [];
  for (const fig of figures) {
    const target = pr.placement?.[fig.f.type];
    if (target === "lead") { leadFigs.push(fig); continue; }
    let idx = target ? lastOfKey(target) : -1;
    if (idx < 0) idx = sections.length - 1;
    if (!placed.has(idx)) placed.set(idx, []);
    placed.get(idx).push(fig);
  }

  let figNo = 0;
  const pageFigures = [];
  const figBlock = (fig) => { figNo++; pageFigures.push(fig.f.type); return figureHtml(fig.f, fig.i, figNo, name, spec, pr); };

  const lead = `
<header class="lead col">
  <p class="kicker">${pr.lead_label ? `${esc(pr.lead_label)} · ` : ""}${esc(typeLabel)} · ${esc(name)}</p>
  <p class="thesis">${esc(spec.thesis)}</p>
  <p class="byline">${esc(bylineText(spec.byline))} · Evidence cut-off ${esc(spec.as_of)} · ${src} sources: ${vrf} primary, ${src - vrf} secondary · Estimates are labelled</p>
</header>`;

  const tiles = `
<section class="tiles" aria-label="At a glance">
${(spec.tiles ?? []).map((t) => `  <div class="tile"><b>${esc(t.value)}</b><span>${esc(t.label)}${cites(t.cites)}</span></div>`).join("\n")}
</section>`;
  const leadFigures = leadFigs.map(figBlock).join("");

  let body = "";
  let n = Math.max(0, (pr.section_number_start ?? 1) - 1);
  sections.forEach((s, k) => {
    const paras = (s.paragraphs ?? []).map((p) => `  <p>${esc(p.text)}${cites(p.cites)}</p>`).join("\n");
    if (isContinuation(s, k)) {
      body += `
<section class="col">
  <h3>${esc(s.heading)}</h3>
${paras}
</section>`;
    } else {
      n++;
      body += `
<div class="dbl"></div>
<section class="col" data-section="${esc(s.key ?? "")}">
  <h2><span class="n">${String(n).padStart(2, "0")} · ${esc(s.heading)}</span>${esc(s.kicker || s.heading)}</h2>
${paras}
</section>`;
    }
    for (const fig of placed.get(k) ?? []) body += figBlock(fig);
    if (k === lastOfKey(s.key)) {
      for (const c of pr.callouts ?? []) {
        if (c.after_section !== s.key) continue;
        if (c.kind === "tier_calls") body += tierCallsHtml(c, spec[c.field]);
        else if (c.kind === "call") body += singleCallHtml(c, spec[c.field]);
        else if (c.kind === "table") body += calloutTableHtml(c, spec[c.field]);
      }
    }
  });

  const changeView = `
<div class="dbl"></div>
<section class="col">
  <h2><span class="n">${String(n + 1).padStart(2, "0")} · What would change this view</span>${(spec.change_view ?? []).length === 3 ? "Three ways the thesis fails" : "Ways the thesis fails"}</h2>
${(spec.change_view ?? []).map((c) => `  <p><b>${esc(c.title)}.</b> ${esc(c.text)}</p>`).join("\n")}
</section>`;

  const personas = (pr.personas ?? []).map(([key, id, label]) => {
    const p = (spec.take?.personas ?? []).find((x) => x.persona === key);
    return p ? `    <div class="persona" id="${esc(id)}" data-persona="${esc(key)}"><h3>${esc(label)}</h3><p>${esc(p.implication)}${cites(p.cites)}</p></div>` : "";
  }).filter(Boolean);
  const take = `
<div class="dbl"></div>
<section class="take">
  <h2>Faraday's Take</h2>
  <p class="col">${esc(spec.take?.position)}</p>
${personas.length ? `  <div class="personas">\n${personas.join("\n")}\n  </div>` : ""}
  <p class="basis col">${esc(basisText(spec.take))}</p>
</section>`;

  const watch = `
<div class="dbl"></div>
<section>
  <h2 class="col"><span class="n">${String(n + 2).padStart(2, "0")} · What to watch</span>Dated triggers</h2>
  <ul class="watch">
${(spec.watch ?? []).map((w) => `    <li><span class="when">${esc(w.when)}${w.estimated && !/\best\b/i.test(w.when) ? " (est.)" : ""}</span><div>${/[.!?]\s+\S/.test(w.trigger) ? firstSentenceBold(w.trigger) : esc(w.trigger)}${cites(w.cites)}</div></li>`).join("\n")}
  </ul>
</section>`;

  const registries = (pr.registries ?? []).map((r) => {
    const rows = Array.isArray(spec[r.field]) ? spec[r.field] : [];
    if (!rows.length) return "";
    const head = r.columns.map(([, hd]) => `<th>${esc(hd)}</th>`).join("") + "<th>Source</th>";
    const body2 = rows.map((x) => `<tr>${r.columns.map(([k]) => `<td>${esc(x[k])}</td>`).join("")}<td>${cites(x.cites)}</td></tr>`).join("\n");
    return `\n  <h3 class="col">${esc(r.title)}</h3>\n  <div class="tw"><table data-registry="${esc(r.field)}"><thead><tr>${head}</tr></thead><tbody>\n${body2}\n</tbody></table></div>`;
  }).join("");

  const vel = (spec.figures ?? []).find((f) => f.type === "signal_velocity" && (f.rows ?? []).length);
  const velRaw = vel ? vel.rows.reduce((a, r) => a + (num(r.raw ?? r.n) ?? 0), 0) : null;
  const method = `
  <h3>Method</h3>
  <div class="built">
    <div><b>${src}</b><span>sources cited</span></div>
    <div><b>${vrf}</b><span>${esc(pr.method_vrf_label ?? "primary records (VRF)")}</span></div>
    ${velRaw != null ? `<div><b>${velRaw}</b><span>distinct headlines, ${esc(vel.rows[0].month)} to ${esc(vel.rows[vel.rows.length - 1].month)}, weighted by source tier</span></div>` : `<div><b>${src - vrf}</b><span>secondary publishers and databases (SRC)</span></div>`}
    <div><b>${figNo}</b><span>figures drawn by code from the data embedded in this page</span></div>
  </div>
  <p class="col thin">Figures marked ${kindBadge("derived")} are Faraday arithmetic on reported numbers, with the formula shown. Figures marked ${kindBadge("estimate")} rest on a stated assumption as well as arithmetic.</p>
  ${(spec.derived ?? []).length ? `<details class="col"><summary>Calculated and queried figures</summary><p class="thin">${spec.derived.map((d) => `${esc(d.value)} = ${esc(d.formula)} (inputs: ${(d.inputs ?? []).map((x) => `${esc(x.value)} ${esc(x.source)}`).join(", ")})`).join("; ")}.</p></details>` : ""}`;

  const sourcesHtml = `
<div class="dbl"></div>
<section>
  <h2 class="col"><span class="n">Sources &amp; method</span>Every figure, traced</h2>
  <p class="col">${pr.sources_note ?? ""}</p>
  <div class="tw"><table id="sources">
    <thead><tr><th>ID</th><th>Source</th><th>Date</th><th>Tier</th><th>Type</th><th>Used for</th></tr></thead>
    <tbody>
${(spec.sources ?? []).map((s) => {
    const url = /^https?:\/\//.test(s.url ?? "") ? `<a href="${esc(s.url)}">${esc(s.title)}</a>` : esc(s.title);
    return `    <tr id="${esc(s.id.toLowerCase())}"><td>${esc(s.id)}</td><td>${url}</td><td>${esc(s.date)}</td><td><span class="tier${s.tier === "VRF" ? " v" : ""}">${esc(s.tier)}</span></td><td>${esc(String(s.kind ?? "").replace(/_/g, " "))}</td><td>${esc(s.used_for)}</td></tr>`;
  }).join("\n")}
    </tbody>
  </table></div>
${registries}
${method}
</section>`;

  const json = JSON.stringify(spec).replace(/</g, "\\u003c").replace(/\u2028/g, "\\u2028").replace(/\u2029/g, "\\u2029");
  const html = `<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${esc(spec.title)} · Faraday Briefing Library</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
${assets.fontsLink}
<style>${assets.css}${EXTRA_CSS}${PROFILE_CSS}</style>
</head>
<body class="standard profile-${esc(spec.profile)}">
${cover}
${draft ? `<div class="signoff"><div>Not yet signed off · not for distribution</div></div>` : ""}
<main>
${lead}
${tiles}
${leadFigures}
${body}
${changeView}
${take}
${watch}
${sourcesHtml}
<footer>${esc(pr.footer ?? "Faraday Intelligence, LLC. Not investment advice.")}</footer>
</main>
<div id="tip" role="status"></div>
<script type="application/json" id="brief-spec">${json}</script>
<script>
${client}
</script>
<script>
${extras}
</script>
</body>
</html>
`;
  return { html, warnings, figures: pageFigures };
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
