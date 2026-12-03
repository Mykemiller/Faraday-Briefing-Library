#!/usr/bin/env node
// BL4-07 (FDY-575) — the verification card: one screen Myke reads before signing a BL4 briefing.
//
//   node scripts/bl4/verification-card.mjs --brief <brief.json> [--g1 <review.json>] [--g3 <review.json>]
//        [--prev <brief.json>] [--prev-label "template"] [--out card.html] [--sql]
//
// <brief.json> is a bl4_briefs row ({id, company_uid, company?, version, tier, as_of, spec, ...}).
// --g1 / --g3 are briefing_reviews rows (result, blockers, notes, created_at). With no --g3 the card says
// "fact check running". --prev is the previous version (or, for the engine's Corning, the template): the card
// lists every number that differs from it. --sql prints the UPDATE that stores the card in bl4_briefs.card_html
// instead of the HTML. No network, no model call.

import { readFileSync, writeFileSync } from "node:fs";
import { resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { extractNumbers } from "./validate-spec.mjs";
import { citedElements } from "./xcheck.mjs";

export const esc = (s) =>
  String(s ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");

function parseNotes(n) {
  if (n == null) return null;
  if (typeof n === "object") return n;
  try { return JSON.parse(n); } catch { return null; }
}

// A bare number such as 2072 would read as a year; a currency sign keeps it a figure.
const money = (v) => (typeof v === "number" ? "$" + v : String(v ?? ""));

/** Numbers by anchor: stable keys that mean the same thing across two versions of a briefing. */
export function anchoredNumbers(spec) {
  const out = new Map();
  const add = (key, text) => {
    const nums = extractNumbers(text);
    if (nums.length) out.set(key, nums);
  };
  (spec.tiles ?? []).forEach((t, i) => add(`Tile ${i + 1}: ${String(t.label).slice(0, 60)}`, `${t.value}`));
  for (const m of spec.unit_economics?.metrics ?? []) add(`Unit economics: ${m.label}`, m.value);
  for (const a of spec.unit_economics?.absorption ?? []) add(`Absorption: ${a.scenario}`, `${a.sales} ${a.net_income} ${a.margin}`);
  for (const f of spec.figures ?? []) {
    for (const r of f.rows ?? []) {
      if (f.type === "financials") add(`Financials ${r.period}`, `sales ${money(r.sales)} net income ${money(r.net_income)}`);
      else if (f.type === "peers") add(`Peer ${r.company}`, `${r.growth}% ${r.revenue ?? ""}`);
      else if (f.type === "profit_pool") add(`Profit pool: ${r.item}`, `${r.value}`);
      else if (f.type === "agreements_timeline") add(`Agreement: ${r.who} ${r.date ?? ""}`, `${r.value}`);
      else if (f.type === "signal_velocity") add(`Signal ${r.month}`, `raw ${r.raw} weighted ${r.weighted}`);
    }
  }
  return out;
}

// Unit and written precision of one extracted figure, read from its raw spelling.
const CURRENCY = { $: "USD", "€": "EUR", "£": "GBP" };
const SCALE_OF = /\s?(%|percent|[Tt]rillion|[Bb]illion|[Mm]illion|[Tt]housand|bn|mn|tn|B|M|K|T|k|x|×)$/;
function figureShape(n) {
  const raw = String(n.raw);
  const cur = CURRENCY[raw.trim()[0]];
  const suf = (raw.match(SCALE_OF) ?? [])[1];
  const unit = cur ?? (suf === "%" || suf === "percent" ? "%" : suf === "x" || suf === "×" ? "x" : "");
  const digits = raw.replace(SCALE_OF, "").replace(/[^0-9.]/g, "");
  const [int, dec = ""] = digits.split(".");
  const scale = n.base ? n.value / n.base : 1;
  const sig = (int.replace(/^0+/, "") + dec).replace(/^0+/, "").length;
  // step = the value of the last written digit, in the figure's scaled units ($2.38B -> 1e7, $2,379 million -> 1e6)
  return { unit, step: 10 ** -dec.length * scale, sig };
}

/** Two figures mean the same number: the same bare figure (so "$585M" equals "$585 million" and a financials
 *  row of 1355 equals "$1,355 million"), or, when they share a unit, the more precise one rounded to the
 *  precision of the rounder one ($2,379 million -> $2.38B; 79.1% -> 79%). Rounding only applies when the
 *  rounder figure keeps at least two significant digits, so "$2B" vs "$2.4B" still shows as a change. */
export function sameFigure(x, y) {
  if (Number(x.base.toPrecision(6)) === Number(y.base.toPrecision(6))) return true;
  const fx = figureShape(x), fy = figureShape(y);
  if (fx.unit !== fy.unit) return false;
  const coarse = fx.step >= fy.step ? fx : fy;
  if (coarse.sig < 2) return false;
  const q = (v) => Math.round(v / coarse.step + Math.sign(v) * 1e-9);
  return q(x.value) === q(y.value);
}

/** Every number that differs between two specs: anchored first, then the overall leftovers. */
export function numberDiff(prev, cur) {
  const a = anchoredNumbers(prev), b = anchoredNumbers(cur);
  const changed = [];
  for (const [k, nb] of b) {
    const na = a.get(k);
    const same = na && na.length === nb.length && na.every((n, i) => sameFigure(n, nb[i]));
    if (na && !same) changed.push({ anchor: k, before: na.map((n) => n.raw).join(", "), after: nb.map((n) => n.raw).join(", ") });
  }
  const bag = (spec) => {
    const m = new Map();
    for (const e of citedElements(spec)) for (const n of extractNumbers(e.text)) m.set(n.key, n.raw);
    return m;
  };
  const pa = bag(prev), pb = bag(cur);
  const onlyPrev = [...pa].filter(([k]) => !pb.has(k)).map(([, raw]) => raw);
  const onlyCur = [...pb].filter(([k]) => !pa.has(k)).map(([, raw]) => raw);
  const missing = [...a.keys()].filter((k) => !b.has(k));
  const added = [...b.keys()].filter((k) => !a.has(k));
  return { changed, onlyPrev, onlyCur, missing, added };
}

export function g1Numbers(spec) {
  const tier = Object.fromEntries((spec.sources ?? []).map((s) => [s.id, s.tier]));
  let vrf = 0, src = 0, elements = 0;
  for (const e of citedElements(spec)) {
    const n = extractNumbers(e.text).length;
    if (!n) continue;
    elements++;
    if (e.cites.some((c) => tier[c] === "VRF")) vrf += n; else src += n;
  }
  return { vrf, src, elements };
}

/** @param {{brief: any, g1?: any, g3?: any, prev?: any, prevLabel?: string, builtAt?: string}} args */
export function buildCard({ brief, g1 = null, g3 = null, prev = null, prevLabel = "previous version", builtAt = new Date().toISOString() }) {
  const spec = brief.spec ?? {};
  const sources = spec.sources ?? [];
  const byTier = { VRF: sources.filter((s) => s.tier === "VRF"), SRC: sources.filter((s) => s.tier === "SRC") };
  const isTemplate = String(spec.source ?? "").startsWith("template");
  const nums = g1Numbers(spec);
  const g3n = parseNotes(g3?.notes);
  const findings = g3n?.findings ?? [];
  const open = findings.filter((f) => f.verdict !== "supported");
  const supported = findings.filter((f) => f.verdict === "supported");
  const g1Blockers = Array.isArray(g1?.blockers) ? g1.blockers : [];
  const diff = prev && brief.spec ? numberDiff(prev.spec ?? prev, spec) : null;

  const chip = (t, cls) => `<span class="chip ${cls}">${esc(t)}</span>`;
  const g1Chip = isTemplate && !g1 ? chip("G1 not run · template reviewed by Myke", "warn")
    : chip(`G1 ${g1?.result ?? brief.g1_result ?? "?"}`, (g1?.result ?? brief.g1_result) === "PASS" ? "ok" : "bad");
  const g3Chip = !g3 ? chip("Fact check running", "run") : chip(`G3 ${g3.result}${open.length ? ` · ${open.length} open` : ""}`, g3.result === "PASS" ? "ok" : "bad");

  const findingRow = (f) =>
    `<tr class="${f.verdict}"><td>${esc(f.verdict.replace("_", " "))}</td><td>${esc(f.source_id)}</td><td>${esc(f.claim)}</td><td>${esc(f.note ?? "")}</td></tr>`;
  const g3Block = !g3
    ? `<p class="muted">Fact check running. Findings appear here when the checker writes its G3-XCHECK row. You can sign now; the sign-off counts only if the check then passes.</p>`
    : `<p>${esc(g3n?.claims_checked ?? findings.length)} SRC-only claim(s) checked · ${supported.length} supported · ${open.length} not supported${g3.created_at ? ` · ${esc(String(g3.created_at).slice(0, 16).replace("T", " "))} UTC` : ""}</p>` +
      (findings.length ? `<table><tr><th>Verdict</th><th>Src</th><th>Claim</th><th>Note</th></tr>${[...open, ...supported].map(findingRow).join("")}</table>` : `<p class="muted">No claim cites only SRC sources; G1 matched every claim to an issuer source.</p>`);

  const diffBlock = !diff ? `<p class="muted">${prev ? `The comparison with ${esc(prevLabel)} waits for the spec.` : "First version: nothing to compare."}</p>`
    : (diff.changed.length || diff.onlyPrev.length || diff.onlyCur.length)
      ? `${diff.changed.length ? `<table><tr><th>Where</th><th>${esc(prevLabel)}</th><th>This version</th></tr>${diff.changed.map((d) => `<tr><td>${esc(d.anchor)}</td><td>${esc(d.before)}</td><td>${esc(d.after)}</td></tr>`).join("")}</table>` : ""}` +
        `<p class="small"><b>Numbers only in ${esc(prevLabel)}:</b> ${esc(diff.onlyPrev.slice(0, 40).join(", ") || "none")}${diff.onlyPrev.length > 40 ? ` … (${diff.onlyPrev.length})` : ""}</p>` +
        `<p class="small"><b>Numbers only in this version:</b> ${esc(diff.onlyCur.slice(0, 40).join(", ") || "none")}${diff.onlyCur.length > 40 ? ` … (${diff.onlyCur.length})` : ""}</p>`
      : `<p>No number differs from ${esc(prevLabel)}.</p>`;

  return `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Verification card · ${esc(brief.company ?? spec.title)}</title>
<style>
body{font:14px/1.45 Inter,system-ui,sans-serif;color:#1d1d1b;background:#faf8f3;margin:0;padding:16px;max-width:980px}
h1{font:600 20px/1.2 Newsreader,Georgia,serif;margin:0 0 4px}h2{font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:#1f3b2d;margin:14px 0 6px;border-top:1px solid #d9d2c3;padding-top:8px}
.chip{display:inline-block;border-radius:10px;padding:1px 8px;margin-right:6px;font-size:12px;font-weight:600}
.ok{background:#dcebdc;color:#1f5130}.bad{background:#f6d9d3;color:#8a2a16}.run{background:#e6e3f3;color:#3b3270}.warn{background:#f5ead0;color:#6b4e0e}
table{border-collapse:collapse;width:100%;font-size:12.5px}td,th{border-bottom:1px solid #e6e0d3;padding:3px 6px;text-align:left;vertical-align:top}
tr.differs td:first-child,tr.stale td:first-child{color:#8a2a16;font-weight:700}tr.not_found td:first-child{color:#6b4e0e;font-weight:700}tr.supported td:first-child{color:#1f5130}
.muted{color:#6c675e}.small{font-size:12.5px}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:8px}
</style></head><body>
<h1>${esc(brief.company ?? "")} — ${esc(spec.title ?? "")}</h1>
<p class="muted">${esc(spec.tier ?? brief.tier)} · as of ${esc(spec.as_of ?? brief.as_of)} · version ${esc(brief.version ?? 1)}${isTemplate ? " · source: template, reviewed by Myke" : ""} · card built ${esc(builtAt.slice(0, 16).replace("T", " "))} UTC</p>
<p>${g1Chip}${g3Chip}</p>
${brief.spec ? "" : `<p class="chip bad">The spec is not stored in bl4_briefs yet, so the fact check and the number comparison wait for it.</p>`}
<h2>Sources by tier</h2>
<div class="grid"><div><b>${byTier.VRF.length} VRF</b> (issuer filings and releases)</div><div><b>${byTier.SRC.length} SRC</b> (named secondary publishers)${byTier.SRC.length ? ": " + esc(byTier.SRC.map((s) => s.id).join(", ")) : ""}</div><div><b>${sources.length}</b> sources in all</div></div>
<h2>Numbers checked by G1</h2>
<p>${nums.vrf} number(s) in elements citing an issuer source were matched to source text by G1; ${nums.src} number(s) sit in elements citing only SRC sources and go to the fact checker. ${g1Blockers.length ? `G1 blockers: ${esc(g1Blockers.map((b) => b.code).join(", "))}.` : isTemplate && !g1 ? "G1 has not been run on the template: its source texts are not in an evidence file." : "No G1 blockers."}</p>
<h2>Fact check (G3-XCHECK) — not supported first</h2>
${g3Block}
<h2>What changed since ${esc(prevLabel)}</h2>
${diffBlock}
</body></html>`;
}

export function cardSql(briefId, html) {
  if (!/^[0-9a-f-]{36}$/.test(briefId ?? "")) throw new Error("brief id is not a uuid");
  if (html.includes("$card$")) throw new Error("card contains the dollar-quote tag");
  return `update public.bl4_briefs set card_html = $card$${html}$card$, card_built_at = now() where id = '${briefId}' returning id, length(card_html) as card_chars;`;
}

function arg(argv, name) {
  const i = argv.indexOf(name);
  return i >= 0 ? argv[i + 1] : undefined;
}
const readJson = (p) => (p ? JSON.parse(readFileSync(p, "utf8")) : null);

function main(argv) {
  const briefPath = arg(argv, "--brief");
  if (!briefPath) {
    console.error("usage: verification-card.mjs --brief b.json [--g1 r.json] [--g3 r.json] [--prev b.json] [--prev-label x] [--out f] [--sql]");
    return 2;
  }
  const brief = readJson(briefPath);
  const html = buildCard({
    brief, g1: readJson(arg(argv, "--g1")), g3: readJson(arg(argv, "--g3")), prev: readJson(arg(argv, "--prev")),
    prevLabel: arg(argv, "--prev-label") ?? "previous version",
  });
  if (argv.includes("--sql")) console.log(cardSql(brief.id, html));
  else if (arg(argv, "--out")) writeFileSync(arg(argv, "--out"), html);
  else console.log(html);
  return 0;
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  try { process.exitCode = main(process.argv.slice(2)); } catch (e) { console.error(String(e.message ?? e)); process.exitCode = 1; }
}
