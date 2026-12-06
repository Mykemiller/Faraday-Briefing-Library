// FDY-591 (ADM-1.7i) — the beta access gate decided in Edge middleware before any /library route renders.
// The decision (open / pass / every denial view / enforce policy), the gated-path set and its carve-outs,
// the gate-route exclusion, header anti-spoofing, equivalence with the vendored guardRoute, and the wiring
// (middleware composes with Clerk, rewrite not redirect, layout gate kept, Edge-safe imports).
import { describe, it, expect, beforeEach } from "vitest";
import fs from "node:fs";
import path from "node:path";
import { LIBRARY_GATE_APP } from "@/lib/faradayGate";
import {
  DENIAL_VIEWS, GATE_EMAIL_HEADER, GATE_ROUTE, GATE_VIEW_HEADER, gateDecision, gateRequestHeaders, hasGateHeaders,
  isDenialView, isGatedPath, lazyEmailGuard, readGateHeaders, stripGateHeaders,
} from "@/lib/faradayGateProxy";
import { clearGateCache, type GateServerConfig } from "@/lib/faraday-gate/server/check.ts";
import { guardRoute } from "@/lib/faraday-gate/server/guard.ts";
import { libraryRewrites } from "../../next.config.mjs";

const ROOT = path.resolve(__dirname, "../..");
const read = (p: string) => fs.readFileSync(path.join(ROOT, p), "utf8");
const URL_ = "https://ycadmmngkdhvpcsrcuaq.supabase.co";

type Handler = (url: string, body: Record<string, unknown> | null) => unknown;
function fakeFetch(handler: Handler) {
  const calls: { url: string; body: Record<string, unknown> | null }[] = [];
  const f = (async (url: string, init: RequestInit = {}) => {
    const body = init.body ? JSON.parse(String(init.body)) : null;
    calls.push({ url, body });
    const out = handler(url, body);
    if (out instanceof Response) return out;
    return new Response(JSON.stringify(out), { status: 200, headers: { "Content-Type": "application/json" } });
  }) as unknown as typeof fetch;
  return { f, calls };
}
const cfg = (f: typeof fetch): GateServerConfig => ({ supabaseUrl: URL_, serviceKey: "svc", anonKey: "anon", fetchImpl: f });
const missingRpc = () => new Response(JSON.stringify({ code: "PGRST202" }), { status: 404 });
const mode = (m: string, reason: string) => () => ({ allowed: false, reason, mode: m });

function thunk(value: string | null | Error) {
  const t = { calls: 0, fn: async () => { t.calls++; if (value instanceof Error) throw value; return value; } };
  return t;
}

describe("FDY-591 · gated paths, carve-outs and the gate route", () => {
  it("gates /library and everything under it, including the routes the layout gates today", () => {
    for (const p of [
      "/library", "/library/", "/library/b/some-brief-abc123", "/library/cart", "/library/owned", "/library/blueprint",
      "/library/director", "/library/director/3f1e0000-0000-4000-8000-000000000000", "/library/sign-in",
      "/library/sign-in/factor-one", "/library/sign-up", "/library/sign-up/verify-email-address",
    ]) expect(isGatedPath(p), p).toBe(true);
  });

  it("gates the short paths next.config rewrites onto /library pages (middleware runs before rewrites)", () => {
    for (const p of ["/", "/b/some-brief-abc123", "/cart", "/owned", "/blueprint", "/cart/"]) expect(isGatedPath(p), p).toBe(true);
    // Every libraryRewrites source, with :slug filled in, is gated.
    for (const r of libraryRewrites as { source: string }[]) {
      expect(isGatedPath(r.source.replace(":slug", "x-1")), r.source).toBe(true);
    }
  });

  it("does not gate the gate's own API, other APIs, Next internals, static files or the gate route", () => {
    for (const p of [
      "/api/faraday-gate/code", "/api/faraday-gate/verify", "/api/library/catalog", "/api/library/cart",
      "/_next/static/chunks/main.js", "/favicon.ico", GATE_ROUTE, "/_faraday-gate/x",
      "/b", "/b/", "/b/a/b", "/libraryx", "/library-old", "/cartx", "/terms", "/privacy",
    ]) expect(isGatedPath(p), p).toBe(false);
  });

  it("only the four denial views travel to the gate route", () => {
    expect([...DENIAL_VIEWS]).toEqual(["request", "expired", "waitlist", "unavailable"]);
    for (const v of DENIAL_VIEWS) expect(isDenialView(v)).toBe(true);
    for (const v of ["pass", "", "REQUEST", null, undefined, 1]) expect(isDenialView(v)).toBe(false);
  });
});

