#!/usr/bin/env node
// FDY-591 (ADM-1.7i) — end-to-end smoke for the Faraday beta access gate decided in middleware.
//
// It proves a refused visitor receives ONLY the gate page: no HTML and no RSC payload of the page they
// asked for. Steps:
//   1. a mock Supabase on 127.0.0.1:54404 answers estate_entitled (mode switchable) and the shelf reads
//      (one sentinel briefing, so the reader page has real content to leak);
//   2. `next build` against that mock (NEXT_PUBLIC_* are inlined at build time) with placeholder Clerk keys
//      in the right format (no Clerk network call is made: every request is signed out);
//   3. INVITE mode, no grant: every gated route, requested twice (plain GET and `RSC: 1`), must return the
//      gate (200) and NONE of a string only that page renders;
//   4. OPEN mode: every route renders exactly as before (page marker present, no gate), and the gate never
//      asked Supabase Auth for an identity.
// `next start` is spawned detached and only its own process group is killed.
//
// Usage: npm run smoke:gate            (build + run)
//        npm run smoke:gate -- --no-build   (reuse the last smoke build in .next)
import http from "node:http";
import { spawn, spawnSync } from "node:child_process";
import path from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const APP_PORT = Number(process.env.SMOKE_APP_PORT || 4104);
const MOCK_PORT = Number(process.env.SMOKE_MOCK_PORT || 54404);
// localhost, not 127.0.0.1: Clerk's middleware re-rewrites to the request origin, which `next start` knows as
// localhost; binding next to 127.0.0.1 only makes that internal rewrite fail as an external proxy.
const BASE = `http://localhost:${APP_PORT}`;
const NO_BUILD = process.argv.includes("--no-build");

// Placeholder Clerk keys: valid FORMAT only (pk_live_ + base64("<frontend api>$")). No session cookie is
// ever sent, so Clerk resolves every request as signed out without calling its API.
const CLERK_PK = "pk_live_" + Buffer.from("clerk.smoke.invalid$").toString("base64");

const ENV = {
  ...process.env,
  NODE_ENV: "production",
  NEXT_TELEMETRY_DISABLED: "1",
  NEXT_PUBLIC_SUPABASE_URL: `http://127.0.0.1:${MOCK_PORT}`,
  NEXT_PUBLIC_SUPABASE_ANON_KEY: "smoke-anon",
  SUPABASE_SERVICE_ROLE_KEY: "smoke-service",
  NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY: CLERK_PK,
  CLERK_SECRET_KEY: "sk_live_smoke",
  FARADAY_GATE_ENFORCE: "",
};

// ---------------------------------------------------------------- mock Supabase
const SENTINEL_TITLE = "FDY591 Smoke Sentinel Briefing";
const SENTINEL_ID = "a5910000-0000-4000-8000-000000000591";
const SENTINEL_SLUG = "fdy591-smoke-sentinel-briefing-a59100"; // briefingSlug(title, id)
const SENTINEL_ROW = {
  id: SENTINEL_ID, airtable_record_id: null, title: SENTINEL_TITLE, status: "planned", tier: null,
  sector_id: null, thread_id: null, theme_tags: ["SMK"], company_id: null, institution_id: null,
  jurisdiction_id: null, briefing_type: "theater", byline: null, hypothesis: null, contents: null,
  published_at: null, last_refreshed: null, updated_at: "2026-12-01T00:00:00Z",
};

const mock = { mode: "invite", calls: { entitled: 0, authUser: 0 } };

function entitlement(email) {
  if (mock.mode === "open") return { allowed: true, reason: "open", mode: "open" };
  return { allowed: false, reason: email ? "no_grant" : "signed_out", mode: mock.mode };
}

