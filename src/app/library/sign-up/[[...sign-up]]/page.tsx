import { ClerkProvider, SignUp } from "@clerk/nextjs";
import type { Metadata } from "next";
import { SIGN_IN_PATH, SIGN_UP_PATH, safeReturnPath } from "@/lib/auth-paths";

export const dynamic = "force-dynamic";
export const metadata: Metadata = { title: "Create account · Briefing Library", robots: { index: false, follow: false } };

/** /library/sign-up — Clerk's sign-up (email is verified by Clerk before the account is usable). */
export default function SignUpPage({ searchParams }: { searchParams?: { redirect_url?: string | string[] } }) {
  const back = safeReturnPath(searchParams?.redirect_url);
  return (
    <main id="main" className="block max-w-5xl mx-auto px-4 py-10 flex flex-col items-center">
      <ClerkProvider>
        <SignUp
          routing="path"
          path={SIGN_UP_PATH}
          signInUrl={`${SIGN_IN_PATH}?redirect_url=${encodeURIComponent(back)}`}
          forceRedirectUrl={back}
          signInForceRedirectUrl={back}
        />
      </ClerkProvider>
    </main>
  );
}