describe("FDY-591 · the middleware decision (injected fetch, no network)", () => {
  beforeEach(() => clearGateCache());

  it("a path outside the gate passes with no network call and no identity lookup", async () => {
    const { f, calls } = fakeFetch(mode("invite", "no_grant"));
    const email = thunk("reader@example.com");
    const d = await gateDecision({ pathname: "/api/library/catalog", cookieHeader: null, appEmail: email.fn }, { cfg: cfg(f), enforce: true });
    expect(d).toEqual({ action: "pass", reason: "not_gated" });
    expect(calls).toHaveLength(0);
    expect(email.calls).toBe(0);
  });

  it("open mode: one mode probe, no Clerk lookup, no Supabase Auth call, pass", async () => {
    const { f, calls } = fakeFetch(() => ({ allowed: true, reason: "open", mode: "open" }));
    const email = thunk("reader@example.com");
    const d = await gateDecision({ pathname: "/library/b/x-1", cookieHeader: "fgate_at=tok", appEmail: email.fn }, { cfg: cfg(f), enforce: true });
    expect(d.action).toBe("pass");
    expect(email.calls).toBe(0);
    expect(calls).toHaveLength(1);
    expect(calls[0].body).toEqual({ p_email: null, p_app: LIBRARY_GATE_APP });
  });

  it("open mode is cached: a second request makes no network call at all", async () => {
    const { f, calls } = fakeFetch(() => ({ allowed: true, reason: "open", mode: "open" }));
    await gateDecision({ pathname: "/library", cookieHeader: null, appEmail: thunk(null).fn }, { cfg: cfg(f) });
    await gateDecision({ pathname: "/cart", cookieHeader: null, appEmail: thunk(null).fn }, { cfg: cfg(f) });
    expect(calls).toHaveLength(1);
  });

  it("invite mode, signed out → gate, view request, no email", async () => {
    const { f } = fakeFetch(mode("invite", "signed_out"));
    const email = thunk(null);
    const d = await gateDecision({ pathname: "/", cookieHeader: null, appEmail: email.fn }, { cfg: cfg(f), enforce: false });
    expect(d).toMatchObject({ action: "gate", view: "request", email: null });
    expect(email.calls).toBe(1);
  });

  it("waitlist mode → gate, view waitlist", async () => {
    const { f } = fakeFetch(mode("waitlist", "waitlist_mode"));
    const d = await gateDecision({ pathname: "/library", cookieHeader: null, appEmail: thunk(null).fn }, { cfg: cfg(f) });
    expect(d).toMatchObject({ action: "gate", view: "waitlist" });
  });

  it("signed in with an expired grant → gate, view expired, carrying the email", async () => {
    const { f } = fakeFetch((_u, b) => (b?.p_email ? { allowed: false, reason: "expired", mode: "invite" } : { allowed: false, reason: "signed_out", mode: "invite" }));
    const d = await gateDecision({ pathname: "/library/owned", cookieHeader: null, appEmail: thunk("Reader@Example.com").fn }, { cfg: cfg(f) });
    expect(d).toMatchObject({ action: "gate", view: "expired", email: "reader@example.com" });
  });

  it("signed in without a grant → gate, view request, carrying the email", async () => {
    const { f } = fakeFetch(mode("invite", "no_grant"));
    const d = await gateDecision({ pathname: "/library", cookieHeader: null, appEmail: thunk("reader@example.com").fn }, { cfg: cfg(f) });
    expect(d).toMatchObject({ action: "gate", view: "request", email: "reader@example.com" });
  });

  it("unknown_app → gate, view unavailable (never softened)", async () => {
    const { f } = fakeFetch(() => ({ allowed: false, reason: "unknown_app", mode: null }));
    const d = await gateDecision({ pathname: "/library", cookieHeader: null, appEmail: thunk(null).fn }, { cfg: cfg(f), enforce: false });
    expect(d).toMatchObject({ action: "gate", view: "unavailable" });
  });

  it("probe error: passes through when FARADAY_GATE_ENFORCE is not '1', gate 'unavailable' when it is", async () => {
    const soft = await gateDecision({ pathname: "/library", cookieHeader: null, appEmail: thunk(null).fn }, { cfg: cfg(fakeFetch(missingRpc).f), enforce: false });
    expect(soft).toMatchObject({ action: "pass", reason: "allowed" });
    expect(soft.action === "pass" && soft.result?.failOpen).toBe(true);
    const hard = await gateDecision({ pathname: "/library", cookieHeader: null, appEmail: thunk(null).fn }, { cfg: cfg(fakeFetch(missingRpc).f), enforce: true });
    expect(hard).toMatchObject({ action: "gate", view: "unavailable" });
  });

  it("no Supabase env at all → pass through unless enforced (same as the layout)", async () => {
    const empty: GateServerConfig = { supabaseUrl: "", serviceKey: "" };
    expect((await gateDecision({ pathname: "/library", cookieHeader: null, appEmail: thunk(null).fn }, { cfg: empty, enforce: false })).action).toBe("pass");
    expect((await gateDecision({ pathname: "/library", cookieHeader: null, appEmail: thunk(null).fn }, { cfg: empty, enforce: true })).action).toBe("gate");
  });

  it("Clerk-verified email with a grant → pass, identity from the app, no gate-cookie lookup", async () => {
    const { f, calls } = fakeFetch((_u, b) => (b?.p_email === "reader@example.com" ? { allowed: true, reason: "grant", mode: "invite" } : { allowed: false, reason: "signed_out", mode: "invite" }));
    const d = await gateDecision({ pathname: "/library", cookieHeader: "fgate_at=tok", appEmail: thunk("reader@example.com").fn }, { cfg: cfg(f), enforce: true });
    expect(d.action).toBe("pass");
    expect(calls.some((c) => c.url.endsWith("/auth/v1/user"))).toBe(false);
  });

  it("gate cookie with a grant → pass, identity from the gate", async () => {
    const { f } = fakeFetch((url, b) => {
      if (url.endsWith("/auth/v1/user")) return { email: "reader@example.com" };
      return b?.p_email ? { allowed: true, reason: "grant", mode: "invite" } : { allowed: false, reason: "signed_out", mode: "invite" };
    });
    const d = await gateDecision({ pathname: "/library", cookieHeader: "fgate_at=tok", appEmail: thunk(null).fn }, { cfg: cfg(f), enforce: true });
    expect(d.action === "pass" && d.result?.identitySource).toBe("gate");
  });

  it("a failing Clerk lookup is treated as no app email (gate cookie fallback), never a crash", async () => {
    const { f } = fakeFetch(mode("invite", "signed_out"));
    const d = await gateDecision({ pathname: "/library", cookieHeader: null, appEmail: thunk(new Error("clerk down")).fn }, { cfg: cfg(f) });
    expect(d).toMatchObject({ action: "gate", view: "request", email: null });
  });
});