const server = http.createServer((req, res) => {
  let body = "";
  req.on("data", (c) => (body += c));
  req.on("end", () => {
    const url = new URL(req.url, "http://mock");
    const send = (status, json) => {
      res.writeHead(status, { "Content-Type": "application/json" });
      res.end(json === undefined ? "" : JSON.stringify(json));
    };
    if (req.method === "POST" && url.pathname === "/rest/v1/rpc/estate_entitled") {
      mock.calls.entitled++;
      let p = {};
      try { p = JSON.parse(body || "{}"); } catch { /* empty */ }
      return send(200, entitlement(p.p_email));
    }
    if (url.pathname === "/auth/v1/user") {
      mock.calls.authUser++;
      return send(401, { message: "invalid token" });
    }
    if (req.method === "GET" && url.pathname === "/rest/v1/briefings") {
      const offset = Number((req.headers["range"] || "0-").split("-")[0]) || 0;
      return send(200, offset === 0 ? [SENTINEL_ROW] : []);
    }
    if (req.method === "GET" && url.pathname === "/rest/v1/faraday_themes") {
      return send(200, url.searchParams.get("select")?.includes("active")
        ? [{ theme_code: "SMK", name: "Smoke Theater", active: true }]
        : [{ theme_code: "SMK", name: "Smoke Theater" }]);
    }
    if (req.method === "GET" && url.pathname.startsWith("/rest/v1/")) return send(200, []);
    if (req.method === "POST" && url.pathname.startsWith("/rest/v1/rpc/")) return send(200, null);
    return send(404, { message: "not mocked" });
  });
});

// ---------------------------------------------------------------- routes and markers
const GATE_HTML = "Faraday is offered as a monthly subscription"; // GatePage's COMMERCIAL_LINE (client text)
const GATE_RSC = ['"view":"request"', '"app":"briefinglibrary"']; // GatePage props in the RSC payload

// Every gated route: /library/** and the short paths next.config rewrites onto it. `marker` is a string only
// that page renders (its own text or its own metadata title). `open` = what open mode returns today for an
// anonymous visitor: 200 with the marker, or 404 (Director Room: reviewers only). `rsc` overrides the marker
// for the RSC request.
const ROUTES = [
  { path: "/library", marker: SENTINEL_TITLE, open: 200 },
  { path: "/", marker: SENTINEL_TITLE, open: 200 },
  { path: `/library/b/${SENTINEL_SLUG}`, marker: SENTINEL_TITLE, open: 200 },
  { path: `/b/${SENTINEL_SLUG}`, marker: SENTINEL_TITLE, open: 200 },
  // The cart is a client page: its text is not in the RSC payload, its own client module reference is.
  { path: "/library/cart", marker: "The Reading Table", rsc: "app/library/cart/page", open: 200 },
  { path: "/cart", marker: "The Reading Table", rsc: "app/library/cart/page", open: 200 },
  { path: "/library/owned", marker: "Nothing acquired yet", open: 200 },
  { path: "/owned", marker: "Nothing acquired yet", open: 200 },
  { path: "/library/blueprint", marker: "mapped here as architecture", open: 200 },
  { path: "/blueprint", marker: "mapped here as architecture", open: 200 },
  { path: "/library/sign-in", marker: "Sign in · Briefing Library", open: 200 },
  { path: "/library/sign-up", marker: "Create account · Briefing Library", open: 200 },
  { path: "/library/director", marker: "Collections Director Room", open: 404 },
  { path: `/library/director/${SENTINEL_ID}`, marker: "Director Room · Reader", open: 404 },
];

let failures = 0;
const ok = (m) => console.log(`  ok   ${m}`);
const fail = (m) => { failures++; console.log(`  FAIL ${m}`); };
const check = (cond, m) => (cond ? ok(m) : fail(m));

async function get(p, headers = {}) {
  const r = await fetch(BASE + p, { headers, redirect: "manual", signal: AbortSignal.timeout(30_000) });
  return { status: r.status, body: await r.text() };
}

// ---------------------------------------------------------------- next start (own process group only)
function startApp() {
  const bin = path.join(ROOT, "node_modules", ".bin", "next");
  const child = spawn(bin, ["start", "-p", String(APP_PORT)], {
    cwd: ROOT, env: ENV, detached: true, stdio: ["ignore", "pipe", "pipe"],
  });
  let log = "";
  child.stdout.on("data", (d) => (log += d));
  child.stderr.on("data", (d) => (log += d));
  child.log = () => log;
  return child;
}
function stopApp(child) {
  try { process.kill(-child.pid, "SIGTERM"); } catch { /* already gone */ }
}
async function waitReady(child) {
  for (let i = 0; i < 120; i++) {
    try {
      const r = await fetch(BASE + "/api/library/flags", { redirect: "manual", signal: AbortSignal.timeout(5_000) });
      if (r.status > 0) return;
    } catch { /* not up yet */ }
    if (child.exitCode !== null) throw new Error("next start exited:\n" + child.log());
    await new Promise((r) => setTimeout(r, 500));
  }
  throw new Error("next start did not come up:\n" + child.log());
}

