// FDY-579 — fixture room for opt-in previews and local runs (DIRECTOR_ROOM_FIXTURES=1, never production).
// Briefing pages are the BL4-05 pilot renders committed under docs/bl4/pilot/<company>/briefing.html;
// verdicts mirror the BL4-07 run report (2 Dec 2026). Writes stay in this process's memory.
import fs from "node:fs";
import path from "node:path";
import type { FixtureItem } from "./store";
import { createFixtureStore } from "./store";
import { FIXTURE_REVIEWER } from "./service";

function pilotHtml(company: string): string | null {
  try {
    return fs.readFileSync(path.join(process.cwd(), "docs/bl4/pilot", company, "briefing.html"), "utf8");
  } catch {
    return null;
  }
}

function card(o: { title: string; g1: string; g3: string; findings: number; sources: number; notes: string[] }): string {
  const rows = o.notes.map((n) => `<li>${n}</li>`).join("");
  return `<!doctype html><html><head><meta charset="utf-8"><style>
body{font:13px/1.45 system-ui,sans-serif;color:#141210;background:#FBF8F2;margin:0;padding:14px}
h1{font:600 15px Georgia,serif;margin:0 0 8px}dl{display:grid;grid-template-columns:auto 1fr;gap:4px 10px;margin:0 0 10px}
dt{color:#8C8279}dd{margin:0;font-weight:600}.pass{color:#2f6b3a}.fail{color:#a33a1f}ul{margin:0;padding-left:18px}
.tag{font:11px ui-monospace,monospace;color:#8C8279;margin-top:10px}</style></head><body>
<h1>${o.title}</h1><dl><dt>G1</dt><dd class="${o.g1 === "PASS" ? "pass" : ""}">${o.g1}</dd>
<dt>G3 fact check</dt><dd class="${o.g3 === "PASS" ? "pass" : o.g3 === "FAIL" ? "fail" : ""}">${o.g3}</dd>
<dt>Open findings</dt><dd>${o.findings}</dd><dt>Sources</dt><dd>${o.sources}</dd></dl>
<ul>${rows}</ul><div class="tag">FIXTURE card · FDY-579 preview</div></body></html>`;
}

const UID = (n: number) => `00000000-0000-4000-8000-${String(n).padStart(12, "0")}`;

export function fixtureItems(): FixtureItem[] {
  const base = (n: number, company: string, title: string, extra: Partial<FixtureItem>): FixtureItem => ({
    bl4BriefId: UID(n),
    title,
    company,
    tier: "standard",
    asOf: "2026-12-01",
    version: 1,
    briefingId: UID(100 + n),
    source: "engine",
    g1Result: "PASS",
    g1PassedAt: `2026-12-02T15:${String(10 + n).padStart(2, "0")}:00Z`,
    g3Result: "PASS",
    openFindings: 0,
    signed: false,
    signedBy: null,
    cardReady: true,
    htmlReady: true,
    liveStatus: "planned",
    liveVersion: 1,
    publishedAt: null,
    html: null,
    cardHtml: null,
    ...extra,
  });
  return [
    base(1, "Corning", "Corning: the optical supplier inside the AI build-out", {
      source: "template", g1Result: "TEMPLATE", g3Result: "FAIL", openFindings: 4, htmlReady: true,
      html: pilotHtml("corning"),
      cardHtml: card({ title: "Corning (template)", g1: "TEMPLATE", g3: "FAIL", findings: 4, sources: 17, notes: ["4 claims rest on feed excerpts the checker could not read in full."] }),
    }),
    base(2, "NVIDIA", "NVIDIA: the supplier that now finances its own demand", {
      html: pilotHtml("nvidia"),
      cardHtml: card({ title: "NVIDIA", g1: "PASS", g3: "PASS", findings: 0, sources: 18, notes: ["Every SRC-only claim supported.", "Financials tie to the Q3 FY27 8-K."] }),
    }),
    base(3, "Microsoft", "Microsoft", {
      html: pilotHtml("microsoft"),
      cardHtml: card({ title: "Microsoft", g1: "PASS", g3: "PASS", findings: 0, sources: 16, notes: ["No open findings."] }),
    }),
    base(4, "Meta", "Meta", {
      g3Result: "FAIL", openFindings: 6, html: pilotHtml("meta"),
      cardHtml: card({ title: "Meta", g1: "PASS", g3: "FAIL", findings: 6, sources: 19, notes: ["Peer paragraph: cited sources do not name Meta as a customer.", "2 figures rest on RSS excerpts."] }),
    }),
    base(5, "Alphabet", "Alphabet", {
      tier: "profile", html: pilotHtml("alphabet"),
      cardHtml: card({ title: "Alphabet (profile)", g1: "PASS", g3: "PASS", findings: 0, sources: 9, notes: ["Teaser profile cut from the Standard spec."] }),
    }),
    base(6, "AMD", "AMD", {
      g3Result: "running", html: pilotHtml("amd"),
      cardHtml: card({ title: "AMD", g1: "PASS", g3: "running", findings: 0, sources: 15, notes: ["Fact checker has not written its verdict yet."] }),
    }),
    // FDY-594: Intel v1 passed G3 but the library row is already at v2 — superseded, points at v2.
    base(7, "Intel", "Intel: a priced CPU shortage, funded by shareholders", {
      briefingId: UID(107), version: 1, liveVersion: 2, html: null,
      cardHtml: card({ title: "Intel v1", g1: "PASS", g3: "PASS", findings: 0, sources: 14, notes: ["Superseded by v2."] }),
    }),
    base(8, "Intel", "Intel: a priced CPU shortage, funded by shareholders", {
      briefingId: UID(107), version: 2, liveVersion: 2, g1PassedAt: "2026-12-06T02:20:46Z", html: null,
      cardHtml: card({ title: "Intel v2", g1: "PASS", g3: "PASS", findings: 0, sources: 14, notes: ["The live version."] }),
    }),
  ];
}

/** One store per server process, so a preview's clicks persist between requests (memory only). */
export function fixtureStore() {
  const g = globalThis as unknown as { __fdy579FixtureStore?: ReturnType<typeof createFixtureStore> };
  g.__fdy579FixtureStore ??= createFixtureStore({ reviewers: [FIXTURE_REVIEWER], items: fixtureItems() });
  return g.__fdy579FixtureStore;
}
