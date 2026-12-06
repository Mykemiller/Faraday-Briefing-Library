# FDY-591 · ADM-1.7i · Gate decided before render (Briefing Library)

Follow-up to FDY-417. The beta access gate ran only in `src/app/library/layout.tsx`. In the App Router a
layout and its page render in parallel, so when the layout returned `<GatePage/>` the page's server
component still ran and its RSC payload (and metadata) streamed to the refused visitor.

## What runs where now
| Step | Where | What |
|---|---|---|
| 1 | `src/middleware.ts` (Edge, inside Clerk's `clerkMiddleware` callback) | `gateDecision()` from `src/lib/faradayGateProxy.ts`. Strips any client copy of `x-faraday-gate-view` / `x-faraday-gate-email` on every request. |
| 2 | refusal | `NextResponse.rewrite` to `/_faraday-gate` (folder `src/app/%5Ffaraday-gate/`), view + URI-encoded email in request headers. Status 200, URL unchanged. |
| 3 | `/_faraday-gate` | renders only the vendored `GatePage` with the layout's props; 404 when middleware's header is absent. |
| 4 | pass | callback returns `undefined` → Clerk's own `NextResponse.next()`, exactly as before. |
| 5 | `src/app/library/layout.tsx` | unchanged, defence in depth. |

Gated paths (`isGatedPath`): `/library` and everything under it (shelf, reader, cart, owned, blueprint,
director, sign-in, sign-up: the layout has no carve-out), plus the short paths next.config rewrites onto
it (`/`, `/b/:slug`, `/cart`, `/owned`, `/blueprint`), because middleware runs before those rewrites.
Not gated: `/api/faraday-gate/*`, `/api/library/*`, `_next`, static files, `/_faraday-gate`.

## Policies (unchanged)
- Mode `open`: the one cached mode probe only (60 s per instance); the Clerk email is a thunk that is never
  called, so no Clerk Backend API or Supabase Auth call.
- Probe error: pass through unless `FARADAY_GATE_ENFORCE === "1"` (via `guardLibrary`).
- Identity: Clerk primary email only when verified (`verifiedClerkEmail`), else the gate's `fgate_at` cookie.

## Runtime
Next 14 middleware runs on Edge. The vendored server code is fetch-only, so it is imported as is; no
plain-JS build and no edit of `src/lib/faraday-gate/**`. `lazyEmailGuard` mirrors `guardRoute` step for step
(only the app email is lazy); a test asserts identical results across nine scenarios.

## Tests
- `src/tests/fdy-591-gate-before-render.test.ts` (Vitest, 35).
- `npm run smoke:gate` (`scripts/faraday-gate-smoke.mjs`): mock Supabase on :54404, `next build && next start`
  on :4104, every gated route in invite mode (GET and `RSC: 1`) must return only the gate; open mode renders
  as before.
