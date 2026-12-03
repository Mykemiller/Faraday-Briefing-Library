// FDY-579 — who may enter the Collections Director Room, and the two actions, checked server-side.
// Pure apart from the injected store: no next/* or @clerk/* imports, so Vitest loads it directly.
//
// Access is decided in three layers, all of which must say yes:
//   1. The room is switched on: DIRECTOR_ROOM=1 (production switch, Myke's) — or, OFF production only,
//      DIRECTOR_ROOM_FIXTURES=1 (an in-memory fixture room for previews and local runs).
//   2. The visitor has a verified identity (Clerk's verified primary email; the fixture reviewer in
//      fixture mode).
//   3. The allow-list says yes: bl_director_is_reviewer(email) in the database.
// Anything else ⇒ the page answers 404 (notFound), so the room's existence is not disclosed.
// Every action re-runs the same check before it touches the store, and the RPC checks again inside.
import type { ActionResult, DirectorStore } from "./model";
import { UUID_RE } from "./model";

type Env = Record<string, string | undefined>;

export const FIXTURE_REVIEWER = "reviewer@fixture.invalid";

export interface DirectorConfig {
  /** The room answers at all. */
  enabled: boolean;
  /** In-memory fixture store + fixture reviewer identity (never in production). */
  fixtures: boolean;
}

export function isProductionEnv(env: Env): boolean {
  return env.VERCEL_ENV === "production" || (env.VERCEL_ENV === undefined && env.NODE_ENV === "production" && env.VERCEL === "1");
}

export function directorConfig(env: Env = process.env): DirectorConfig {
  const fixtures = env.DIRECTOR_ROOM_FIXTURES === "1" && !isProductionEnv(env);
  const enabled = fixtures || env.DIRECTOR_ROOM === "1";
  return { enabled, fixtures };
}

export type AccessReason = "ok" | "disabled" | "no_identity" | "not_reviewer" | "error";
export interface DirectorAccess {
  allowed: boolean;
  reason: AccessReason;
  email: string | null;
}

export interface DirectorContext {
  config: DirectorConfig;
  /** The verified email of the visitor (Clerk primary + verified), or null. */
  verifiedEmail: string | null;
  /** True when a Clerk session exists at all (even with an unverified email). */
  signedIn?: boolean;
  store: DirectorStore;
}

/** Never throws: a store error is a denial ("error"), not an open door. */
export async function directorAccess(ctx: DirectorContext): Promise<DirectorAccess> {
  if (!ctx.config.enabled) return { allowed: false, reason: "disabled", email: null };
  const email = ctx.config.fixtures ? FIXTURE_REVIEWER : ctx.verifiedEmail?.trim().toLowerCase() || null;
  if (!email) return { allowed: false, reason: "no_identity", email: null };
  try {
    const ok = await ctx.store.isReviewer(email);
    return ok ? { allowed: true, reason: "ok", email } : { allowed: false, reason: "not_reviewer", email };
  } catch {
    return { allowed: false, reason: "error", email };
  }
}

async function guarded(ctx: DirectorContext, id: string, act: (email: string) => Promise<ActionResult>): Promise<ActionResult> {
  const access = await directorAccess(ctx);
  // A signed-out (or expired-session) click is not a reviewer refusal: say so, so a real reviewer
  // knows to reload instead of being told they are off the list.
  if (access.reason === "no_identity") return { ok: false, reason: "signed_out" };
  if (!access.allowed || !access.email) return { ok: false, reason: "not_authorized" };
  if (!UUID_RE.test(id ?? "")) return { ok: false, reason: "bad_id" };
  try {
    return await act(access.email);
  } catch {
    return { ok: false, reason: "error" };
  }
}

/**
 * What a room page should do for a visitor the gate refused: send a signed-OUT visitor to sign-in (only
 * when the room is switched on, so a closed room stays an indistinguishable 404), otherwise 404. A
 * signed-in visitor who is refused always gets 404 — never a redirect loop back to sign-in.
 */
export function refusalAction(ctx: Pick<DirectorContext, "config" | "signedIn">, access: DirectorAccess): "allow" | "sign_in" | "not_found" {
  if (access.allowed) return "allow";
  if (ctx.config.enabled && !ctx.config.fixtures && access.reason === "no_identity" && !ctx.signedIn) return "sign_in";
  return "not_found";
}

/** A reviewer's Publish click. `confirm` must be the literal confirmation the UI sends after its dialog. */
export function publishBrief(ctx: DirectorContext, bl4BriefId: string, confirm: string): Promise<ActionResult> {
  return guarded(ctx, bl4BriefId, (email) => ctx.store.publish(bl4BriefId, email, confirm));
}

/** A reviewer's Provide-feedback submit. `idempotencyKey` is minted once per form draft by the client. */
export function submitFeedback(ctx: DirectorContext, bl4BriefId: string, comment: string, idempotencyKey: string): Promise<ActionResult> {
  return guarded(ctx, bl4BriefId, (email) => ctx.store.addFeedback(bl4BriefId, email, comment, idempotencyKey));
}
