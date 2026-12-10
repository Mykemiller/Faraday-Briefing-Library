// FDY-594 — superseded versions never show as ready, never offer Publish, and point at the live version;
// the G3 watchdog surfaces as "fact check error". Pure model + fixture store + migration text.
import { describe, it, expect } from "vitest";
import fs from "node:fs";
import path from "node:path";
import { createFixtureStore, type FixtureItem } from "@/lib/director/store";
import { awaiting, linkSuperseded, publishBlocker, reasonText, rowToItem, supersededHref, supersededText, STATE_LABEL, STATE_ORDER } from "@/lib/director/model";
import { fixtureItems } from "@/lib/director/fixtures";

const REVIEWER = "director@faraday.test";
const V1 = "aaaaaaaa-0000-4000-8000-000000000001";
const V2 = "aaaaaaaa-0000-4000-8000-000000000002";
const OTHER = "aaaaaaaa-0000-4000-8000-000000000003";
const BRIEFING = "bbbbbbbb-0000-4000-8000-000000000001";

const item = (id: string, version: number, liveVersion: number | null, g3: string, extra: Partial<FixtureItem> = {}): FixtureItem => ({
  bl4BriefId: id, title: "Intel", company: "Intel", tier: "standard", asOf: "2026-12-02", version, liveVersion,
  briefingId: BRIEFING, source: "engine", g1Result: "PASS", g1PassedAt: `2026-12-0${version + 1}T02:00:00Z`, g3Result: g3,
  openFindings: 0, signed: false, signedBy: null, cardReady: true, htmlReady: true, liveStatus: "planned", publishedAt: null,
  html: null, cardHtml: null, ...extra,
});
const store = (items: FixtureItem[]) => createFixtureStore({ reviewers: [REVIEWER], items });

describe("FDY-594 · superseded state", () => {
  it("a v1 with G3 PASS under a v2 library row is superseded, not ready; v2 is ready", async () => {
    const s = store([item(V1, 1, 2, "PASS"), item(V2, 2, 2, "PASS")]);
    const q = await s.listQueue();
    expect(q.find((i) => i.bl4BriefId === V1)).toMatchObject({ state: "superseded", supersededBy: { bl4BriefId: V2, version: 2 } });
    expect(q.find((i) => i.bl4BriefId === V2)).toMatchObject({ state: "ready", supersededBy: null });
  });
  it("only version = live_version can be ready (no ready row is off its live version)", async () => {
    const s = store([item(V1, 1, 2, "PASS"), item(V2, 2, 2, "PASS"), item(OTHER, 3, 2, "PASS", { briefingId: "x" })]);
    const q = await s.listQueue();
    expect(q.filter((i) => i.state === "ready" && i.version !== i.liveVersion)).toEqual([]);
    expect(q.find((i) => i.bl4BriefId === OTHER)?.state).toBe("not_in_library");
  });
  it("superseded wins over open feedback and over a failed or running fact check", async () => {
    const s = store([item(V1, 1, 2, "running"), item(V2, 2, 2, "FAIL")]);
    await s.addFeedback(V1, REVIEWER, "old version note", "key-fdy594-1");
    expect((await s.getItem(V1))?.state).toBe("superseded");
  });
  it("getItem links the superseded row to the live version's bl4 row", async () => {
    const s = store([item(V1, 1, 2, "PASS"), item(V2, 2, 2, "running")]);
    const v1 = await s.getItem(V1);
    expect(v1?.supersededBy).toEqual({ bl4BriefId: V2, version: 2 });
    expect(supersededHref(v1!)).toBe(`/library/director/${V2}`);
  });
  it("a superseded publish is refused by the same version guard as the RPC, and nothing is written", async () => {
    const s = store([item(V1, 1, 2, "PASS"), item(V2, 2, 2, "PASS")]);
    expect(await s.publish(V1, REVIEWER, "PUBLISH")).toMatchObject({ ok: false, reason: "version_mismatch" });
    expect(s.writes.publishes).toEqual([]);
    expect(await s.publish(V2, REVIEWER, "PUBLISH")).toMatchObject({ ok: true, published: true, version: 2 });
  });
  it("the queue's awaiting list drops superseded rows", async () => {
    const q = await store([item(V1, 1, 2, "PASS"), item(V2, 2, 2, "PASS")]).listQueue();
    expect(awaiting(q).map((i) => i.bl4BriefId)).toEqual([V2]);
  });
});

