#!/usr/bin/env node
// BL4-08 (FDY-576) — cut a Profile-tier spec from a Standard-tier spec.
//
//   node scripts/bl4/cut-profile.mjs <standard.spec.json> [--evidence <evidence.json>] [--from <bl4_briefs id>] [--drop-personas] --out <profile.spec.json>
//
// A Profile is a subset of its Standard spec, so the two cannot disagree. The cut copies, never writes:
//   - the cover fields (title, subtitle, punchline, as_of, byline, logo), the thesis and the four tiles;
//   - the signal_velocity figure (the one figure a Profile renders);
//   - the Take as it stands (position, basis, confidence, personas);
//   - the section the signal_velocity figure follows in the Standard (the schema needs one section; the
//     Profile page does not print sections) and the three change_view items (the schema needs three; the
//     Profile page does not print them);
//   - the first three watch items dated after as_of;
//   - the derived entries whose values the kept parts use, and only the sources those parts cite.
// unit_economics becomes null (allowed on profile). Source ids keep their Standard numbering, so every
// cite traces back to the Standard. With --evidence, a number in the Take that none of the kept sources
// or derived entries carries pulls in the first Standard source whose evidence carries it (G1 checks the
// Take against all sources, so that source is what the Take rests on).
//
// --drop-personas trims the Take to its position, basis and confidence (G1 allows an empty personas list on
// a profile). It is the trim the BL4-08 prompt allows when a Profile runs past two printed pages; the
// change_log says it was applied. Sources are never trimmed.
//
// assertSubset() is the guard: every string in the Profile, except tier and change_log, must occur in the
// Standard spec.

