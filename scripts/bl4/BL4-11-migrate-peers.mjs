#!/usr/bin/env node
// BL4-11 (Myke's G1 rulings, 5 Dec 2026) — move a stored company spec's peers figure to the new contract from
// the evidence the briefing already cites. It never invents a number:
//   - revenue stays the string the briefing already showed; revenue_cites = the cited sources whose text carries
//     that number (G1's own matcher), figure cites first;
//   - revenue_period = the period phrase nearest before that number in that source (or an override);
//   - market = the market named for the row (override) or the layer's own label;
//   - market_share = "not disclosed" unless an override cites a share found in the evidence;
//   - the subject's row gets self: true; overrides may drop rows (3 to 6 others) and set fields.
//
//   node scripts/bl4/BL4-11-migrate-peers.mjs <spec.json> [overrides.json] [--write]
//
// overrides.json: { "<slug>": { "drop": ["Company"], "rows": { "Company": { ...fields } }, "figure": { ...fields } } }
// Prints a report; with --write rewrites the spec in place (2-space JSON, trailing newline).

import { readFileSync, writeFileSync } from "node:fs";
import { resolve, basename, dirname } from "node:path";
import { fileURLToPath } from "node:url";
import { extractNumbers, sourceNumbers, numbersMatch, EXCLUDED_COMPARISONS } from "./validate-spec.mjs";

