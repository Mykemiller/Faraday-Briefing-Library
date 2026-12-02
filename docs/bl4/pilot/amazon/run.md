# BL4-05 pilot run: Amazon

- Company: Amazon (AWS in the entity cluster), queue rank 7, SEC CIK 1018724
- Start: 2026-12-02 14:22 CT · End: 2026-12-02 14:50 CT (about 28 minutes)
- **Result: G1 PASS.** Attempts: 3 (FAIL, PASS, PASS; the third carried accuracy edits after the pass and is the one recorded). Rendered and stored.

## Files

`pack.json` (pack head plus the SQL-computed weighted velocity table) · `evidence.json` · `spec.json` · `briefing.html` ·
`raw/` (fetched documents as `.txt`/`.html`, entity-decoded `.dec`, `fetch.mjs`, `velocity.sql`, `build_evidence.py`, `build_spec.py`,
`record-g1.sql`, `chunk0-3.txt` used to store the HTML, `shots/` screenshots).

## Pack

`ba36e9f7-f435-49e2-a3e9-eb437b39eb51`, status `ok`, window 2025-12-02 to 2026-12-02. Full pack is 3,258,390 characters, so `pack.json`
keeps the head only; velocity was aggregated in SQL against `bl4_evidence_packs` (`raw/velocity.sql`).

| Count | Value |
|---|---|
| raw / fts / linked artifacts | 7,464 / 7,220 / 3,784 |
| distinct headlines | 5,006 (4,925 in 2026) |
| primary documents | 12 (8-K, 10-Q) |
| own-domain items | 1,162 (aws.amazon.com; 0 before June, 122 in July, 381 in November) |

## Sources

18 sources: **12 VRF** (Amazon Q4 2025, Q1, Q2, Q3 2026 results releases; Q3 2026 10-Q; OpenAI partnership 8-K exhibit; peer releases from
Microsoft, Alphabet, Oracle, CoreWeave, Nebius; the evidence pack) and **6 SRC** (w.media, SiliconANGLE x2, TechCrunch, Utility Dive,
Voltgrid News). All fetched with `fetch-doc.mjs` (plain). DCD (403) was not used. `artifacts.raw_content` for the chosen articles was only
a 130–600 character summary, so the publisher pages were fetched instead. Evidence passages are verbatim slices of the decoded text,
matched whitespace-tolerantly because the releases use non-breaking spaces after table figures.

Note: `www.sec.gov` returned 403 to curl/urllib with the same User-Agent but 200 to `fetch-doc.mjs` (Node fetch), so all EDGAR pulls went
through the script.

## G1 attempts

| # | Time | Result | Blockers |
|---|---|---|---|
| 1 | 14:35 CT | FAIL | `number_mismatch` x4: $62.6bn, $53.4bn (S2) and $62.8bn (S5, para and investor persona) were in the documents but outside the evidence slices. Fixed by widening the S2 and S5 slices (verbatim), not by changing the text. |
| 2 | 14:35 CT | PASS | none |
| 3 | 14:36 CT | PASS | none. Accuracy edits after the pass: backlog defined as contracts over one year; "two largest Trainium customers" reworded (not sourced); velocity "steepest steps" corrected to July and October (measured); Trainium2 timing; punchline wording; S15 slice extended to cover the Nitro note; S1 added to where-they-play cites. |

Recorded once, for attempt 3: `briefing_reviews` **`7be31964-f0f4-4ba1-804e-c9fc78c7b2c5`** (G1-AUTO, PASS, 0 blockers). It attached to the
**pre-existing** `briefings` row `31f796ec-b6db-4e56-8a51-e53db9a2c440` (title "Amazon", **tier `deep`**, status planned, created 2026-11-06);
no new briefing row was created. Same issue Meta hit: `record-g1.mjs` prefers a standard row but falls back to any company row.

