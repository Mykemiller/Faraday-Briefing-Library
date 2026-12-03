import { describe, it, expect, vi, beforeEach, afterEach } from "vitest";
import { createElement } from "react";
import { renderToStaticMarkup } from "react-dom/server";
import { FacetRail } from "@/components/FacetRail";
import { LibraryShell } from "@/components/LibraryShell";
import type { ShelfPage } from "@/lib/types";

// FDY-579 entry point: the shelf rail links to the Director Room only for visitors the room admits.

const viewerIdentity = vi.fn();
const isReviewer = vi.fn();
vi.mock("server-only", () => ({}));
vi.mock("@/lib/viewer", () => ({ viewerIdentity: () => viewerIdentity() }));
vi.mock("@/lib/supabase/admin", () => ({ supabaseAdmin: () => ({}) }));
vi.mock("@/lib/director/store", () => ({ createSupabaseStore: () => ({ isReviewer: (e: string) => isReviewer(e) }) }));
vi.mock("@/lib/director/fixtures", () => ({ fixtureStore: () => ({ isReviewer: async () => true }) }));

const ENV_KEYS = ["DIRECTOR_ROOM", "DIRECTOR_ROOM_FIXTURES", "VERCEL_ENV"] as const;
let saved: Record<string, string | undefined>;
beforeEach(() => {
  saved = Object.fromEntries(ENV_KEYS.map((k) => [k, process.env[k]]));
  for (const k of ENV_KEYS) delete process.env[k];
  viewerIdentity.mockReset();
  isReviewer.mockReset();
});
afterEach(() => {
  for (const k of ENV_KEYS) (saved[k] === undefined ? delete process.env[k] : (process.env[k] = saved[k]));
});

describe("FDY-579 entry · rail link rendering", () => {
  it("hidden by default", () => {
    const html = renderToStaticMarkup(createElement(FacetRail, { theaters: [], navKey: "all", onNav: () => {} }));
    expect(html).not.toContain("Director Room");
  });
  it("shown under Your Shelf when a href is passed", () => {
    const html = renderToStaticMarkup(createElement(FacetRail, { theaters: [], navKey: "all", onNav: () => {}, directorHref: "/library/director" }));
    expect(html).toContain('href="/library/director"');
    expect(html.indexOf("Director Room")).toBeGreaterThan(html.indexOf("Reserved Briefings"));
  });
  it("LibraryShell passes it through, and hides it with null", () => {
    const initial: ShelfPage = { items: [], nextCursor: null, facets: { theme: [], domain: [], subdomain: [], company: [] }, availableCount: 0, comingSoonCount: 0 };
    const on = renderToStaticMarkup(createElement(LibraryShell, { initial, theaters: [], directorHref: "/library/director" }));
    const off = renderToStaticMarkup(createElement(LibraryShell, { initial, theaters: [], directorHref: null }));
    expect(on).toContain("director-room-link");
    expect(off).not.toContain("director-room-link");
  });
});

describe("FDY-579 entry · directorEntryVisible", () => {
  const load = async () => (await import("@/lib/director/context")).directorEntryVisible;

  it("room off ⇒ false with no Clerk or database read", async () => {
    expect(await (await load())()).toBe(false);
    expect(viewerIdentity).not.toHaveBeenCalled();
    expect(isReviewer).not.toHaveBeenCalled();
  });
  it("room on, reviewer ⇒ true", async () => {
    process.env.DIRECTOR_ROOM = "1";
    viewerIdentity.mockResolvedValue({ verifiedEmail: "Director@Faraday.test" });
    isReviewer.mockResolvedValue(true);
    expect(await (await load())()).toBe(true);
    expect(isReviewer).toHaveBeenCalledWith("director@faraday.test");
  });
  it("room on, anonymous or non-reviewer ⇒ false", async () => {
    process.env.DIRECTOR_ROOM = "1";
    viewerIdentity.mockResolvedValue({ verifiedEmail: null });
    expect(await (await load())()).toBe(false);
    viewerIdentity.mockResolvedValue({ verifiedEmail: "someone@else.test" });
    isReviewer.mockResolvedValue(false);
    expect(await (await load())()).toBe(false);
  });
  it("identity lookup throws ⇒ false, never breaks the shelf", async () => {
    process.env.DIRECTOR_ROOM = "1";
    viewerIdentity.mockRejectedValue(new Error("clerk down"));
    expect(await (await load())()).toBe(false);
  });
});
