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
};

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
const LONG_DATE_RE = new RegExp(`\\b(${MONTHS})\\s+(\\d{1,2}),\\s+(\\d{4})\\b`, "g");
const DAY_MONTH_RE = new RegExp(`\\b\\d{1,2}\\s+(${MONTHS})\\s+\\d{4}\\b`, "g");
const SUFFIX_SCALE = {
  trillion: 1e12, Trillion: 1e12, tn: 1e12, T: 1e12,
  billion: 1e9, Billion: 1e9, bn: 1e9, B: 1e9,
  million: 1e6, Million: 1e6, mn: 1e6, M: 1e6,
  thousand: 1e3, Thousand: 1e3, k: 1e3, K: 1e3,
};
// A number not glued to letters/digits on either side (so "Q3", "200G", "NVL576", "B34" are labels,
// not figures), with an optional currency sign and an optional scale/percent/multiple suffix.
const NUM_RE =
  /(?<![A-Za-z0-9_.,])([$€£]\s?)?(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?\s?(%|percent|[Tt]rillion|[Bb]illion|[Mm]illion|[Tt]housand|bn|mn|tn|B|M|K|T|k|x|×)?(?![A-Za-z0-9_])/g;

function canon(v) {
  return String(Number(v.toPrecision(6)));
}

/** Numbers in a text, normalised: thousands separators, currency signs and B/M/bn/mn suffixes removed
 *  (value scaled), percent and "x" kept as plain values. Bare years 1900–2100 and ISO dates/months are
 *  dates, not figures, and are skipped (dates are governed by future_dated). */
export function extractNumbers(text) {
  const out = [];
  const s = String(text ?? "")
    .replace(ISO_MONTH_RE, " ")
    .replace(LONG_DATE_RE, " ")
    .replace(DAY_MONTH_RE, " ");
  for (const m of s.matchAll(NUM_RE)) {
    const [raw, cur, int, dec, suf] = m;
    const base = parseFloat(int.replace(/,/g, "") + (dec ?? ""));
    if (!Number.isFinite(base)) continue;
    if (!cur && !dec && !suf && base >= 1900 && base <= 2100) continue;
    const scale = suf && SUFFIX_SCALE[suf] ? SUFFIX_SCALE[suf] : 1;
    out.push({ raw: raw.trim(), base, value: base * scale, key: canon(base * scale) });
  }
  return out;
}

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

function close(a, b) {
  if (b === 0) return Math.abs(a) < 1e-9;
  return Math.abs(a - b) / Math.abs(b) <= 0.01;
}

/** Validate a spec against its evidence. Returns {result, blockers, stats}. */
export function validateSpec(spec, evidence, { schema = loadSchema() } = {}) {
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
  // and, when the formula is plain arithmetic, the formula reproduces the value.
  const derivedKeys = new Set();
  spec.derived.forEach((d, i) => {
    let ok = true;
    for (const inp of d.inputs) {
      const have = new Set(extractNumbers(evidenceText(evidence, inp.source)).map((n) => n.key));
      for (const n of extractNumbers(inp.value)) {
        if (!have.has(n.key)) {
          ok = false;
          add("number_mismatch", `derived[${i}] input ${n.raw} is not in ${inp.source}`);
        }
      }
    }
    const vals = extractNumbers(d.value);
    const got = evalFormula(d.formula);
    if (got != null && vals.length === 1 && !(close(got, vals[0].base) || close(got * 100, vals[0].base))) {
      ok = false;
      add("number_mismatch", `derived[${i}] formula ${d.formula} = ${canon(got)}, not ${d.value}`);
    }
    if (ok) vals.forEach((n) => derivedKeys.add(n.key));
  });

  const allSourceKeys = new Set(
    spec.sources.flatMap((s) => extractNumbers(evidenceText(evidence, s.id)).map((n) => n.key)),
  );
  const checkNumbers = (where, text, cites) => {
    if (cites && cites.length === 0) return; // already a cite_missing blocker; don't double-report
    const allowed = cites
      ? new Set(cites.flatMap((c) => extractNumbers(evidenceText(evidence, c)).map((n) => n.key)))
      : allSourceKeys;
    for (const n of extractNumbers(text)) {
      if (!allowed.has(n.key) && !derivedKeys.has(n.key)) {
        add("number_mismatch", `${where}: ${n.raw} is not in ${cites ? cites.join(",") || "(no cites)" : "any source"} or derived`);
      }
    }
  };
  spec.tiles.forEach((t, i) => checkNumbers(`tiles[${i}]`, `${t.value} ${t.label}`, t.cites));
  spec.sections.forEach((s, i) =>
    s.paragraphs.forEach((p, j) => checkNumbers(`sections[${i}].paragraphs[${j}]`, p.text, p.cites)),
  );
  spec.figures.forEach((f, i) =>
    f.rows.forEach((r, j) => checkNumbers(`figures[${i}].rows[${j}]`, flattenStrings(r).join(" "), f.cites)),
  );
  spec.take.personas.forEach((p, i) =>
    checkNumbers(`take.personas[${i}]`, p.implication, p.cites.length ? p.cites : null),
  );
  if (spec.unit_economics) {
    const ue = spec.unit_economics;
    const ueCites = ue.cites.length ? ue.cites : null;
    ue.metrics.forEach((m, i) =>
      checkNumbers(`unit_economics.metrics[${i}]`, `${m.label} ${m.value}`, m.cites.length ? m.cites : ueCites),
    );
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

  // unit_economics_missing (standard)
  const ue = spec.unit_economics;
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

  // estimate_unlabeled
  if (ue) {
    ue.metrics.forEach((m, i) => {
      if (m.kind !== "reported" && !m.formula.trim()) add("estimate_unlabeled", `unit_economics.metrics[${i}] is ${m.kind} with no formula`);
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

  // peers_ungrouped
  spec.figures.forEach((f, i) => {
    if (f.type !== "peers") return;
    f.rows.forEach((r, j) => {
      const e = rowErrs("peers_row", r);
      if (e.length) add("peers_ungrouped", `figures[${i}].rows[${j}]: ${e.slice(0, 3).join("; ")}`);
    });
    const layers = new Set(f.rows.map((r) => r?.layer));
    if (!layers.has("passive") || !layers.has("active_system")) {
      add("peers_ungrouped", `figures[${i}] needs both passive and active_system rows; has ${[...layers].join(", ") || "none"}`);
    }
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

  // profit_pool_missing (row shape is checked on every tier; presence only on standard)
  const pools = spec.figures.map((f, i) => [f, i]).filter(([f]) => f.type === "profit_pool");
  for (const [f, i] of pools) {
    f.rows.forEach((r, j) => {
      const e = rowErrs("profit_pool_row", r);
      if (e.length) add("profit_pool_missing", `figures[${i}].rows[${j}]: ${e.slice(0, 3).join("; ")}`);
    });
  }
  if (standard) {
    if (!pools.length) add("profit_pool_missing", "no profit_pool figure");
    for (const [f, i] of pools) {
      if (!f.rows.some((r) => r?.layer === "passive")) add("profit_pool_missing", `figures[${i}] has no passive row`);
      if (!f.rows.some((r) => String(r?.cpo_effect ?? "").trim())) add("profit_pool_missing", `figures[${i}] has no row with a cpo_effect`);
    }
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
