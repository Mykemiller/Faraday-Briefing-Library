// FDY-579 — resolve the Director Room context for a request (server only).
import "server-only";
import { viewerIdentity } from "@/lib/viewer";
import { supabaseAdmin } from "@/lib/supabase/admin";
import { createSupabaseStore } from "./store";
import { fixtureStore } from "./fixtures";
import { directorAccess, directorConfig, type DirectorContext } from "./service";

export async function directorContext(): Promise<DirectorContext> {
  const config = directorConfig();
  if (config.fixtures) return { config, verifiedEmail: null, store: fixtureStore() };
  const { verifiedEmail } = await viewerIdentity();
  // Only build the service-role client once the room is switched on and there is an identity to check.
  const store = config.enabled && verifiedEmail ? createSupabaseStore(supabaseAdmin()) : createSupabaseStore(nullClient);
  return { config, verifiedEmail, store };
}

/** Resolve context and access together; callers notFound() unless allowed. */
export async function directorGate() {
  const ctx = await directorContext();
  const access = await directorAccess(ctx);
  return { ctx, access };
}

// A client that refuses everything: used when the room is off or the visitor is anonymous, so no
// service-role client is ever constructed for a request that cannot pass the gate.
const nullClient = {
  from: () => { throw new Error("director room closed"); },
  rpc: () => { throw new Error("director room closed"); },
};
