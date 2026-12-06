// BL4-11 — Myke's G1 rulings of 5 Dec 2026 (Notion "Briefing Library V2.0 Regeneration Status Log", ANSWERED
// 18:48 CT): "Yes on All but P9. Drop Corning from all other briefings. Comparatives can be 3-6 other companies
// depending on fit. Use Revenue and Market share as the metrics for comparison."
// Each block below failed on the validator as it stood before the rulings and passes after.
import { describe, expect, it } from "vitest";
import { readFileSync } from "node:fs";
import { resolve } from "node:path";
import { validateSpec, extractNumbers, maskScenarios } from "../../scripts/bl4/validate-spec.mjs";
import { buildRecordSql } from "../../scripts/bl4/record-g1.mjs";
import { weightedVelocity, VELOCITY_WEIGHTS } from "../../scripts/bl4/velocity.mjs";
import { renderBriefing } from "../../scripts/bl4/render.mjs";

const FIX = resolve(__dirname, "fixtures/bl4");
const base = JSON.parse(readFileSync(resolve(FIX, "corning.spec.json"), "utf8"));
const evidence = JSON.parse(readFileSync(resolve(FIX, "corning.evidence.json"), "utf8"));
const schema = JSON.parse(readFileSync(resolve(__dirname, "../../docs/bl4/brief-spec.schema.json"), "utf8"));
const renderMd = readFileSync(resolve(__dirname, "../../docs/bl4/render.md"), "utf8");
const agentBrief = readFileSync(resolve(__dirname, "../../docs/bl4/batches/agent-brief.md"), "utf8");

/* eslint-disable @typescript-eslint/no-explicit-any */
type Spec = any;
const clone = (): Spec => JSON.parse(JSON.stringify(base));
const ev = (): Record<string, string> => JSON.parse(JSON.stringify(evidence));
const figure = (s: Spec, type: string): any => s.figures.find((f: { type: string }) => f.type === type)!;
const codes = (spec: unknown, e: unknown = evidence, opts: Record<string, unknown> = {}) =>
  [...new Set(validateSpec(spec, e, opts).blockers.map((b: { code: string }) => b.code))];
const blockers = (spec: unknown, e: unknown = evidence) => validateSpec(spec, e).blockers as { code: string; message: string }[];
const META_UID = "cmp_e9a23cbc45515895";

describe("P1 free layer labels", () => {
  it("peers layers are free labels; at least 2 distinct layers", () => {
    const s = clone();
    const rows = figure(s, "peers").rows;
    rows.forEach((r: any) => (r.layer = r.layer === "passive" ? "Fiber and cable" : "Optical modules"));
    expect(codes(s)).toEqual([]);
    rows.forEach((r: any) => (r.layer = "Fiber and cable"));
    expect(codes(s)).toEqual(["peers_ungrouped"]);
  });
  it("cpo_effect is renamed shift_effect, the old name stays an alias; 2 layers, no passive row needed", () => {
    const s = clone();
    const pool = figure(s, "profit_pool");
    pool.rows.forEach((r: any) => {
      r.shift_effect = r.cpo_effect;
      delete r.cpo_effect;
      r.layer = r.layer === "compute" ? "Accelerators" : "Optical supply";
    });
    expect(codes(s)).toEqual([]);
    pool.rows.forEach((r: any) => (r.layer = "Optical supply"));
    expect(codes(s)).toEqual(["profit_pool_missing"]);
  });
  it("a profit pool row with neither shift_effect nor cpo_effect fails", () => {
    const s = clone();
    delete figure(s, "profit_pool").rows[1].cpo_effect;
    expect(codes(s)).toEqual(["profit_pool_missing"]);
  });
  it("a peers row may carry self: true", () => {
    const s = clone();
    expect(figure(s, "peers").rows[0].self).toBe(true);
    expect(codes(s)).toEqual([]);
  });
});