describe("FDY-591 · lazyEmailGuard mirrors the vendored guardRoute exactly", () => {
  const scenarios: [string, Handler, string | null, string | null][] = [
    ["open", () => ({ allowed: true, reason: "open", mode: "open" }), "a@b.co", "fgate_at=t"],
    ["invite signed out", mode("invite", "signed_out"), null, null],
    ["invite no grant", mode("invite", "no_grant"), "a@b.co", null],
    ["invite grant (app)", (_u, b) => (b?.p_email ? { allowed: true, reason: "grant", mode: "invite" } : { allowed: false, reason: "signed_out", mode: "invite" }), "a@b.co", null],
    ["invite grant (cookie)", (u, b) => (u.endsWith("/auth/v1/user") ? { email: "c@d.co" } : b?.p_email ? { allowed: true, reason: "grant", mode: "invite" } : { allowed: false, reason: "signed_out", mode: "invite" }), null, "fgate_at=t"],
    ["expired", (_u, b) => (b?.p_email ? { allowed: false, reason: "expired", mode: "invite" } : { allowed: false, reason: "signed_out", mode: "invite" }), "a@b.co", null],
    ["waitlist", mode("waitlist", "waitlist_mode"), null, null],
    ["unknown app", () => ({ allowed: false, reason: "unknown_app", mode: null }), null, null],
    ["rpc error", missingRpc, "a@b.co", null],
  ];
  for (const [name, handler, appEmail, cookie] of scenarios) {
    it(name, async () => {
      clearGateCache();
      const want = await guardRoute({ app: LIBRARY_GATE_APP, appEmail, cookieHeader: cookie }, cfg(fakeFetch(handler).f));
      clearGateCache();
      const got = await lazyEmailGuard(async () => appEmail)({ app: LIBRARY_GATE_APP, appEmail: null, cookieHeader: cookie }, cfg(fakeFetch(handler).f));
      expect(got).toEqual(want);
    });
  }
});

