import { describe, expect, it } from "vitest";
import { readFileSync } from "node:fs";
import { resolve } from "node:path";
import { renderBriefing, selectFigures, templateAssets, esc, layerMedians, poolPartition, figureLabels, scaled, unitLabel, DEFAULT_LABELS, CLIENT_PATH, peersHaveShare } from "../../scripts/bl4/render.mjs";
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

    it("draws peers by layer: cited market share and revenue (5 Dec 2026 contract), else growth with medians", () => {
      const fig = page.match(/<figure[^>]*data-fig-type="peers"[\s\S]*?<\/figure>/)![0];
      expect(fig).toContain("<td>Passive</td>");
      expect(fig).toContain("<td>Active / system</td>");
      expect(fig).toMatch(/<td>JPY<\/td>/);
      if (peersHaveShare(spec.figures.find((f: { type: string }) => f.type === "peers").rows)) {
        expect(fig).toContain('<th class="num">Market share</th>');
        expect(fig).toContain("<th>Revenue period</th>");
        expect(fig).toContain('<td class="num">not disclosed</td>');
        expect(fig).toContain("Corning (subject)");
        expect(fig).toContain("Share not disclosed");
        expect(fig).not.toContain("Layer medians");
      } else {
        expect(fig).toContain("Passive 47.5%");
        expect(fig).toContain("Active / system 79%");
      }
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

/* ---------- FDY-571 follow-up: company-neutral, spec-driven figure labels ---------- */

const unesc = (s: string) => s.replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&amp;/g, "&");

/** Runs figures.client.js against a minimal SVG stub DOM and returns every text it draws, per figure type. */
function runClient(html: string) {
  type Node = { tag: string; attrs: Record<string, string>; children: Node[]; textContent: string; style: Record<string, string>;
    classList: { add: () => void }; setAttribute: (k: string, v: unknown) => void; getAttribute: (k: string) => string | null;
    appendChild: (c: Node) => Node; addEventListener: (ev: string, h: () => void) => void; getTotalLength: () => number; querySelector: (s: string) => Node | null;
    focus?: () => void; getBoundingClientRect: () => { left: number; top: number; width: number }; innerHTML?: string; offsetHeight: number };
  const mk = (tag: string): Node => {
    const n: Node = { tag, attrs: {}, children: [], textContent: "", style: {}, classList: { add: () => {} },
      setAttribute: (k, v) => { n.attrs[k] = String(v); }, getAttribute: (k) => n.attrs[k] ?? null,
      appendChild: (c) => { n.children.push(c); return c; }, addEventListener: (ev, h) => { if (ev === "focus") n.focus = h; }, getTotalLength: () => 100,
      getBoundingClientRect: () => ({ left: 0, top: 0, width: 0 }), offsetHeight: 0,
      querySelector: (sel) => (sel === ".plot" ? n.children[0] ?? null : null) };
    return n;
  };
  const json = html.match(/<script type="application\/json" id="brief-spec">([\s\S]*?)<\/script>/)![1];
  const client = readFileSync(CLIENT_PATH, "utf8");
  const figs: Node[] = [];
  for (const m of html.matchAll(/<figure ([^>]*)>/g)) {
    const node = mk("figure");
    for (const a of m[1].matchAll(/([\w-]+)=(?:"([^"]*)"|'([^']*)')/g)) node.attrs[a[1]] = unesc(a[2] ?? a[3]);
    node.appendChild(mk("div"));
    figs.push(node);
  }
  const warns: string[] = [];
  const tip = mk("div");
  const document = {
    getElementById: (id: string) => (id === "brief-spec" ? { textContent: json } : id === "tip" ? tip : null),
    createElementNS: (_ns: string, t: string) => mk(t),
    documentElement: {},
    querySelectorAll: (sel: string) => (sel.startsWith("figure") ? figs : []),
  };
  new Function("document", "getComputedStyle", "matchMedia", "innerWidth", "window", "console", client)(
    document, () => ({ getPropertyValue: () => "#000" }), () => ({ matches: true }), 1000, {}, { warn: (m: string) => warns.push(m) });
  const texts = (n: Node): string[] => [n.textContent, ...n.children.flatMap(texts)].filter(Boolean);
  const tips = (n: Node): string[] => [...(n.focus ? (n.focus(), [String(tip.innerHTML)]) : []), ...n.children.flatMap(tips)];
  return {
    warns,
    byType: Object.fromEntries(figs.map((f) => [f.attrs["data-fig-type"], texts(f.children[0])])) as Record<string, string[]>,
    tipsByType: Object.fromEntries(figs.map((f) => [f.attrs["data-fig-type"], tips(f.children[0])])) as Record<string, string[]>,
  };
}

const OPTICAL = ["fiber, cable", "transceivers, lasers", "Co-packaged optics", "Customer cash", "draws lag"];
// eslint-disable-next-line @typescript-eslint/no-explicit-any
const stripLabels = (spec: any) => { const s = clone(spec); s.figures.forEach((f: { labels?: unknown }) => delete f.labels); return s; };

describe("FDY-571 figure labels", () => {
  it("the client library hard-codes none of the optical wording", () => {
    const client = readFileSync(CLIENT_PATH, "utf8");
    for (const o of [...OPTICAL, "Fibers per GPU"]) expect(client).not.toContain(o);
  });

  it("a spec with no labels renders the neutral defaults and none of the optical strings it does not itself contain", () => {
    const s = stripLabels(corning);
    const { html } = renderBriefing(s);
    const page = visible(html);
    const specText = JSON.stringify(s);
    for (const o of OPTICAL.filter((x) => !specText.includes(x))) expect(page).not.toContain(o);
    const pool = page.match(/<figure[^>]*data-fig-type="profit_pool"[\s\S]*?<\/figure>/)![0];
    expect(pool).toContain("<th>Architecture shift effect</th>");
    expect(pool).toContain("Architecture shift:");
    expect(pool).not.toContain("Co-packaged optics:");
    expect(pool).not.toContain("Co-packaged optics effect");
    const { warns, byType } = runClient(html);
    expect(warns).toEqual([]);
    expect(byType.peers).toContain("PASSIVE LAYER");
    expect(byType.peers).toContain("ACTIVE / SYSTEM LAYER");
    expect(byType.unit_economics_bridge).toEqual(expect.arrayContaining(["Capital: capex vs funding", "Absorption: margin if demand lags", "Funding"]));
    expect(byType.profit_pool).toContain("Fibers per unit");
    const drawn = Object.values(byType).flat().join(" | ");
    for (const o of OPTICAL.filter((x) => !specText.includes(x))) expect(drawn).not.toContain(o);
    // the label-bearing texts themselves are the defaults
    expect(byType.unit_economics_bridge).not.toContain("Customer cash");
    expect(byType.profit_pool).not.toContain("Fibers per GPU (company estimates)");
  });

  it("defaults are resolved per figure, with <Unit> per unit from the pool's count group", () => {
    const s = stripLabels(template);
    const pool = s.figures.find((f: { type: string }) => f.type === "profit_pool");
    expect(figureLabels(pool)).toEqual({ ...DEFAULT_LABELS, layers: { ...DEFAULT_LABELS.layers }, per_unit_head: "Fibers per unit" });
    expect(figureLabels({ type: "peers", rows: [] }).per_unit_head).toBeNull();
  });

  it("spec labels override the defaults (the Corning fixtures keep the template wording)", () => {
    for (const spec of [corning, template]) {
      const { html } = renderBriefing(spec);
      const pool = visible(html).match(/<figure[^>]*data-fig-type="profit_pool"[\s\S]*?<\/figure>/)![0];
      expect(pool).toContain("<th>Co-packaged optics effect</th>");
      const { warns, byType } = runClient(html);
      expect(warns).toEqual([]);
      expect(byType.peers).toContain("PASSIVE LAYER: FIBER, CABLE, CONNECTIVITY");
      expect(byType.peers).toContain("ACTIVE / SYSTEM LAYER: TRANSCEIVERS, LASERS, OPTICAL SYSTEMS");
      expect(byType.unit_economics_bridge).toEqual(expect.arrayContaining(["Capital: capex vs customer cash", "Absorption: margin if draws lag", "Customer cash"]));
      expect(byType.profit_pool).toContain("Fibers per GPU (company estimates)");
    }
    const s = clone(corning);
    s.figures.find((f: { type: string }) => f.type === "unit_economics_bridge").labels = { funding: "Operating cash flow" };
    const { byType } = runClient(renderBriefing(s).html);
    expect(byType.unit_economics_bridge).toContain("Operating cash flow");
    expect(byType.unit_economics_bridge).toContain("Capital: capex vs funding");
  });

  it("labels are schema-valid; an unknown label key is not", () => {
    expect(schemaErrors(loadSchema(), corning)).toEqual([]);
    const s = clone(corning);
    s.figures[0].labels = { colour: "red" };
    expect(schemaErrors(loadSchema(), s).join(" ")).toMatch(/unexpected property colour/);
  });

  it("prints the not-advice line exactly once, whether or not the basis already ends with it", () => {
    const once = (spec: typeof corning) => {
      const basis = visible(renderBriefing(spec).html).match(/<p class="basis col">([\s\S]*?)<\/p>/)![1];
      return (basis.match(/not investment advice/gi) ?? []).length;
    };
    expect(once(corning)).toBe(1);
    const s = clone(corning);
    s.take.basis += " This is market intelligence, not investment advice.";
    expect(once(s)).toBe(1);
    s.take.basis = s.take.basis.replace("This is market", "this is MARKET");
    expect(once(s)).toBe(1);
  });

  it("the byline adds the publisher only when missing and never adds \"desk\"", () => {
    const byline = (b: string) => { const s = clone(corning); s.byline = b; return visible(renderBriefing(s).html).match(/<p class="byline">([^<]*)<\/p>/)![1]; };
    expect(byline("Gilbert")).toMatch(/^Gilbert · Faraday Intelligence · Evidence cut-off/);
    const own = byline("Faraday Intelligence desk");
    expect(own).toMatch(/^Faraday Intelligence desk · Evidence cut-off/);
    expect((own.match(/Faraday Intelligence/g) ?? []).length).toBe(1);
    expect(byline("Gilbert")).not.toContain("desk");
  });

  it("per-unit values keep their scale: \"~1 million\" plots as 1,000,000 and is labelled as written", () => {
    expect(scaled("~1 million (company est.)")).toBe(1_000_000);
    expect(scaled("2.5k")).toBe(2500);
    expect(scaled("1.2bn")).toBe(1.2e9);
    expect(scaled("about 16 (company est.)")).toBe(16);
    expect(scaled("200G")).toBe(200);
    expect(unitLabel("~1 million (company est.)")).toBe("~1 million");
    const s = clone(template);
    const pool = s.figures.find((f: { type: string }) => f.type === "profit_pool");
    pool.rows[5].value = "~1 million (company est.)";
    pool.rows[6].value = "250,000 (company est.)";
    const { warns, byType } = runClient(renderBriefing(s).html);
    expect(warns).toEqual([]);
    expect(byType.profit_pool).toContain("~1 million");
    expect(byType.profit_pool).toContain("250,000");
    expect(byType.profit_pool).not.toContain("1");
  });
});

describe("FDY-571 financials series labels", () => {
  const figOf = (page: string, t: string) => page.match(new RegExp(`<figure[^>]*data-fig-type="${t}"[\\s\\S]*?<\\/figure>`))![0];

  it("defaults: Net sales / Net income / net income margin in legend, table, tooltips and margin row", () => {
    const s = clone(corning);
    s.figures.forEach((f: { labels?: unknown }) => delete f.labels);
    const { html } = renderBriefing(s);
    const fin = figOf(visible(html), "financials");
    expect(fin).toContain("</i>Net sales</span>");
    expect(fin).toContain("</i>Net income</span>");
    expect(fin).toContain('<th class="num">Net sales</th><th class="num">Net income</th><th class="num">Net income margin</th>');
    const { warns, byType } = runClient(html);
    expect(warns).toEqual([]);
    expect(byType.financials).toEqual(expect.arrayContaining(["net income", "margin"]));
    const { tipsByType } = runClient(html);
    expect(tipsByType.financials.join(" ")).toMatch(/Net sales \$[\d,]+M<br>Net income \$[\d,]+M<br>Net income margin /);
    expect(tipsByType.unit_economics_bridge.join(" ")).toContain("% net income margin");
    expect(tipsByType.unit_economics_bridge.join(" ")).not.toContain("segment net income margin");
    const client = readFileSync(CLIENT_PATH, "utf8");
    expect(client).not.toContain("segment net income margin");
  });

  it("labels.series and labels.margin override the financials and bridge wording", () => {
    const s = clone(corning);
    const fin = s.figures.find((f: { type: string }) => f.type === "financials");
    fin.labels = { series: { net_income: "Google Cloud operating income" }, margin: "operating margin" };
    const br = s.figures.find((f: { type: string }) => f.type === "unit_economics_bridge");
    br.labels = { ...br.labels, series: { net_income: "Segment net income", sales: "Segment sales" } };
    expect(schemaErrors(loadSchema(), s)).toEqual([]);
    const { html } = renderBriefing(s);
    const page = visible(html);
    const f = figOf(page, "financials");
    expect(f).toContain("</i>Google Cloud operating income</span>");
    expect(f).toContain("</i>Net sales</span>");
    expect(f).toContain('<th class="num">Google Cloud operating income</th><th class="num">Operating margin</th>');
    expect(f).not.toMatch(/>Net income</);
    expect(f).not.toContain("Net income margin");
    expect(figOf(page, "unit_economics_bridge")).toContain('<th class="num">Segment sales</th><th class="num">Segment net income</th>');
    const { warns, byType } = runClient(html);
    expect(warns).toEqual([]);
    expect(byType.financials).toEqual(expect.arrayContaining(["operating", "margin"]));
    expect(byType.financials).not.toContain("net income");
    const { tipsByType } = runClient(html);
    const ft = tipsByType.financials.join(" ");
    expect(ft).toMatch(/Google Cloud operating income \$[\d,]+M<br>Operating margin /);
    expect(ft).not.toContain("Net income");
    expect(tipsByType.unit_economics_bridge.join(" ")).toMatch(/Segment net income .* on segment sales /);
  });
});