describe("P2 private companies", () => {
  const privateSpec = () => {
    const s = clone();
    const ue = s.unit_economics;
    ue.audited_statements = false;
    for (const m of ue.metrics) {
      if (m.key === "capex_to_sales" || m.key === "incremental_roic") {
        m.kind = "not_disclosed";
        m.value = "Not disclosed";
        m.formula = "";
        m.reason = "The company files no audited statements; capital spending and invested capital are not public.";
      }
    }
    ue.metrics.push({ key: "funding_runway", label: "Optical Communications quarter sales", value: "$2.38 billion", kind: "reported", formula: "", cites: ["S2"] });
    return s;
  };
  it("capex_to_sales and incremental_roic may be not_disclosed with a reason and a funding line", () => {
    expect(codes(privateSpec())).toEqual([]);
  });
  it("needs audited_statements = false, a reason, and a funding or runway line", () => {
    const a = privateSpec();
    delete a.unit_economics.audited_statements;
    expect(codes(a)).toEqual(["unit_economics_missing"]);
    const b = privateSpec();
    b.unit_economics.metrics.find((m: any) => m.kind === "not_disclosed").reason = "";
    expect(codes(b)).toEqual(["unit_economics_missing"]);
    const c = privateSpec();
    c.unit_economics.metrics = c.unit_economics.metrics.filter((m: any) => m.key !== "funding_runway");
    expect(codes(c)).toEqual(["unit_economics_missing"]);
  });
  it("only capex_to_sales and incremental_roic may be not_disclosed", () => {
    const s = privateSpec();
    const m = s.unit_economics.metrics.find((x: any) => x.key === "incremental_margin");
    Object.assign(m, { kind: "not_disclosed", value: "Not disclosed", formula: "", reason: "Private." });
    expect(codes(s)).toEqual(["unit_economics_missing"]);
  });
});

describe("P3 scaled units", () => {
  it("a passage under '(in millions)' matches the scaled figure", () => {
    const s = clone();
    const e = ev();
    e.S10 += "\nSegment results (in millions)\nWidget sales 4,321";
    s.sections[1].paragraphs[0].cites = [...s.sections[1].paragraphs[0].cites, "S10"];
    s.sections[1].paragraphs[0].text += " Widget sales were $4.321 billion.";
    expect(codes(s, e)).toEqual([]);
  });
  it.each(["(dollars in millions)", "($ in millions)", "(Millions of dollars)", "(US$ millions)", "(in millions of U.S. dollars, except share data)", "（百万円 | Millions of JPY）"])(
    "the unit heading %s scales the same way",
    (heading) => {
      const s = clone();
      const e = ev();
      e.S10 += `\nSegment results ${heading}\nWidget sales 4,321`;
      s.sections[1].paragraphs[0].cites = [...s.sections[1].paragraphs[0].cites, "S10"];
      s.sections[1].paragraphs[0].text += " Widget sales were $4.321 billion.";
      expect(codes(s, e)).toEqual([]);
    },
  );
  it("running text that says 'in millions' is not a unit heading", () => {
    const s = clone();
    const e = ev();
    e.S10 += "\nWe sold widgets in millions of homes. Widget sales 4,321";
    s.sections[1].paragraphs[0].cites = [...s.sections[1].paragraphs[0].cites, "S10"];
    s.sections[1].paragraphs[0].text += " Widget sales were $4.321 billion.";
    expect(codes(s, e)).toEqual(["number_mismatch"]);
  });
  it("the same bare number without a unit marker does not scale", () => {
    const s = clone();
    const e = ev();
    e.S10 += "\nWidget count 4,321";
    s.sections[1].paragraphs[0].cites = [...s.sections[1].paragraphs[0].cites, "S10"];
    s.sections[1].paragraphs[0].text += " Widget sales were $4.321 billion.";
    expect(codes(s, e)).toEqual(["number_mismatch"]);
  });
});

describe("P4 labels", () => {
  it("a decimal before a month is a value, not a day ('52.95 of November's weight')", () => {
    expect(extractNumbers("accounted for 52.95 of November's weight").map((n) => n.value)).toEqual([52.95]);
    expect(extractNumbers("by November 4, then 95 of 120").map((n) => n.value)).toEqual([95, 120]);
  });
  it("SEC form names and day-month dates without a year are labels", () => {
    expect(extractNumbers("The 10-K, the 10-Q, an 8-K, an S-1, a 20-F, a 6-K and a 424B4")).toEqual([]);
    expect(extractNumbers("filed 30 September and on October 26 and Sept. 4")).toEqual([]);
    const s = clone();
    s.sections[1].paragraphs[0].text += " The 10-Q filed 30 September and the 8-K of October 26 say so.";
    expect(codes(s)).toEqual([]);
  });
});