describe("FDY-591 · request headers (anti-spoof)", () => {
  it("strips every client copy of the gate headers", () => {
    const incoming = new Headers({ [GATE_VIEW_HEADER]: "request", [GATE_EMAIL_HEADER]: "evil%40x.co", cookie: "a=1", rsc: "1" });
    expect(hasGateHeaders(incoming)).toBe(true);
    const h = stripGateHeaders(incoming);
    expect(h.has(GATE_VIEW_HEADER) || h.has(GATE_EMAIL_HEADER)).toBe(false);
    expect([h.get("cookie"), h.get("rsc")]).toEqual(["a=1", "1"]);
    expect(hasGateHeaders(new Headers({ cookie: "a=1" }))).toBe(false);
  });

  it("the rewrite carries OUR view and email, replacing any spoofed copy", () => {
    const incoming = new Headers({ [GATE_VIEW_HEADER]: "waitlist", [GATE_EMAIL_HEADER]: "evil%40x.co" });
    const h = gateRequestHeaders(incoming, "request", null);
    expect(h.get(GATE_VIEW_HEADER)).toBe("request");
    expect(h.has(GATE_EMAIL_HEADER)).toBe(false);
    const withEmail = gateRequestHeaders(new Headers(), "expired", "rëader@example.com");
    expect(readGateHeaders((n) => withEmail.get(n))).toEqual({ view: "expired", email: "rëader@example.com" });
  });

  it("the gate route trusts only a valid view; no view means no email and a 404", () => {
    const get = (o: Record<string, string>) => (n: string) => o[n] ?? null;
    expect(readGateHeaders(get({}))).toEqual({ view: null, email: null });
    expect(readGateHeaders(get({ [GATE_VIEW_HEADER]: "pass" }))).toEqual({ view: null, email: null });
    expect(readGateHeaders(get({ [GATE_EMAIL_HEADER]: "a%40b.co" }))).toEqual({ view: null, email: null });
    expect(readGateHeaders(get({ [GATE_VIEW_HEADER]: "request", [GATE_EMAIL_HEADER]: "%E0%A4%A" }))).toEqual({ view: "request", email: null });
  });
});

describe("FDY-591 · wiring", () => {
  const mw = read("src/middleware.ts");
  const route = read("src/app/%5Ffaraday-gate/page.tsx");

  it("middleware keeps Clerk (same matcher) and composes the gate decision in its callback", () => {
    expect(mw).toMatch(/export default clerkMiddleware\(async \(auth, req\) =>/);
    expect(mw).toContain('matcher: ["/((?!_next|.*\\\\..*).*)", "/(api|trpc)(.*)"]');
    expect(mw).toMatch(/gateDecision\(/);
    expect(mw).toMatch(/NextResponse\.rewrite\(new URL\(GATE_ROUTE, req\.url\)/);
    expect(mw).toMatch(/request: \{ headers: gateRequestHeaders\(/);
    expect(mw).not.toMatch(/redirect\(/);
    // A passed request returns undefined, i.e. Clerk's own NextResponse.next(), exactly as before.
    expect(mw).toMatch(/return undefined;/);
  });

  it("the Clerk email in middleware is the verified primary address only (same as the layout)", () => {
    expect(mw).toMatch(/verifiedClerkEmail\(user\)/);
  });

  it("the gate route renders only GatePage with the layout's props, 404 without middleware's header", () => {
    expect(GATE_ROUTE).toBe("/_faraday-gate");
    expect(route).toMatch(/if \(!view\) notFound\(\);/);
    expect(route).toMatch(/<GatePage\s+app=\{LIBRARY_GATE_APP\}\s+appName=\{LIBRARY_GATE_APP_NAME\}\s+copy=\{LIBRARY_GATE_COPY\}\s+view=\{view\}\s+email=\{email\}/);
    expect(route).toMatch(/force-dynamic/);
  });

  it("the /library layout gate is kept as defence in depth (D2)", () => {
    const layout = read("src/app/library/layout.tsx");
    expect(layout).toMatch(/await guardLibrary\(/);
    expect(layout).toMatch(/<GatePage/);
  });

  it("everything middleware imports for the decision is Edge-safe (no node:* or Node built-ins)", () => {
    const files = [
      "src/middleware.ts", "src/lib/faradayGateProxy.ts", "src/lib/faradayGate.ts", "src/lib/faraday-gate/core.ts",
      "src/lib/faraday-gate/server/check.ts", "src/lib/faraday-gate/server/guard.ts", "src/lib/faraday-gate/server/identity.ts",
    ];
    for (const f of files) {
      const src = read(f);
      expect(src, f).not.toMatch(/from\s+["'](node:|fs|path|crypto|http|https|stream|buffer)["']/);
      expect(src, f).not.toMatch(/\bBuffer\./);
    }
  });

  it("the smoke script is wired into package.json", () => {
    const pkg = JSON.parse(read("package.json"));
    expect(pkg.scripts["smoke:gate"]).toBe("node scripts/faraday-gate-smoke.mjs");
  });
});
