// FDY-579 — Collections Director Room: authorization denial, idempotent publish, feedback persistence,
// the Supabase store's RPC wiring, and the migration's safety properties.
import { describe, it, expect } from "vitest";
import fs from "node:fs";
import path from "node:path";
import { createFixtureStore, createSupabaseStore, type FixtureItem } from "@/lib/director/store";
import { FIXTURE_REVIEWER, directorAccess, directorConfig, publishBrief, submitFeedback, type DirectorContext } from "@/lib/director/service";
import { publishBlocker, reasonText, rowToItem } from "@/lib/director/model";
import { fixtureItems } from "@/lib/director/fixtures";

const REVIEWER = "director@faraday.test";
const READY = "11111111-1111-4111-8111-111111111111";
const FAILED = "22222222-2222-4222-8222-222222222222";
const RUNNING = "33333333-3333-4333-8333-333333333333";

const item = (id: string, g3: string, extra: Partial<FixtureItem> = {}): FixtureItem => ({
  bl4BriefId: id, title: `Brief ${id.slice(0, 4)}`, company: "Co", tier: "standard", asOf: "2026-12-01", version: 1,
  briefingId: id.replace(/^./, "9"), source: "engine", g1Result: "PASS", g1PassedAt: "2026-12-02T15:00:00Z", g3Result: g3,
  openFindings: 0, signed: false, signedBy: null, cardReady: true, htmlReady: true, liveStatus: "planned", publishedAt: null,
  html: "<p>brief</p>", cardHtml: "<p>card</p>", ...extra,
});
const newStore = () => createFixtureStore({ reviewers: [REVIEWER], items: [item(READY, "PASS"), item(FAILED, "FAIL"), item(RUNNING, "running")] });
const ctx = (store: ReturnType<typeof newStore>, email: string | null, env: Record<string, string> = { DIRECTOR_ROOM: "1" }): DirectorContext => ({
  config: directorConfig(env), verifiedEmail: email, store,
});

describe("FDY-579 · authorization denial", () => {
  it("is closed (404) when the room is not switched on, even for a reviewer", async () => {
    const a = await directorAccess(ctx(newStore(), REVIEWER, {}));
    expect(a).toMatchObject({ allowed: false, reason: "disabled" });
  });
  it("denies an anonymous visitor and a signed-in visitor who is not on the allow-list", async () => {
    expect((await directorAccess(ctx(newStore(), null))).reason).toBe("no_identity");
    expect((await directorAccess(ctx(newStore(), "someone@else.test"))).reason).toBe("not_reviewer");
  });
  it("admits an allow-listed reviewer (case and whitespace insensitive)", async () => {
    expect(await directorAccess(ctx(newStore(), "  Director@Faraday.TEST "))).toMatchObject({ allowed: true, email: REVIEWER });
  });
  it("treats an allow-list lookup error as a denial, never an open door", async () => {
    const s = newStore();
    s.isReviewer = async () => { throw new Error("db down"); };
    expect(await directorAccess(ctx(s, REVIEWER))).toMatchObject({ allowed: false, reason: "error" });
  });
  it("refuses both actions for a non-reviewer without touching the store", async () => {
    const s = newStore();
    expect(await publishBrief(ctx(s, "someone@else.test"), READY, "PUBLISH")).toEqual({ ok: false, reason: "not_authorized" });
    expect(await submitFeedback(ctx(s, "someone@else.test"), READY, "change it", "key-00000001")).toEqual({ ok: false, reason: "not_authorized" });
    expect(s.writes).toEqual({ publishes: [], signoffs: [], feedback: [] });
  });
  it("the store re-checks the allow-list itself (defence in depth, mirrors the RPC)", async () => {
    const s = newStore();
    expect(await s.publish(READY, "intruder@x.test", "PUBLISH")).toEqual({ ok: false, reason: "not_authorized" });
    expect(await s.addFeedback(READY, "intruder@x.test", "x", "key-00000001")).toEqual({ ok: false, reason: "not_authorized" });
  });
  it("fixture mode never opens in production, whatever the env says", () => {
    expect(directorConfig({ DIRECTOR_ROOM_FIXTURES: "1", VERCEL_ENV: "production" })).toEqual({ enabled: false, fixtures: false });
    expect(directorConfig({ DIRECTOR_ROOM_FIXTURES: "1", VERCEL_ENV: "preview" })).toEqual({ enabled: true, fixtures: true });
    expect(directorConfig({})).toEqual({ enabled: false, fixtures: false });
  });
  it("fixture mode admits only the fixture reviewer identity", async () => {
    const s = createFixtureStore({ reviewers: [FIXTURE_REVIEWER], items: [item(READY, "PASS")] });
    const c: DirectorContext = { config: { enabled: true, fixtures: true }, verifiedEmail: "anyone@x.test", store: s };
    expect(await directorAccess(c)).toMatchObject({ allowed: true, email: FIXTURE_REVIEWER });
  });
});