describe("P5 signs", () => {
  it("a negative claim does not match a positive source figure", () => {
    const s = clone();
    s.tiles[0].value = "-$2.38B";
    expect(codes(s)).toEqual(["number_mismatch"]);
  });
  it("a positive amount matches a negative source figure only when the text says loss, decline or down", () => {
    const e = ev();
    e.S2 += " Segment result was -$7.77 billion.";
    const s = clone();
    s.sections[0].paragraphs[0].cites = ["S2"];
    s.sections[0].paragraphs[0].text = s.sections[0].paragraphs[0].text.replace(/\d[\d,.]*\s?(%|percent|billion|million|B|M)?/g, "") + " The segment result was $7.77 billion.";
    const plain = blockers(s, e).filter((b) => b.code === "number_mismatch" && b.message.includes("7.77"));
    expect(plain.length).toBe(1);
    s.sections[0].paragraphs[0].text = s.sections[0].paragraphs[0].text.replace("The segment result was $7.77 billion.", "The segment posted a loss of $7.77 billion.");
    expect(blockers(s, e).filter((b) => b.message.includes("7.77"))).toEqual([]);
  });
  it("an accounting bracket in a source reads as either sign; an explicit minus is negative only", () => {
    expect(extractNumbers("Purchases of property (1,234)", { accounting: true })[0].cands).toEqual([1234, -1234]);
    expect(extractNumbers("Net result -1,234", { accounting: true })[0].cands).toEqual([-1234]);
  });
});

describe("P6 tolerance", () => {
  it("the larger of 1% relative and half the last displayed digit", () => {
    const e = ev();
    e.S2 += " Gross margin rose by 2.53 points.";
    const s = clone();
    s.tiles[1].cites = [...s.tiles[1].cites, "S2"];
    s.tiles[1].label += " (2.5 points)";
    expect(codes(s, e)).toEqual([]); // 2.5 covers 2.45-2.55
    s.tiles[1].label = s.tiles[1].label.replace("(2.5 points)", "(2.6 points)");
    expect(codes(s, e)).toEqual(["number_mismatch"]);
  });
});

describe("P7 thesis, punchline and change_view are number-checked", () => {
  it("an unsourced number in the thesis, the punchline or a change-view text fails", () => {
    const a = clone();
    a.thesis += " Shipments could reach 97.3 million units.";
    expect(codes(a)).toEqual(["number_mismatch"]);
    const b = clone();
    b.punchline = b.punchline.replace(/\.$/, "") + ", worth 97.3 million units.";
    expect(codes(b)).toEqual(["number_mismatch"]);
    const c = clone();
    c.change_view[0].text += " Watch for 97.3 million units.";
    expect(codes(c)).toEqual(["number_mismatch"]);
  });
  it("scenario assumptions are exempt", () => {
    expect(maskScenarios("If sales fell 25%, margins would halve; a 10% fall is survivable.").match(/\d/)).toBeNull();
    const s = clone();
    s.change_view[1].text += " A 13% fall in orders, or if sales fell 27%, would change this view.";
    expect(codes(s)).toEqual([]);
  });
  it("an absorption label's scenario assumption ('Sales -20%') is exempt; its results are still checked", () => {
    expect(maskScenarios("Sales -20%, at the incremental margin").match(/\d/)).toBeNull();
    const s = clone();
    const bridge = figure(s, "unit_economics_bridge");
    const row = bridge.rows.find((r: any) => r.panel === "absorption");
    row.label = "Sales -37%, at the incremental margin";
    expect(codes(s)).toEqual([]);
    row.net_income = "$9,876 million";
    expect(codes(s)).toEqual(["number_mismatch"]);
  });
  it("the proximity rule is off by default and can be trialled behind a flag", () => {
    const e = ev();
    e.S2 += " Unrelated footnote 73.";
    const s = clone();
    s.sections[0].paragraphs[0].cites = [...s.sections[0].paragraphs[0].cites, "S2"];
    s.sections[0].paragraphs[0].text += " Hyperscaler demand rose 73%.";
    expect(codes(s, e)).toEqual([]);
    expect(codes(s, e, { proximity: true })).toContain("number_mismatch");
  });
});

describe("P8 record-g1 matches the spec's tier only", () => {
  const v = validateSpec(base, evidence);
  it("a standard spec never lands on a deep or profile row", () => {
    const sql = buildRecordSql(base, v);
    expect(sql).toContain("and b.tier = 'standard'");
    expect(sql).not.toContain("(b.tier = 'standard') desc");
    expect(sql).toContain("select c.canonical_name, 'planned', 'standard', 'company'");
  });
  it("a profile spec matches only a profile row", () => {
    expect(buildRecordSql({ ...base, tier: "profile" }, v)).toContain("and b.tier = 'profile'");
  });
});

