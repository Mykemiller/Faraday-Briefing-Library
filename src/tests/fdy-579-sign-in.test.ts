// FDY-579 follow-up: the Library had no sign-in UI, so no visitor could carry a verified Clerk identity
// and the Director Room 404'd for everyone. Covers the return-path guard, the masthead link, and the
// refusal rule (signed-out ⇒ sign-in only when the room is on; signed-in non-reviewer ⇒ 404, no loop).
import { describe, it, expect } from "vitest";
import fs from "node:fs";
import path from "node:path";
import { SIGN_IN_PATH, safeReturnPath, signInHref } from "@/lib/auth-paths";
import { LIBRARY_SIGN_IN } from "@/components/LibraryMasthead";
import { refusalAction, type DirectorAccess } from "@/lib/director/service";

const on = { enabled: true, fixtures: false };
const off = { enabled: false, fixtures: false };
const deny = (reason: DirectorAccess["reason"]): DirectorAccess => ({ allowed: false, reason, email: null });

describe("sign-in route", () => {
  it("the masthead's Sign in opens the Library's own sign-in, not My Briefings", () => {
    expect(LIBRARY_SIGN_IN).toBe("/library/sign-in");
  });
  it("sign-in and sign-up pages exist as Clerk catch-all routes", () => {
    const root = path.resolve(__dirname, "../app/library");
    expect(fs.existsSync(path.join(root, "sign-in/[[...sign-in]]/page.tsx"))).toBe(true);
    expect(fs.existsSync(path.join(root, "sign-up/[[...sign-up]]/page.tsx"))).toBe(true);
  });
  it("only same-site paths survive as a return target", () => {
    expect(safeReturnPath("/library/director")).toBe("/library/director");
    for (const bad of ["https://evil.test", "//evil.test", "/\\evil.test", "javascript:alert(1)", "", undefined, null, "/x\r\nSet-Cookie: a"]) {
      expect(safeReturnPath(bad as string | undefined)).toBe("/library");
    }
    expect(safeReturnPath(["/library/cart", "/x"])).toBe("/library/cart");
  });
  it("builds a sign-in link that returns to the room", () => {
    expect(signInHref("/library/director")).toBe(`${SIGN_IN_PATH}?redirect_url=%2Flibrary%2Fdirector`);
    expect(signInHref("https://evil.test")).toBe(SIGN_IN_PATH);
  });
});

describe("Director Room refusal rule", () => {
  it("signed-out visitor + room on ⇒ sign in", () => {
    expect(refusalAction({ config: on, signedIn: false }, deny("no_identity"))).toBe("sign_in");
  });
  it("room off ⇒ 404 for everyone (a closed room never reveals itself)", () => {
    expect(refusalAction({ config: off, signedIn: false }, deny("disabled"))).toBe("not_found");
  });
  it("signed in but not on the allow-list, or unverified email ⇒ 404, never a loop back to sign-in", () => {
    expect(refusalAction({ config: on, signedIn: true }, deny("not_reviewer"))).toBe("not_found");
    expect(refusalAction({ config: on, signedIn: true }, deny("no_identity"))).toBe("not_found");
    expect(refusalAction({ config: on, signedIn: true }, deny("error"))).toBe("not_found");
  });
  it("allowed ⇒ allow", () => {
    expect(refusalAction({ config: on, signedIn: true }, { allowed: true, reason: "ok", email: "a@b.test" })).toBe("allow");
  });
});
