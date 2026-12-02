# BL4-05 pilot run: Meta

- Company: Meta Platforms, `cmp_e9a23cbc45515895`, queue rank 4, SEC CIK 1326801
- Start: 2026-12-02 13:44 CT · End: 2026-12-02 14:14 CT (about 30 minutes)
- **Result: G1 PASS on attempt 3 of 3. Rendered and stored.** Queue row `status='g1_pass'`, `attempts=3`.

## Files

`pack.json` (pack head plus the 4,110 items dated 2026, in compact form) · `evidence.json` · `spec.json` · `briefing.html` ·
`raw/` (fetched documents, the artifact texts, `velocity.py`, `build_evidence.py`, `build_spec.py`).

## Pack

`226084cd-b230-48bc-8f53-3e1732cd65b8`, status `ok`, window 2025-12-02 to 2026-12-02.

| Count | Value |
|---|---|
| raw_artifacts | 7,957 |
| fts_artifacts / linked_artifacts | 7,817 / 7,264 |
| distinct_headlines | 4,145 (4,110 in 2026) |
| primary_documents | 12 (8-K, 10-Q) |
| own_domain_items | 1 (`companies.website_url` host is meta.com; about.fb.com, investor.atmeta.com and engineering.fb.com are not credited) |

## Sources

26 sources: **14 VRF** (Meta's Q4 2025 and Q1–Q3 2026 results releases, the Q3 10-Q, four 8-Ks covering the preferred and forward
offering, the USD and euro notes and the Class C litigation, two Meta newsroom/engineering posts, Oklo's 10-Q as counterparty filing,
the evidence pack) and **12 SRC** (Converge Digest x8, w.media, The Fast Mode, Averin, Yield Theory).

Primary text came from SEC EDGAR, about.fb.com, engineering.fb.com, w.media and thefastmode.com via `fetch-doc.mjs` (plain fetch).
convergedigest.com, datacenterdynamics.com, cnbc.com and investor.atmeta.com returned 403 or a bot challenge with no Firecrawl key,
so S13 and S16–S24 are verbatim `artifacts.raw_content`. Evidence decodes HTML entities and collapses whitespace; nothing else changed.

## G1 attempts

| # | Time | Result | Blockers |
|---|---|---|---|
| 1 | 13:58 CT | FAIL | `number_mismatch` ($40.6 billion not derived); `number_mismatch` ("October 26": the bare day 26 read as a figure); `punchline_missing` (42 words) |
| 2 | 13:58 CT | PASS | none |
| 3 | 13:58 CT | PASS | none: accuracy edits after PASS (thesis "five weeks" to "three weeks"; capex sentence wrongly said "rose" across a fall; dropped an unsupported comparison; extended the S11 excerpt to cover "closed-loop liquid cooling") |

Recorded once, for attempt 3: `briefing_reviews` `0ccccc9e-6dd9-4459-86af-bdf5ff601f5a` (G1-AUTO, PASS, briefing
`23d0bbb9-737d-4aec-9514-9f51bdc92101` v1). `bl4_briefs` `69b71a52-d6b5-49a2-a7dc-bc1c90ccb653` (html 160,228 chars, md5
`16ec15e0a08fe06b9719e9865ff1e5f2` equal to the local file; spec 7 figures, 26 sources). No logo row in `bl4_logos`, so `logo` is null.

Final stats: body 2,815 words, thesis 72, punchline 35, 7 figures (agreements timeline, financials, unit economics bridge,
where-they-play, profit pool, peers, signal velocity), 25 derived entries.

## How the optical-layer rules were mapped for a hyperscaler

- **Peers (`passive` + `active_system`).** Meta has no passive vs active split. The peer figure is Meta's **supplier set grouped by the
  layer they sell into**: Corning (passive: fiber, cable) and NVIDIA, Broadcom, AMD, Arista and Celestica (active/system). The caption
  and a paragraph say plainly that these are not substitutes for Meta and are a demand read-through; Meta's true peers (Microsoft,
  Alphabet, Amazon) are compared in prose on capex and free cash flow (S23, S24). Meta itself has no peer row, because either layer
  label would be false.
- **Profit pool (`passive` row with `cpo_effect`).** Read as "the wallet Meta funds": supplier revenue pools by layer (Corning passive;
  NVIDIA, Broadcom, AMD, Celestica, Arista active/system), Meta's own capex and outlook as the `compute` layer, dollar content per MW
  `unsized`. `cpo_effect` texts come only from sources (Arista's 2028–2030 CPO window, Broadcom selling CPO); Corning's row says the
  effect on Meta's fiber volumes is not disclosed. No number was invented.
- **Unit economics** fit naturally: incremental operating margin (20.7% excl. legal charges vs 41.5% base), capex-to-sales (47.2%),
  incremental pre-tax return (~9.8%, estimate). "Customer funding" was mapped to partner capital in the two 20%-owned data center
  ventures ($32.8 billion, matched by leases and $41.5 billion of residual value guarantees); advertisers fund nothing.

## Rule and tooling problems (with evidence)

1. **Peers/profit-pool layers are optical-only (too strict for buyers).** The schema enum allows only `passive|active_system` for peers,
   so a hyperscaler cannot appear in its own peer figure and its real peers cannot be grouped. Suggest a free `layer` label (or add
   `buyer`/`hyperscaler`) and let `peers_ungrouped` require two or more distinct layers rather than these two.
2. **`number_mismatch` reads bare day numbers as figures.** "On October 26" failed (26 not in source); "April 19, 2027" is only
   handled with a year. Short dates without a year should be labels.
3. **Table figures in releases are bare numbers in millions**, so "$181,712 million" never matches "181,712". Passing needs `derived`
   entries whose formula just divides by 1,000. Suggest the evidence note may declare a unit scale per source.
4. **Renderer labels are Corning-specific.** The bridge figure hard-codes "Capital: capex vs customer cash", "Customer cash" and
   "Absorption: margin if draws lag", and its hover text says "segment net income margin" even for operating margins. The peers figure
   labels the layers "transceivers, lasers, optical systems" even when rows are GPUs and switches.
5. **Profit-pool right panel mis-draws a "~1 million" value as "1"** (the parser drops the scale word). The renderer should use
   `money`-style scaling or skip non-numeric counts.
6. **`record-g1.mjs` attached the review to a pre-existing `briefings` row with `tier='deep'`** (title "Meta", status planned) because
   no standard-tier row existed; it prefers standard but does not create one. The briefing_id in `bl4_briefs` therefore points at a
   deep-tier row while the spec is standard.
7. **The thin test credits only `companies.website_url`.** Meta's newsroom (about.fb.com, 108 items), engineering blog and IR site are
   not own-domain, so own_domain_items = 1. Harmless here (12 primary filings) but it would park a company without SEC rows.
8. **Storing ~160 KB of HTML through the MCP connector** took five chunked statements with md5 checks; the Supabase CLI could not be
   used (it stalls on "Initialising login role"). A server-side render or a storage upload path would remove this cost.
