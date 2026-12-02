// FDY-340: --requeue redrafts the review chain's requeue entries at next_version (v3 after a v2 G2 FAIL).
import { describe, expect, it } from "vitest";
import { createStatusLog } from "../../scripts/statuslog.mjs";
import { createFixtureDb, parseArgs, runLane } from "../../scripts/lanes/run.mjs";

const NOW = () => new Date("2026-12-01T20:00:00Z");
const sig = (i: number) => ({ ref_kind: "signal", url: `https://www.datacenterdynamics.com/en/news/${i}`, publisher: "Data Center Dynamics" });
const pack = (n: number) => ({ items: Array.from({ length: n }, (_, i) => sig(i)) });
const brief = (id: string, key: string) => ({ id, title: key, tier: "profile", status: "draft", briefing_type: "company", version: 1, page_target: 2, company_id: `cmp_${key}`, institution_id: null, jurisdiction_id: null, key });
const gen = async (b: any) => ({
  title: b.title, hypothesis: "x [S1]", contents: ["x [S1]"], source_refs: [{ ref: "S1", url: "https://x", title: "t" }], byline: null,
  evidence_from: "2025-12-01T00:00:00Z", evidence_to: "2026-12-01T00:00:00Z", manuscript_md: "x [S1]\n", pages: 2, page_range: [2, 2], in_range: true,
  render_checked: true, thin: false, signal_count: 8, source_count: 1, items_in_scope: 8, polished: false,
});

function setup(requeue: any[], versions: any[] = []) {
  const briefs = [brief("aaaa0000-0000-4000-8000-000000000001", "alpha"), brief("bbbb0000-0000-4000-8000-000000000002", "beta"), brief("cccc0000-0000-4000-8000-000000000003", "gamma"), brief("dddd0000-0000-4000-8000-000000000004", "thin")];
  const counts: Record<string, number> = { alpha: 12, beta: 10, gamma: 9, thin: 3 };
  const rollup = briefs.map((b) => ({ company_id: b.company_id, signal_count: counts[b.key] }));
  const db = createFixtureDb({ lanes: [{ lane: "companies", daily_quota: 8, cursor: { requeue }, blocked_reason: null }] as any, briefings: briefs, rollup, institutions: [], institutionSignals: [], versions } as any);
  const drafted: any[] = [];
  const run = (o: Record<string, unknown> = {}) =>
    runLane({ lane: "companies", quota: 8, db, statuslog: createStatusLog({ token: undefined, now: NOW, out: () => {} }), now: NOW, out: () => {},
      generate: async (b: any) => { drafted.push(b); return gen(b); }, fetchPack: async (b: any) => pack(counts[b.key] ?? 0), ...o } as any);
  return { db, run, drafted, briefs };
}

const entry = (id: string, o: Record<string, unknown> = {}) => ({ briefing_id: id, version: 2, next_version: 3, gate: "G2-PANEL", blockers: [], required_edits: [], parked: false, ...o });

