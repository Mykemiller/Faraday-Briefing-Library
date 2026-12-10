// FDY-579 — the two DirectorStore implementations.
//
// createSupabaseStore: a service-role client. Every write goes through an RPC that re-checks the
//   allow-list inside the database (bl_director_publish / bl_director_feedback_add), so the app is never
//   the only line of defence. Reads come from v_bl_director_queue, bl4_briefs and bl_director_feedback,
//   all deny-all to anon/authenticated (RLS + revoked grants).
// createFixtureStore: an in-memory mirror of the same rules for tests and opt-in Vercel previews.
//   It never talks to a database.
import type { ActionResult, DirectorStore, FeedbackEntry, ItemDetail, QueueItem } from "./model";
import { FEEDBACK_MAX, PUBLISH_CONFIRMATION, linkSuperseded, rowToItem } from "./model";

type Client = {
  from: (t: string) => any;
  rpc: (fn: string, args: Record<string, unknown>) => PromiseLike<{ data: any; error: any }>;
};

export function createSupabaseStore(client: Client): DirectorStore {
  const rpc = async (fn: string, args: Record<string, unknown>) => {
    const { data, error } = await client.rpc(fn, args);
    if (error) throw Object.assign(new Error(error.message ?? String(error)), { code: error.code });
    return data;
  };
  return {
    kind: "supabase",
    async isReviewer(email) {
      return (await rpc("bl_director_is_reviewer", { p_email: email })) === true;
    },
    async listQueue() {
      const { data, error } = await client.from("v_bl_director_queue").select("*").order("queue_position", { ascending: true });
      if (error) throw new Error(error.message);
      return linkSuperseded((data ?? []).map(rowToItem));
    },
    async getItem(id) {
      const { data: q, error } = await client.from("v_bl_director_queue").select("*").eq("bl4_brief_id", id).maybeSingle();
      if (error) throw new Error(error.message);
      if (!q) return null;
      const { data: b, error: e2 } = await client.from("bl4_briefs").select("html, card_html").eq("id", id).maybeSingle();
      if (e2) throw new Error(e2.message);
      const { data: f, error: e3 } = await client
        .from("bl_director_feedback")
        .select("id, reviewer_email, comment, status, created_at")
        .eq("bl4_brief_id", id)
        .order("created_at", { ascending: false });
      if (e3) throw new Error(e3.message);
      const item = rowToItem(q);
      // FDY-594: a superseded version points at the newest bl4 row of the same briefing at the live version.
      if (item.state === "superseded" && item.briefingId && item.liveVersion != null) {
        const { data: n, error: e4 } = await client
          .from("bl4_briefs")
          .select("id, version")
          .eq("briefing_id", item.briefingId)
          .eq("version", item.liveVersion)
          .order("created_at", { ascending: false })
          .limit(1)
          .maybeSingle();
        if (e4) throw new Error(e4.message);
        if (n?.id) item.supersededBy = { bl4BriefId: n.id, version: Number(n.version) };
      }
      return {
        ...item,
        html: b?.html ?? null,
        cardHtml: b?.card_html ?? null,
        feedback: (f ?? []).map((r: any) => ({ id: r.id, reviewerEmail: r.reviewer_email, comment: r.comment, status: r.status, createdAt: r.created_at })),
      };
    },
    async publish(id, email, confirm) {
      return (await rpc("bl_director_publish", { p_bl4_brief_id: id, p_reviewer_email: email, p_confirm: confirm })) as ActionResult;
    },
    async addFeedback(id, email, comment, key) {
      const r = await rpc("bl_director_feedback_add", { p_bl4_brief_id: id, p_reviewer_email: email, p_comment: comment, p_idempotency_key: key });
      return (r?.ok && r.feedback_id ? { ...r, feedbackId: r.feedback_id } : r) as ActionResult;
    },
  };
}

export interface FixtureItem extends Omit<ItemDetail, "feedback" | "state" | "openFeedback" | "totalFeedback" | "lastFeedbackAt" | "supersededBy" | "liveVersion"> {
  /** The live briefings.version; omitted = this item is the live version. */
  liveVersion?: number | null;
  feedback?: FeedbackEntry[];
}

/**
 * In-memory store with the same rules as the SQL functions: allow-list check first, explicit
 * confirmation, one publish per item (replays after), no publish while feedback is open or G3 is not
 * PASS, feedback idempotent per key and refused once published. `writes` records what happened.
 */