describe("FDY-594 · UI text", () => {
  it("superseded blocker reads 'Superseded by vN'", () => {
    expect(supersededText({ liveVersion: 2 })).toBe("Superseded by v2");
    expect(publishBlocker({ state: "superseded", liveVersion: 3 })).toBe("Superseded by v3");
    expect(supersededText({ liveVersion: null })).toBe("Superseded by a newer version");
  });
  it("fact_check_error and not_in_library block publish with plain English", () => {
    expect(publishBlocker({ state: "fact_check_error" })).toBe(reasonText("g3_error"));
    expect(reasonText("g3_error")).toMatch(/watchdog/);
    expect(publishBlocker({ state: "not_in_library" })).toBe(reasonText("version_mismatch"));
  });
  it("every state has a label and a place in the summary order", () => {
    for (const s of STATE_ORDER) expect(STATE_LABEL[s]).toBeTruthy();
    expect(new Set(STATE_ORDER)).toEqual(new Set(Object.keys(STATE_LABEL)));
  });
  it("rowToItem carries live_version; linkSuperseded uses the queue rows", () => {
    const rows = [
      { bl4_brief_id: V1, version: 1, live_version: 2, briefing_id: BRIEFING, director_state: "superseded", g1_passed_at: "2026-12-02" },
      { bl4_brief_id: V2, version: 2, live_version: 2, briefing_id: BRIEFING, director_state: "ready", g1_passed_at: "2026-12-06" },
    ].map(rowToItem);
    expect(rows[0]).toMatchObject({ liveVersion: 2, supersededBy: null });
    expect(linkSuperseded(rows)[0].supersededBy).toEqual({ bl4BriefId: V2, version: 2 });
  });
  it("fixtures include a superseded pair", async () => {
    const ids = fixtureItems().filter((i) => i.company === "Intel");
    expect(ids.map((i) => i.version).sort()).toEqual([1, 2]);
  });
});

describe("FDY-594 · migrations", () => {
  const dir = path.join(process.cwd(), "supabase/migrations");
  const file = (re: RegExp) => fs.readFileSync(path.join(dir, fs.readdirSync(dir).find((f) => re.test(f))!), "utf8");
  const view = file(/fdy594_director_superseded\.sql$/);
  const dog = file(/fdy594_g3_watchdog\.sql$/);
  it("superseded is decided before ready, and ready requires version = live_version", () => {
    const i = view.indexOf("then 'superseded'");
    expect(i).toBeGreaterThan(0);
    expect(i).toBeLessThan(view.indexOf("then 'ready'"));
    expect(view).toMatch(/q\.g3_result = 'PASS' and q\.version = l\.version\s+then 'ready'/);
    expect(view).toMatch(/director_state = 'ready' and version is distinct from live_version/);
  });
  it("bl_director_publish is not touched (its version guard stays the backstop)", () => {
    expect(view + dog).not.toMatch(/function public\.bl_director_publish/);
  });
  it("watchdog: re-queues once, then writes ERROR; never deletes; skips superseded; every 15 minutes", () => {
    expect(dog).toMatch(/check \(requeue_count between 0 and 1\)/);
    expect(dog).toMatch(/'ERROR', 1,/);
    expect(dog).toMatch(/result = 'ERROR' and gate = 'G3-XCHECK'/);
    expect(dog).toMatch(/not \(l\.version is not null and b\.version < l\.version\)/);
    expect(dog).toMatch(/cron\.schedule\('bl4-g3-watchdog', '\*\/15 \* \* \* \*'/);
    expect(dog).not.toMatch(/\bdelete\s+from\b/i);
    expect(dog).not.toMatch(/\btruncate\b/i);
  });
});
