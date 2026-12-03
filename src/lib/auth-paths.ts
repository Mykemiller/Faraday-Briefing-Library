// FDY-579 follow-up: the Library's own Clerk sign-in / sign-up routes. Until now the app had no sign-in
// UI at all (Clerk ran as middleware only, no <ClerkProvider>), so no visitor could ever carry a verified
// Clerk email — which is what the Director Room (and every viewer lookup) reads.
export const SIGN_IN_PATH = "/library/sign-in";
export const SIGN_UP_PATH = "/library/sign-up";

/**
 * Where to send a visitor after signing in. Only same-site absolute paths are honoured (no scheme, no
 * protocol-relative `//host`, no backslash tricks); anything else falls back to the shelf.
 */
export function safeReturnPath(raw: string | string[] | undefined | null, fallback = "/library"): string {
  const v = Array.isArray(raw) ? raw[0] : raw;
  if (!v || typeof v !== "string") return fallback;
  if (!v.startsWith("/") || v.startsWith("//") || v.includes("\\") || /[\r\n]/.test(v)) return fallback;
  return v;
}

export function signInHref(returnTo?: string): string {
  const r = safeReturnPath(returnTo ?? null, "");
  return r ? `${SIGN_IN_PATH}?redirect_url=${encodeURIComponent(r)}` : SIGN_IN_PATH;
}