Stored: `bl4_briefs` **`b50d3688-d53f-42d0-9181-6aafed419678`** (briefing 31f796ec…, v1, standard, as_of 2026-12-02, g1 PASS). HTML went
in through 4 chunked `update … html || $q7x$…$q7x$` calls, each checked against the local chunk md5; final md5
`d0ad8fb27880ce3b6f06c2756fb3f029`, 152,933 characters, equal to `briefing.html`. Spec parsed into `spec` from the embedded JSON
(7 figures, 18 sources). No row in `bl4_logos`, so `logo` is null. Queue: `status='g1_pass'`, `attempts=3`, `last_run` 20:49 UTC.

Final stats: body 2,409 words, thesis 68, punchline 39, take position 57, 7 figures (agreements timeline, financials, unit economics
bridge, where-they-play, profit pool, peers, signal velocity), 4 forward watch items, 40 derived entries.

## How the optical rules were mapped for a cloud company

- **Peers.** passive = GPU clouds that rent dedicated accelerator capacity (CoreWeave, Nebius); active_system = full-stack clouds (AWS,
  Azure, Google Cloud, Oracle OCI). Stated in the caption and a paragraph; growth as reported, no organic figures exist.
- **Profit pool.** Left: quarterly revenue by the same layers. Right: contracted backlog on each company's own definition (AWS $578bn,
  Microsoft $677bn, Oracle $664bn, CoreWeave $132.5bn). Compute layer: Amazon chips run rate (reported) and dollar content per MW
  (`unsized`, no source gives it). `cpo_effect` carries the custom-silicon shift (Trainium vs merchant GPU), and the caption says so.
- **Unit economics.** Margin and capital are AWS segment figures (segment operating income; AWS net additions to property and equipment
  from the 10-Q segment note). `customer_funding` is the unearned-revenue inflow (AWS and Prime prepayments, $3.36bn in nine months);
  the $60bn Amazon put into OpenAI and Anthropic is shown as "customer funding in reverse" under `other`. Incremental return (~14.0%) is
  an estimate with the formula and its biases stated; no accretion claim (no cost of capital in the sources).
- **Financials figure.** `net_income` holds AWS segment operating income (Amazon reports no segment net income); the caption says so.

## Rule and tooling problems (with evidence)

1. **Renderer labels are still Corning-specific** (confirmed in `raw/shots`): peers headings read "Passive layer: fiber, cable,
   connectivity" / "Active / system layer: transceivers, lasers, optical systems"; profit-pool cells and key print "Co-packaged optics:";
   the bridge prints "Capital: capex vs customer cash", "Customer cash" and "Absorption: margin if draws lag", and its tooltip says
   "segment net income margin" for an operating margin; the financials legend says "Net income". I explained each in captions instead.
2. **Profit-pool right panel overflows.** With four right-panel rows plus one `unsized` row, the fourth bar (CoreWeave backlog, cx ≈ 1007)
   is drawn off the 940-wide canvas and the dashed "not sized" box overlaps the Oracle bar (`figures.client.js` pool(): `cx = X0 + 62 + i*115`,
   unsized box clamped to 812). The data table still shows the row. The panel title also says "per unit (company estimates)" for backlog.
3. **Table numbers in millions need conversion entries.** Statement figures are bare ("45,984"), so prose in billions or "$X million"
   needed 13 identity or ÷1000 `derived` entries (40 total). A per-source unit scale in the evidence file would remove this.
4. **G1 failure was an evidence-slicing miss, not a content error**: the numbers were in the fetched release but outside my trimmed
   excerpt. The rule worked as intended.
5. **Pack tier.** The brief says the pack source is VRF; it lifts the VRF count to 12 although the pack is mostly secondary headlines.
6. **Own-domain ingestion step change.** aws.amazon.com items jump from 8 in June to 122 in July (381 in November) and carry weight 1.0,
   so most of the weighted-velocity rise is the start of AWS blog ingestion, not outside attention. Flagged in the caption and text; a
   velocity method that caps own-domain items would be fairer.
7. **record-g1 attached to a deep-tier briefing row** (see above); `bl4_briefs.briefing_id` therefore points at a `tier='deep'` row while the
   spec is standard.
8. **Change-view texts are not number-checked** (only body word count). Mine are consistent with derived values, but the rule lets an
   unsupported number through there.
