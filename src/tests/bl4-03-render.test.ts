import { describe, expect, it } from "vitest";
import { readFileSync } from "node:fs";
import { resolve } from "node:path";
import { renderBriefing, selectFigures, templateAssets, esc, layerMedians, poolPartition } from "../../scripts/bl4/render.mjs";
import { extractNumbers, validateSpec, schemaErrors, loadSchema } from "../../scripts/bl4/validate-spec.mjs";

const FIX = resolve(__dirname, "fixtures/bl4");
const load = (f: string) => JSON.parse(readFileSync(resolve(FIX, f), "utf8"));
const corning = load("corning.spec.json");
const template = load("corning-template.spec.json");
const evidence = load("corning.evidence.json");
const clone = <T>(x: T): T => JSON.parse(JSON.stringify(x));

/** The page minus the embedded JSON spec, so number checks prove the value is printed, not just carried. */
const visible = (html: string) => html.replace(/<script type="application\/json" id="brief-spec">[\s\S]*?<\/script>/, "");
/** What a reader sees: no <style>, no <script>, no tags. The template's font stack legitimately names Tiempos/Söhne in CSS. */
const visibleText = (html: string) =>
  html.replace(/<style>[\s\S]*?<\/style>/g, " ").replace(/<script[\s\S]*?<\/script>/g, " ").replace(/<[^>]+>/g, " ").replace(/&amp;/g, "&");

const BANNED = ["IDF placement", "estate query", "proof of concept", "placeholder", "Tiempos", "Söhne", "draft", "How this draft was built"];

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

const FIGURE_TYPES = ["agreements_timeline", "financials", "peers", "profit_pool", "signal_velocity", "unit_economics_bridge", "where_they_play"];

for (const [label, spec] of [["Corning G1 fixture", corning], ["template reproduction fixture", template]] as const) {
  describe(`BL4-03 renderer v2 — ${label}`, () => {
    const { html, warnings, figures } = renderBriefing(spec, { tier: "standard" });
    const page = visible(html);
    const text = visibleText(html);

    it("prints every number in the spec", () => {
      expect(specNumbers(spec).filter((n) => !page.includes(esc(n)))).toEqual([]);
    });

    it("renders all seven figure types with no warnings, each with a data table and a replay button", () => {
      expect([...figures].sort()).toEqual(FIGURE_TYPES);
      expect(warnings).toEqual([]);
      const figs = page.match(/<figure id="fig-\d+"[\s\S]*?<\/figure>/g) ?? [];
      expect(figs.length).toBe(7);
      for (const f of figs) {
        expect(f).toMatch(/<details><summary>View data table<\/summary><div class="tw"><table>/);
        expect(f).toContain('<button class="play" type="button"');
      }
    });

    it("has no banned scaffolding in the visible text", () => {
      for (const b of BANNED) expect(text.toLowerCase()).not.toContain(b.toLowerCase());
    });

    it("draws the punchline on the cover, with the subtitle only as a small deck line", () => {
      const cover = page.slice(page.indexOf('<section class="cover"'), page.indexOf("</section>"));
      expect(cover).toContain('<p class="punch">');
      expect(visibleText(cover)).toContain(spec.punchline.split(". ")[0]);
      expect(cover).toContain(`<p class="csub">${esc(spec.subtitle)}</p>`);
    });

    it("hides the logo container when logo is null, with no text in it", () => {
      expect(page).toContain('<div class="logo-slot" id="cover-logo" hidden></div>');
      expect(html).toContain(".logo-slot[hidden]{display:none}");
    });

    it("renders the unit economics metrics with kind badges and the verdict", () => {
      expect(page).toContain('<table class="ue" id="ueTable">');
      expect(page).toContain('<span class="kind d">Derived</span>');
      expect(page).toContain('<span class="kind e">Estimate</span>');
      for (const m of spec.unit_economics.metrics) expect(page).toContain(esc(m.formula));
      expect(page).toContain('<p class="verdict"><b>');
      // the bridge figure's absorption panel carries the block's scenarios in its data table
      for (const a of spec.unit_economics.absorption) expect(page).toContain(esc(a.scenario));
    });

    it("renders three persona cards in the fixed order, between the position and the basis", () => {
      const ids = [...page.matchAll(/<div class="persona" id="(take-[a-z]+)"/g)].map((m) => m[1]);
      expect(ids).toEqual(["take-procurement", "take-investors", "take-vendors"]);
      const take = page.slice(page.indexOf('<section class="take">'));
      expect(take.indexOf('<p class="col">')).toBeLessThan(take.indexOf('<div class="personas">'));
      expect(take.indexOf('<div class="personas">')).toBeLessThan(take.indexOf('<p class="basis col">'));
    });

    it("groups peers by layer and prints the organic-where-given medians", () => {
      const fig = page.match(/<figure[^>]*data-fig-type="peers"[\s\S]*?<\/figure>/)![0];
      expect(fig).toContain("<td>Passive</td>");
      expect(fig).toContain("<td>Active / system</td>");
      expect(fig).toContain("Passive 47.5%");
      expect(fig).toContain("Active / system 79%");
      expect(fig).toMatch(/<td>JPY<\/td>/);
    });

    it("prints the velocity method weights in the caption, raw counts and other in the table", () => {
      const fig = page.match(/<figure[^>]*data-fig-type="signal_velocity"[\s\S]*?<\/figure>/)![0];
      const cap = fig.match(/<figcaption>([\s\S]*?)<\/figcaption>/)![1];
      expect(cap).toContain("Method:");
      expect(cap).toMatch(/1\.0[\s\S]*0\.6[\s\S]*0\.25/);
      expect(fig).toContain("<th class=\"num\">Raw headlines</th>");
      expect(fig).toContain("<th class=\"num\">Other, weighted</th>");
    });

    it("renders the profit pool's unsized row as a dashed empty cell and shows the CPO effect", () => {
      const fig = page.match(/<figure[^>]*data-fig-type="profit_pool"[\s\S]*?<\/figure>/)![0];
      expect(fig).toMatch(/<div class="cell unsized"><span class="kind u">Not sized<\/span><b>Not sized<\/b>/);
      expect(fig).toContain('<ul class="cpo-key">');
      expect(fig).toContain("Co-packaged optics:");
    });

    it("has a Method block, the sign-off strip without draft language, and no production notes", () => {
      expect(page).toContain("<h3>Method</h3>");
      expect(page).not.toContain("How this briefing was built");
      expect(page).toContain('<div class="signoff"><div>Not yet signed off · not for distribution</div></div>');
      expect(visible(renderBriefing(spec, { draft: false }).html)).not.toContain('class="signoff"');
    });
  });
}

