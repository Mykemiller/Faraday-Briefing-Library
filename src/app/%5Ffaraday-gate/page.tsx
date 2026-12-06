import { headers } from "next/headers";
import { notFound } from "next/navigation";
import type { Metadata } from "next";
import GatePage from "@/lib/faraday-gate/ui/GatePage.tsx";
import { LIBRARY_GATE_APP, LIBRARY_GATE_APP_NAME, LIBRARY_GATE_COPY } from "@/lib/faradayGate";
import { readGateHeaders } from "@/lib/faradayGateProxy";

export const dynamic = "force-dynamic";
export const metadata: Metadata = { title: "Briefing Library", robots: { index: false, follow: false } };

/**
 * /_faraday-gate (FDY-591, ADM-1.7i) — the internal route src/middleware.ts rewrites a refused /library
 * request to. It renders ONLY the vendored GatePage, with the same props the /library layout uses, so the
 * refused page's server component never runs and nothing of it streams. The folder is "%5F…" because an
 * App Router folder starting with "_" is private (not a route).
 *
 * The view and email arrive in request headers that only middleware sets (it strips any client copy first).
 * No header ⇒ the visitor did not come through the rewrite ⇒ 404: this route has no content of its own.
 */
export default function FaradayGateRoute() {
  const { view, email } = readGateHeaders((n) => headers().get(n));
  if (!view) notFound();
  return (
    <GatePage
      app={LIBRARY_GATE_APP}
      appName={LIBRARY_GATE_APP_NAME}
      copy={LIBRARY_GATE_COPY}
      view={view}
      email={email}
    />
  );
}
