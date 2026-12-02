import { describe, expect, it } from "vitest";
import { readFileSync } from "node:fs";
import { resolve } from "node:path";
import { srcOnlyClaims, citedElements, judge, buildRecordSql, numberHits, neededSources, REGEN_MARK } from "../../scripts/bl4/xcheck.mjs";
import { buildCard, cardSql, numberDiff } from "../../scripts/bl4/verification-card.mjs";

const FIX = resolve(__dirname, "fixtures/bl4");
const load = (f: string) => JSON.parse(readFileSync(resolve(FIX, f), "utf8"));
const template = load("corning-template.spec.json");
const fixture = load("corning.spec.json");
const clone = <T>(x: T): T => JSON.parse(JSON.stringify(x));

const brief = (spec: unknown) => ({
  id: "3a94fe3e-4f85-49c8-9127-f4b9c02fdd9e",
  company_uid: "cmp_d1659d567cb4b8ac",
  company: "Corning",
  briefing_id: "6d282165-bf0a-4a6d-87f1-4d1a9d12dfa8",
  version: 1,
  spec,
});

const allSupported = (spec: Record<string, unknown>) => ({
  findings: srcOnlyClaims(spec).flatMap((c: { claim_id: string; path: string; text: string; source_ids: string[] }) =>
    c.source_ids.map((s) => ({ claim_id: c.claim_id, path: c.path, claim: c.text.slice(0, 80), source_id: s, verdict: "supported", note: "ok" })),
  ),
});

describe("BL4-07 xcheck: which claims the fact checker sees", () => {
  it("takes only claims whose every cite is an SRC source", () => {
    const tier = Object.fromEntries(template.sources.map((s: { id: string; tier: string }) => [s.id, s.tier]));
    const claims = srcOnlyClaims(template);
    expect(claims.length).toBe(6);
    for (const c of claims) expect(c.source_ids.every((s: string) => tier[s] === "SRC")).toBe(true);
    // a paragraph citing S4 (SRC) and S3 (VRF) is G1's, not the checker's
    expect(claims.find((c: { path: string }) => c.path === "sections[0].paragraphs[0]")).toBeUndefined();
  });

  it("covers derived inputs and returns sources with their URLs", () => {
    const s = clone(template);
    s.derived[0].inputs[0].source = "S23";
    expect(srcOnlyClaims(s).some((c: { path: string }) => c.path === "derived[0].inputs[0]")).toBe(true);
    expect(neededSources(template).map((x: { id: string }) => x.id).sort()).toEqual(["S11", "S12", "S13", "S23"]);
    expect(citedElements(template).length).toBeGreaterThan(30);
  });

  it("marks which numbers appear in the cited text (reading aid only)", () => {
    const c = srcOnlyClaims(template).find((x: { path: string }) => x.path === "sections[7].paragraphs[0]");
    const hits = numberHits(c, { S23: "about 16 fibers per GPU ... 160 fibers ... 1.3x to 1.5x by 2028 ... 130,000 accelerators ... 50%" });
    expect(hits.find((h: { n: string }) => h.n === "160")?.found).toBe(true);
  });
});

describe("BL4-07 xcheck: verdict and SQL", () => {
  it("PASS only when every finding is supported; a briefing with no SRC-only claims passes", () => {
    expect(judge(template, allSupported(template)).result).toBe("PASS");
    const noSrc = clone(template);
    noSrc.sources.forEach((s: { tier: string }) => (s.tier = "VRF"));
    expect(judge(noSrc, { findings: [] })).toMatchObject({ result: "PASS", claims: 0 });
    const f = allSupported(template);
    f.findings[0].verdict = "not_found";
    expect(judge(template, f).result).toBe("FAIL");
  });

  it("refuses findings that skip a claim/source pair, a bad verdict or an unknown source", () => {
    const f = allSupported(template);
    expect(() => judge(template, { findings: f.findings.slice(1) })).toThrow(/unanswered/);
    expect(() => judge(template, { findings: [{ ...f.findings[0], verdict: "maybe" }, ...f.findings.slice(1)] })).toThrow(/verdict/);
    expect(() => judge(template, { findings: [{ ...f.findings[0], source_id: "S99" }, ...f.findings.slice(1)] })).toThrow(/source id/);
  });

  it("writes G3-XCHECK / bl4-xcheck with bl4_brief_id; differs or stale returns the company once", () => {
    const pass = buildRecordSql(brief(template), judge(template, allSupported(template)));
    expect(pass).toContain("'G3-XCHECK', 'bl4-xcheck', 'PASS'");
    expect(pass).toContain("'3a94fe3e-4f85-49c8-9127-f4b9c02fdd9e')");
    expect(pass).not.toContain("bl4_company_queue");
    const f = allSupported(template);
    f.findings[0].verdict = "differs";
    const fail = buildRecordSql(brief(template), judge(template, f));
    expect(fail).toContain("'FAIL'");
    expect(fail).toContain("update public.bl4_company_queue");
    expect(fail).toContain(`not like '%${REGEN_MARK}%'`);
    const nf = allSupported(template);
    nf.findings[0].verdict = "not_found";
    expect(buildRecordSql(brief(template), judge(template, nf))).not.toContain("bl4_company_queue");
    expect(() => buildRecordSql({ ...brief(template), briefing_id: null }, judge(template, allSupported(template)))).toThrow(/briefing row/);
  });
});

describe("BL4-07 verification card", () => {
  it("says the fact check is running until G3 lands, then lists open findings first", () => {
    const running = buildCard({ brief: brief(template), g1: { result: "PASS", blockers: [] } });
    expect(running).toContain("Fact check running");
    const f = allSupported(template);
    f.findings[f.findings.length - 1].verdict = "differs";
    f.findings[f.findings.length - 1].note = "source says 12";
    const card = buildCard({ brief: brief({ ...template, source: "template, reviewed by Myke" }), g3: { result: "FAIL", notes: JSON.stringify({ findings: f.findings, claims_checked: 6 }) } });
    expect(card.indexOf('class="differs"')).toBeLessThan(card.indexOf('class="supported"'));
    expect(card).toContain("G1 not run · template reviewed by Myke");
    expect(card).not.toMatch(/cmp_[0-9a-f]{16}/);
  });

  it("lists every number that differs from the previous version, ignoring unit spelling", () => {
    const next = clone(template);
    next.tiles[1].value = "23.1%";
    next.figures.find((x: { type: string }) => x.type === "financials").rows[6].net_income = 540;
    const d = numberDiff(template, next);
    expect(d.changed.map((c: { anchor: string }) => c.anchor)).toEqual(
      expect.arrayContaining([expect.stringMatching(/^Tile 2/), "Financials Q3 2026"]),
    );
    // the fixture prints $1,355 million where the template stores 1355: not a difference
    expect(numberDiff(template, fixture).changed.find((c: { anchor: string }) => c.anchor === "Financials Q1 2025")).toBeUndefined();
    const card = buildCard({ brief: brief(next), prev: { spec: template }, prevLabel: "the template" });
    expect(card).toContain("What changed since the template");
    expect(card).toContain("23.1%");
  });

  it("stores the card through a dollar-quoted UPDATE", () => {
    const html = buildCard({ brief: brief(template) });
    expect(cardSql("3a94fe3e-4f85-49c8-9127-f4b9c02fdd9e", html)).toMatch(/^update public\.bl4_briefs set card_html = \$card\$<!doctype html>/);
    expect(() => cardSql("nope", html)).toThrow();
  });
});
