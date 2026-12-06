#!/usr/bin/env node
// BL4-02 (FDY-570) — G1 validator for a BL4 brief spec.
//
//   node scripts/bl4/validate-spec.mjs <spec.json> <evidence.json>
//
// evidence.json maps source id -> the text of that source ({"S1": "...", ...}; keys starting "_" are
// ignored). Prints {result: 'PASS'|'FAIL', blockers: [{code, message}]} and exits 0 on PASS, 1 on FAIL,
// 2 on bad input. Rules: docs/bl4/g1-rules.md. Schema: docs/bl4/brief-spec.schema.json.
//
// The JSON Schema check uses the small subset validator below (type, enum, required, properties,
// additionalProperties:false, items, min/maxItems, minLength, pattern, format:date, local $ref), so
// G1 needs no new dependency.

import { readFileSync } from "node:fs";
import { dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const HERE = dirname(fileURLToPath(import.meta.url));
export const SCHEMA_PATH = resolve(HERE, "../../docs/bl4/brief-spec.schema.json");

export const CODES = [
  "schema_invalid", "thesis_missing", "take_no_position", "watch_backward", "number_mismatch",
  "cite_missing", "no_primary", "source_unusable", "internal_code_in_body", "figures_short",
  "length_range", "future_dated",
  // Template v2 (FDY-577)
  "punchline_missing", "persona_take_missing", "unit_economics_missing", "estimate_unlabeled",
  "peers_ungrouped", "velocity_unweighted", "profit_pool_missing", "scaffolding_in_body",
  // Myke's G1 rulings, 5 Dec 2026 (BL4-11): Corning is not a comparison in other companies' briefings.
  "comparison_excluded",
];

export const LIMITS = {
  thesis: { min: 30, max: 90 },
  take_position_min: 20,
  watch_forward_min: 3,
  figures_min_standard: 4,
  figure_rows_min: 3,
  words: { standard: { min: 1800, max: 3200 }, profile: { min: 450, max: 800 } },
  punchline: { min: 12, max: 40 },
  persona_implication_min: 25,
  personas: ["hyperscale_procurement", "institutional_investors", "competing_vendors"],
  unit_economics_keys: ["incremental_margin", "capex_to_sales", "incremental_roic"],
  absorption_rows_min: 2,
  // Rulings 5 Dec 2026 (BL4-11)
  peers_others: { min: 3, max: 6 },
  layers_min: 2,
  not_disclosed_keys: ["capex_to_sales", "incremental_roic"],
};

/** Companies that may not be used as a comparison in another company's briefing (Myke, 5 Dec 2026): peers rows
 *  and profit pool rows of any spec whose company_uid differs. The company's own briefing is exempt, and prose
 *  about a real supply relationship (Meta's Corning fiber agreement) is not a comparison and is not checked. */
// A profit pool row is a comparison when it sizes the excluded company's own pool ("Corning Optical Communications,
// quarter revenue"); a row about the subject's agreement with it ("Meta agreement with Corning") is the subject's own
// story and stays (Myke, 5 Dec 2026, 18:51 CT: keep Meta's Corning agreement).
export const EXCLUDED_COMPARISONS = [{ name: "Corning", company_uid: "cmp_d1659d567cb4b8ac", re: /\bCorning\b/i, pool_re: /^\s*Corning\b/i }];

/** Default options. proximity is the P7 second half (values under 100 must sit within 300 characters of a unit or
 *  keyword shared with the claim). It is OFF until Myke rules on a trial; set BL4_G1_PROXIMITY=1 or pass
 *  {proximity: true} to try it. */
export const DEFAULT_OPTIONS = { proximity: process.env.BL4_G1_PROXIMITY === "1", proximity_chars: 300, proximity_max: 100 };

// Template scaffolding that must never reach a published page (FDY-577 critique 8).
export const SCAFFOLDING_RE =
  /\b(IDF placement|estate query|proof of concept|placeholder|stand-?ins? for|lorem ipsum|TODO|TBD)\b|Tiempos|Söhne|\bDRAFT\b/i;

// ------------------------------------------------------------------------------------------ helpers

export function wordCount(s) {
  return String(s ?? "").trim().split(/\s+/).filter(Boolean).length;
}

const ISO_DATE_RE = /\b(\d{4})-(\d{2})-(\d{2})\b/g;
const ISO_MONTH_RE = /\b\d{4}-\d{2}(?:-\d{2})?\b/g;
const MONTHS = "January|February|March|April|May|June|July|August|September|October|November|December";
const MON_ABBR = "Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec";
const LONG_DATE_RE = new RegExp(`\\b(${MONTHS})\\s+(\\d{1,2}),\\s+(\\d{4})\\b`, "g");
const DAY_MONTH_RE = new RegExp(`\\b\\d{1,2}\\s+(${MONTHS})\\s+\\d{4}\\b`, "g");
// P4: day-month dates without a year ("30 September", "October 26", "Sept. 30") are labels, not figures.
// A day is 1-31 and is not the decimal part of another number ("52.95 of November's weight" is a value, not a date).
const DAY = "(?:3[01]|[12]\\d|0?[1-9])";
const DAY_MONTH_NOYEAR_RE = new RegExp(`(?<![\\d.,])\\b${DAY}(?:st|nd|rd|th)?\\s+(?:of\\s+)?(?:${MONTHS}|(?:${MON_ABBR})\\.?)(?![A-Za-z])`, "g");
const MONTH_DAY_NOYEAR_RE = new RegExp(`\\b(?:${MONTHS}|(?:${MON_ABBR})\\.?)\\s+${DAY}(?:st|nd|rd|th)?\\b(?![.,]\\d)`, "g");
// P4: SEC form names are labels.
export const SEC_FORM_RE = /\b(?:10-[KQ]|8-K|S-1|20-F|6-K|424B\d)(?:\/A)?\b/g;
const SUFFIX_SCALE = {
  trillion: 1e12, Trillion: 1e12, tn: 1e12, T: 1e12,
  billion: 1e9, Billion: 1e9, bn: 1e9, B: 1e9,
  million: 1e6, Million: 1e6, mn: 1e6, M: 1e6,
  thousand: 1e3, Thousand: 1e3, k: 1e3, K: 1e3,
};
// A number not glued to letters/digits on either side (so "Q3", "200G", "NVL576", "B34" are labels, not figures),
// with an optional minus sign (P5), an optional currency sign and an optional scale/percent/multiple suffix. A minus
// counts only when it touches the figure ("-$5.2B", "−3%"): a hyphen after a digit, letter, % or bracket is a range or
// label dash ("10-20"), and a spaced dash ("$4.4B - $4.6B") is a range.
// A number may follow an ISO currency code written without a space ("RMB60,973 million"); any other letter
// before a digit makes it a label (S7, Q3, FY27).
const NUM_RE =
  /(?:(?<=(?<![A-Za-z])(?:RMB|CNY|KRW|JPY|EUR|GBP|INR|TWD|CHF|USD))|(?<![A-Za-z0-9_.,]))(?:(?<![%)\]])([-−]))?([$€£¥]\s?)?(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?\s?(%|percent|[Tt]rillion|[Bb]illion|[Mm]illion|[Tt]housand|bn|mn|tn|B|M|K|T|k|x|×)?(?![A-Za-z0-9_])/g;
// P5: a positive amount stands for a negative value only when the text near it says so.
export const NEGATIVE_WORDS_RE = /\b(?:loss|losses|declin(?:e|es|ed|ing)|down|fell|fall(?:s|ing)?|dropp?(?:s|ed)?|decreas(?:e|es|ed|ing)|negative)\b/i;
// P5: "the text says loss, decline or down" is read within the figure's own sentence: up to 160 characters back
// and 60 forward, cut at a sentence end (". ", "; ", "! ", "? " or a line break) so a loss word in a neighbouring
// sentence never makes a positive amount negative. ("a net loss attributable to common stockholders from
// continuing operations of $53.1 million" carries the word 75 characters before the figure.)
const NEG_BEFORE = 160, NEG_AFTER = 60;
const SENTENCE_END_RE = /[.;!?](?=\s)|\n/g;
function negContext(src, start, end) {
  let from = Math.max(0, start - NEG_BEFORE);
  const before = src.slice(from, start);
  let last = -1;
  for (const m of before.matchAll(SENTENCE_END_RE)) last = m.index;
  if (last >= 0) from += last + 1;
  let to = Math.min(src.length, end + NEG_AFTER);
  const after = src.slice(end, to);
  const m = /[.;!?](?=\s)|\n/.exec(after);
  if (m) to = end + m.index;
  return src.slice(from, to);
}
// P7: a scenario assumption ("a 10% fall", "if sales fell 25%") states a hypothesis, not a fact.
const SCENARIO_RES = [
  /\b(?:if|should|were|assuming|assume|suppose|when)\b[^.;:!?]{0,60}?\b(?:fell|fall|falls|drop|drops|dropped|declin(?:e|es|ed)|r[oi]se|rises|grew|grow|grows|slip|slips|slipped|cut|cuts|shr[ai]nk|shrinks|lag|lags|lagged|miss(?:es|ed)?|halve[sd]?)\b(?:\s+by)?\s+(?:about\s+|roughly\s+|some\s+)?[-−]?\d+(?:\.\d+)?\s?(?:%|percent)/gi,
  /\b(?:a|an|another)\s+(?:further\s+)?\d+(?:\.\d+)?\s?(?:%|percent)\s+(?:fall|drop|decline|cut|rise|increase|slowdown|shortfall|miss|reduction|haircut|slip|contraction|downturn)\b/gi,
  // scenario labels in absorption tables: "Sales -20%", "Revenue -10% against the third quarter"
  /\b(?:sales|revenue|revenues|volume|volumes|demand|draws?|utili[sz]ation)\s+[-−+]\s?\d+(?:\.\d+)?\s?(?:%|percent)/gi,
];

const blank = (m) => " ".repeat(m.length);
/** Remove spans that are labels or dates, keeping string length so match indexes still point into the text. */
function maskLabels(text) {
  return String(text ?? "")
    .replace(ISO_MONTH_RE, blank)
    .replace(LONG_DATE_RE, blank)
    .replace(DAY_MONTH_RE, blank)
    .replace(SEC_FORM_RE, blank)
    .replace(DAY_MONTH_NOYEAR_RE, blank)
    .replace(MONTH_DAY_NOYEAR_RE, blank);
}
/** P7: blank scenario assumptions in thesis, punchline and change-view text before number checking. */
export function maskScenarios(text) {
  let s = String(text ?? "");
  for (const re of SCENARIO_RES) s = s.replace(re, blank);
  return s;
}

function canon(v) {
  return String(Number(v.toPrecision(6)));
}

/** Numbers in a text. Each has raw, base (absolute, unscaled), value (absolute, scaled), key (canonical absolute
 *  value; kept for callers that compare keys), sign (-1 for an explicit minus), neg (true when the text near a
 *  positive amount says loss, decline or down, or, with {accounting: true}, the amount sits in a bracket), cands
 *  (the signed values it can stand for), decimals, scale and index. Thousands separators, currency signs and
 *  B/M/bn/mn suffixes are removed (value scaled); percent and "x" are kept as plain values. Bare years 1900-2100,
 *  ISO and written dates, day-month dates without a year and SEC form names are skipped. */
export function extractNumbers(text, { accounting = false } = {}) {
  const out = [];
  const src = String(text ?? "");
  const s = maskLabels(src);
  for (const m of s.matchAll(NUM_RE)) {
    const [raw, minus, cur, int, dec, suf] = m;
    const base = parseFloat(int.replace(/,/g, "") + (dec ?? ""));
    if (!Number.isFinite(base)) continue;
    if (!minus && !cur && !dec && !suf && base >= 1900 && base <= 2100) continue;
    const scale = suf && SUFFIX_SCALE[suf] ? SUFFIX_SCALE[suf] : 1;
    const value = base * scale;
    const start = m.index, end = m.index + raw.length;
    const sign = minus ? -1 : 1;
    // An accounting bracket "(12,715)" in a source table may be a loss or just a cash-flow direction (capex paid),
    // so it reads as either sign; only an explicit minus fixes a source figure as negative.
    const bracket = accounting && !minus && src[start - 1] === "(" && src[end] === ")";
    const ctx = negContext(src, start, end);
    const neg = sign > 0 && (bracket || NEGATIVE_WORDS_RE.test(ctx));
    const cands = sign < 0 ? [-value] : neg ? [value, -value] : [value];
    out.push({
      raw: raw.trim(), base, value, key: canon(value), sign, neg, cands,
      decimals: dec ? dec.length - 1 : 0, scale, suffix: suf ?? "", index: start,
    });
  }
  return out;
}

/** P3: numbers in a source passage governed by "(in millions)" / "(in billions)" also count at that scale. A
 *  marker governs the bare numbers after it until the next marker ("(in thousands)" stops scaling). The same unit
 *  heading written the other usual ways counts too: "(dollars in millions)", "($ in millions)", "(in millions of
 *  U.S. dollars …)", "(Millions of dollars)", "(US$ millions)", "（百万円 | Millions of JPY）". Only a bracketed heading counts, never
 *  running text. */
const UNIT_MARKER_RE =
  /[(（](?:[^()（）\n]{0,40}?\s)?in\s+(millions|billions|thousands)\b|[(（](?:[^()（）\n]{0,20}?[\s|])?\s*(millions|billions|thousands)\s+of\s+[^()（）\n]{1,30}[)）]|[(（](?:[^()（）\n]{0,20}\s)?(?:US\$|NT\$|\$|€|£|¥|RMB|EUR|USD|JPY)\s?(millions?|billions?|thousands?)\s*[)）]|\bin\s+(?:US\$|NT\$|\$|€|£|¥|RMB|EUR|USD|JPY)\s?(millions?|billions?|thousands?)\b/gi;
const unitScale = (m) => {
  const w = String(m[1] ?? m[2] ?? m[3] ?? m[4] ?? "").toLowerCase().replace(/s$/, "");
  return { million: 1e6, billion: 1e9 }[w] ?? 1;
};
export function sourceNumbers(text) {
  const t = String(text ?? "");
  const nums = extractNumbers(t, { accounting: true });
  const markers = [...t.matchAll(UNIT_MARKER_RE)].map((m) => ({ at: m.index, scale: unitScale(m) }));
  if (!markers.length) return nums;
  // Excerpts join separate passages with "[...]" or " … "; a heading never governs a later passage.
  const breaks = [...t.matchAll(/\[(?:\.\.\.|…)\]| … /g)].map((m) => m.index);
  const passage = (at) => breaks.filter((b) => b < at).length;
  const scaled = [];
  for (const n of nums) {
    if (n.suffix) continue; // already scaled, a percent or a multiple
    let gov = null;
    for (const mk of markers) if (mk.at < n.index) gov = mk;
    if (gov && passage(gov.at) !== passage(n.index)) gov = null;
    if (!gov || gov.scale === 1) continue;
    const value = n.base * gov.scale;
    scaled.push({ ...n, value, key: canon(value), scale: gov.scale, cands: n.cands.map((c) => (c < 0 ? -value : value)), scaledBy: "unit_marker" });
  }
  return nums.concat(scaled);
}

/** P6: tolerance is the larger of 1% relative and half the claim's last displayed digit ("2.5%" covers 2.45-2.55). */
export function tolerance(claim, target) {
  return Math.max(0.01 * Math.abs(target), 0.5 * 10 ** -(claim.decimals ?? 0) * (claim.scale ?? 1));
}
/** P5 + P6: a claim matches a source number when a signed value of each agrees within tolerance. */
export function numbersMatch(claim, src) {
  for (const c of claim.cands) {
    for (const v of src.cands) {
      if (Math.sign(c) !== Math.sign(v) && !(c === 0 && v === 0)) continue;
      if (Math.abs(c - v) <= tolerance(claim, v)) return true;
    }
  }
  return false;
}

/** A market share written as "not disclosed" (any case, optional trailing words). */
export const NOT_DISCLOSED_RE = /^not disclosed\b/i;
/** P1: profit pool rows carry shift_effect; cpo_effect is the stored alias. */
export const shiftEffect = (r) => (typeof r?.shift_effect === "string" ? r.shift_effect : typeof r?.cpo_effect === "string" ? r.cpo_effect : "");

function flattenStrings(v, acc = []) {
  if (v == null) return acc;
  if (typeof v === "string" || typeof v === "number") acc.push(String(v));
  else if (Array.isArray(v)) v.forEach((x) => flattenStrings(x, acc));
  else if (typeof v === "object") Object.values(v).forEach((x) => flattenStrings(x, acc));
  return acc;
}

function evidenceText(evidence, id) {
  const t = evidence?.[id];
  return typeof t === "string" ? t : "";
}

// --------------------------------------------------------------------------- JSON Schema (subset)

function typeOf(v) {
  if (v === null) return "null";
  if (Array.isArray(v)) return "array";
  if (Number.isInteger(v)) return "integer";
  return typeof v;
}

export function schemaErrors(schema, value, root = schema, path = "$") {
  const errs = [];
  if (schema.$ref) {
    const ref = schema.$ref.replace(/^#\//, "").split("/").reduce((o, k) => o?.[k], root);
    return ref ? schemaErrors(ref, value, root, path) : [`${path}: unresolved $ref ${schema.$ref}`];
  }
  if (schema.type) {
    const types = [].concat(schema.type);
    const t = typeOf(value);
    const ok = types.some((x) => x === t || (x === "number" && t === "integer"));
    if (!ok) return [`${path}: expected ${types.join("|")}, got ${t}`];
  }
  if (value === null) return errs;
  if (schema.enum && !schema.enum.includes(value)) errs.push(`${path}: ${JSON.stringify(value)} not in enum`);
  if (typeof value === "string") {
    if (schema.minLength != null && value.length < schema.minLength) errs.push(`${path}: shorter than ${schema.minLength}`);
    if (schema.pattern && !new RegExp(schema.pattern).test(value)) errs.push(`${path}: does not match ${schema.pattern}`);
    if (schema.format === "date" && !isIsoDate(value)) errs.push(`${path}: not an ISO date`);
  }
  if (Array.isArray(value)) {
    if (schema.minItems != null && value.length < schema.minItems) errs.push(`${path}: fewer than ${schema.minItems} items`);
    if (schema.maxItems != null && value.length > schema.maxItems) errs.push(`${path}: more than ${schema.maxItems} items`);
    if (schema.items) value.forEach((v, i) => errs.push(...schemaErrors(schema.items, v, root, `${path}[${i}]`)));
  }
  if (typeOf(value) === "object") {
    for (const k of schema.required ?? []) if (!(k in value)) errs.push(`${path}: missing ${k}`);
    const props = schema.properties ?? {};
    for (const [k, v] of Object.entries(value)) {
      if (props[k]) errs.push(...schemaErrors(props[k], v, root, `${path}.${k}`));
      else if (schema.additionalProperties === false) errs.push(`${path}: unexpected property ${k}`);
    }
  }
  return errs;
}

function isIsoDate(s) {
  if (!/^\d{4}-\d{2}-\d{2}$/.test(s)) return false;
  const d = new Date(`${s}T00:00:00Z`);
  return !Number.isNaN(d.getTime()) && d.toISOString().slice(0, 10) === s;
}

// -------------------------------------------------------------------------------------- the rules

const INTERNAL_RE = /cmp_|FDY-C-|\brec[A-Za-z0-9]{14}\b/;
function hasInternalCode(text) {
  const s = String(text ?? "");
  if (/cmp_|FDY-C-/.test(s)) return true;
  // Airtable record ids: "rec" + 14 alphanumerics with at least one capital or digit (so an English
  // word of the same length is not a hit).
  for (const m of s.matchAll(/\brec([A-Za-z0-9]{14})\b/g)) if (/[A-Z0-9]/.test(m[1])) return true;
  return false;
}
export { INTERNAL_RE };

// Lower-case segments only: SEC EDGAR paths are "/Archives/edgar/..." and are primary documents.
const UNUSABLE_PATH_RE = /\/(tag|tags|topic|topics|category|categories|search|archive|author)(\/|$)/;
const UNUSABLE_QUERY_RE = /[?&](s|q|query|search)=/i;
export function sourceUnusableReason(url) {
  const u = String(url ?? "");
  if (/^faraday:evidence-pack\/[0-9a-f-]{36}$/.test(u)) return null; // BL4 evidence pack (internal SRC)
  let parsed;
  try {
    parsed = new URL(u);
  } catch {
    return "not a URL";
  }
  if (!/^https?:$/.test(parsed.protocol)) return `unsupported scheme ${parsed.protocol}`;
  if (/(^|\.)news\.google\.com$/i.test(parsed.hostname)) return "news.google.com redirect";
  if (parsed.pathname === "" || parsed.pathname === "/") return "site home page";
  if (/\/index\.(html?|php)$/i.test(parsed.pathname)) return "index page";
  if (UNUSABLE_PATH_RE.test(parsed.pathname)) return "tag, topic, archive or search page";
  if (UNUSABLE_QUERY_RE.test(parsed.search)) return "search results page";
  return null;
}

function bodyText(spec) {
  const parts = [spec.thesis];
  for (const s of spec.sections ?? []) for (const p of s.paragraphs ?? []) parts.push(p.text);
  parts.push(spec.take?.position, spec.take?.basis);
  for (const p of spec.take?.personas ?? []) parts.push(p.implication);
  parts.push(spec.unit_economics?.verdict);
  for (const c of spec.change_view ?? []) parts.push(c.text);
  return parts.filter(Boolean).join(" ");
}

function evalFormula(f) {
  if (!/^[\d.\s+\-*/()]+$/.test(f)) return null;
  try {
    // Digits and arithmetic operators only (checked above).
    const v = Function(`"use strict"; return (${f});`)();
    return Number.isFinite(v) ? v : null;
  } catch {
    return null;
  }
}

/** Formula check (P6): the formula's result agrees with one of the value's signed readings within tolerance. */
function formulaMatches(got, n) {
  // Formulas work in the units the value is displayed in ("2379 * 0.9" for "$2,141 million"), so compare with the
  // unscaled value; a ratio formula may also be read as a percent.
  const unit = { ...n, scale: 1 };
  return n.cands.some((c) => {
    const v = (c / n.scale);
    return [got, got * 100].some((g) => Math.sign(g) === Math.sign(v) && Math.abs(g - v) <= tolerance(unit, v));
  });
}

/** Validate a spec against its evidence. Returns {result, blockers, stats}. */
export function validateSpec(spec, evidence, { schema = loadSchema(), ...opts } = {}) {
  const options = { ...DEFAULT_OPTIONS, ...opts };
  const blockers = [];
  const add = (code, message) => blockers.push({ code, message });

  // schema_invalid ends the check: every later rule assumes the shape.
  const errs = typeOf(spec) === "object" ? schemaErrors(schema, spec) : ["$: not an object"];
  if (errs.length) {
    add("schema_invalid", errs.slice(0, 10).join("; ") + (errs.length > 10 ? ` (+${errs.length - 10} more)` : ""));
    return { result: "FAIL", blockers, stats: {} };
  }

  const asOf = spec.as_of;
  const sourceIds = new Set(spec.sources.map((s) => s.id));

  // thesis_missing
  const tw = wordCount(spec.thesis);
  if (tw < LIMITS.thesis.min || tw > LIMITS.thesis.max) {
    add("thesis_missing", `thesis is ${tw} words; needs ${LIMITS.thesis.min}–${LIMITS.thesis.max}`);
  }

  // take_no_position
  const pw = wordCount(spec.take.position);
  if (pw < LIMITS.take_position_min || !spec.take.confidence) {
    add("take_no_position", `take.position is ${pw} words (min ${LIMITS.take_position_min})${spec.take.confidence ? "" : ", no confidence"}`);
  }

  // watch_backward
  const forward = spec.watch.filter((w) => w.date && w.date > asOf).length;
  if (forward < LIMITS.watch_forward_min) {
    add("watch_backward", `${forward} watch items dated after ${asOf}; needs ${LIMITS.watch_forward_min}`);
  }

  // cite_missing (required on paragraphs, tiles, figures; every cite anywhere must resolve)
  const needCites = [
    ...spec.tiles.map((t, i) => [`tiles[${i}]`, t.cites]),
    ...spec.sections.flatMap((s, i) => s.paragraphs.map((p, j) => [`sections[${i}].paragraphs[${j}]`, p.cites])),
    ...spec.figures.map((f, i) => [`figures[${i}]`, f.cites]),
  ];
  for (const [where, cites] of needCites) if (!cites.length) add("cite_missing", `${where} has no cites`);
  const allCites = [
    ...needCites,
    ...spec.watch.map((w, i) => [`watch[${i}]`, w.cites]),
    ...spec.derived.flatMap((d, i) => d.inputs.map((x, j) => [`derived[${i}].inputs[${j}]`, [x.source]])),
    ...spec.take.personas.map((p, i) => [`take.personas[${i}]`, p.cites]),
    ...(spec.unit_economics
      ? [
          ["unit_economics", spec.unit_economics.cites],
          ...spec.unit_economics.metrics.map((m, i) => [`unit_economics.metrics[${i}]`, m.cites]),
        ]
      : []),
    ...spec.figures.flatMap((f, i) =>
      f.type !== "peers"
        ? []
        : f.rows.flatMap((r, j) => [
            [`figures[${i}].rows[${j}].revenue_cites`, Array.isArray(r?.revenue_cites) ? r.revenue_cites : []],
            [`figures[${i}].rows[${j}].share_cites`, Array.isArray(r?.share_cites) ? r.share_cites : []],
          ]),
    ),
  ];
  for (const [where, cites] of allCites) {
    for (const c of cites) if (!sourceIds.has(c)) add("cite_missing", `${where} cites ${c}, which is not in sources`);
  }

  // no_primary
  if (!spec.sources.some((s) => s.tier === "VRF")) add("no_primary", "no source has tier VRF");

  // source_unusable
  for (const s of spec.sources) {
    const why = sourceUnusableReason(s.url);
    if (why) add("source_unusable", `${s.id} (${s.url}): ${why}`);
  }

  // number_mismatch — derived first: a derived value counts only if its inputs are in their sources
  // and, when the formula is plain arithmetic, the formula reproduces the value (within the P6 tolerance).
  const srcCache = new Map();
  const numsOf = (id) => {
    if (!srcCache.has(id)) srcCache.set(id, sourceNumbers(evidenceText(evidence, id)));
    return srcCache.get(id);
  };
  const inSource = (n, id) => numsOf(id).some((x) => numbersMatch(n, x));
  const derivedNums = [];
  spec.derived.forEach((d, i) => {
    let ok = true;
    for (const inp of d.inputs) {
      for (const n of extractNumbers(inp.value)) {
        if (!inSource(n, inp.source)) {
          ok = false;
          add("number_mismatch", `derived[${i}] input ${n.raw} is not in ${inp.source}`);
        }
      }
    }
    const vals = extractNumbers(d.value);
    const got = evalFormula(d.formula);
    if (got != null && vals.length === 1 && !formulaMatches(got, vals[0])) {
      ok = false;
      add("number_mismatch", `derived[${i}] formula ${d.formula} = ${canon(got)}, not ${d.value}`);
    }
    if (ok) derivedNums.push(...vals);
  });

  const allIds = spec.sources.map((s) => s.id);
  const STOP = new Set("that this with from have were been their there which about into than they them over also more most such only when what will would could under after before while where these those other between against".split(" "));
  const keywordsNear = (text, n) => {
    const w = String(text).slice(Math.max(0, n.index - 80), n.index + n.raw.length + 80).toLowerCase();
    const set = new Set((w.match(/[a-z]{4,}/g) ?? []).filter((x) => !STOP.has(x)));
    if (/%|percent/.test(n.raw)) set.add("%");
    return set;
  };
  // P7 second half (OFF by default): a value under 100 must sit within N characters of a word or unit the claim
  // shares with the source occurrence.
  const nearShared = (claimText, n, id) => {
    const t = evidenceText(evidence, id);
    const kws = keywordsNear(claimText, n);
    return numsOf(id).some((x) => {
      if (!numbersMatch(n, x)) return false;
      const win = t.slice(Math.max(0, x.index - options.proximity_chars), x.index + options.proximity_chars).toLowerCase();
      for (const k of kws) if (k === "%" ? /%|percent/.test(win) : win.includes(k)) return true;
      return false;
    });
  };
  const checkNumbers = (where, text, cites, { mask = null } = {}) => {
    if (cites && cites.length === 0) return; // already a cite_missing blocker; don't double-report
    const ids = cites ?? allIds;
    const body = mask ? mask(text) : text;
    for (const n of extractNumbers(body)) {
      const sourced = ids.some((id) => inSource(n, id));
      const derived = derivedNums.some((x) => numbersMatch(n, x));
      if (!sourced && !derived) {
        add("number_mismatch", `${where}: ${n.raw} is not in ${cites ? cites.join(",") || "(no cites)" : "any source"} or derived`);
      } else if (options.proximity && !derived && Math.abs(n.value) < options.proximity_max && !ids.some((id) => nearShared(body, n, id))) {
        add("number_mismatch", `${where}: ${n.raw} is in a source but not within ${options.proximity_chars} characters of a word or unit the claim shares (proximity trial)`);
      }
    }
  };
  const company = !spec.profile; // profile specs (BL4-10) keep their own peers contract
  spec.tiles.forEach((t, i) => checkNumbers(`tiles[${i}]`, `${t.value} ${t.label}`, t.cites));
  spec.sections.forEach((s, i) =>
    s.paragraphs.forEach((p, j) => checkNumbers(`sections[${i}].paragraphs[${j}]`, p.text, p.cites)),
  );
  spec.figures.forEach((f, i) =>
    f.rows.forEach((r, j) => {
      if (company && f.type === "peers" && r && typeof r === "object") {
        // New peer rule: revenue is checked against its own cites, market share against its own cites; the rest
        // of the row against the figure's cites.
        const { revenue, market_share, revenue_cites, share_cites, ...rest } = r;
        if (revenue != null) checkNumbers(`figures[${i}].rows[${j}].revenue`, String(revenue), Array.isArray(revenue_cites) && revenue_cites.length ? revenue_cites : f.cites);
        if (market_share != null && !NOT_DISCLOSED_RE.test(String(market_share))) checkNumbers(`figures[${i}].rows[${j}].market_share`, String(market_share), Array.isArray(share_cites) && share_cites.length ? share_cites : f.cites);
        checkNumbers(`figures[${i}].rows[${j}]`, flattenStrings(rest).join(" "), f.cites);
      } else if (f.type === "unit_economics_bridge" && r?.panel === "absorption") {
        // P7: the scenario assumption in an absorption label ("Sales -20%") is exempt, like the thesis's
        const { label, ...rest } = r ?? {};
        checkNumbers(`figures[${i}].rows[${j}]`, `${maskScenarios(String(label ?? ""))} ${flattenStrings(rest).join(" ")}`, f.cites);
      } else checkNumbers(`figures[${i}].rows[${j}]`, flattenStrings(r).join(" "), f.cites);
    }),
  );
  spec.take.personas.forEach((p, i) =>
    checkNumbers(`take.personas[${i}]`, p.implication, p.cites.length ? p.cites : null),
  );
  if (spec.unit_economics) {
    const ue = spec.unit_economics;
    const ueCites = ue.cites.length ? ue.cites : null;
    ue.metrics.forEach((m, i) => {
      const t = m.kind === "not_disclosed" ? m.label : `${m.label} ${m.value}`;
      checkNumbers(`unit_economics.metrics[${i}]`, t, m.cites.length ? m.cites : ueCites);
    });
    // A scenario's name states its assumption ("sales -10%"); only its outputs are checked.
    ue.absorption.forEach((r, i) =>
      checkNumbers(`unit_economics.absorption[${i}]`, `${r.sales} ${r.net_income} ${r.margin}`, ueCites),
    );
    checkNumbers("unit_economics.verdict", ue.verdict, ueCites);
  }
  spec.watch.forEach((w, i) =>
    checkNumbers(`watch[${i}]`, `${w.when} ${w.trigger}`, w.cites.length ? w.cites : null),
  );
  checkNumbers("take", `${spec.take.position} ${spec.take.basis}`, null);
  // P7: thesis, punchline and change-view text are checked against all sources, like the Take; scenario
  // assumptions ("a 10% fall", "if sales fell 25%") are exempt, as absorption scenario names are.
  checkNumbers("thesis", spec.thesis, null, { mask: maskScenarios });
  checkNumbers("punchline", spec.punchline, null, { mask: maskScenarios });
  spec.change_view.forEach((c, i) => checkNumbers(`change_view[${i}]`, `${c.title} ${c.text}`, null, { mask: maskScenarios }));

  // internal_code_in_body
  const bodyParts = [
    ["thesis", spec.thesis],
    ...spec.sections.flatMap((s, i) => [
      [`sections[${i}].heading`, s.heading],
      [`sections[${i}].kicker`, s.kicker],
      ...s.paragraphs.map((p, j) => [`sections[${i}].paragraphs[${j}]`, p.text]),
    ]),
    ["take", `${spec.take.position} ${spec.take.basis}`],
    ...spec.watch.map((w, i) => [`watch[${i}]`, `${w.when} ${w.trigger}`]),
  ];
  for (const [where, t] of bodyParts) if (hasInternalCode(t)) add("internal_code_in_body", `${where} contains an internal code`);

  // figures_short
  if (spec.tier === "standard" && spec.figures.length < LIMITS.figures_min_standard) {
    add("figures_short", `${spec.figures.length} figures; standard tier needs ${LIMITS.figures_min_standard}`);
  }
  if (!spec.figures.some((f) => f.type === "signal_velocity")) add("figures_short", "no signal_velocity figure");
  spec.figures.forEach((f, i) => {
    if (f.rows.length < LIMITS.figure_rows_min) add("figures_short", `figures[${i}] has ${f.rows.length} rows; needs ${LIMITS.figure_rows_min}`);
  });

  // length_range
  const words = wordCount(bodyText(spec));
  const lim = LIMITS.words[spec.tier];
  if (lim && (words < lim.min || words > lim.max)) {
    add("length_range", `body is ${words} words; ${spec.tier} needs ${lim.min}–${lim.max}`);
  }

  // future_dated (everything except watch; as_of itself is the reference). Also exempt (BL4-03): the
  // start/end of an agreements_timeline row, because a contracted term runs into the future by
  // definition (Verizon delivers 2027–2032), and change_log, which records when the spec was written.
  const { watch, as_of, change_log, ...rest } = spec;
  const TERM_RE = /^\$\.figures\[(\d+)\]\.rows\[\d+\]\.(start|end)$/;
  const scan = (v, path) => {
    const term = path.match(TERM_RE);
    if (term && spec.figures[+term[1]]?.type === "agreements_timeline") return;
    if (typeof v === "string") {
      for (const m of v.matchAll(ISO_DATE_RE)) if (isIsoDate(m[0]) && m[0] > asOf) add("future_dated", `${path}: ${m[0]} is after as_of ${asOf}`);
      for (const m of v.matchAll(LONG_DATE_RE)) {
        const d = new Date(`${m[0]} UTC`);
        if (!Number.isNaN(d.getTime()) && d.toISOString().slice(0, 10) > asOf) add("future_dated", `${path}: ${m[0]} is after as_of ${asOf}`);
      }
    } else if (Array.isArray(v)) v.forEach((x, i) => scan(x, `${path}[${i}]`));
    else if (v && typeof v === "object") Object.entries(v).forEach(([k, x]) => scan(x, `${path}.${k}`));
  };
  scan(rest, "$");

  // ---------------------------------------------------------------- Template v2 rules (FDY-577)
  const standard = spec.tier === "standard";
  const rowErrs = (def, row) => schemaErrors(schema.$defs[def], row, schema);

  // punchline_missing
  const punch = String(spec.punchline ?? "").trim();
  const pnw = wordCount(punch);
  if (!punch) add("punchline_missing", "no punchline");
  else if (pnw < LIMITS.punchline.min || pnw > LIMITS.punchline.max) {
    add("punchline_missing", `punchline is ${pnw} words; needs ${LIMITS.punchline.min}–${LIMITS.punchline.max}`);
  } else if (punch.toLowerCase() === String(spec.subtitle ?? "").trim().toLowerCase()) {
    add("punchline_missing", "punchline repeats the subtitle");
  }

  // persona_take_missing (standard)
  if (standard) {
    const ps = spec.take.personas;
    const names = new Set(ps.map((p) => p.persona));
    if (ps.length !== 3 || names.size !== 3 || !LIMITS.personas.every((n) => names.has(n))) {
      add("persona_take_missing", `take.personas has ${ps.length} entries (${[...names].join(", ") || "none"}); needs one each of ${LIMITS.personas.join(", ")}`);
    }
    ps.forEach((p, i) => {
      const n = wordCount(p.implication);
      if (n < LIMITS.persona_implication_min) add("persona_take_missing", `take.personas[${i}] implication is ${n} words (min ${LIMITS.persona_implication_min})`);
    });
  }

  // unit_economics_missing (standard). P2: capex_to_sales and incremental_roic may be "not_disclosed" (with a
  // reason) only when the company files no audited statements; then at least one reported financial metric and a
  // funding or runway line are required.
  const ue = spec.unit_economics;
  if (ue) {
    const nd = ue.metrics.map((m, i) => [m, i]).filter(([m]) => m.kind === "not_disclosed");
    for (const [m, i] of nd) {
      if (!LIMITS.not_disclosed_keys.includes(m.key)) add("unit_economics_missing", `unit_economics.metrics[${i}] (${m.key}) is not_disclosed; only ${LIMITS.not_disclosed_keys.join(" and ")} may be`);
      if (!String(m.reason ?? "").trim()) add("unit_economics_missing", `unit_economics.metrics[${i}] is not_disclosed with no reason`);
    }
    if (nd.length) {
      if (ue.audited_statements !== false) add("unit_economics_missing", "not_disclosed metrics need unit_economics.audited_statements = false (the company files no audited statements)");
      const hasNum = (m) => extractNumbers(m.value).length > 0;
      if (!ue.metrics.some((m) => m.kind === "reported" && hasNum(m))) add("unit_economics_missing", "with not_disclosed metrics, at least one reported financial metric is required");
      if (!ue.metrics.some((m) => m.key === "funding_runway" && m.kind !== "not_disclosed" && hasNum(m))) add("unit_economics_missing", "with not_disclosed metrics, a funding_runway metric (funding or runway, with a number) is required");
    }
  }
  if (standard) {
    if (!ue) add("unit_economics_missing", "unit_economics is null");
    else {
      const keys = new Set(ue.metrics.map((m) => m.key));
      const missing = LIMITS.unit_economics_keys.filter((k) => !keys.has(k));
      if (missing.length) add("unit_economics_missing", `unit_economics.metrics lacks ${missing.join(", ")}`);
      if (ue.absorption.length < LIMITS.absorption_rows_min) {
        add("unit_economics_missing", `unit_economics.absorption has ${ue.absorption.length} rows; needs ${LIMITS.absorption_rows_min}`);
      }
    }
  }

  // estimate_unlabeled (a not_disclosed metric carries a reason instead of a formula)
  if (ue) {
    ue.metrics.forEach((m, i) => {
      if (m.kind !== "reported" && m.kind !== "not_disclosed" && !m.formula.trim()) add("estimate_unlabeled", `unit_economics.metrics[${i}] is ${m.kind} with no formula`);
    });
    ue.absorption.forEach((r, i) => {
      if (r.kind !== "estimate") add("estimate_unlabeled", `unit_economics.absorption[${i}] is ${r.kind}, not estimate`);
    });
  }
  spec.figures.forEach((f, i) => {
    if (f.type !== "profit_pool") return;
    f.rows.forEach((r, j) => {
      if ((r?.kind === "estimate" || r?.kind === "company_estimate") && !/est/i.test(String(r.value ?? ""))) {
        add("estimate_unlabeled", `figures[${i}].rows[${j}] is ${r.kind} but its value "${r.value}" does not say est.`);
      }
    });
  });

  // peers_ungrouped. P1: layer is a free label and a peers figure needs at least 2 distinct layers. New peer rule
  // (company specs): 3 to 6 other companies chosen for fit, plus at most one self row; every row carries revenue
  // and market share, each cited, with the period and the market named ("not disclosed" when no source gives the
  // share). growth is optional; when given it needs growth_basis.
  spec.figures.forEach((f, i) => {
    if (f.type !== "peers") return;
    f.rows.forEach((r, j) => {
      const e = rowErrs("peers_row", r);
      if (e.length) add("peers_ungrouped", `figures[${i}].rows[${j}]: ${e.slice(0, 3).join("; ")}`);
      if (r && r.growth != null && !r.growth_basis) add("peers_ungrouped", `figures[${i}].rows[${j}] has growth but no growth_basis`);
    });
    const layers = new Set(f.rows.map((r) => String(r?.layer ?? "").trim()).filter(Boolean));
    if (layers.size < LIMITS.layers_min) {
      add("peers_ungrouped", `figures[${i}] needs at least ${LIMITS.layers_min} distinct layers; has ${[...layers].join(", ") || "none"}`);
    }
    if (!company) return;
    const selfRows = f.rows.filter((r) => r?.self === true);
    const others = f.rows.filter((r) => r?.self !== true);
    const names = others.map((r) => String(r?.company ?? "").trim().toLowerCase());
    const distinct = new Set(names);
    if (selfRows.length > 1) add("peers_ungrouped", `figures[${i}] has ${selfRows.length} self rows; at most 1`);
    if (distinct.size !== names.length) add("peers_ungrouped", `figures[${i}] lists a company more than once; one row per company`);
    if (distinct.size < LIMITS.peers_others.min || distinct.size > LIMITS.peers_others.max) {
      add("peers_ungrouped", `figures[${i}] lists ${distinct.size} other companies; needs ${LIMITS.peers_others.min}–${LIMITS.peers_others.max}`);
    }
    f.rows.forEach((r, j) => {
      if (!r || typeof r !== "object") return;
      const at = `figures[${i}].rows[${j}] (${r.company ?? "?"})`;
      const need = (k) => typeof r[k] === "string" && r[k].trim();
      if (!need("revenue") || !extractNumbers(r.revenue).length) add("peers_ungrouped", `${at} has no revenue figure`);
      if (!need("revenue_period")) add("peers_ungrouped", `${at} has no revenue_period`);
      if (!Array.isArray(r.revenue_cites) || !r.revenue_cites.length) add("peers_ungrouped", `${at} has no revenue_cites`);
      if (!need("market")) add("peers_ungrouped", `${at} does not name the market`);
      const share = typeof r.market_share === "string" ? r.market_share.trim() : "";
      if (!share) add("peers_ungrouped", `${at} has no market_share (write "not disclosed" when no source gives it)`);
      else if (!NOT_DISCLOSED_RE.test(share)) {
        if (!extractNumbers(share).length) add("peers_ungrouped", `${at} market_share "${share}" is neither a figure nor "not disclosed"`);
        if (!need("share_period")) add("peers_ungrouped", `${at} has a market share but no share_period`);
        if (!Array.isArray(r.share_cites) || !r.share_cites.length) add("peers_ungrouped", `${at} has a market share but no share_cites`);
      }
    });
  });

  // velocity_unweighted
  spec.figures.forEach((f, i) => {
    if (f.type !== "signal_velocity") return;
    if (!String(f.method ?? "").trim()) add("velocity_unweighted", `figures[${i}] has no method describing the weights`);
    f.rows.forEach((r, j) => {
      const e = rowErrs("signal_velocity_row", r);
      if (e.length) add("velocity_unweighted", `figures[${i}].rows[${j}]: ${e.slice(0, 3).join("; ")}`);
    });
  });

  // profit_pool_missing (row shape is checked on every tier; presence only on standard). P1: layer is a free label;
  // cpo_effect is renamed shift_effect (cpo_effect stays valid as an alias); a standard profit pool needs at least
  // 2 distinct layers and one row with a non-empty shift_effect.
  const pools = spec.figures.map((f, i) => [f, i]).filter(([f]) => f.type === "profit_pool");
  for (const [f, i] of pools) {
    f.rows.forEach((r, j) => {
      const e = rowErrs("profit_pool_row", r);
      if (e.length) add("profit_pool_missing", `figures[${i}].rows[${j}]: ${e.slice(0, 3).join("; ")}`);
      if (r && typeof r === "object" && typeof r.shift_effect !== "string" && typeof r.cpo_effect !== "string") {
        add("profit_pool_missing", `figures[${i}].rows[${j}]: missing shift_effect`);
      }
    });
  }
  if (standard) {
    if (!pools.length) add("profit_pool_missing", "no profit_pool figure");
    for (const [f, i] of pools) {
      const layers = new Set(f.rows.map((r) => String(r?.layer ?? "").trim()).filter(Boolean));
      if (layers.size < LIMITS.layers_min) add("profit_pool_missing", `figures[${i}] needs at least ${LIMITS.layers_min} distinct layers; has ${[...layers].join(", ") || "none"}`);
      if (!f.rows.some((r) => String(shiftEffect(r)).trim())) add("profit_pool_missing", `figures[${i}] has no row with a shift_effect`);
    }
  }

  // comparison_excluded (rulings 5 Dec 2026): Corning is not a comparison in another company's briefing.
  for (const ex of EXCLUDED_COMPARISONS) {
    if (spec.company_uid === ex.company_uid) continue;
    spec.figures.forEach((f, i) => {
      if (f.type === "peers") f.rows.forEach((r, j) => { if (ex.re.test(String(r?.company ?? ""))) add("comparison_excluded", `figures[${i}].rows[${j}]: ${ex.name} is not used as a comparison in other briefings`); });
      if (f.type === "profit_pool") f.rows.forEach((r, j) => { if ((ex.pool_re ?? ex.re).test(String(r?.item ?? ""))) add("comparison_excluded", `figures[${i}].rows[${j}]: ${ex.name} is not used as a comparison in other briefings`); });
    });
  }

  // scaffolding_in_body (every string except sources[].url and sources[].title)
  const scanScaffold = (v, path) => {
    if (typeof v === "string") {
      const m = v.match(SCAFFOLDING_RE);
      if (m) add("scaffolding_in_body", `${path}: "${m[0]}"`);
    } else if (Array.isArray(v)) v.forEach((x, i) => scanScaffold(x, `${path}[${i}]`));
    else if (v && typeof v === "object") Object.entries(v).forEach(([k, x]) => scanScaffold(x, `${path}.${k}`));
  };
  const { sources: srcs, ...notSources } = spec;
  scanScaffold(notSources, "$");
  srcs.forEach((s, i) => {
    const { url, title, ...restSrc } = s;
    scanScaffold(restSrc, `$.sources[${i}]`);
  });

  return {
    result: blockers.length ? "FAIL" : "PASS",
    blockers,
    stats: {
      thesis_words: tw, take_position_words: pw, watch_forward: forward, body_words: words, figures: spec.figures.length,
      punchline_words: pnw, personas: spec.take.personas.length,
    },
  };
}

export function loadSchema(path = SCHEMA_PATH) {
  return JSON.parse(readFileSync(path, "utf8"));
}

function main(argv) {
  const [specPath, evidencePath] = argv;
  if (!specPath || !evidencePath) {
    console.error("usage: node scripts/bl4/validate-spec.mjs <spec.json> <evidence.json>");
    return 2;
  }
  let spec, evidence;
  try {
    spec = JSON.parse(readFileSync(specPath, "utf8"));
    evidence = JSON.parse(readFileSync(evidencePath, "utf8"));
  } catch (e) {
    console.error(`cannot read input: ${e.message}`);
    return 2;
  }
  const { result, blockers, stats } = validateSpec(spec, evidence);
  console.log(JSON.stringify({ result, blockers, stats }, null, 2));
  return result === "PASS" ? 0 : 1;
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  process.exitCode = main(process.argv.slice(2));
}
