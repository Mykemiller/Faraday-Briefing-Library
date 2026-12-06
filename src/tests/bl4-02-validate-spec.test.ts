import { describe, expect, it } from "vitest";
import { readFileSync } from "node:fs";
import { resolve } from "node:path";
import {
  CODES,
  extractNumbers,
  sourceUnusableReason,
  validateSpec,
} from "../../scripts/bl4/validate-spec.mjs";
import { buildRecordSql, sqlLiteral } from "../../scripts/bl4/record-g1.mjs";

const FIX = resolve(__dirname, "fixtures/bl4");
const base = JSON.parse(readFileSync(resolve(FIX, "corning.spec.json"), "utf8"));
const evidence = JSON.parse(readFileSync(resolve(FIX, "corning.evidence.json"), "utf8"));

type Spec = typeof base;
const clone = (): Spec => JSON.parse(JSON.stringify(base));
// eslint-disable-next-line @typescript-eslint/no-explicit-any
const figure = (s: Spec, type: string): any => s.figures.find((f: { type: string }) => f.type === type)!;
const codes = (spec: unknown) => [...new Set(validateSpec(spec, evidence).blockers.map((b: { code: string }) => b.code))];

describe("BL4-02 G1 validator — Corning fixture", () => {
  it("passes", () => {
    const v = validateSpec(base, evidence);
    expect(v.blockers).toEqual([]);
    expect(v.result).toBe("PASS");
  });
});

// One mutation per rule; each must fail with exactly that rule's code.
const MUTATIONS: Record<string, (s: Spec) => void> = {
  schema_invalid: (s) => {
    (s as { tier: string }).tier = "deep";
  },
  thesis_missing: (s) => {
    s.thesis = "Corning is growing because of AI data centers.";
  },
  take_no_position: (s) => {
    s.take.position = "Corning looks interesting.";
  },
  watch_backward: (s) => {
    s.watch.forEach((w: { date: string | null }, i: number) => {
      if (i > 0) (w as { date: string | null }).date = null;
    });
  },
  number_mismatch: (s) => {
    s.tiles[0].value = "$2.48B";
  },
  cite_missing: (s) => {
    s.sections[0].paragraphs[0].cites = [];
  },
  no_primary: (s) => {
    s.sources.forEach((x: { tier: string }) => (x.tier = "SRC"));
  },
  source_unusable: (s) => {
    s.sources[6].url = "https://news.google.com/rss/articles/CBMiAbc123";
  },
  internal_code_in_body: (s) => {
    s.sections[1].paragraphs[0].text += " See cmp_d1659d567cb4b8ac.";
  },
  figures_short: (s) => {
    s.figures[3].rows = s.figures[3].rows.slice(0, 2);
  },
  length_range: (s) => {
    s.sections = s.sections.slice(0, 3);
  },
  future_dated: (s) => {
    s.sources[2].date = "2027-01-15";
  },
  // Template v2 (FDY-577)
  punchline_missing: (s) => {
    s.punchline = s.subtitle;
  },
  persona_take_missing: (s) => {
    s.take.personas = s.take.personas.slice(0, 2);
  },
  unit_economics_missing: (s) => {
    (s as { unit_economics: unknown }).unit_economics = null;
  },
  estimate_unlabeled: (s) => {
    s.unit_economics.metrics.find((m: { kind: string }) => m.kind === "estimate")!.formula = "";
  },
  peers_ungrouped: (s) => {
    figure(s, "peers").rows.forEach((r: { layer: string }) => (r.layer = "passive"));
  },
  velocity_unweighted: (s) => {
    delete (figure(s, "signal_velocity") as { method?: string }).method;
  },
  profit_pool_missing: (s) => {
    s.figures = s.figures.filter((f: { type: string }) => f.type !== "profit_pool");
  },
  scaffolding_in_body: (s) => {
    s.sections[0].kicker += " (placeholder)";
  },
  // Rulings 5 Dec 2026 (BL4-11): the same rows in another company's briefing compare against Corning.
  comparison_excluded: (s) => {
    (s as { company_uid: string }).company_uid = "cmp_e9a23cbc45515895";
  },
};

describe("BL4-02 G1 validator — one mutation per rule", () => {
  it("covers every rule", () => {
    expect(Object.keys(MUTATIONS).sort()).toEqual([...CODES].sort());
  });
  for (const [code, mutate] of Object.entries(MUTATIONS)) {
    it(`${code}`, () => {
      const s = clone();
      mutate(s);
      expect(codes(s)).toEqual([code]);
    });
  }
});

