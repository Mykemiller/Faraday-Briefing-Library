// FDY-591 (ADM-1.7i) — the Faraday beta access gate decided in Edge middleware, BEFORE any /library
// route renders.
//
// WHY: in the App Router a layout and its page render in parallel. When src/app/library/layout.tsx
// returns <GatePage/>, the page's server component still runs and its RSC payload streams to the refused
// visitor. So the decision now also runs in src/middleware.ts: on a refusal the request is REWRITTEN (not
// redirected; the address bar keeps the deep link) to the internal gate route /_faraday-gate, which renders
// only the vendored GatePage. The layout gate stays as defence in depth (FDY-591 D2).
//
// The view (and the email, when known) travel to that route in REQUEST headers set here, never in the URL.
// Any copy of those headers the client sent is stripped first, on every request middleware sees, so they
// cannot be spoofed.
//
// Runtime: Next 14 middleware runs on Edge. The vendored server code (fetch only, no node:* imports) is
// imported as is; nothing is copied or edited (FDY-591 D3/D4). Policies are exactly the layout's
// (src/lib/faradayGate.ts): mode "open" passes with no identity lookup; a probe error passes through unless
// FARADAY_GATE_ENFORCE === "1"; real denials are always honoured.
//
// Pure apart from injected deps: no next/* or @clerk/* imports, so Vitest loads it directly.

import { gateView, type GateView } from "./faraday-gate/core.ts";
import { appMode, checkAccess, type GateServerConfig } from "./faraday-gate/server/check.ts";
import { readCookie, resolveIdentity } from "./faraday-gate/server/identity.ts";
import type { GuardResult, guardRoute } from "./faraday-gate/server/guard.ts";
import { guardLibrary, type GuardDeps, type LibraryGuardResult } from "./faradayGate";

/** The internal route a refused request is rewritten to (src/app/%5Ffaraday-gate/page.tsx). */
export const GATE_ROUTE = "/_faraday-gate";
/** Request header carrying the gate view to GATE_ROUTE. Set only by middleware. */
export const GATE_VIEW_HEADER = "x-faraday-gate-view";
/** Request header carrying the signed-in email (URI-encoded) to GATE_ROUTE. Set only by middleware. */
export const GATE_EMAIL_HEADER = "x-faraday-gate-email";
export const GATE_HEADERS = [GATE_VIEW_HEADER, GATE_EMAIL_HEADER] as const;

/** The denial views GatePage renders. "pass" is never sent. */
export const DENIAL_VIEWS = ["request", "expired", "waitlist", "unavailable"] as const;
export type DenialView = (typeof DENIAL_VIEWS)[number];

/**
 * Short paths next.config.mjs rewrites onto /library pages (libraryRewrites). Middleware runs BEFORE those
 * rewrites, so it sees the short path and must gate it too. A test asserts this list covers every
 * libraryRewrites source.
 */
const SHORT_EXACT = new Set(["/", "/cart", "/owned", "/blueprint"]);

/**
 * True for every path the /library layout gates today: /library and everything under it (shelf, reader,
 * cart, owned, blueprint, director, sign-in, sign-up — the layout has no carve-out), plus the short paths
 * rewritten onto those pages. Everything else (the gate's own /api/faraday-gate/*, /api/library/*, _next,
 * static files, the gate route itself) is not gated here.
 */
export function isGatedPath(pathname: string): boolean {
  const p = pathname.length > 1 && pathname.endsWith("/") ? pathname.slice(0, -1) : pathname;
  if (p === "/library" || p.startsWith("/library/")) return true;
  if (SHORT_EXACT.has(p)) return true;
  // /b/:slug — exactly one non-empty segment after /b/ (the rewrite's :slug).
  return /^\/b\/[^/]+$/.test(p);
}

export function isDenialView(v: unknown): v is DenialView {
  return typeof v === "string" && (DENIAL_VIEWS as readonly string[]).includes(v);
}

