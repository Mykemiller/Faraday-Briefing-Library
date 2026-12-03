// FDY-579 — resolve the Director Room context for a request (server only).
import "server-only";
import { viewerIdentity } from "@/lib/viewer";
import { supabaseAdmin } from "@/lib/supabase/admin";
import { createSupabaseStore } from "./store";
import { fixtureStore } from "./fixtures";
import { notFound, redirect } from "next/navigation";
import { signInHref } from "@/lib/auth-paths";
import { directorAccess, directorConfig, refusalAction, type DirectorContext } from "./service";

export async function directorContext(): Promise<DirectorContext> {
  const config = directorConfig();
  if (config.fixtures) return { config, verifiedEmail: null, store: fixtureStore() };
  if (!config.enabled) return { config, verifiedEmail: null, signedIn: false, store: createSupabaseStore(nullClient) };
  const { email, verifiedEmail } = await viewerIdentity();
  // Only build the service-role client once the room is switched on and there is an identity to check.
  const store = verifiedEmail ? createSupabaseStore(supabaseAdmin()) : createSupabaseStore(nullClient);
  return { config, verifiedEmail, signedIn: Boolean(email), store };
}

/** Resolve context and access together; callers notFound() unless allowed. */
export async function directorGate() {
  const ctx = await directorContext();
  const access = await directorAccess(ctx);
  return { ctx, access };
}

/** For room pages: allowed ⇒ the context; signed-out (room on) ⇒ redirect to sign-in and back; else 404. */
export async function requireDirector(returnTo: string) {
  const { ctx, access } = await directorGate();
  const act = refusalAction(ctx, access);
  if (act === "sign_in") redirect(signInHref(returnTo));
  if (act === "not_found") notFound();
  return { ctx, access };
}

// A client that refuses everything: used when the room is off or the visitor is anonymous, so no
// service-role client is ever constructed for a request that cannot pass the gate.
const nullClient = {
  from: () => { throw new Error("director room closed"); },
  rpc: () => { throw new Error("director room closed"); },
};

/**
 * Should the shelf show the "Director Room" rail link to this visitor? Exactly the room's own gate
 * (switch on + verified identity + allow-list), so the link appears only for people the room would
 * admit. Room off ⇒ false before any Clerk or database read. Never throws: any failure hides the
 * link rather than breaking the shelf.
 */
export async function directorEntryVisible(): Promise<boolean> {
  try {
    if (!directorConfig().enabled) return false;
    const { access } = await directorGate();
    return access.allowed;
  } catch {
    return false;
  }
}
