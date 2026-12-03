// FDY-579 — Collections Director Room: types, the store interface, and pure helpers.
// Pure: no next/* or @clerk/* imports, so Vitest loads it directly.
//
// The room is the human front end for machinery that already exists in the database:
//   v_bl_director_queue      (FDY-579) = v_bl4_signoff_queue (BL4-07) + title, live status, feedback
//   bl_director_publish      (FDY-579) signs via bl4_sign_brief (BL4-07), promotes/snapshots, publishes
//   bl_director_feedback_add (FDY-579) stores a comment; open feedback = "changes requested"
//   bl_director_is_reviewer  (FDY-579) the allow-list (estate owner or product_access role 'director')

export type DirectorState = "ready" | "awaiting_fact_check" | "fact_check_failed" | "changes_requested" | "published";

export interface QueueItem {
  bl4BriefId: string;
  title: string;
  company: string | null;
  tier: string;
  asOf: string | null;
  version: number;
  briefingId: string | null;
  source: "engine" | "template" | string;
  g1Result: string | null;
  g1PassedAt: string | null;
  g3Result: string; // PASS | FAIL | running
  openFindings: number;
  signed: boolean;
  signedBy: string | null;
  cardReady: boolean;
  htmlReady: boolean;
  liveStatus: string | null;
  publishedAt: string | null;
  openFeedback: number;
  totalFeedback: number;
  lastFeedbackAt: string | null;
  state: DirectorState;
}

export interface FeedbackEntry {
  id: string;
  reviewerEmail: string;
  comment: string;
  status: "open" | "addressed";
  createdAt: string;
}

export interface ItemDetail extends QueueItem {
  html: string | null;
  cardHtml: string | null;
  feedback: FeedbackEntry[];
}

/** What a publish or feedback call returns: the RPC's jsonb, typed. */
export type ActionResult =
  | { ok: true; replayed?: boolean; published?: boolean; feedbackId?: string; [k: string]: unknown }
  | { ok: false; reason: string; [k: string]: unknown };

/** One interface, two implementations: Supabase (production) and an in-memory fixture (tests, preview). */
export interface DirectorStore {
  kind: "supabase" | "fixture";
  isReviewer(email: string): Promise<boolean>;
  listQueue(): Promise<QueueItem[]>;
  getItem(bl4BriefId: string): Promise<ItemDetail | null>;
  publish(bl4BriefId: string, reviewerEmail: string, confirm: string): Promise<ActionResult>;
  addFeedback(bl4BriefId: string, reviewerEmail: string, comment: string, idempotencyKey: string): Promise<ActionResult>;
}

export const PUBLISH_CONFIRMATION = "PUBLISH";
export const FEEDBACK_MAX = 10000;
export const UUID_RE = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;

export const STATE_LABEL: Record<DirectorState, string> = {
  ready: "Ready to publish",
  awaiting_fact_check: "Fact check running",
  fact_check_failed: "Fact check failed",
  changes_requested: "Changes requested",
  published: "Published",
};

/** Plain-English text for every refusal reason the RPCs (or the service layer) can return. */
export function reasonText(reason: string): string {
  const map: Record<string, string> = {
    not_authorized: "You are not on the reviewer list for this room.",
    signed_out: "Your sign-in expired before this reached the server. Reload the page and try again; nothing was changed.",
    not_confirmed: "Publishing needs an explicit confirmation.",
    not_found: "That briefing is no longer in the queue.",
    no_briefing_row: "This briefing has no library row to publish yet.",
    already_published: "This briefing is already published.",
    changes_requested: "Open feedback is waiting on this version; it cannot be published until the pipeline addresses it.",
    g3_fail: "The fact check failed for this version, so it cannot be published.",
    g3_running: "The fact check has not finished yet.",
    version_mismatch: "The version you read is no longer the version in the library.",
    version_already_signed: "Another copy of this briefing version has already been signed.",
    empty_comment: "Write the feedback before sending it.",
    comment_too_long: `Feedback is limited to ${FEEDBACK_MAX.toLocaleString("en-US")} characters.`,
    bad_idempotency_key: "The form expired; reload and try again.",
    bad_id: "That is not a valid briefing id.",
    error: "Something went wrong; nothing was changed.",
  };
  return map[reason] ?? `Not done (${reason}).`;
}

/** Why the Publish button is disabled for this item, or null when it may be pressed. */
export function publishBlocker(item: Pick<QueueItem, "state">): string | null {
  switch (item.state) {
    case "ready": return null;
    case "published": return reasonText("already_published");
    case "changes_requested": return reasonText("changes_requested");
    case "fact_check_failed": return reasonText("g3_fail");
    default: return reasonText("g3_running");
  }
}

/** Items still awaiting a decision (everything not yet published), queue order preserved. */
export const awaiting = (items: QueueItem[]) => items.filter((i) => i.state !== "published");

/** Map one v_bl_director_queue row to a QueueItem. */
export function rowToItem(r: Record<string, any>): QueueItem {
  return {
    bl4BriefId: r.bl4_brief_id,
    title: r.title ?? r.company ?? "Untitled briefing",
    company: r.company ?? null,
    tier: r.tier ?? "standard",
    asOf: r.as_of ?? null,
    version: Number(r.version ?? 1),
    briefingId: r.briefing_id ?? null,
    source: r.source ?? "engine",
    g1Result: r.g1_result ?? null,
    g1PassedAt: r.g1_passed_at ?? null,
    g3Result: r.g3_result ?? "running",
    openFindings: Number(r.open_findings ?? 0),
    signed: Boolean(r.signed),
    signedBy: r.signed_by ?? null,
    cardReady: Boolean(r.card_ready),
    htmlReady: Boolean(r.html_ready),
    liveStatus: r.live_status ?? null,
    publishedAt: r.published_at ?? null,
    openFeedback: Number(r.open_feedback ?? 0),
    totalFeedback: Number(r.total_feedback ?? 0),
    lastFeedbackAt: r.last_feedback_at ?? null,
    state: (r.director_state ?? "awaiting_fact_check") as DirectorState,
  };
}
