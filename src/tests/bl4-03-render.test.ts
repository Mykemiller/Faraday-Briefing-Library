import { describe, expect, it } from "vitest";
import { readFileSync } from "node:fs";
import { resolve } from "node:path";
import { renderBriefing, selectFigures, templateAssets, esc } from "../../scripts/bl4/render.mjs";
import { extractNumbers, validateSpec, schemaErrors, loadSchema } from "../../scripts/bl4/validate-spec.mjs";

const FIX = resolve(__dirname, "fixtures/bl4");
const load = (f: string) => JSON.parse(readFileSync(resolve(FIX, f), "utf8"));
const corning = load("corning.spec.json");
const template = load("corning-template.spec.json");
const evidence = load("corning.evidence.json");
const clone = <T>(x: T): T => JSON.parse(JSON.stringify(x));

/** The page minus the embedded JSON spec, so number checks prove the value is printed, not just carried. */
const visible = (html: string) => html.replace(/<script type="application\/json" id="brief-spec">[\s\S]*?<\/script>/, "");

function specNumbers(spec: Record<string, unknown>): string[] {
  const out: string[] = [];
  const walk = (v: unknown, key = "") => {
    if (key === "company_uid" || key === "change_log" || key === "url") return; // urls live in hrefs
    if (typeof v === "number") out.push(String(v));
    else if (typeof v === "string") for (const n of extractNumbers(v)) out.push(n.raw);
    else if (Array.isArray(v)) v.forEach((x) => walk(x));
    else if (v && typeof v === "object") Object.entries(v).forEach(([k, x]) => walk(x, k));
  };
  walk(spec);
  return [...new Set(out)];
}

