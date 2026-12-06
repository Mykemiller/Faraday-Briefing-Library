import { clerkMiddleware, clerkClient } from "@clerk/nextjs/server";
import { NextResponse } from "next/server";
import { verifiedClerkEmail } from "@/lib/faradayGate";
import { GATE_ROUTE, gateDecision, gateRequestHeaders, hasGateHeaders, stripGateHeaders } from "@/lib/faradayGateProxy";

// Clerk auth front. The storefront allows anonymous browsing (§4.1); route-level checks gate
// cart/checkout. Subscriber-live + commerce-on remain behind feature flags regardless.
//
// FDY-591 (ADM-1.7i): the Faraday beta access gate is decided here too, before any /library route renders
// (src/lib/faradayGateProxy.ts). A refusal is rewritten to the internal /_faraday-gate route, which renders
// only the vendored GatePage, so the refused page's server component never runs. Clerk keeps working exactly
// as before: same matcher, and a request the gate passes returns undefined, i.e. Clerk's own
// NextResponse.next(). The /library layout gate stays as defence in depth.
export default clerkMiddleware(async (auth, req) => {
  const decision = await gateDecision({
    pathname: req.nextUrl.pathname,
    cookieHeader: req.headers.get("cookie"),
    // Called only when the gate is not open. Same identity as the layout (viewerIdentity): the Clerk
    // PRIMARY email, and only when Clerk reports it verified. Any failure ⇒ null (gate cookie fallback).
    appEmail: async () => {
      const { userId } = await auth();
      if (!userId) return null;
      const user = await (await clerkClient()).users.getUser(userId);
      return verifiedClerkEmail(user);
    },
  });

  if (decision.action === "gate") {
    return NextResponse.rewrite(new URL(GATE_ROUTE, req.url), {
      request: { headers: gateRequestHeaders(req.headers, decision.view, decision.email) },
    });
  }
  // Anti-spoof: a client-sent copy of a gate header never reaches a route.
  if (hasGateHeaders(req.headers)) {
    return NextResponse.next({ request: { headers: stripGateHeaders(req.headers) } });
  }
  return undefined;
});

export const config = {
  // Unchanged: Clerk needs its broad matcher (auth() in API routes and pages). The gate decision itself is
  // scoped inside, by path (isGatedPath): /library/** and the short paths next.config rewrites onto it.
  matcher: ["/((?!_next|.*\\..*).*)", "/(api|trpc)(.*)"],
};
