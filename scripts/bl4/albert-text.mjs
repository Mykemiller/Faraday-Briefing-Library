#!/usr/bin/env node
// BL4-10 (FDY-581): print the reader-facing text of a BL4 spec for the Albert (Gemini) review.
// Generic over profiles: walks known keys, prints figure rows compactly, omits source URLs and derived.
// Usage: node scripts/bl4/albert-text.mjs <spec.json>   (prints to stdout)
import { readFileSync } from "node:fs";

const spec = JSON.parse(readFileSync(process.argv[2], "utf8"));
const out = [];
const p = (s = "") => out.push(s);
const txt = (v) => (typeof v === "string" ? v : v && typeof v === "object" && "text" in v ? v.text : "");

p(`TITLE: ${spec.title ?? ""}`);
if (spec.subtitle) p(`SUBTITLE: ${spec.subtitle}`);
if (spec.punchline) p(`PUNCHLINE: ${spec.punchline}`);
p(`TIER: ${spec.tier ?? ""} · AS OF: ${spec.as_of ?? ""}`);
p();
p(`THESIS: ${spec.thesis ?? ""}`);
if (Array.isArray(spec.tiles) && spec.tiles.length) {
  p();
  p("KEY FIGURES:");
  for (const t of spec.tiles) p(`- ${t.value} — ${t.label}`);
}
for (const [i, s] of (spec.sections ?? []).entries()) {
  p();
  p(`## ${String(i + 1).padStart(2, "0")} ${s.heading ?? ""}`);
  if (s.kicker) p(`(${s.kicker})`);
  for (const para of s.paragraphs ?? []) p(txt(para));
}
const ue = spec.unit_economics;
if (ue && typeof ue === "object") {
  p();
  p("UNIT ECONOMICS:");
  for (const m of ue.metrics ?? []) p(`- ${m.label ?? m.key}: ${m.value} (${m.kind ?? ""}${m.formula ? `; ${m.formula}` : ""})`);
  for (const a of ue.absorption ?? []) p(`- scenario: ${JSON.stringify(a)}`);
  if (ue.verdict) p(`Verdict: ${ue.verdict}`);
}
p();
p("FIGURES:");
for (const f of spec.figures ?? []) {
  p(`[${f.type}] ${f.title ?? ""}${f.caption ? ` — ${f.caption}` : ""}`);
  if (f.method) p(`  method: ${f.method}`);
  for (const r of (f.rows ?? []).slice(0, 40)) p(`  · ${JSON.stringify(r)}`);
}
const take = spec.take ?? {};
p();
p(`TAKE: ${take.position ?? ""}`);
if (take.basis) p(`Basis: ${take.basis}`);
if (take.confidence) p(`Confidence: ${take.confidence}`);
for (const per of take.personas ?? []) p(`- ${per.persona ?? per.key ?? ""}: ${per.implication ?? per.text ?? ""}`);
if (Array.isArray(spec.change_view)) {
  p();
  p("WHAT WOULD CHANGE THIS VIEW:");
  for (const c of spec.change_view) p(`- ${txt(c) || JSON.stringify(c)}`);
}
p();
p("WATCH:");
for (const w of spec.watch ?? []) p(`- ${w.date ?? ""}${w.estimated ? " (est.)" : ""} ${w.when ?? ""}: ${w.trigger ?? ""}`);
// Profile-specific blocks the generic walk did not print (e.g. momentum calls), minus plumbing keys.
const skip = new Set(["company_uid","title","subtitle","punchline","tier","as_of","byline","thesis","logo","tiles","sections","figures","take","unit_economics","change_view","watch","sources","derived","change_log","cover_mark","profile","subject","jurisdiction_id","briefing_id"]);
for (const [k, v] of Object.entries(spec)) {
  if (skip.has(k) || v == null) continue;
  p();
  p(`${k.toUpperCase()}: ${typeof v === "string" ? v : JSON.stringify(v)}`);
}
p();
p(`SOURCES: ${(spec.sources ?? []).length} cited (${(spec.sources ?? []).filter((s) => s.tier === "VRF").length} primary)`);
process.stdout.write(out.join("\n") + "\n");
