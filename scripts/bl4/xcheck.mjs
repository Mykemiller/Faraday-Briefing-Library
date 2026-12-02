#!/usr/bin/env node
// BL4-07 (FDY-575) — the G3 fact checker's tooling. The judgement itself is made by a fresh session that
// did not write the spec, following docs/bl4/xcheck-prompt.md. This file does the mechanical parts.
//
//   node scripts/bl4/xcheck.mjs claims <brief.json> [--texts <texts.json>]
//       Lists every claim in the spec that cites ONLY SRC-tier sources (VRF claims were matched to their
//       source text by G1), with the sources it cites. With --texts ({"S4": "<source text>", ...}) each
//       claim also lists its numbers and whether each one appears in the cited text, as a reading aid.
//   node scripts/bl4/xcheck.mjs sources <brief.json>
//       Prints the SRC sources the claims need ({id, url, title, date}), so the session can fetch them
//       (scripts/bl4/fetch-doc.mjs, then the stored artifacts copy when the site is unreachable).
//   node scripts/bl4/xcheck.mjs record <brief.json> <findings.json>
//       Validates the findings and prints ONE SQL statement that writes the G3-XCHECK row to
//       briefing_reviews (reviewer 'bl4-xcheck', bl4_brief_id set) and, when any finding is 'differs' or
//       'stale', returns the company to the daily batch for one regeneration.
//
// <brief.json> is a bl4_briefs row: {id, company_uid, briefing_id, version, spec, ...}.
// <findings.json> is {result?, findings: [{claim, source_id, verdict, note}]}. The result is recomputed
// here: PASS only when every finding is 'supported' (a brief with no SRC-only claims passes with none).