describe("P10 velocity counts each issuer or partner domain once per day", () => {
  const items = [
    ...Array.from({ length: 381 }, (_, i) => ({ date: "2026-11-05", url: `https://www.aboutamazon.com/news/post-${i}`, tier: "issuer", theme: i ? "other" : "operating" })),
    { date: "2026-11-05", url: "https://press.partner.com/a", tier: "partner", theme: "market" },
    { date: "2026-11-05", url: "https://press.partner.com/b", tier: "partner", theme: "market" },
    { date: "2026-11-06", url: "https://www.aboutamazon.com/news/next-day", tier: "issuer", theme: "operating" },
    { date: "2026-11-05", url: "https://trade.example/x", tier: "trade", theme: "operating" },
    { date: "2026-11-05", url: "https://trade.example/y", tier: "trade", theme: "operating" },
    { date: "2026-11-05", url: "https://agg.example/z", tier: "aggregator", theme: "market" },
  ];
  it("collapses same-domain same-day issuer and partner items, not trade or aggregator items", () => {
    const { rows, dropped } = weightedVelocity(items);
    expect(dropped).toBe(381);
    expect(rows).toEqual([{ month: "2026-11", raw: 6, weighted: 4.45, by_theme: { operating: 3.2, market: 1.25, other: 0 } }]);
    expect(VELOCITY_WEIGHTS).toEqual({ issuer: 1, partner: 1, trade: 0.6, aggregator: 0.25 });
  });
  it("the generation brief tells the agent to use it", () => {
    expect(agentBrief).toContain("scripts/bl4/velocity.mjs");
    expect(agentBrief).toMatch(/once per day/);
  });
});