describe("BL4-02 G1 validator — rule details", () => {
  it("normalises separators, currency and suffixes", () => {
    const keys = (t: string) => extractNumbers(t).map((n: { key: string }) => n.key);
    expect(keys("$2.38 billion")).toEqual(keys("$2.38B"));
    expect(keys("2,380 million")).toEqual(keys("2.38bn"));
    expect(keys("$585M")).toEqual(keys("585 million"));
    expect(keys("44%")).toEqual(["44"]);
  });
  it("skips years, ISO dates and labels glued to letters", () => {
    expect(extractNumbers("Q3 2026 PCIe NVL576 200G 2026-10-27 on 31 December 2026")).toEqual([]);
  });
  it("flags tag, search and Google News URLs but not SEC EDGAR archives", () => {
    expect(sourceUnusableReason("https://example.com/tag/corning/")).not.toBeNull();
    expect(sourceUnusableReason("https://example.com/?s=corning")).not.toBeNull();
    expect(sourceUnusableReason("https://example.com/")).not.toBeNull();
    expect(sourceUnusableReason("https://news.google.com/rss/articles/x")).not.toBeNull();
    expect(sourceUnusableReason("https://www.sec.gov/Archives/edgar/data/1/x.htm")).toBeNull();
  });
  it("a number in the Take must be sourced or derived", () => {
    const s = clone();
    s.take.basis += " Margin could reach 63.7%.";
    expect(codes(s)).toEqual(["number_mismatch"]);
  });
  it("a derived value whose formula does not reproduce it fails", () => {
    const s = clone();
    s.derived[0].value = "52.0%";
    expect(codes(s)).toContain("number_mismatch");
  });
  it("estimated watch dates count as forward, null dates do not", () => {
    const s = clone();
    s.watch[0].date = null; // three estimated forward dates remain
    expect(codes(s)).toEqual([]);
  });
  it("profile tier uses the 450–800 word limits", () => {
    const s = clone();
    s.tier = "profile";
    expect(codes(s)).toEqual(["length_range"]);
  });
  it("profile tier is exempt from personas, unit economics and the profit pool", () => {
    const s = clone();
    s.tier = "profile";
    s.take.personas = [];
    (s as { unit_economics: unknown }).unit_economics = null;
    s.figures = s.figures.filter((f: { type: string }) => f.type !== "profit_pool");
    expect(codes(s)).toEqual(["length_range"]);
  });
  it("a short punchline fails", () => {
    const s = clone();
    s.punchline = "The fiber is spoken for.";
    expect(codes(s)).toEqual(["punchline_missing"]);
  });
  it("a persona implication under 25 words fails, as do duplicate personas", () => {
    const s = clone();
    s.take.personas[0].implication = "Sign an agreement now.";
    expect(codes(s)).toEqual(["persona_take_missing"]);
    const t = clone();
    t.take.personas[2].persona = t.take.personas[0].persona;
    expect(codes(t)).toEqual(["persona_take_missing"]);
  });
  it("unit economics without an incremental_roic metric or with one absorption row fails", () => {
    const s = clone();
    s.unit_economics.metrics = s.unit_economics.metrics.filter((m: { key: string }) => m.key !== "incremental_roic");
    expect(codes(s)).toEqual(["unit_economics_missing"]);
    const t = clone();
    t.unit_economics.absorption = t.unit_economics.absorption.slice(0, 1);
    expect(codes(t)).toEqual(["unit_economics_missing"]);
  });
  it("an absorption row not marked estimate, or a company estimate without 'est', fails", () => {
    const s = clone();
    s.unit_economics.absorption[0].kind = "derived";
    expect(codes(s)).toEqual(["estimate_unlabeled"]);
    const t = clone();
    const row = figure(t, "profit_pool").rows.find((r: { kind: string }) => r.kind === "company_estimate");
    row.value = row.value.replace(/\s*\(company est\.\)/, "");
    expect(codes(t)).toEqual(["estimate_unlabeled"]);
  });
  it("a peers row without a currency fails", () => {
    const s = clone();
    delete figure(s, "peers").rows[0].currency;
    expect(codes(s)).toEqual(["peers_ungrouped"]);
  });
  it("a velocity row without weights fails", () => {
    const s = clone();
    delete figure(s, "signal_velocity").rows[0].by_theme;
    expect(codes(s)).toEqual(["velocity_unweighted"]);
  });
  it("a profit pool without a CPO effect fails", () => {
    const s = clone();
    figure(s, "profit_pool").rows.forEach((r: { cpo_effect: string }) => (r.cpo_effect = ""));
    expect(codes(s)).toEqual(["profit_pool_missing"]);
  });
  it("numbers in velocity, peers, profit-pool rows and unit economics must be sourced or derived", () => {
    const muts: ((s: Spec) => void)[] = [
      (s) => (figure(s, "signal_velocity").rows[0].weighted = 4.45),
      (s) => (figure(s, "peers").rows[4].growth = 85.9),
      (s) => (figure(s, "profit_pool").rows[2].value = "$3,333 million"),
      (s) => (s.unit_economics.metrics[0].value = "33.6%"),
      (s) => (s.unit_economics.absorption[0].sales = "$2,191 million"),
    ];
    for (const m of muts) {
      const s = clone();
      m(s);
      expect(codes(s)).toEqual(["number_mismatch"]);
    }
  });
  it("scaffolding is caught anywhere but source titles and URLs", () => {
    const s = clone();
    s.change_log += " DRAFT";
    expect(codes(s)).toEqual(["scaffolding_in_body"]);
    const t = clone();
    t.sources[0].title += " (proof of concept)";
    expect(codes(t)).toEqual([]);
  });
  it("an English word shaped like rec+14 letters is not an internal code", () => {
    const s = clone();
    s.sections[0].paragraphs[0].text += " The recommendationsx follow.";
    expect(codes(s)).toEqual([]);
  });
});

describe("BL4-02 record-g1 SQL", () => {
  const v = validateSpec(base, evidence);
  const sql = buildRecordSql(base, v);
  it("uses the exact gate, reviewer and result spelling", () => {
    expect(sql).toContain("'G1-AUTO'");
    expect(sql).toContain("'bl4-g1'");
    expect(sql).toContain("'PASS'");
    expect(sql).toContain("company_id = 'cmp_d1659d567cb4b8ac'");
    expect(sql).not.toMatch(/\b(delete|drop|truncate)\b/i);
  });
  it("escapes quotes in blocker messages", () => {
    expect(sqlLiteral("it's")).toBe("'it''s'");
    const fail = buildRecordSql(base, { result: "FAIL", blockers: [{ code: "thesis_missing", message: "Corning's thesis" }] });
    expect(fail).toContain("Corning''s thesis");
    expect(fail).toContain("'FAIL'");
  });
  it("rejects a spec without a company_uid", () => {
    expect(() => buildRecordSql({ ...base, company_uid: "recABC" }, v)).toThrow();
  });
});