import { readFileSync } from "node:fs";
import { resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { extractNumbers } from "./validate-spec.mjs";

export const G3_GATE = "G3-XCHECK";
export const G3_REVIEWER = "bl4-xcheck";
export const VERDICTS = ["supported", "not_found", "differs", "stale"];
export const REGEN_VERDICTS = new Set(["differs", "stale"]);
export const REGEN_MARK = "BL4-07 xcheck regen";

const sqlLiteral = (v) => (v === null || v === undefined ? "null" : `'${String(v).replace(/'/g, "''")}'`);

function flat(v, acc = []) {
  if (v == null) return acc;
  if (typeof v === "string" || typeof v === "number") acc.push(String(v));
  else if (Array.isArray(v)) v.forEach((x) => flat(x, acc));
  else if (typeof v === "object") for (const [k, x] of Object.entries(v)) if (k !== "cites") flat(x, acc);
  return acc;
}

/** Every element of the spec that carries cites, as {path, text, cites}. Derived inputs carry one source each. */
export function citedElements(spec) {
  const out = [];
  const push = (path, el, text) => out.push({ path, text: text.replace(/\s+/g, " ").trim(), cites: el.cites ?? [] });
  (spec.tiles ?? []).forEach((t, i) => push(`tiles[${i}]`, t, `${t.value} — ${t.label}`));
  (spec.sections ?? []).forEach((s, i) =>
    (s.paragraphs ?? []).forEach((p, j) => push(`sections[${i}].paragraphs[${j}]`, p, p.text ?? "")),
  );
  (spec.figures ?? []).forEach((f, i) => {
    const rows = (f.rows ?? []).map((r) => flat(r).join(" · ")).join(" | ");
    push(`figures[${i}]`, f, [f.type, f.title, f.caption, rows].filter(Boolean).join(" — "));
  });
  (spec.watch ?? []).forEach((w, i) => push(`watch[${i}]`, w, `${w.when ?? w.date}: ${w.trigger}`));
  (spec.take?.personas ?? []).forEach((p, i) => push(`take.personas[${i}]`, p, p.implication ?? ""));
  (spec.unit_economics?.metrics ?? []).forEach((m, i) =>
    push(`unit_economics.metrics[${i}]`, m, `${m.label}: ${m.value}${m.formula ? ` (${m.formula})` : ""}`),
  );
  (spec.change_view ?? []).forEach((c, i) => { if (c.cites) push(`change_view[${i}]`, c, `${c.title ?? ""}: ${c.text ?? ""}`); });
  (spec.derived ?? []).forEach((d, i) =>
    (d.inputs ?? []).forEach((inp, j) =>
      out.push({ path: `derived[${i}].inputs[${j}]`, text: `${inp.value} (input to ${d.value} = ${d.formula ?? ""})`, cites: inp.source ? [inp.source] : [] }),
    ),
  );
  return out;
}

/** Claims whose every cite is an SRC-tier source. */
export function srcOnlyClaims(spec) {
  const tier = Object.fromEntries((spec.sources ?? []).map((s) => [s.id, s.tier]));
  const byId = Object.fromEntries((spec.sources ?? []).map((s) => [s.id, s]));
  return citedElements(spec)
    .filter((e) => e.cites.length > 0 && e.cites.every((c) => tier[c] === "SRC"))
    .map((e, n) => ({
      claim_id: `C${n + 1}`,
      path: e.path,
      text: e.text,
      source_ids: e.cites,
      sources: e.cites.map((c) => ({ id: c, url: byId[c]?.url, title: byId[c]?.title, date: byId[c]?.date })),
    }));
}

/** Reading aid: which numbers in a claim appear in its cited texts. Not a verdict. */
export function numberHits(claim, texts) {
  const pool = new Set(claim.source_ids.flatMap((id) => extractNumbers(texts?.[id] ?? "").map((n) => n.key)));
  return extractNumbers(claim.text).map((n) => ({ n: n.raw, found: pool.has(n.key) }));
}

export function neededSources(spec) {
  const seen = new Map();
  for (const c of srcOnlyClaims(spec)) for (const s of c.sources) seen.set(s.id, s);
  return [...seen.values()];
}

/** Validates findings against the claim list; returns {result, findings, counts}. Throws on bad input. */
export function judge(spec, findingsDoc) {
  const claims = srcOnlyClaims(spec);
  const findings = findingsDoc?.findings ?? [];
  if (!Array.isArray(findings)) throw new Error("findings must be an array");
  const ids = new Set((spec.sources ?? []).map((s) => s.id));
  for (const [i, f] of findings.entries()) {
    if (!f || typeof f.claim !== "string" || !f.claim.trim()) throw new Error(`findings[${i}].claim missing`);
    if (!ids.has(f.source_id)) throw new Error(`findings[${i}].source_id ${f.source_id} is not a source id`);
    if (!VERDICTS.includes(f.verdict)) throw new Error(`findings[${i}].verdict ${f.verdict} is not one of ${VERDICTS.join("|")}`);
  }
  // Every SRC-only claim must be answered for every source it cites (claim matched by claim_id or path).
  const answered = new Set(findings.map((f) => `${f.claim_id ?? f.path ?? ""}|${f.source_id}`));
  const missing = claims.flatMap((c) =>
    c.source_ids.filter((s) => !answered.has(`${c.claim_id}|${s}`) && !answered.has(`${c.path}|${s}`)).map((s) => `${c.claim_id}/${s}`),
  );
  if (missing.length) throw new Error(`unanswered claims: ${missing.slice(0, 10).join(", ")}${missing.length > 10 ? " …" : ""}`);
  const counts = Object.fromEntries(VERDICTS.map((v) => [v, findings.filter((f) => f.verdict === v).length]));
  const result = findings.every((f) => f.verdict === "supported") ? "PASS" : "FAIL";
  return { result, findings, counts, claims: claims.length };
}

export function buildRecordSql(brief, judged, { checkedAt = new Date().toISOString() } = {}) {
  if (!/^[0-9a-f-]{36}$/.test(brief?.id ?? "")) throw new Error("brief.id is not a uuid");
  if (!brief.briefing_id) throw new Error("brief.briefing_id is null: the briefing row must exist before G3 is recorded");
  const open = judged.findings.filter((f) => f.verdict !== "supported");
  const blockers = open.map((f) => ({ code: `xcheck_${f.verdict}`, claim: f.claim, path: f.path ?? null, source_id: f.source_id, verdict: f.verdict, message: f.note ?? "" }));
  const notes = {
    bl4_brief_id: brief.id,
    company_uid: brief.company_uid,
    claims_checked: judged.claims,
    counts: judged.counts,
    checked_at: checkedAt,
    findings: judged.findings.map(({ claim_id, path, claim, source_id, verdict, note, text_from }) => ({ claim_id, path, claim, source_id, verdict, note, text_from })),
  };
  const regen = judged.findings.some((f) => REGEN_VERDICTS.has(f.verdict));
  const ins = `insert into public.briefing_reviews (briefing_id, version, gate, reviewer, result, score, blockers, notes, bl4_brief_id)
values (${sqlLiteral(brief.briefing_id)}, ${Number(brief.version) || 1}, ${sqlLiteral(G3_GATE)}, ${sqlLiteral(G3_REVIEWER)}, ${sqlLiteral(judged.result)}, ${open.length}, ${sqlLiteral(JSON.stringify(blockers))}::jsonb, ${sqlLiteral(JSON.stringify(notes))}, ${sqlLiteral(brief.id)})
returning id, briefing_id, version, gate, result`;
  if (!regen) return `${ins};`;
  // One regeneration only: a company already returned once by the checker is left for a human.
  return `with g3 as (
${ins}
), regen as (
  update public.bl4_company_queue q
     set status = 'queued',
         note = coalesce(q.note, '') || ' | ' || ${sqlLiteral(`${REGEN_MARK} ${checkedAt.slice(0, 10)}: G3 found ${open.filter((f) => REGEN_VERDICTS.has(f.verdict)).length} differs/stale claim(s) in bl4_briefs ${brief.id}; one regeneration`)}
   where q.company_uid = ${sqlLiteral(brief.company_uid)}
     and coalesce(q.note, '') not like ${sqlLiteral(`%${REGEN_MARK}%`)}
     and q.status not in ('queued', 'running')
  returning q.company_uid
)
select g3.*, (select count(*) from regen) as returned_to_batch from g3;`;
}

function arg(argv, name) {
  const i = argv.indexOf(name);
  return i >= 0 ? argv[i + 1] : undefined;
}

function main(argv) {
  const [cmd, briefPath, third] = argv;
  if (!cmd || !briefPath) {
    console.error("usage: xcheck.mjs claims|sources <brief.json> [--texts t.json] | record <brief.json> <findings.json>");
    return 2;
  }
  const brief = JSON.parse(readFileSync(briefPath, "utf8"));
  const spec = brief.spec ?? brief;
  if (cmd === "claims") {
    const textsPath = arg(argv, "--texts");
    const texts = textsPath ? JSON.parse(readFileSync(textsPath, "utf8")) : null;
    const claims = srcOnlyClaims(spec).map((c) => (texts ? { ...c, numbers: numberHits(c, texts) } : c));
    console.log(JSON.stringify({ bl4_brief_id: brief.id ?? null, company_uid: spec.company_uid, as_of: spec.as_of, claims }, null, 2));
    return 0;
  }
  if (cmd === "sources") {
    console.log(JSON.stringify(neededSources(spec), null, 2));
    return 0;
  }
  if (cmd === "record") {
    if (!third) { console.error("record needs <findings.json>"); return 2; }
    const judged = judge(spec, JSON.parse(readFileSync(third, "utf8")));
    console.log(`-- G3-XCHECK ${judged.result} for ${spec.company_uid}: ${judged.claims} SRC-only claims, ${JSON.stringify(judged.counts)}`);
    console.log(buildRecordSql(brief, judged));
    return 0;
  }
  console.error(`unknown command ${cmd}`);
  return 2;
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  try { process.exitCode = main(process.argv.slice(2)); } catch (e) { console.error(String(e.message ?? e)); process.exitCode = 1; }
}
