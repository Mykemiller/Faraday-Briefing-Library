import { describe, expect, it } from "vitest";
import { readFileSync } from "node:fs";
import { resolve } from "node:path";
import { cutProfile, assertSubset, velocitySections, profileWatch } from "../../scripts/bl4/cut-profile.mjs";
import { validateSpec } from "../../scripts/bl4/validate-spec.mjs";
import { buildRecordSql } from "../../scripts/bl4/record-g1.mjs";
import { renderBriefing } from "../../scripts/bl4/render.mjs";

const FIX = resolve(__dirname, "fixtures/bl4");
const load = (f: string) => JSON.parse(readFileSync(resolve(FIX, f), "utf8"));
const standard = load("corning.spec.json");
const evidence = load("corning.evidence.json");
const clone = <T>(x: T): T => JSON.parse(JSON.stringify(x));
type Src = { id: string; tier: string };

describe("BL4-08 cut-profile", () => {
  const profile = cutProfile(standard, { evidence, fromId: "47a5d94f-c730-4a3c-8122-6006c783e0e4" });

  it("keeps thesis, tiles, the signal_velocity figure, the Take and three forward watch items", () => {
    expect(profile.tier).toBe("profile");
    expect(profile.thesis).toBe(standard.thesis);
    expect(profile.tiles).toEqual(standard.tiles);
    expect(profile.take).toEqual(standard.take);
    expect(profile.figures.map((f: { type: string }) => f.type)).toEqual(["signal_velocity"]);
    expect(profile.unit_economics).toBeNull();
    expect(profile.watch).toHaveLength(3);
    expect(profile.watch.every((w: { date: string }) => w.date > standard.as_of)).toBe(true);
    expect(profile.watch).toEqual(profileWatch(standard));
    expect(profile.sections).toEqual(velocitySections(standard).map((k: number) => standard.sections[k]));
    expect(profile.change_log).toContain("cut from the Standard spec (bl4_briefs 47a5d94f-c730-4a3c-8122-6006c783e0e4)");
  });

  it("keeps only cited sources, with their Standard ids, and adds nothing", () => {
    const ids = profile.sources.map((s: Src) => s.id);
    expect(ids.length).toBeLessThan(standard.sources.length);
    for (const s of profile.sources) expect(standard.sources).toContainEqual(s);
    const cited = new Set<string>([
      ...profile.tiles.flatMap((t: { cites: string[] }) => t.cites),
      ...profile.figures[0].cites,
      ...profile.take.personas.flatMap((p: { cites: string[] }) => p.cites),
      ...profile.watch.flatMap((w: { cites: string[] }) => w.cites),
      ...profile.sections.flatMap((x: { paragraphs: { cites: string[] }[] }) => x.paragraphs.flatMap((p) => p.cites)),
      ...profile.derived.flatMap((d: { inputs: { source: string }[] }) => d.inputs.map((i) => i.source)),
    ]);
    for (const c of cited) expect(ids).toContain(c);
    expect(assertSubset(profile, standard)).toBe(true);
  });

  it("passes G1 at profile limits", () => {
    const v = validateSpec(profile, evidence);
    expect(v.result).toBe("PASS");
    expect(v.stats.body_words).toBeGreaterThanOrEqual(450);
    expect(v.stats.body_words).toBeLessThanOrEqual(800);
  });

  it("refuses a profile that carries a value the Standard does not", () => {
    const bad = clone(profile);
    bad.tiles[0].value = "$9.99 billion";
    expect(() => assertSubset(bad, standard)).toThrow(/not in the standard/);
  });

  it("drops persona cards only when asked, says so, and G1 still decides", () => {
    const trimmed = cutProfile(standard, { evidence, dropPersonas: true });
    expect(trimmed.take.personas).toEqual([]);
    expect(trimmed.take.position).toBe(standard.take.position);
    expect(trimmed.change_log).toContain("persona cards trimmed");
    // On this fixture the trim removes the only VRF-cited parts and the body falls under 450 words.
    const v = validateSpec(trimmed, evidence);
    expect(v.result).toBe("FAIL");
    expect(v.blockers.map((b: { code: string }) => b.code)).toEqual(expect.arrayContaining(["length_range"]));
  });

  it("refuses a spec that is not standard tier", () => {
    expect(() => cutProfile(profile)).toThrow(/standard spec/);
  });
});

describe("BL4-08 record-g1 for profiles", () => {
  const profile = cutProfile(standard, { evidence });
  it("matches and creates only a tier 'profile' briefing row", () => {
    const sql = buildRecordSql(profile, validateSpec(profile, evidence));
    expect(sql).toContain("b.company_id = 'cmp_d1659d567cb4b8ac' and b.tier = 'profile'");
    expect(sql).toContain("'planned', 'profile', 'company'");
  });
  it("leaves the standard lookup unchanged", () => {
    const sql = buildRecordSql(standard, validateSpec(standard, evidence));
    expect(sql).not.toContain("b.tier = 'profile'");
    expect(sql).toContain("'planned', 'standard', 'company'");
  });
});

describe("BL4-08 profile print stylesheet", () => {
  it("scopes every two-page print rule to .profile", () => {
    const { html } = renderBriefing(cutProfile(standard, { evidence }), { tier: "profile" });
    const block = html.slice(html.indexOf("/* BL4-08"), html.indexOf("</style>"));
    const rules = block.slice(block.indexOf("@media print{") + 13).split("\n").map((l) => l.trim()).filter((l) => l && l !== "}");
    expect(rules.length).toBeGreaterThan(8);
    for (const r of rules) expect(r.startsWith(".profile ")).toBe(true);
    expect(html).toContain('<body class="profile">');
  });
});