export function createFixtureStore(opts: { reviewers: string[]; items: FixtureItem[]; now?: () => Date }) {
  const now = opts.now ?? (() => new Date());
  const reviewers = new Set(opts.reviewers.map((e) => e.trim().toLowerCase()));
  const items = new Map<string, FixtureItem & { feedback: FeedbackEntry[] }>(
    opts.items.map((i) => [i.bl4BriefId, { ...i, feedback: [...(i.feedback ?? [])] }]),
  );
  const publishLedger = new Map<string, ActionResult>();
  const keys = new Map<string, string>();
  const writes = { publishes: [] as { id: string; reviewer: string }[], signoffs: [] as { id: string; reviewer: string }[], feedback: [] as { id: string; reviewer: string; comment: string }[] };
  let seq = 0;
  const norm = (e: string | null | undefined) => (e ?? "").trim().toLowerCase();

  // A fixture without liveVersion is taken to be the live version (pre-FDY-594 fixtures).
  const liveOf = (i: FixtureItem) => (i.liveVersion === undefined ? i.version : i.liveVersion);
  const stateOf = (i: FixtureItem & { feedback: FeedbackEntry[] }): QueueItem["state"] => {
    const live = liveOf(i);
    // Mirrors v_bl_director_queue.director_state (FDY-579 + FDY-594), same precedence.
    if (i.liveStatus === "published" && (live ?? i.version) >= i.version) return "published";
    if (live != null && i.version < live) return "superseded";
    if (i.feedback.some((f) => f.status === "open")) return "changes_requested";
    if (i.g3Result === "PASS" && i.version === live) return "ready";
    if (i.g3Result === "PASS") return "not_in_library";
    if (i.g3Result === "FAIL") return "fact_check_failed";
    if (i.g3Result === "ERROR") return "fact_check_error";
    return "awaiting_fact_check";
  };
  const view = (i: FixtureItem & { feedback: FeedbackEntry[] }): ItemDetail => {
    const open = i.feedback.filter((f) => f.status === "open").length;
    return {
      ...i,
      liveVersion: liveOf(i),
      openFeedback: open,
      totalFeedback: i.feedback.length,
      lastFeedbackAt: i.feedback[0]?.createdAt ?? null,
      state: stateOf(i),
      supersededBy: null,
      feedback: [...i.feedback],
    };
  };

  const store: DirectorStore & { writes: typeof writes } = {
    kind: "fixture",
    writes,
    async isReviewer(email) {
      return reviewers.has(norm(email));
    },
    async listQueue() {
      const all = linkSuperseded([...items.values()].map(view)) as ItemDetail[];
      // Same ordering idea as the view: undecided first, template pinned, then oldest G1 pass.
      return all.sort(
        (a, b) =>
          Number(a.state === "published") - Number(b.state === "published") ||
          Number(b.source === "template") - Number(a.source === "template") ||
          String(a.g1PassedAt ?? "").localeCompare(String(b.g1PassedAt ?? "")),
      ).map(({ html, cardHtml, feedback, ...q }) => q);
    },
    async getItem(id) {
      const i = items.get(id);
      if (!i) return null;
      const v = view(i);
      return v.state === "superseded" ? (linkSuperseded([...items.values()].map(view)).find((x) => x.bl4BriefId === id) as ItemDetail) : v;
    },
    async publish(id, email, confirm) {
      const reviewer = norm(email);
      if (!reviewers.has(reviewer)) return { ok: false, reason: "not_authorized" };
      if (confirm !== PUBLISH_CONFIRMATION) return { ok: false, reason: "not_confirmed" };
      const prior = publishLedger.get(id);
      if (prior) return { ...prior, replayed: true };
      const i = items.get(id);
      if (!i) return { ok: false, reason: "not_found" };
      if (!i.briefingId) return { ok: false, reason: "no_briefing_row" };
      if (i.liveStatus === "published" && (liveOf(i) ?? i.version) >= i.version) return { ok: false, reason: "already_published" };
      if (i.feedback.some((f) => f.status === "open")) return { ok: false, reason: "changes_requested" };
      if (i.g3Result !== "PASS") return { ok: false, reason: `g3_${(i.g3Result || "running").toLowerCase()}` };
      // Same version guard as bl_director_publish: only the live version can publish.
      if (liveOf(i) !== i.version) return { ok: false, reason: "version_mismatch", live_version: liveOf(i), brief_version: i.version };
      writes.signoffs.push({ id, reviewer });
      i.signed = true;
      i.signedBy = reviewer;
      i.liveStatus = "published";
      i.publishedAt = now().toISOString();
      writes.publishes.push({ id, reviewer });
      const res: ActionResult = { ok: true, published: true, bl4_brief_id: id, briefing_id: i.briefingId, version: i.version, reviewer, published_at: i.publishedAt };
      publishLedger.set(id, res);
      return res;
    },
    async addFeedback(id, email, comment, key) {
      const reviewer = norm(email);
      const txt = (comment ?? "").trim();
      const k = (key ?? "").trim();
      if (!reviewers.has(reviewer)) return { ok: false, reason: "not_authorized" };
      if (!txt) return { ok: false, reason: "empty_comment" };
      if (txt.length > FEEDBACK_MAX) return { ok: false, reason: "comment_too_long" };
      if (k.length < 8) return { ok: false, reason: "bad_idempotency_key" };
      const existing = keys.get(k);
      if (existing) return { ok: true, feedbackId: existing, replayed: true };
      const i = items.get(id);
      if (!i) return { ok: false, reason: "not_found" };
      if (publishLedger.has(id) || i.liveStatus === "published") return { ok: false, reason: "already_published" };
      const fid = `fb-${String(++seq).padStart(4, "0")}`;
      i.feedback.unshift({ id: fid, reviewerEmail: reviewer, comment: txt, status: "open", createdAt: now().toISOString() });
      keys.set(k, fid);
      writes.feedback.push({ id, reviewer, comment: txt });
      return { ok: true, feedbackId: fid, changes_requested: true };
    },
  };
  return store;
}
