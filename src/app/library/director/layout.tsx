import { ClerkProvider } from "@clerk/nextjs";
import type { ReactNode } from "react";

/**
 * FDY-579 — the Director Room mounts Clerk's browser client. Clerk's session cookie is a 60-second
 * token: page loads (GET) are refreshed by the middleware handshake, but a server action (POST from
 * Publish / Provide feedback) cannot be, so without the browser client the action arrived signed out
 * and was refused as "not on the reviewer list". <ClerkProvider> keeps the token fresh in the
 * background. Scoped to this room only, like the sign-in pages; the rest of the Library is unchanged.
 */
export default function DirectorLayout({ children }: { children: ReactNode }) {
  return <ClerkProvider>{children}</ClerkProvider>;
}
