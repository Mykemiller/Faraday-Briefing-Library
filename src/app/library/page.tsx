import { getShelfPage, getTheaters } from "@/lib/catalog";
import { LibraryShell } from "@/components/LibraryShell";
import { LibraryFooter } from "@/components/LibraryFooter";
import { directorEntryVisible } from "@/lib/director/context";

export const dynamic = "force-dynamic";

/**
 * /library — The Shelf (FBL 1.0). Faraday masthead + AppBar (library/layout.tsx, FDY-449), sidebar (Theater › Sector › Thread public
 * vocabulary), search + type chips, grouped briefing-card grid. Served on the flag-gated
 * preview route; subscriber-live exposure waits on FAR-132. Pricing is out of scope (1.1):
 * no token amounts, no wallet chip, no checkout in nav.
 */
export default async function LibraryPage() {
  const [page, theaters, director] = await Promise.all([getShelfPage({ sort: "newest" }), getTheaters(), directorEntryVisible()]);
  // Sidebar theaters (BL3-02): all faraday_themes themes in briefings theater row order, any status.
  // FDY-579 entry: the Director Room rail link, shown only to visitors the room itself would admit.

  return (
    <>
      <LibraryShell initial={page} theaters={theaters} directorHref={director ? "/library/director" : null} />
      <LibraryFooter />
    </>
  );
}
