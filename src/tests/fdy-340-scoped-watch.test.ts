// FDY-340: dated watch triggers from scoped records (moratorium terms, PUC docket calendar).
import { describe, expect, it } from "vitest";
import { moratoriumTrigger, pucCalendarTriggers, scopedTriggers, watchList, MORATORIUM_WATCH_MAX } from "../../scripts/lanes/compose.mjs";

const NOW = new Date("2026-12-02T00:00:00Z");
const mor = (date: string | null, duration: string, o: Record<string, unknown> = {}) => ({ ref_kind: "moratorium", enacted_status: "active", date, duration_days: null, duration_kind: "calendar_term", headline: "X (County): data center moratorium — active", text: ["Adopted.", `Recorded duration: ${duration}.`], ...o });
const w = (r: any) => r && { when: r.when, date: r.date };

describe("FDY-340 moratoriumTrigger", () => {
  it("prints the end date the record names; the latest one wins", () => {
    expect(w(moratoriumTrigger(mor("2026-08-27", "Twelve calendar months from August 27, 2026 to August 27, 2027"), NOW))).toEqual({ when: "Through Aug 27, 2027", date: "2027-08-27" });
    expect(w(moratoriumTrigger(mor("2025-12-24", "Extended 12 months, through 2027-02-24", { enacted_status: "extended", duration_days: 60, duration_kind: "fixed_days" }), NOW))).toEqual({ when: "Through Feb 24, 2027", date: "2027-02-24" });
    expect(w(moratoriumTrigger(mor("2026-08-11", "180 days from passage (through approx. 2027-02-07)", { duration_days: 180, duration_kind: "fixed_days" }), NOW))!.when).toBe("Through Feb 7, 2027 (approx.)");
  });
  it("counts a stated term from enactment and prints the end date with the term and enactment date", () => {
    expect(w(moratoriumTrigger(mor("2026-09-16", "One year from the executive order"), NOW))).toEqual({ when: "Ends Sep 16, 2027 (one year from Sep 16, 2026)", date: "2027-09-16" });
    expect(w(moratoriumTrigger(mor("2026-08-11", "180 days from passage", { duration_days: 180, duration_kind: "fixed_days" }), NOW))).toEqual({ when: "Ends Feb 7, 2027 (180 days from Aug 11, 2026)", date: "2027-02-07" });
    expect(moratoriumTrigger(mor("2026-02-24", "Up to 1 year"), NOW)!.when).toBe("Ends by Feb 24, 2027 (up to 1 year from Feb 24, 2026)");
  });
  it("drops terms that ran out, pending/expired moratoria, and records without a term", () => {
    expect(moratoriumTrigger(mor("2026-04-13", "Six calendar months, or until amendments"), NOW)).toBeNull();
    expect(moratoriumTrigger(mor("2025-11-17", "1 year, until 2026-11-17"), NOW)).toBeNull();
    expect(moratoriumTrigger(mor("2026-09-22", "12-month moratorium", { enacted_status: "pending" }), NOW)).toBeNull();
    expect(moratoriumTrigger({ ...mor("2026-09-22", "x"), text: ["Adopted."] }, NOW)).toBeNull();
  });
});

describe("FDY-340 PUC calendar and the watch list", () => {
  const puc = { ref_kind: "puc", calendar: [{ kind: "hearing", date: "2027-01-12" }, { kind: "comment deadline", date: "2026-11-01" }], text: ["Docket 1: X.", "Docket 1 calendar: hearing 2027-01-12; comment deadline 2026-11-01."] };
  it("keeps only future calendar dates", () => {
    expect(pucCalendarTriggers(puc, NOW).map((r: any) => [r.when, r.date])).toEqual([["Hearing Jan 12, 2027", "2027-01-12"]]);
  });
  it("caps moratorium rows, sorts soonest first, and puts scoped rows into watchList", () => {
    const many = Array.from({ length: 8 }, (_, i) => mor(`2026-0${i + 1}-15`, "One year"));
    const rows = scopedTriggers(many, NOW);
    expect(rows).toHaveLength(MORATORIUM_WATCH_MAX);
    expect(rows[0].date).toBe("2027-01-15");
    const wl = watchList([], NOW, 10, [mor("2026-09-16", "One year"), puc]);
    expect(wl.map((r: any) => r.date)).toEqual(["2027-01-12", "2027-09-16"]);
  });
});