import { readFileSync, writeFileSync } from "node:fs";
import { resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { extractNumbers } from "./validate-spec.mjs";
import { placeFigures } from "./render.mjs";

const keysOf = (text) => new Set(extractNumbers(text).map((n) => n.key));
const flat = (v, acc = []) => {
  if (v == null) return acc;
  if (typeof v === "string" || typeof v === "number") acc.push(String(v));
  else if (Array.isArray(v)) v.forEach((x) => flat(x, acc));
  else if (typeof v === "object") Object.values(v).forEach((x) => flat(x, acc));
  return acc;
};

/** Index of the Standard section the signal_velocity figure follows, plus its continuation sections. */
export function velocitySections(spec) {
  const vi = spec.figures.findIndex((f) => f.type === "signal_velocity");
  if (vi < 0) throw new Error("standard spec has no signal_velocity figure");
  const placed = placeFigures(spec.sections, [{ f: spec.figures[vi], i: vi }]);
  const at = [...placed.keys()][0];
  const out = [at];
  for (let k = at + 1; k < spec.sections.length && (spec.sections[k].kicker ?? "") === ""; k++) out.push(k);
  return out;
}

/** The first three watch items dated after as_of, in spec order (topped up with undated ones if short). */
export function profileWatch(spec, n = 3) {
  const fwd = spec.watch.filter((w) => w.date && w.date > spec.as_of);
  const rest = spec.watch.filter((w) => !fwd.includes(w));
  return [...fwd, ...rest].slice(0, n).sort((a, b) => spec.watch.indexOf(a) - spec.watch.indexOf(b));
}

/**
 * @param {any} standard a standard-tier spec
 * @param {{ evidence?: Record<string, string> | null, fromId?: string | null, today?: string, dropPersonas?: boolean }} [opts]
 */
export function cutProfile(standard, { evidence = null, fromId = null, today = standard.as_of, dropPersonas = false } = {}) {
  if (standard.tier !== "standard") throw new Error(`expected a standard spec, got tier ${standard.tier}`);
  const s = structuredClone(standard);
  if (dropPersonas) s.take = { ...s.take, personas: [] };
  const vel = s.figures.find((f) => f.type === "signal_velocity");
  const sections = velocitySections(s).map((k) => s.sections[k]);
  const watch = profileWatch(s);

  // Text of every kept part that G1 number-checks.
  const kept = [
    ...s.tiles.map((t) => `${t.value} ${t.label}`),
    ...sections.flatMap((x) => x.paragraphs.map((p) => p.text)),
    ...flat(vel.rows),
    ...s.take.personas.map((p) => p.implication),
    ...watch.map((w) => `${w.when} ${w.trigger}`),
    s.take.position, s.take.basis,
  ].join(" ");
  const keptKeys = keysOf(kept);
  const derived = s.derived.filter((d) => extractNumbers(d.value).some((n) => keptKeys.has(n.key)));

  const cited = new Set([
    ...s.tiles.flatMap((t) => t.cites),
    ...vel.cites,
    ...sections.flatMap((x) => x.paragraphs.flatMap((p) => p.cites)),
    ...s.take.personas.flatMap((p) => p.cites),
    ...watch.flatMap((w) => w.cites),
    ...derived.flatMap((d) => d.inputs.map((x) => x.source)),
  ]);

  // The Take is checked against all sources: keep the Standard source that carries each of its numbers.
  if (evidence) {
    const have = new Set([
      ...[...cited].flatMap((id) => [...keysOf(evidence[id] ?? "")]),
      ...derived.flatMap((d) => [...keysOf(d.value)]),
    ]);
    for (const n of extractNumbers(`${s.take.position} ${s.take.basis}`)) {
      if (have.has(n.key)) continue;
      const src = s.sources.find((x) => keysOf(evidence[x.id] ?? "").has(n.key));
      if (src) { cited.add(src.id); keysOf(evidence[src.id]).forEach((k) => have.add(k)); }
    }
  }

  const profile = {
    ...s,
    tier: "profile",
    sections,
    figures: [vel],
    unit_economics: null,
    watch,
    derived,
    sources: s.sources.filter((x) => cited.has(x.id)),
    change_log: `${s.change_log ? `${s.change_log} ` : ""}Profile v1, ${today}: cut from the Standard spec${fromId ? ` (bl4_briefs ${fromId})` : ""} by scripts/bl4/cut-profile.mjs; nothing added${dropPersonas ? "; persona cards trimmed from the Take to fit two printed pages" : ""}.`,
  };
  // Keep the Standard's key order so the two specs diff cleanly.
  return Object.fromEntries(Object.keys(standard).map((k) => [k, profile[k]]));
}

/** Throws if the Profile carries any string that is not in the Standard (tier and change_log excepted). */
export function assertSubset(profile, standard) {
  const pool = new Set(flat(standard));
  const { tier, change_log, ...rest } = profile;
  const extra = flat(rest).filter((x) => !pool.has(x));
  if (extra.length) throw new Error(`profile adds ${extra.length} value(s) not in the standard: ${extra.slice(0, 3).join(" | ")}`);
  return true;
}

function main(argv) {
  const a = {};
  for (let i = 0; i < argv.length; i++) {
    if (argv[i] === "--evidence") a.evidence = argv[++i];
    else if (argv[i] === "--from") a.from = argv[++i];
    else if (argv[i] === "--out") a.out = argv[++i];
    else if (argv[i] === "--drop-personas") a.dropPersonas = true;
    else a.spec = argv[i];
  }
  if (!a.spec || !a.out) {
    console.error("usage: node scripts/bl4/cut-profile.mjs <standard.spec.json> [--evidence <evidence.json>] [--from <bl4_briefs id>] [--drop-personas] --out <profile.spec.json>");
    return 2;
  }
  const standard = JSON.parse(readFileSync(a.spec, "utf8"));
  const evidence = a.evidence ? JSON.parse(readFileSync(a.evidence, "utf8")) : null;
  const profile = cutProfile(standard, { evidence, fromId: a.from ?? null, dropPersonas: !!a.dropPersonas });
  assertSubset(profile, standard);
  writeFileSync(a.out, JSON.stringify(profile, null, 2) + "\n");
  console.log(`profile: ${profile.sources.length}/${standard.sources.length} sources, ${profile.derived.length}/${standard.derived.length} derived, watch ${profile.watch.length}, section "${profile.sections[0].heading}"`);
  return 0;
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  process.exitCode = main(process.argv.slice(2));
}