describe("FDY-579 · publish is confirmed and idempotent", () => {
  it("refuses without the explicit confirmation", async () => {
    const s = newStore();
    expect(await publishBrief(ctx(s, REVIEWER), READY, "yes")).toEqual({ ok: false, reason: "not_confirmed" });
    expect(s.writes.publishes).toHaveLength(0);
  });
  it("a double click publishes once; the second call replays the first result", async () => {
    const s = newStore();
    const [a, b] = await Promise.all([publishBrief(ctx(s, REVIEWER), READY, "PUBLISH"), publishBrief(ctx(s, REVIEWER), READY, "PUBLISH")]);
    const c = await publishBrief(ctx(s, REVIEWER), READY, "PUBLISH");
    expect(a).toMatchObject({ ok: true, published: true, reviewer: REVIEWER });
    expect([b, c].every((r) => r.ok && r.replayed === true)).toBe(true);
    expect(s.writes.publishes).toEqual([{ id: READY, reviewer: REVIEWER }]);
    expect(s.writes.signoffs).toEqual([{ id: READY, reviewer: REVIEWER }]);
    const after = await s.getItem(READY);
    expect(after).toMatchObject({ state: "published", liveStatus: "published", signed: true, signedBy: REVIEWER });
  });
  it("records reviewer identity and timestamp on the sign-off", async () => {
    const s = createFixtureStore({ reviewers: [REVIEWER], items: [item(READY, "PASS")], now: () => new Date("2026-12-03T02:00:00Z") });
    const r = await publishBrief(ctx(s, REVIEWER), READY, "PUBLISH");
    expect(r).toMatchObject({ reviewer: REVIEWER, published_at: "2026-12-03T02:00:00.000Z" });
  });
  it("will not publish a version whose fact check failed or is still running", async () => {
    const s = newStore();
    expect(await publishBrief(ctx(s, REVIEWER), FAILED, "PUBLISH")).toEqual({ ok: false, reason: "g3_fail" });
    expect(await publishBrief(ctx(s, REVIEWER), RUNNING, "PUBLISH")).toEqual({ ok: false, reason: "g3_running" });
    expect(s.writes.publishes).toHaveLength(0);
  });
  it("rejects a malformed id before reaching the store", async () => {
    expect(await publishBrief(ctx(newStore(), REVIEWER), "not-a-uuid", "PUBLISH")).toEqual({ ok: false, reason: "bad_id" });
  });
  it("the UI blocker matches the state", () => {
    expect(publishBlocker({ state: "ready" })).toBeNull();
    expect(publishBlocker({ state: "changes_requested" })).toBe(reasonText("changes_requested"));
    expect(publishBlocker({ state: "published" })).toBe(reasonText("already_published"));
  });
});

describe("FDY-579 · feedback persists and blocks publish", () => {
  it("stores the comment against the version, marks changes requested, and stays unpublished", async () => {
    const s = newStore();
    const r = await submitFeedback(ctx(s, REVIEWER), READY, "  Tighten the peer paragraph.  ", "key-00000001");
    expect(r).toMatchObject({ ok: true, changes_requested: true });
    const it1 = await s.getItem(READY);
    expect(it1).toMatchObject({ state: "changes_requested", liveStatus: "planned", openFeedback: 1 });
    expect(it1!.feedback[0]).toMatchObject({ comment: "Tighten the peer paragraph.", reviewerEmail: REVIEWER, status: "open" });
    expect(await publishBrief(ctx(s, REVIEWER), READY, "PUBLISH")).toEqual({ ok: false, reason: "changes_requested" });
    expect(s.writes.publishes).toHaveLength(0);
  });
  it("a double submit with the same key stores one comment", async () => {
    const s = newStore();
    await submitFeedback(ctx(s, REVIEWER), FAILED, "Fix the figures.", "key-00000002");
    const again = await submitFeedback(ctx(s, REVIEWER), FAILED, "Fix the figures.", "key-00000002");
    expect(again).toMatchObject({ ok: true, replayed: true });
    expect((await s.getItem(FAILED))!.feedback).toHaveLength(1);
  });
  it("is readable by the pipeline in queue form (open count + state)", async () => {
    const s = newStore();
    await submitFeedback(ctx(s, REVIEWER), FAILED, "Fix the figures.", "key-00000003");
    const q = await s.listQueue();
    expect(q.find((i) => i.bl4BriefId === FAILED)).toMatchObject({ state: "changes_requested", openFeedback: 1, totalFeedback: 1 });
  });
  it("refuses empty feedback and feedback on a published version", async () => {
    const s = newStore();
    expect(await submitFeedback(ctx(s, REVIEWER), READY, "   ", "key-00000004")).toEqual({ ok: false, reason: "empty_comment" });
    await publishBrief(ctx(s, REVIEWER), READY, "PUBLISH");
    expect(await submitFeedback(ctx(s, REVIEWER), READY, "late", "key-00000005")).toEqual({ ok: false, reason: "already_published" });
  });
});