describe("P11 continuation sections", () => {
  it("schema and render.md say a continuation section has a heading and an empty kicker", () => {
    expect(schema.properties.sections.items.properties.kicker.description).toMatch(/heading is still required/);
    expect(renderMd).toMatch(/continuation section[^.]*heading[^.]*empty `?kicker/i);
  });
});

describe("New peer rule: 3 to 6 comparatives with cited revenue and market share", () => {
  const peerRows = (s: Spec) => figure(s, "peers").rows;
  it("growth is optional", () => {
    const s = clone();
    peerRows(s).forEach((r: any) => { delete r.growth; delete r.growth_basis; });
    expect(codes(s)).toEqual([]);
  });
  it("fewer than 3 or more than 6 other companies fails; the self row does not count", () => {
    const few = clone();
    figure(few, "peers").rows = peerRows(few).slice(0, 3); // self + 2
    expect(codes(few)).toEqual(["peers_ungrouped"]);
    const ok = clone();
    figure(ok, "peers").rows = peerRows(ok).filter((r: any) => r.company !== "Prysmian" && r.company !== "Ciena" && r.company !== "Lumentum"); // self + 3
    expect(codes(ok)).toEqual([]);
    const many = clone();
    peerRows(many).push({ ...peerRows(many)[1], company: "Hengtong" });
    expect(codes(many)).toEqual(["peers_ungrouped"]);
  });
  it("each row names the market and carries revenue with its period and cites", () => {
    for (const k of ["market", "revenue_period", "revenue_cites"]) {
      const s = clone();
      delete peerRows(s)[2][k];
      expect(codes(s), k).toEqual(["peers_ungrouped"]);
    }
  });
  it("a market share figure needs its period and cites, and must be in the cited source", () => {
    const s = clone();
    const e = ev();
    e.S16 += " Amphenol held 19% of data center interconnect in 2025.";
    Object.assign(peerRows(s)[1], { market_share: "19%", share_period: "2025", share_cites: ["S16"] });
    expect(codes(s, e)).toEqual([]);
    const noCite = clone();
    Object.assign(peerRows(noCite)[1], { market_share: "19%", share_period: "2025" });
    expect(codes(noCite, e)).toEqual(["peers_ungrouped"]);
    const wrong = clone();
    Object.assign(peerRows(wrong)[1], { market_share: "23%", share_period: "2025", share_cites: ["S16"] });
    expect(codes(wrong, e)).toEqual(["number_mismatch"]);
  });
  it("revenue is checked against its own cites", () => {
    const s = clone();
    peerRows(s)[1].revenue_cites = ["S15"]; // Lumentum's release does not carry Amphenol's $6.58B
    expect(codes(s)).toEqual(["number_mismatch"]);
  });
  it("the renderer legend names revenue and market share", () => {
    const html = renderBriefing(base, { tier: "standard" }).html;
    const fig = html.match(/<figure[^>]*data-fig-type="peers"[\s\S]*?<\/figure>/)![0];
    expect(fig).toContain("Bar: market share in the market named");
    expect(fig).toContain("revenue, latest reported quarter of the segment");
  });
  it("the generation brief asks for 3 to 6 comparatives with revenue and market share", () => {
    expect(agentBrief).not.toMatch(/five to seven peers|\(5–7/);
    expect(agentBrief).toMatch(/3 to 6 other companies/);
    expect(agentBrief).toMatch(/market share/i);
  });
});

describe("Corning is not a comparison in other companies' briefings", () => {
  it("a Corning peers or profit pool row in another company's spec fails", () => {
    const s = clone();
    s.company_uid = META_UID;
    const b = blockers(s);
    expect([...new Set(b.map((x) => x.code))]).toEqual(["comparison_excluded"]);
    expect(b.some((x) => /figures\[\d\]\.rows\[0\]: Corning/.test(x.message))).toBe(true);
  });
  it("Corning's own briefing is exempt, and prose about a supply agreement is not checked", () => {
    expect(codes(base)).toEqual([]);
    const s = clone();
    s.company_uid = META_UID;
    figure(s, "peers").rows = figure(s, "peers").rows.filter((r: any) => !/Corning/.test(r.company));
    figure(s, "profit_pool").rows = figure(s, "profit_pool").rows.filter((r: any) => !/Corning/.test(r.item));
    expect(codes(s)).not.toContain("comparison_excluded");
  });
  it("a profit pool row about the subject's own Corning agreement stays", () => {
    const s = clone();
    s.company_uid = META_UID;
    figure(s, "peers").rows = figure(s, "peers").rows.filter((r: any) => !/Corning/.test(r.company));
    const pool = figure(s, "profit_pool");
    pool.rows = pool.rows.filter((r: any) => !/Corning/.test(r.item));
    pool.rows.push({ layer: "passive", item: "Meta agreement with Corning, multiyear ceiling", value: "up to $6 billion", unit: "USD", kind: "reported", shift_effect: "" });
    expect(blockers(s).filter((b) => b.code === "comparison_excluded")).toEqual([]);
  });
  it("the generation brief carries the rule", () => {
    expect(agentBrief).toMatch(/Corning is not used as a comparison in other briefings/);
  });
});

describe("Numbers written straight after a currency code are extracted (found in the 5 Dec fact check)", () => {
  it("reads RMB60,973 million and KRW147.1 trillion", () => {
    expect(extractNumbers("RMB60,973 million").map((n) => n.value)).toEqual([60973e6]);
    expect(extractNumbers("revenue of KRW147.1 trillion").map((n) => n.value)).toEqual([147.1e12]);
    expect(extractNumbers("EUR9,615 million").map((n) => n.value)).toEqual([9615e6]);
  });
  it("still skips labels such as S7, Q3, FY27, H1 and 2nm", () => {
    expect(extractNumbers("S7 Q3 FY27 H1 a 2nm node")).toEqual([]);
  });
});

describe("A unit heading governs only its own excerpt passage (found in the 5 Dec fact check)", () => {
  it("does not carry '(in billions)' across a [...] break", async () => {
    const { sourceNumbers } = await import("../../scripts/bl4/validate-spec.mjs");
    const t = "Revenue (in billions, except percentages) 12.5 [...] Deferred revenue 77,415 90,805";
    const v = sourceNumbers(t).filter((n) => n.base === 77415).map((n) => n.value);
    expect(v).toEqual([77415]);
  });
  it("still scales within the passage that carries the heading", async () => {
    const { sourceNumbers } = await import("../../scripts/bl4/validate-spec.mjs");
    const t = "x [...] Balance sheet (in millions) Deferred revenue 77,415 90,805";
    expect(sourceNumbers(t).filter((n) => n.base === 77415).map((n) => n.value).sort()).toEqual([77415, 77415e6]);
  });
});

describe("A heading such as 'in € million' without brackets is a unit heading", () => {
  it("scales the table that follows it", async () => {
    const { sourceNumbers } = await import("../../scripts/bl4/validate-spec.mjs");
    const t = "[...] Analysis of net debt change in € million FY 2024 FY 2025 Capital expenditure – net (1,364) (1,496)";
    expect(sourceNumbers(t).some((n) => n.base === 1496 && Math.abs(n.value) === 1496e6)).toBe(true);
  });
});
