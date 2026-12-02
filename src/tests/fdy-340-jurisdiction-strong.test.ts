// FDY-340: state briefs rank items about the jurisdiction (headline names it) above passing mentions.
import { describe, expect, it } from "vitest";
import { strongLocal, subjectOf } from "../../scripts/lanes/jurisdiction.mjs";
import { applyEntryBudget } from "../../scripts/lanes/compose.mjs";

const TX = subjectOf({ name: "Texas", level: "state", state_abbr: "TX" });
const it_ = (headline: string, ref_kind = "artifact") => ({ headline, ref_kind, text: [headline] });

describe("FDY-340 strongLocal", () => {
  it("headline naming the state, its single-state grid, or a moratorium/PUC record is strong", () => {
    expect(strongLocal(it_("Texas Governor-Elect Pledges Moratorium on New Data Center Approvals"), TX)).toBe(true);
    expect(strongLocal(it_("PUCT Staff Proposes Standard Large Load Interconnection Agreement for ERCOT Data Centers"), TX)).toBe(true);
    expect(strongLocal(it_("Docket 58481 — Public Comment", "puc"), TX)).toBe(true);
    expect(strongLocal(it_("Oak Ridge Opens Lux AI Supercomputer"), TX)).toBe(false);
    expect(strongLocal(it_("AOI Secures $2.2B Hyperscaler Commitment"), TX)).toBe(false);
  });
  it("applyEntryBudget drops the oldest passing mention before a strong item", () => {
    const s = [{ name: "A", items: [it_("Texas A"), it_("weak B"), it_("Texas C")] }, { name: "B", items: [it_("Texas D")] }];
    const out = applyEntryBudget(s as any, 3, (x: any) => strongLocal(x, TX));
    expect(out[0].items.map((x: any) => x.headline)).toEqual(["Texas A", "Texas C"]);
  });
});

import { glanceRows } from "../../scripts/lanes/compose.mjs";
describe("FDY-340 glanceRows keeps the qualifier", () => {
  it("prints 'more than $6 billion', not '$6 billion'", () => {
    const item = { figures: ["$6 billion"], text: ["Voters recalled a councilor who gave tax breaks amounting to more than $6 billion."] };
    expect(glanceRows([item] as any)[0].figure).toBe("more than $6 billion");
    expect(glanceRows([{ figures: ["474 GW"], text: ["ERCOT tracks 474 GW of requests."] }] as any)[0].figure).toBe("474 GW");
  });
});

import { apiSchema } from "../../scripts/review/panel.mjs";
describe("FDY-340 apiSchema", () => {
  it("drops numeric range keywords at any depth, keeps the rest", () => {
    const s = { type: "object", properties: { a: { type: "integer", minimum: 0, maximum: 5 }, b: { type: "array", items: { type: "integer", minimum: 0 } }, c: { enum: ["x"] } }, required: ["a"] };
    expect(apiSchema(s)).toEqual({ type: "object", properties: { a: { type: "integer" }, b: { type: "array", items: { type: "integer" } }, c: { enum: ["x"] } }, required: ["a"] });
  });
});