describe("FDY-579 · Supabase store wiring", () => {
  function fakeClient(rpcData: Record<string, unknown>) {
    const calls: { fn: string; args: Record<string, unknown> }[] = [];
    return {
      calls,
      client: {
        from: () => { throw new Error("not used"); },
        rpc: async (fn: string, args: Record<string, unknown>) => { calls.push({ fn, args }); return { data: rpcData[fn], error: null }; },
      },
    };
  }
  it("publish and feedback go through the guarded RPCs with the reviewer's email", async () => {
    const { client, calls } = fakeClient({
      bl_director_is_reviewer: true,
      bl_director_publish: { ok: true, published: true },
      bl_director_feedback_add: { ok: true, feedback_id: "f1" },
    });
    const s = createSupabaseStore(client);
    const c: DirectorContext = { config: { enabled: true, fixtures: false }, verifiedEmail: REVIEWER, store: s };
    expect(await publishBrief(c, READY, "PUBLISH")).toEqual({ ok: true, published: true });
    expect(await submitFeedback(c, READY, "note", "key-00000006")).toMatchObject({ ok: true, feedbackId: "f1" });
    expect(calls.map((x) => x.fn)).toEqual(["bl_director_is_reviewer", "bl_director_publish", "bl_director_is_reviewer", "bl_director_feedback_add"]);
    expect(calls[1].args).toEqual({ p_bl4_brief_id: READY, p_reviewer_email: REVIEWER, p_confirm: "PUBLISH" });
    expect(calls[3].args).toEqual({ p_bl4_brief_id: READY, p_reviewer_email: REVIEWER, p_comment: "note", p_idempotency_key: "key-00000006" });
  });
  it("an RPC error becomes a refusal, not a crash", async () => {
    const s = createSupabaseStore({ from: () => null, rpc: async (fn: string) => (fn === "bl_director_is_reviewer" ? { data: true, error: null } : { data: null, error: { message: "boom" } }) });
    const c: DirectorContext = { config: { enabled: true, fixtures: false }, verifiedEmail: REVIEWER, store: s };
    expect(await publishBrief(c, READY, "PUBLISH")).toEqual({ ok: false, reason: "error" });
  });
  it("maps a v_bl_director_queue row", () => {
    expect(rowToItem({ bl4_brief_id: READY, title: "T", director_state: "ready", open_findings: 2, signed: false, version: 1 })).toMatchObject({ bl4BriefId: READY, state: "ready", openFindings: 2 });
  });
});

describe("FDY-579 · migration safety", () => {
  const dir = path.resolve(__dirname, "../../supabase/migrations");
  const file = fs.readdirSync(dir).find((f) => f.endsWith("_fdy579_director_room.sql"))!;
  const sql = fs.readFileSync(path.join(dir, file), "utf8");
  const code = sql.split("\n").filter((l) => !l.trim().startsWith("--")).join("\n");
  it("is additive: no DELETE, DROP or TRUNCATE", () => {
    expect(code).not.toMatch(/\b(delete|drop|truncate)\b/i);
  });
  it("keeps every director object away from anon/authenticated and re-checks the allow-list in each RPC", () => {
    expect(code).toMatch(/revoke all on function public\.bl_director_publish\(uuid, text, text\) from public, anon, authenticated/);
    expect(code).toMatch(/revoke all on table public\.bl_director_feedback\s+from public, anon, authenticated/);
    expect(code.match(/if not public\.bl_director_is_reviewer\(v_email\)/g)).toHaveLength(2);
    expect(code).toMatch(/create unique index if not exists bl_director_actions_one_publish_uq[\s\S]*where action = 'publish'/);
    expect(code).toMatch(/pg_advisory_xact_lock/);
  });
  it("never writes a sign-off except through bl4_sign_brief inside the reviewer's publish", () => {
    expect(code).not.toMatch(/insert into public\.briefing_signoff/i);
    expect(code.match(/bl4_sign_brief\(/g)).toHaveLength(1);
  });
});

describe("FDY-579 · fixtures", () => {
  it("cover every state but published and ship card html", () => {
    const states = new Set(fixtureItems().map((i) => i.g3Result));
    expect(states).toEqual(new Set(["PASS", "FAIL", "running"]));
    expect(fixtureItems().every((i) => i.cardHtml)).toBe(true);
  });
});