describe("BL4-03 renderer — Corning fixture", () => {
  const { html, warnings, figures } = renderBriefing(corning, { tier: "standard" });
  const page = visible(html);

  it("prints every number in the spec", () => {
    const missing = specNumbers(corning).filter((n) => !page.includes(esc(n)));
    expect(missing).toEqual([]);
  });

  it("has five figure containers, one per type, and no warnings", () => {
    expect((page.match(/<figure id="fig-\d+" data-fig-index=/g) ?? []).length).toBe(5);
    expect(figures.sort()).toEqual(["agreements_timeline", "financials", "peers", "signal_velocity", "where_they_play"]);
    expect(warnings).toEqual([]);
  });

  it("has the cover-logo slot, a dashed placeholder naming the company when there is no logo", () => {
    expect(page).toMatch(/<div class="logo-slot" id="cover-logo"[^>]*><span>Corning<\/span><\/div>/);
  });

  it("shows a data-URI logo as an image", () => {
    const s = clone(corning);
    s.logo = { src: "data:image/svg+xml;base64,PHN2Zy8+", alt: "Corning" };
    const out = visible(renderBriefing(s).html);
    expect(out).toContain('<div class="logo-slot filled" id="cover-logo" data-logo-slot="company"><img src="data:image/svg+xml;base64,PHN2Zy8+" alt="Corning"></div>');
  });

  it("loads no external script or image, and no remote asset but the template's Google Fonts", () => {
    expect(html).not.toMatch(/<script[^>]*\ssrc=/i);
    expect(html).not.toMatch(/<img[^>]*\ssrc=["']?https?:/i);
    expect(html).not.toMatch(/url\(\s*["']?https?:/i);
    const links = [...html.matchAll(/<link[^>]*href="([^"]+)"/g)].map((m) => m[1]);
    expect(links.every((u) => /^https:\/\/fonts\.(googleapis|gstatic)\.com/.test(u))).toBe(true);
  });

  it("carries the template's stylesheet, the double rules, the Take callout and tier chips", () => {
    expect(html).toContain(templateAssets().css.slice(0, 200));
    expect(page).toContain('<div class="dbl"></div>');
    expect(page).toContain('<section class="take col">');
    expect(page).toContain('<span class="tier v">VRF</span>');
    expect(page).toContain('<span class="tier">SRC</span>');
    expect(page).toContain("How this briefing was built");
  });

  it("escapes spec text", () => {
    const s = clone(corning);
    s.title = 'Corning <script>alert("x")</script>';
    const out = visible(renderBriefing(s).html);
    expect(out).not.toContain('<script>alert("x")</script>');
    expect(out).toContain("Corning &lt;script&gt;");
    expect(renderBriefing(s).html).toContain("\\u003cscript>alert"); // embedded JSON cannot close its tag
  });
});

describe("BL4-03 renderer — rules", () => {
  it("skips a figure with fewer than 3 rows, with a warning", () => {
    const s = clone(corning);
    s.figures[2].rows = s.figures[2].rows.slice(0, 2);
    const { html, warnings, figures } = renderBriefing(s);
    expect(figures).not.toContain(s.figures[2].type);
    expect(warnings[0]).toMatch(/skipped financials figure .*2 rows/);
    expect((visible(html).match(/data-fig-index=/g) ?? []).length).toBe(4);
  });

  it("profile tier: cover, thesis, tiles, one signal_velocity figure, Take, three watch items, sources", () => {
    const { html, figures } = renderBriefing(corning, { tier: "profile" });
    const page = visible(html);
    expect(figures).toEqual(["signal_velocity"]);
    expect(page).toContain("Company Briefing · Profile");
    expect(page).toContain('<p class="thesis">');
    expect(page).toContain('<section class="tiles"');
    expect(page).toContain("<h2>Faraday's Take</h2>");
    expect((page.match(/<li><span class="when">/g) ?? []).length).toBe(3);
    expect(page).toContain('<table id="sources">');
    expect(page).not.toContain("What would change this view");
    expect(page).not.toContain('<span class="n">01 ·');
  });

  it("profile tier falls back to the first figure when there is no signal_velocity", () => {
    const s = clone(corning);
    s.figures = s.figures.filter((f: { type: string }) => f.type !== "signal_velocity");
    expect(selectFigures(s, "profile").figures.map((x: { f: { type: string } }) => x.f.type)).toEqual([s.figures[0].type]);
  });

  it("places figure k after section k", () => {
    const page = visible(renderBriefing(corning).html);
    const sec2 = page.indexOf('<span class="n">02 ·');
    const fig1 = page.indexOf('data-fig-index="0"');
    const sec1 = page.indexOf('<span class="n">01 ·');
    expect(sec1).toBeLessThan(fig1);
    expect(fig1).toBeLessThan(sec2);
  });
});

describe("BL4-03 renderer — template reproduction fixture", () => {
  it("is schema-valid", () => {
    expect(schemaErrors(loadSchema(), template)).toEqual([]);
  });

  it("renders the approved template's five figures and prints every number", () => {
    const { html, figures, warnings } = renderBriefing(template);
    expect(figures).toEqual(["agreements_timeline", "financials", "where_they_play", "peers", "signal_velocity"]);
    expect(warnings).toEqual([]);
    const page = visible(html);
    expect(specNumbers(template).filter((n) => !page.includes(esc(n)))).toEqual([]);
    expect(page).toContain("Corning Optical: the fiber is spoken for");
    expect(page).toContain("<h4>Where Corning Optical plays</h4>");
  });
});

describe("G1 future_dated exemptions (BL4-03)", () => {
  it("the reshaped Corning fixture still passes G1", () => {
    expect(validateSpec(corning, evidence).blockers).toEqual([]);
  });

  it("a contracted term ending after as_of is not future-dated; the same date in a paragraph is", () => {
    const s = clone(corning);
    const t = s.figures.find((f: { type: string }) => f.type === "agreements_timeline");
    t.rows[3].end = "2032-12-31";
    t.rows[3].start = "2027-01-01";
    s.change_log = "v3, 2026-12-09: written after as_of";
    expect(validateSpec(s, evidence).blockers.filter((b: { code: string }) => b.code === "future_dated")).toEqual([]);
    s.sections[0].paragraphs[0].text += " Deliveries end on 2032-12-31.";
    expect(validateSpec(s, evidence).blockers.map((b: { code: string }) => b.code)).toContain("future_dated");
  });
});