/**
 * The vendored guardRoute, with one difference: the app email is a THUNK, called only after the mode probe
 * says the gate is not open. That keeps mode "open" free of any identity lookup in middleware (where the
 * Clerk email costs a Backend API call), exactly like the layout. Every other step mirrors guardRoute line
 * for line; a test asserts both return the same result across modes, identities and errors.
 */
export function lazyEmailGuard(appEmail: () => Promise<string | null>): typeof guardRoute {
  return async (opts, cfg): Promise<GuardResult> => {
    const probe = await appMode(opts.app, cfg);
    if (probe.allowed && probe.reason === "open") {
      return { pass: true, entitlement: probe, view: "pass", email: null, identitySource: "none" };
    }
    let email: string | null = null;
    try {
      email = await appEmail();
    } catch {
      email = null;
    }
    const id = await resolveIdentity({ appEmail: email, gateToken: readCookie(opts.cookieHeader) }, cfg);
    const ent = id.email ? await checkAccess({ email: id.email, app: opts.app }, cfg) : probe;
    const view = gateView(ent, Boolean(id.email));
    return { pass: view === "pass", entitlement: ent, view, email: id.email, identitySource: id.source };
  };
}

export type GateDecision =
  | { action: "pass"; reason: "not_gated" | "allowed"; result?: LibraryGuardResult }
  | { action: "gate"; view: DenialView; email: string | null; result: LibraryGuardResult };

export interface DecisionDeps extends Omit<GuardDeps, "guard"> {
  cfg?: GateServerConfig;
}

/**
 * The middleware decision for one request. Paths outside the gated set pass with no network call at all.
 * Gated paths go through guardLibrary (same enforce policy and never-throw behaviour as the layout) with the
 * lazy-email guard above.
 */
export async function gateDecision(
  req: { pathname: string; cookieHeader: string | null; appEmail: () => Promise<string | null> },
  deps: DecisionDeps = {},
): Promise<GateDecision> {
  if (!isGatedPath(req.pathname)) return { action: "pass", reason: "not_gated" };
  const result = await guardLibrary(
    { cookieHeader: req.cookieHeader, appEmail: null },
    { ...deps, guard: lazyEmailGuard(req.appEmail) },
  );
  if (result.pass) return { action: "pass", reason: "allowed", result };
  const view: DenialView = isDenialView(result.view) ? result.view : "unavailable";
  return { action: "gate", view, email: result.email, result };
}

/** A copy of the incoming request headers with every gate header removed (anti-spoof). */
export function stripGateHeaders(incoming: Headers): Headers {
  const h = new Headers(incoming);
  for (const name of GATE_HEADERS) h.delete(name);
  return h;
}

export function hasGateHeaders(incoming: Headers): boolean {
  return GATE_HEADERS.some((n) => incoming.has(n));
}

/** Request headers for the rewrite to GATE_ROUTE: the client's copies stripped, then ours set. */
export function gateRequestHeaders(incoming: Headers, view: DenialView, email: string | null): Headers {
  const h = stripGateHeaders(incoming);
  h.set(GATE_VIEW_HEADER, view);
  // URI-encoded so a non-ASCII address can never make the header value invalid.
  if (email) h.set(GATE_EMAIL_HEADER, encodeURIComponent(email));
  return h;
}

/** Read the gate headers on GATE_ROUTE. Null view ⇒ the request did not come through middleware's rewrite. */
export function readGateHeaders(get: (name: string) => string | null): { view: DenialView | null; email: string | null } {
  const raw = get(GATE_VIEW_HEADER);
  const view = isDenialView(raw) ? raw : null;
  let email: string | null = null;
  const e = get(GATE_EMAIL_HEADER);
  if (e) {
    try {
      email = decodeURIComponent(e);
    } catch {
      email = null;
    }
  }
  return { view, email: view ? email : null };
}

export type { GateView };