import { forwardEnd } from "../../scripts/lanes/compose.mjs";
describe("FDY-340 watch-row hygiene", () => {
  it("names the place and prints the clause that holds the end date", () => {
    const r = moratoriumTrigger(mor("2026-07-16", "Initial 45 days from 2026-07-16; extended by a 4-0 City Council vote on 2026-08-18 through 2027-07-15", { headline: "Patterson (City): data center moratorium — extended", enacted_status: "extended" }), NOW);
    expect(r!.sentence).toBe("Patterson (City) moratorium. Recorded duration: … extended by a 4-0 City Council vote on 2026-08-18 through 2027-07-15.");
    expect(moratoriumTrigger(mor("2026-09-16", "One year from the executive order", { headline: "Gary (City): data center moratorium — active" }), NOW)!.sentence).toBe("Gary (City) moratorium. Recorded duration: One year from the executive order.");
  });
  it("an ordinance number is not a date; one row per record per date", () => {
    expect(forwardEnd("2026-85-08", NOW)).toBeNull();
    const m = mor("2026-08-25", "Approximately one year, to September 1, 2027", { url: "https://x/m1" });
    const dup = { ...m, text: ["A moratorium halted applications until September 1, 2027."] };
    expect(watchList([dup], NOW, 10, [m]).map((r: any) => r.date)).toEqual(["2027-09-01"]);
  });
});

describe("FDY-340 long duration texts", () => {
  it("windows a long clause around the end date", () => {
    const long = "Signed Ordinance 4562 states twenty-two months and fifteen days from its October 6, 2026 adoption by the Board of Supervisors after a noticed public hearing, through August 21, 2028, unless repealed earlier";
    const r = moratoriumTrigger(mor("2026-09-01", long, { headline: "Mendocino County (County): data center moratorium — extended", enacted_status: "extended" }), NOW)!;
    expect(r.when).toBe("Through Aug 21, 2028");
    expect(r.sentence).toContain("through August 21, 2028");
    expect(r.sentence.length).toBeLessThan(220);
    expect(r.sentence).toMatch(/^Mendocino County \(County\) moratorium\. Recorded duration: … /);
  });
});

import { checkComputedEnd, matchableSourceText, sourceContainsToken, numberTokens } from "../../scripts/review/g1.mjs";
describe("FDY-340 G1: computed watch dates and ISO dates in source text", () => {
  it("accepts a correct sum, strips only the end date; rejects a wrong one", () => {
    const ok = checkComputedEnd("Ends Dec 16, 2026 (six months from Jun 16, 2026) · Webster County (County) moratorium. Recorded duration: Six months. · [S21]")!;
    expect(ok.ok).toBe(true);
    expect(ok.stripped.startsWith("Ends (six months from Jun 16, 2026)")).toBe(true);
    expect(checkComputedEnd("Ends Feb 7, 2027 (180 days from Aug 11, 2026) · x")!.ok).toBe(true);
    expect(checkComputedEnd("Ends by Feb 24, 2027 (up to 1 year from Feb 24, 2026) · x")!.ok).toBe(true);
    expect(checkComputedEnd("Ends Dec 17, 2026 (six months from Jun 16, 2026) · x")!.ok).toBe(false);
    expect(checkComputedEnd("Through Feb 7, 2027 (approx.) · x")).toBeNull();
  });
  it("an ISO date inside source text matches its spelled-out form", () => {
    const src = matchableSourceText([{ resolved: true, text: "180 days from passage (through approx. 2027-02-07)" }], null)!;
    for (const tok of numberTokens("Through Feb 7, 2027 (approx.)")) expect(sourceContainsToken(src, tok)).toBe(true);
  });
});
