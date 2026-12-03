import { ClerkProvider, SignIn } from "@clerk/nextjs";
import type { Metadata } from "next";
import { SIGN_IN_PATH, SIGN_UP_PATH, safeReturnPath } from "@/lib/auth-paths";

export const dynamic = "force-dynamic";
export const metadata: Metadata = { title: "Sign in · Briefing Library", robots: { index: false, follow: false } };

/**
 * /library/sign-in — Clerk's sign-in, mounted with its own <ClerkProvider> so the rest of the Library
 * stays exactly as it was (server-side Clerk only). `redirect_url` returns the visitor to the page they
 * came from (same-site paths only).
 */
export default function SignInPage({ searchParams }: { searchParams?: { redirect_url?: string | string[] } }) {
  const back = safeReturnPath(searchParams?.redirect_url);
  return (
    <main id="main" className="block max-w-5xl mx-auto px-4 py-10 flex flex-col items-center">
      <ClerkProvider>
        <SignIn
          routing="path"
          path={SIGN_IN_PATH}
          signUpUrl={`${SIGN_UP_PATH}?redirect_url=${encodeURIComponent(back)}`}
          forceRedirectUrl={back}
          signUpForceRedirectUrl={back}
        />
      </ClerkProvider>
    </main>
  );
}