describe("FDY-340 --requeue", () => {
  it("parses --requeue and --ids on any lane; rejects --census", () => {
    expect(parseArgs(["--lane", "companies", "--requeue", "--ids", "aaaa,bbbb"])).toMatchObject({ requeue: true, ids: ["aaaa", "bbbb"] });
    expect(parseArgs(["--lane", "states", "--requeue"])).toMatchObject({ requeue: true, lane: "states" });
    expect(() => parseArgs(["--lane", "companies", "--requeue", "--census"])).toThrow(/exclusive/);
  });

  it("drafts requeued briefs at next_version, skipping parked, thin and already-staged ones; requeue survives", async () => {
    const ids = ["aaaa0000-0000-4000-8000-000000000001", "bbbb0000-0000-4000-8000-000000000002", "cccc0000-0000-4000-8000-000000000003", "dddd0000-0000-4000-8000-000000000004"];
    const requeue = [entry(ids[0]), entry(ids[1], { parked: true }), entry(ids[2]), entry(ids[3])];
    const h = setup(requeue, [{ briefing_id: ids[2], version: 3, kind: "draft" }]);
    const s = await h.run({ redraftRequeued: true });
    expect(h.drafted.map((b) => b.key)).toEqual(["alpha"]);
    expect(h.db.writes.versions.map((v: any) => [v.briefing_id, v.version])).toEqual([[ids[0], 3]]);
    expect(s.requeue_redraft).toEqual([{ briefing_id: ids[0], version: 3 }]);
    expect((await h.db.getLane("companies")).cursor.requeue).toEqual(requeue);
  });

  it("--ids narrows by id prefix; without --requeue requeued briefs are still left alone", async () => {
    const ids = ["aaaa0000-0000-4000-8000-000000000001", "cccc0000-0000-4000-8000-000000000003"];
    const h = setup([entry(ids[0]), entry(ids[1])]);
    await h.run({ redraftRequeued: true, ids: ["cccc"] });
    expect(h.drafted.map((b) => b.key)).toEqual(["gamma"]);
    const h2 = setup([entry(ids[0]), entry(ids[1])]);
    await h2.run();
    expect(h2.drafted.map((b) => b.key)).not.toContain("alpha");
  });

  it("states lane: redrafts non-parked requeue entries at next_version without moving the id cursor", async () => {
    const st = (id: string, j: string) => ({ id, title: j, tier: "standard", status: "draft", briefing_type: "jurisdiction", version: 1, page_target: 6, company_id: null, institution_id: null, jurisdiction_id: j, key: j });
    const ids = ["0f7921e2-0000-4000-8000-000000000001", "1a3ac7e1-0000-4000-8000-000000000002", "262e7f05-0000-4000-8000-000000000003"];
    const briefs = [st(ids[0], "US-TX"), st(ids[1], "US-TN"), st(ids[2], "US-IN")];
    const requeue = [entry(ids[0]), entry(ids[1], { parked: true }), entry(ids[2])];
    const db = createFixtureDb({ lanes: [{ lane: "states", daily_quota: 8, cursor: { last_id: ids[2], requeue }, blocked_reason: null }] as any, briefings: briefs, versions: [{ briefing_id: ids[2], version: 3, kind: "draft" }] } as any);
    const drafted: any[] = [];
    const s = await runLane({ lane: "states", quota: 8, redraftRequeued: true, db, statuslog: createStatusLog({ token: undefined, now: NOW, out: () => {} }), now: NOW, out: () => {},
      generate: async (b: any) => { drafted.push(b); return gen(b); } } as any);
    expect(drafted.map((b) => b.key)).toEqual(["US-TX"]);
    expect(db.writes.versions.map((v: any) => [v.briefing_id, v.version])).toEqual([[ids[0], 3]]);
    expect(s.requeue_redraft).toEqual([{ briefing_id: ids[0], version: 3 }]);
    const lane = await db.getLane("states");
    expect(lane.cursor.last_id).toBe(ids[2]);
    // two entries for one brief (v2→3 then v3→4): only the highest next_version is drafted
    const db2 = createFixtureDb({ lanes: [{ lane: "states", daily_quota: 8, cursor: { requeue: [entry(ids[0]), entry(ids[0], { version: 3, next_version: 4, gate: "G1-AUTO" })] }, blocked_reason: null }] as any, briefings: briefs, versions: [{ briefing_id: ids[0], version: 3, kind: "draft" }] } as any);
    const s2 = await runLane({ lane: "states", quota: 8, redraftRequeued: true, db: db2, statuslog: createStatusLog({ token: undefined, now: NOW, out: () => {} }), now: NOW, out: () => {}, generate: gen } as any);
    expect(s2.requeue_redraft).toEqual([{ briefing_id: ids[0], version: 4 }]);
    expect(lane.cursor.requeue).toEqual(requeue);
  });
});
