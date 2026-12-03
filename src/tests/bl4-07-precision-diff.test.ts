import { describe, expect, it } from "vitest";
import { readFileSync } from "node:fs";
import { resolve } from "node:path";
import { extractNumbers } from "../../scripts/bl4/validate-spec.mjs";
import { numberDiff, sameFigure } from "../../scripts/bl4/verification-card.mjs";

// BL4-07 (FDY-575): rounded billions vs exact millions are spelling, not change.
const same = (a: string, b: string) => {
  const x = extractNumbers(a), y = extractNumbers(b);
  return x.length === y.length && x.every((n: unknown, i: number) => sameFigure(n, y[i]));
};

describe("precision-aware number comparison", () => {
  it.each([
    ["44%, $2.38B", "44%, $2,379 million"],
    ["51%, $6.58B", "51%, $6,583.0 million"],
    ["79%, $1.95B", "79.1%, $1,951.7 million"],
    ["136.5%, $1.26B", "136.5%, $1,262.6 million"],
  ])("treats %s and %s as the same figures", (a, b) => {
    expect(same(a, b)).toBe(true);
    expect(same(b, a)).toBe(true);
  });

  it.each([
    ["4.35", "9.3"],
    ["$2.38B", "$2.50B"],
    ["$2B", "$2.4B"], // a one-digit figure is not a precision to round to
    ["79%", "80.1%"],
    ["44%", "$44.2"], // different units never round together
  ])("still reports %s vs %s as a change", (a, b) => {
    expect(same(a, b)).toBe(false);
  });

  it("keeps the existing bare-figure equality", () => {
    expect(same("$585M", "$585 million")).toBe(true);
    expect(same("$1355", "$1,355 million")).toBe(true);
  });

  it("drops peer-row spelling differences from the diff but keeps a real change", () => {
    const template = JSON.parse(readFileSync(resolve(__dirname, "fixtures/bl4/corning-template.spec.json"), "utf8"));
    const next = JSON.parse(JSON.stringify(template));
    const rows = next.figures.find((f: { type: string }) => f.type === "peers").rows as { company: string; revenue?: string }[];
    let respelled = 0;
    for (const r of rows) {
      const m = String(r.revenue ?? "").match(/^\$(\d+\.\d\d)B$/);
      if (m) { r.revenue = `$${Math.round(Number(m[1]) * 1000 + 3).toLocaleString("en-US")} million`; respelled++; }
    }
    expect(respelled).toBeGreaterThan(1);
    const target = rows.find((r) => /B$/.test(String(r.revenue)) || /million$/.test(String(r.revenue)))!;
    target.revenue = "$9,999 million";
    const anchors = numberDiff(template, next).changed.map((c: { anchor: string }) => c.anchor);
    expect(anchors).toEqual([`Peer ${target.company}`]);
  });
});