const MONTHS = "January|February|March|April|May|June|July|August|September|October|November|December";
const PERIOD_RES = [
  new RegExp(`(?:three months|quarter|period)\\s+ended\\s+(?:${MONTHS})\\s+\\d{1,2},?\\s+\\d{4}`, "gi"),
  /\b(?:first|second|third|fourth)\s+(?:fiscal\s+)?quarter(?:\s+(?:of\s+)?(?:fiscal\s+(?:year\s+)?)?(?:FY)?\d{2,4})?/gi,
  /\b(?:fiscal\s+)?Q[1-4]\s*(?:FY)?[’']?\d{2,4}\b/gi,
  /\b[1-4]Q\s?(?:FY)?\d{2,4}\b/gi,
  /\bFQ[1-4]\s?\d{2,4}\b/gi,
  /\b(?:first|second|third|fourth)\s+quarter\b/gi,
];

export const NEW_TITLE = "Comparatives by layer";
const WORDS = { 3: "Three", 4: "Four", 5: "Five", 6: "Six" };
export const METHOD =
  "Revenue as each company reports it for its latest quarter: the segment that sells into the layer where the company reports one, " +
  "otherwise the whole company, as each row states. ";
const SHARE_GIVEN = "Shares are as the cited source states them, for the market and period given.";
const SHARE_NONE = "No cited source gives a market share for these segments, so each share reads not disclosed rather than an estimate.";

const digits = (raw) => String(raw).replace(/[^0-9.]/g, "").replace(/^\.+|\.+$/g, "");
/** The source occurrence of a claimed amount: G1's matcher AND the same digits as written ("$46.0 billion" must
 *  not be located at "46,055" in another company's table, which G1's tolerance would accept). */
function numberIn(text, claimRaw, { strict = true } = {}) {
  const c = extractNumbers(claimRaw)[0];
  if (!c) return null;
  return sourceNumbers(text).find((x) => numbersMatch(c, x) && (!strict || Number(digits(x.raw)) === Number(digits(c.raw)))) ?? null;
}

/** Where a peer row's revenue sits in the evidence: written-digit matches first (trailing zeros ignored), then G1's
 *  tolerance match; among those, a source that names the company, nearest mention first. */
export function locateRevenue(evidence, ids, company, revenue, { titles = {}, currency = "", derived = [] } = {}) {
  const name = String(company).split(/[\s(]/)[0].toLowerCase();
  const c = extractNumbers(revenue)[0];
  if (!c) return null;
  const own = (id) => String(titles[id] ?? "").toLowerCase().includes(name);
  const text = (id) => (typeof evidence[id] === "string" ? evidence[id] : "");
  const pick = (hits) => hits.sort((a, b) => a.score - b.score)[0] ?? null;
  const scoreOf = (id, at) => {
    const low = text(id).toLowerCase();
    const before = low.lastIndexOf(name, at);
    return (own(id) ? 0 : low.includes(name) ? 1e7 : 2e7) + (before >= 0 ? at - before : 5e6);
  };
  // 0. the briefing already restates the figure in a derived entry (e.g. "NT$1,013.95 billion" from a thousands
  //    table): keep it as shown and cite the derived entry's input sources
  const d = derived.find((x) => String(x.value).trim() === String(revenue).trim());
  let viaDerived = null;
  if (d) {
    const src = [...new Set((d.inputs ?? []).map((i) => i.source))];
    const id = src.find(own) ?? src[0];
    if (id) viaDerived = { id, cites: src, index: 0, strict: true, derived: true, score: 0 };
    if (id && own(id)) return viaDerived;
  }
  // 1. the same digits as written, G1's matcher agreeing (scale included)
  let hits = [];
  for (const id of ids) for (const x of sourceNumbers(text(id)))
    if (numbersMatch(c, x) && Number(digits(x.raw)) === Number(digits(c.raw))) hits.push({ id, index: x.index, strict: true, score: scoreOf(id, x.index) });
  const strict = pick(hits.filter((h) => own(h.id))) ?? pick(hits);
  if (strict && own(strict.id)) return strict;
  if (viaDerived) return viaDerived;
  // 2. the company's own source writes the figure in a units table ("980.8" under "in millions of U.S. dollars"
  //    above the excerpt): the row then shows the figure as written with its unit ("980.8 (USD millions)").
  hits = [];
  for (const id of ids) {
    if (!own(id)) continue;
    for (const x of sourceNumbers(text(id))) {
      if (x.suffix) continue;
      for (const [S, word] of [[1e6, "millions"], [1e9, "billions"], [1e3, "thousands"]]) {
        if (!numbersMatch(c, { ...x, cands: x.cands.map((v) => (x.scaledBy ? v : v * S)) })) continue;
        if (x.scaledBy) continue; // already counted at its marked scale in step 1
        // the source figure must round to the claim as displayed ("16,283" millions is "$16.3 billion"; "152,568"
        // millions is not "¥151.5 billion", though it sits inside G1's 1% band)
        const asShown = (x.base * S) / (c.scale || 1);
        if (Number(asShown.toFixed(c.decimals ?? 0)) !== Number(c.base.toFixed(c.decimals ?? 0))) continue;
        hits.push({ id, index: x.index, strict: false, rewrite: `${x.raw.replace(/^[$€£¥]\s?/, "")} (${currency || "reporting currency"} ${word})`, score: scoreOf(id, x.index) + (S === c.scale ? 0 : 1e3) });
      }
    }
  }
  const rescaled = pick(hits);
  if (rescaled) return rescaled;
  if (strict) return strict;
  // 3. G1's tolerance anywhere (reported for review)
  hits = [];
  for (const id of ids) for (const x of sourceNumbers(text(id))) if (numbersMatch(c, x)) hits.push({ id, index: x.index, strict: false, score: scoreOf(id, x.index) });
  return pick(hits);
}

const ORD = { first: "Q1", second: "Q2", third: "Q3", fourth: "Q4" };
const MONTH_RE = new RegExp(`(?:quarter|period|months|quarter and (?:fiscal )?year)\\s+ended\\s+((?:${MONTHS})\\s+\\d{1,2}),?\\s+(\\d{4})`, "gi");
/** The period a results release covers, from the source's own title ("Amazon third quarter 2026 results release",
 *  "Credo second quarter fiscal 2027 …", "Apple fourth quarter fiscal 2026 …", "HPE Q4 …"), plus the quarter-end
 *  date when the release text states one for that year. Null when the title names no quarter. */
export function titlePeriod(title, text = "") {
  const t = String(title ?? "");
  let q = null, fiscal = false, year = null;
  let m = t.match(/\b(first|second|third|fourth)[\s-]+(?:fiscal\s+)?quarter(?:\s+(?:and\s+)?(fiscal)(?:\s+year)?)?\s+(?:of\s+)?(?:(fiscal)\s+(?:year\s+)?)?(\d{4})/i);
  if (m) { q = ORD[m[1].toLowerCase()]; fiscal = Boolean(m[2] || m[3]) || /fiscal/i.test(t.slice(0, m.index + m[0].length)); year = m[4]; }
  if (!q) { m = t.match(/\bfiscal\s+(\d{4})\s+(first|second|third|fourth)\s+quarter/i); if (m) { q = ORD[m[2].toLowerCase()]; fiscal = true; year = m[1]; } }
  if (!q) { m = t.match(/\b(?:fiscal\s+)?(\d{4})\s+(first|second|third|fourth)\s+quarter/i); if (m) { q = ORD[m[2].toLowerCase()]; year = m[1]; fiscal = /fiscal/i.test(m[0]); } }
  if (!q) { m = t.match(/\b(September|June|March|December)\s+quarter\s+(\d{4})/i); if (m) return `Quarter to ${m[1]} ${m[2]}`.replace(/to (\w+) (\d{4})/, (_, mo, y) => `to 30 ${mo} ${y}`.replace("30 March", "31 March").replace("30 December", "31 December")); }
  if (!q) return null;
  const label = `${fiscal ? "fiscal " : ""}${q} ${year}`;
  // the quarter-end date: the latest "… ended <date>" in the release that falls in the title's year (or, for a fiscal
  // year, the calendar year before it) — never the comparative prior-year column
  const okYear = (y) => (fiscal ? y === Number(year) || y === Number(year) - 1 : y === Number(year));
  const MONTH_INDEX = MONTHS.split("|");
  const ends = [...String(text).matchAll(MONTH_RE)]
    .map((x) => { const [mo, d] = x[1].split(/\s+/); return { mo, d: Number(d), y: Number(x[2]) }; })
    .filter((e) => okYear(e.y))
    .sort((a, b) => b.y - a.y || MONTH_INDEX.indexOf(b.mo) - MONTH_INDEX.indexOf(a.mo) || b.d - a.d);
  const best = ends[0];
  if (best) return `${label[0].toUpperCase()}${label.slice(1)}, quarter to ${best.d} ${best.mo} ${best.y}`;
  return `${label[0].toUpperCase()}${label.slice(1)}`;
}

function nearestPeriod(text, at) {
  let best = null;
  for (const re of PERIOD_RES) {
    for (const m of text.matchAll(re)) {
      const d = at - m.index;
      const dist = d >= 0 ? d : -d * 3; // prefer a phrase before the number
      if (dist > 1500) continue;
      if (!best || dist < best.dist) best = { dist, phrase: m[0].replace(/\s+/g, " ").trim() };
    }
  }
  return best?.phrase ?? null;
}

export function migratePeers(spec, evidence, ov = {}) {
  const report = { slug: null, notes: [], unresolved: [] };
  const fig = spec.figures.find((f) => f.type === "peers");
  if (!fig) return { spec, report: { ...report, notes: ["no peers figure"] } };
  const subject = String(spec.title ?? "").split(/[:—–-]/)[0].trim().toLowerCase();
  const labels = { ...(fig.labels?.layers ?? {}), ...(ov.layers ?? {}) };
  const ids = [...new Set([...(fig.cites ?? []), ...spec.sources.map((s) => s.id)])];
  const drop = new Set((ov.drop ?? []).map((x) => x.toLowerCase()));
  const keyOf = (r) => `${r.company}|${r.segment ?? ""}`;
  const excluded = (name) => EXCLUDED_COMPARISONS.some((e) => e.re.test(name) && e.company_uid !== spec.company_uid);
  const rows = [];
  for (const r0 of [...fig.rows, ...(ov.add ?? [])]) {
    if (drop.has(String(r0.company).toLowerCase()) || drop.has(keyOf(r0).toLowerCase())) { report.notes.push(`dropped ${keyOf(r0)} (override)`); continue; }
    if (excluded(String(r0.company))) { report.notes.push(`dropped ${r0.company} (comparison_excluded)`); continue; }
    const o = ov.rows?.[keyOf(r0)] ?? ov.rows?.[r0.company] ?? {};
    const r = { company: r0.company };
    const isSelf = o.self ?? (subject && (String(r0.company).toLowerCase() === subject || subject.startsWith(String(r0.company).toLowerCase())));
    if (isSelf) r.self = true;
    if (o.segment ?? r0.segment) r.segment = o.segment ?? r0.segment;
    r.layer = o.layer ?? r0.layer;
    r.currency = r0.currency;
    r.revenue = o.revenue ?? r0.revenue;
    let cites = o.revenue_cites ?? null, period = o.revenue_period ?? null;
    if (!cites || !period) {
      const titles = Object.fromEntries(spec.sources.map((x) => [x.id, x.title]));
      const loc = o.revenue_cites ? null : locateRevenue(evidence, ids, r0.company, String(r.revenue), { titles, currency: r0.currency, derived: spec.derived ?? [] });
      if (loc) {
        cites ??= loc.cites ?? [loc.id];
        if (loc.rewrite) { report.notes.push(`${r0.company}: revenue ${r.revenue} shown as written in ${loc.id}: ${loc.rewrite}`); r.revenue = loc.rewrite; }
        const src = spec.sources.find((x) => x.id === loc.id);
        period ??= titlePeriod(src?.title, evidence[loc.id]) ?? nearestPeriod(evidence[loc.id], loc.index);
        const name = String(r0.company).split(/[\s(]/)[0].toLowerCase();
        if (!String(src?.title ?? "").toLowerCase().includes(name)) report.unresolved.push(`${r0.company}: located in ${loc.id} (${String(src?.title ?? "").slice(0, 60)}), which is not the company's own source`);
        report.located ??= {};
        report.located[r0.company] = loc;
        if (!loc.strict && !loc.rewrite) report.notes.push(`${r0.company}: revenue located only by tolerance in ${loc.id}`);
      }
      if (!period && cites?.length) {
        const src = spec.sources.find((x) => x.id === cites[0]);
        period = titlePeriod(src?.title, evidence[cites[0]]);
      }
    }
    if (!cites) report.unresolved.push(`${r0.company}: revenue ${r.revenue} not found in any source`);
    if (!period) report.unresolved.push(`${r0.company}: no period phrase near revenue`);
    r.revenue_period = period ?? "latest reported quarter";
    r.revenue_cites = cites ?? fig.cites;
    r.market = o.market ?? labels[r.layer] ?? r.layer;
    r.market_share = o.market_share ?? "not disclosed";
    if (o.share_period) r.share_period = o.share_period;
    if (o.share_cites) r.share_cites = o.share_cites;
    if (o.growth === null) { /* dropped by override */ } else if ((o.growth ?? r0.growth) != null) { r.growth = o.growth ?? r0.growth; if (o.growth_basis ?? r0.growth_basis) r.growth_basis = o.growth_basis ?? r0.growth_basis; }
    const note = o.note === null ? null : o.note ?? r0.note;
    if (note) r.note = note;
    rows.push(r);
  }
  const others = rows.filter((r) => !r.self).length;
  if (others < 3 || others > 6) report.unresolved.push(`${others} other companies (needs 3 to 6)`);
  if (rows.filter((r) => r.self).length > 1) report.unresolved.push("more than one self row");
  const layers = new Set(rows.map((r) => r.layer));
  if (layers.size < 2) report.unresolved.push("fewer than 2 layers");
  const shareCount = rows.filter((r) => !/^not disclosed/i.test(r.market_share)).length;
  const nextLabels = Object.keys(ov.layers ?? {}).length ? { ...(fig.labels ?? {}), layers: labels } : fig.labels;
  const next = {
    ...fig,
    ...(nextLabels ? { labels: nextLabels } : {}),
    title: NEW_TITLE,
    caption:
      `${WORDS[others] ?? others} comparatives chosen for fit, grouped by the layer they sell into. Revenue is the latest reported quarter of the ` +
      "segment that sells into the same layer, period stated per row, in each company's reporting currency and not converted; " +
      "market share is shown where a cited source gives it.",
    method: METHOD + (shareCount ? SHARE_GIVEN : SHARE_NONE),
    cites: [...new Set([...(fig.cites ?? []), ...rows.flatMap((r) => [...r.revenue_cites, ...(r.share_cites ?? [])])])],
    rows,
    ...(ov.figure ?? {}),
  };
  if (ov.figure?.caption == null) next.caption = next.caption;
  const out = { ...spec, figures: spec.figures.map((f) => (f === fig ? next : f)) };
  return { spec: out, report };
}

function main(argv) {
  const write = argv.includes("--write");
  const [specPath, ovPath] = argv.filter((a) => !a.startsWith("--"));
  const spec = JSON.parse(readFileSync(specPath, "utf8"));
  const evPath = specPath.replace(/spec\.json$/, "evidence.json");
  const evidence = JSON.parse(readFileSync(evPath, "utf8"));
  const slug = basename(dirname(specPath));
  const ovAll = ovPath ? JSON.parse(readFileSync(ovPath, "utf8")) : {};
  const { spec: out, report } = migratePeers(spec, evidence, ovAll[slug] ?? {});
  report.slug = slug;
  const fig = out.figures.find((f) => f.type === "peers");
  console.log(`== ${slug}`);
  for (const n of report.notes) console.log("   note:", n);
  for (const r of fig?.rows ?? []) console.log(`   ${r.self ? "*" : " "} ${r.company} | ${r.segment ?? ""} | ${r.layer} | ${r.revenue} | ${r.revenue_period} | ${r.revenue_cites} | ${r.market} | ${r.market_share}`);
  for (const u of report.unresolved) console.log("   UNRESOLVED:", u);
  if (write) writeFileSync(specPath, JSON.stringify(out, null, 2) + "\n");
  return report.unresolved.length ? 1 : 0;
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  process.exitCode = main(process.argv.slice(2));
}