let current = null;
for (const sig of ["SIGINT", "SIGTERM"]) process.on(sig, () => { if (current) stopApp(current); process.exit(130); });

async function withApp(fn) {
  const child = (current = startApp());
  const before = failures;
  try {
    await waitReady(child);
    await fn();
  } finally {
    if (failures > before) console.log("--- next start log (tail) ---\n" + child.log().split("\n").slice(-40).join("\n"));
    stopApp(child);
    current = null;
    await new Promise((r) => setTimeout(r, 500));
  }
}

// ---------------------------------------------------------------- phases
async function invitePhase() {
  console.log("\n== invite mode, no grant: every gated route must return ONLY the gate");
  mock.mode = "invite";
  await withApp(async () => {
    for (const r of ROUTES) {
      const html = await get(r.path);
      check(html.status === 200 && html.body.includes(GATE_HTML), `${r.path} GET → 200 gate page (got ${html.status})`);
      check(!html.body.includes(r.marker), `${r.path} GET → no page marker "${r.marker}"`);
      const rsc = await get(r.path, { RSC: "1" });
      check(rsc.status === 200 && GATE_RSC.every((s) => rsc.body.includes(s)), `${r.path} RSC → 200 gate payload (got ${rsc.status})`);
      check(!rsc.body.includes(r.rsc ?? r.marker), `${r.path} RSC → no page marker "${r.rsc ?? r.marker}"`);
    }
    // Spoof: the gate route without middleware's own header has no content (404), even when the client
    // sends a forged view header (middleware strips it).
    const direct = await get("/_faraday-gate", { "x-faraday-gate-view": "request", "x-faraday-gate-email": "x%40y.co" });
    check(direct.status === 404 && !direct.body.includes(GATE_HTML), `/_faraday-gate with forged header → 404, no gate (got ${direct.status})`);
    // Carve-out: the gate's own API is never rewritten to the gate page.
    const api = await get("/api/faraday-gate/status");
    check(!api.body.includes(GATE_HTML) && !api.body.includes('"view":"request"'), `/api/faraday-gate/* not rewritten (got ${api.status})`);
  });
}

async function openPhase() {
  console.log("\n== open mode: every route renders exactly as before, no identity lookup");
  mock.mode = "open";
  mock.calls.authUser = 0;
  await withApp(async () => {
    for (const r of ROUTES) {
      const html = await get(r.path);
      check(!html.body.includes(GATE_HTML), `${r.path} GET → no gate`);
      if (r.open === 200) check(html.status === 200 && html.body.includes(r.marker), `${r.path} GET → 200 with "${r.marker}" (got ${html.status})`);
      else check(html.status === r.open, `${r.path} GET → ${r.open} as before (got ${html.status})`);
      const rsc = await get(r.path, { RSC: "1" });
      check(!GATE_RSC.every((s) => rsc.body.includes(s)), `${r.path} RSC → no gate payload`);
      if (r.open === 200) check(rsc.status === 200 && rsc.body.includes(r.rsc ?? r.marker), `${r.path} RSC → 200 with "${r.rsc ?? r.marker}" (got ${rsc.status})`);
    }
    // A forged view header on an open, gated path changes nothing.
    const spoof = await get("/library", { "x-faraday-gate-view": "request" });
    check(spoof.status === 200 && spoof.body.includes(SENTINEL_TITLE) && !spoof.body.includes(GATE_HTML), "/library with forged view header → page, no gate");
    check(mock.calls.authUser === 0, `open mode made no Supabase Auth identity call (${mock.calls.authUser})`);
  });
}

async function main() {
  await new Promise((r) => server.listen(MOCK_PORT, "127.0.0.1", r));
  console.log(`mock Supabase on :${MOCK_PORT}, app on :${APP_PORT}`);
  try {
    if (!NO_BUILD) {
      console.log("== next build (against the mock)");
      const b = spawnSync(path.join(ROOT, "node_modules", ".bin", "next"), ["build"], { cwd: ROOT, env: ENV, stdio: "inherit" });
      if (b.status !== 0) throw new Error("next build failed");
    }
    await invitePhase();
    await openPhase();
  } finally {
    server.close();
  }
  console.log(failures ? `\n${failures} check(s) FAILED` : "\nall gate smoke checks passed");
  process.exit(failures ? 1 : 0);
}

main().catch((e) => {
  console.error(e);
  server.close();
  process.exit(1);
});