describe("BL4-03 renderer v2 — page", () => {
  const { html } = renderBriefing(corning);
  const page = visible(html);

  it("shows a data-URI logo as an image, not hidden", () => {
    const s = clone(corning);
    s.logo = { src: "data:image/svg+xml;base64,PHN2Zy8+", alt: "Corning" };
    const out = visible(renderBriefing(s).html);
    expect(out).toContain('<div class="logo-slot" id="cover-logo"><img src="data:image/svg+xml;base64,PHN2Zy8+" alt="Corning"></div>');
  });

  it("omits the deck line when the subtitle repeats the punchline", () => {
    const s = clone(corning);
    s.subtitle = s.punchline;
    expect(visible(renderBriefing(s).html)).not.toContain('<p class="csub">');
  });

  it("loads no external script or image, and no remote asset but the template's Google Fonts", () => {
    expect(html).not.toMatch(/<script[^>]*\ssrc=/i);
    expect(html).not.toMatch(/<img[^>]*\ssrc=["']?https?:/i);
    expect(html).not.toMatch(/url\(\s*["']?https?:/i);
    const links = [...html.matchAll(/<link[^>]*href="([^"]+)"/g)].map((m) => m[1]);
    expect(links.every((u) => /^https:\/\/fonts\.(googleapis|gstatic)\.com/.test(u))).toBe(true);
  });

  it("carries the template's stylesheet (with the v2 classes), double rules, Take callout and tier chips", () => {
    const css = templateAssets().css;
    expect(html).toContain(css.slice(0, 200));
    for (const cls of [".cover .punch", ".kind.r", ".ue td", ".verdict", ".personas", ".persona h3"]) expect(css).toContain(cls);
    expect(page).toContain('<div class="dbl"></div>');
    expect(page).toContain('<section class="take">');
    expect(page).toContain('<span class="tier v">VRF</span>');
    expect(page).toContain('<span class="tier">SRC</span>');
  });

  it("keeps reduced-motion handling and print styles", () => {
    expect(html).toContain("prefers-reduced-motion: reduce");
    expect(html).toContain("@media print");
  });

  it("escapes spec text", () => {
    const s = clone(corning);
    s.title = 'Corning <script>alert("x")</script>';
    const out = visible(renderBriefing(s).html);
    expect(out).not.toContain('<script>alert("x")</script>');
    expect(out).toContain("Corning &lt;script&gt;");
    expect(renderBriefing(s).html).toContain("\\u003cscript>alert"); // embedded JSON cannot close its tag
  });

  it("places each figure after the section it belongs to", () => {
    const at = (t: string) => page.indexOf(`data-fig-type="${t}"`);
    const sec = (n: string) => page.indexOf(`<span class="n">${n} ·`);
    expect(sec("01")).toBeLessThan(at("agreements_timeline"));
    expect(at("agreements_timeline")).toBeLessThan(sec("02"));
    expect(at("unit_economics_bridge")).toBeGreaterThan(page.indexOf("Unit economics: is the build earning its cost"));
    expect(at("peers")).toBeGreaterThan(page.indexOf("Competitive field"));
  });

  it("template fixture: sub-headings (empty kicker) render as unnumbered h3s, figures interleaved as in the template", () => {
    const t = visible(renderBriefing(template).html);
    expect(t).toContain("<h3>Where Corning plays</h3>");
    expect(t).toContain("<h4>Where Corning Optical plays</h4>");
    expect(t).toContain('<span class="n">05 · Market dynamics</span>');
    expect(t.indexOf("<h3>Where Corning plays</h3>")).toBeLessThan(t.indexOf('data-fig-type="where_they_play"'));
    expect(t.indexOf('data-fig-type="where_they_play"')).toBeLessThan(t.indexOf("<h3>What Corning does not make</h3>"));
    expect(t.indexOf('data-fig-type="unit_economics_bridge"')).toBeLessThan(t.indexOf("<h3>Fixed-cost absorption"));
    expect(t.indexOf("<h3>Fixed-cost absorption")).toBeLessThan(t.indexOf('<p class="verdict">'));
  });
});

describe("BL4-03 renderer v2 — helpers", () => {
  it("layer medians use the row growth, which is organic where given", () => {
    const peers = corning.figures.find((f: { type: string }) => f.type === "peers");
    expect(layerMedians(peers.rows)).toEqual({ passive: 47.5, active_system: 79 });
  });

  it("profit pool: reported currency rows are the left panel, the largest count group the right, the rest cells", () => {
    const pool = template.figures.find((f: { type: string }) => f.type === "profit_pool");
    expect(poolPartition(pool.rows)).toEqual({ left: [0, 1, 2, 3, 4], right: [5, 6], cells: [7] });
  });
});

describe("BL4-03 renderer v2 — rules", () => {
  it("skips a figure with fewer than 3 rows, with a warning", () => {
    const s = clone(corning);
    const i = s.figures.findIndex((f: { type: string }) => f.type === "financials");
    s.figures[i].rows = s.figures[i].rows.slice(0, 2);
    const { html, warnings, figures } = renderBriefing(s);
    expect(figures).not.toContain("financials");
    expect(warnings[0]).toMatch(/skipped financials figure .*2 rows/);
    expect((visible(html).match(/data-fig-index=/g) ?? []).length).toBe(6);
  });

  it("profile tier: cover with punchline, thesis, tiles, one signal_velocity figure, Take with personas, three watch items, sources", () => {
    const { html, figures } = renderBriefing(corning, { tier: "profile" });
    const page = visible(html);
    expect(figures).toEqual(["signal_velocity"]);
    expect(page).toContain("Company Briefing · Profile");
    expect(page).toContain('<p class="punch">');
    expect(page).toContain('<p class="thesis">');
    expect(page).toContain('<section class="tiles"');
    expect(page).toContain("<h2>Faraday's Take</h2>");
    expect((page.match(/<div class="persona" /g) ?? []).length).toBe(3);
    expect((page.match(/<li><span class="when">/g) ?? []).length).toBe(3);
    expect(page).toContain('<table id="sources">');
    expect(page).not.toContain("What would change this view");
    expect(page).not.toContain('<span class="n">01 ·');
    expect(page).not.toContain('<table class="ue"');
    expect(page).not.toContain("<h3>Method</h3>");
  });

  it("profile tier without personas or unit economics renders no persona cards", () => {
    const s = clone(corning);
    s.tier = "profile"; s.take.personas = []; s.unit_economics = null;
    const page = visible(renderBriefing(s).html);
    expect(page).not.toContain('<div class="personas">');
    expect(page).toContain("<h2>Faraday's Take</h2>");
  });

  it("profile tier falls back to the first figure when there is no signal_velocity", () => {
    const s = clone(corning);
    s.figures = s.figures.filter((f: { type: string }) => f.type !== "signal_velocity");
    expect(selectFigures(s, "profile").figures.map((x: { f: { type: string } }) => x.f.type)).toEqual([s.figures[0].type]);
  });

  it("a standard spec whose sections never name unit economics gets a generated Unit economics section", () => {
    const s = clone(corning);
    s.sections = s.sections.filter((x: { heading: string }) => !/unit economics/i.test(x.heading));
    const page = visible(renderBriefing(s).html);
    expect(page).toMatch(/<span class="n">03 · Unit economics<\/span>Is the build paying for itself\?/);
    expect(page.indexOf("03 · Unit economics")).toBeLessThan(page.indexOf('data-fig-type="unit_economics_bridge"'));
  });
});

describe("BL4-03 fixtures", () => {
  it("the template reproduction fixture is schema-valid", () => {
    expect(schemaErrors(loadSchema(), template)).toEqual([]);
  });

  it("the Corning G1 fixture still passes G1", () => {
    expect(validateSpec(corning, evidence).blockers).toEqual([]);
  });
});

describe("G1 future_dated exemptions (BL4-03)", () => {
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
