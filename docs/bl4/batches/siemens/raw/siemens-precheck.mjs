import { readFileSync } from "node:fs";
import { extractNumbers, wordCount, schemaErrors, loadSchema, SCAFFOLDING_RE } from "/home/user/Faraday-Briefing-Library/scripts/bl4/validate-spec.mjs";
const spec = JSON.parse(readFileSync(process.argv[2], "utf8"));
const ev = JSON.parse(readFileSync(process.argv[3], "utf8"));
const keys = (t) => new Set(extractNumbers(t).map((n) => n.key));
const evk = (id) => keys(ev[id] ?? "");
const flat = (v, a = []) => { if (v == null) return a; if (typeof v !== "object") a.push(String(v)); else Object.values(v).forEach((x) => flat(x, a)); return a; };
const probs = [];
// derived
const dk = new Set();
spec.derived.forEach((d, i) => {
  let ok = true;
  for (const inp of d.inputs) for (const n of extractNumbers(inp.value)) if (!evk(inp.source).has(n.key)) { ok = false; probs.push(`derived[${i}] ${d.value} input ${n.raw} not in ${inp.source}`); }
  const vals = extractNumbers(d.value);
  let got = null; if (/^[\d.\s+\-*/()]+$/.test(d.formula)) got = Function(`return (${d.formula})`)();
  const close = (a, b) => Math.abs(a - b) / Math.abs(b) <= 0.01;
  if (got != null && vals.length === 1 && !(close(got, vals[0].base) || close(got * 100, vals[0].base))) { ok = false; probs.push(`derived[${i}] ${d.value} formula=${got}`); }
  if (vals.length !== 1) probs.push(`derived[${i}] ${d.value} has ${vals.length} numbers`);
  if (ok) vals.forEach((n) => dk.add(n.key));
});
const all = new Set(spec.sources.flatMap((s) => [...evk(s.id)]));
const chk = (w, t, c) => { const al = c ? new Set(c.flatMap((x) => [...evk(x)])) : all; for (const n of extractNumbers(t)) if (!al.has(n.key) && !dk.has(n.key)) probs.push(`${w}: ${n.raw} not in ${c ? c.join(",") : "any"}`); };
spec.tiles.forEach((t, i) => chk(`tile${i}`, `${t.value} ${t.label}`, t.cites));
spec.sections.forEach((s, i) => s.paragraphs.forEach((p, j) => chk(`sec${i}.p${j}`, p.text, p.cites)));
spec.figures.forEach((f, i) => f.rows.forEach((r, j) => chk(`fig${i}(${f.type}).r${j}`, flat(r).join(" "), f.cites)));
spec.take.personas.forEach((p, i) => chk(`persona${i}`, p.implication, p.cites));
const ue = spec.unit_economics;
ue.metrics.forEach((m, i) => chk(`ue.m${i}`, `${m.label} ${m.value}`, m.cites.length ? m.cites : ue.cites));
ue.absorption.forEach((r, i) => chk(`ue.a${i}`, `${r.sales} ${r.net_income} ${r.margin}`, ue.cites));
chk("ue.verdict", ue.verdict, ue.cites);
spec.watch.forEach((w, i) => chk(`watch${i}`, `${w.when} ${w.trigger}`, w.cites));
chk("take", `${spec.take.position} ${spec.take.basis}`, null);
// unchecked-by-G1 fields, checked here against all sources + derived
chk("UNCHECKED thesis", spec.thesis, null); chk("UNCHECKED punchline", spec.punchline, null); chk("UNCHECKED title", spec.title, null);
spec.sections.forEach((s, i) => chk(`UNCHECKED sec${i}.kicker/heading`, `${s.kicker} ${s.heading}`, null));
spec.change_view.forEach((c, i) => chk(`UNCHECKED cv${i}`, `${c.title} ${c.text}`, null));
spec.figures.forEach((f, i) => chk(`UNCHECKED fig${i} caption`, `${f.title} ${f.caption} ${f.method ?? ""}`, null));
// cites exist
const ids = new Set(spec.sources.map((s) => s.id));
JSON.stringify(spec).replace(/"(?:cites)":\[([^\]]*)\]/g, (_, a) => { for (const x of a.split(",").map((y) => y.replace(/"/g, "").trim()).filter(Boolean)) if (!ids.has(x)) probs.push(`bad cite ${x}`); });
for (const s of spec.sources) if (!ev[s.id]) probs.push(`no evidence for ${s.id}`);
// words
const body = [spec.thesis, ...spec.sections.flatMap((s) => s.paragraphs.map((p) => p.text)), spec.take.position, spec.take.basis, ...spec.take.personas.map((p) => p.implication), ue.verdict, ...spec.change_view.map((c) => c.text)].join(" ");
console.log("body words", wordCount(body), "thesis", wordCount(spec.thesis), "punch", wordCount(spec.punchline), "position", wordCount(spec.take.position), "personas", spec.take.personas.map((p) => wordCount(p.implication)));
// future dates outside watch
const txt = JSON.stringify({ ...spec, watch: [], change_log: "" });
for (const m of txt.matchAll(/(20\d\d-\d\d-\d\d)|((January|February|March|April|May|June|July|August|September|October|November|December) \d{1,2}, 20\d\d)/g)) { const d = new Date(m[1] ?? m[2]); if (d > new Date(spec.as_of + "T23:59:59Z")) probs.push(`future date ${m[0]}`); }
if (SCAFFOLDING_RE.test(JSON.stringify(spec))) probs.push("scaffolding word");
if (/cmp_|FDY-C-|\brec[A-Za-z0-9]{14}\b/.test(JSON.stringify({ ...spec, company_uid: "" }))) probs.push("internal code somewhere (check body)");
const se = schemaErrors(loadSchema(), spec); if (se.length) probs.push(...se.slice(0, 10).map((e) => "schema " + JSON.stringify(e)));
console.log(probs.length ? probs.join("\n") : "precheck clean");
