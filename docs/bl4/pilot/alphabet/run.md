# BL4-05 pilot run: Alphabet

- Company: Alphabet (Google, Google Cloud and DeepMind merged in the queue), queue rank 2, SEC CIK 1652044
- Start: 2026-12-02 13:41 CT · End: 2026-12-02 13:45 CT
- Pack: `55bc7596-2fbc-442b-a5b8-4d2966be51d4` (saved as `pack.json`), window 2025-12-02 to 2026-12-02
- **Result: PACK · PARKED (status `thin`).** Steps 2 to 5 not run (the brief stops on a thin pack). No spec, evidence, G1 attempt, render, `briefing_reviews` or `bl4_briefs` row.

## Pack counts

| Count | Value |
|---|---|
| raw_artifacts | 1,533 |
| fts_artifacts | 1,523 |
| linked_artifacts | 130 |
| distinct_headlines | 790 (747 in the current year) |
| primary_documents | **0** |
| own_domain_items | **0** |
| by_source_type | web_news 1,013 · financial 480 · regulatory 27 · social 8 · permit_utility 3 · academic 2 |

Monthly distinct headlines, Jan to Dec 2026: 21, 29, 8, 52, 31, 58, 101, 90, 72, 148, 137, 0.

## Why it is thin

The rule (`docs/bl4/evidence-pack.md`): thin when (no primary row **and** no own-domain item) **or** fewer than
25 distinct headlines. Alphabet clears the headline test 32 times over and fails only the first clause:

- `public.sec_filings` has **0 rows** for `company_uid = cmp_cafc7170ed01c2f5` (any form), measured 2026-12-02 13:43 CT,
  although Alphabet is a large SEC registrant (CIK 1652044) that files 8-K, 10-Q and 10-K.
- `companies.website_url` is null, so no item can count as own-domain (`abc.xyz` and `blog.google` items are not credited).

Queue row updated: `status='thin'`, `attempts=0`, `last_run=2026-12-02 19:43:53 UTC`, note records the counts and cause.
Notion log line appended to page `41389a0c1680803dbb99e929c19d402d` (PACK · PARKED).

## Rule problems

1. **The thin test measures data plumbing, not evidence.** A company with 790 distinct headlines and full SEC
   filings available on EDGAR parks because the estate has not linked its filings to the company_uid. The step-2
   fallback in the brief (SEC EDGAR from this machine) would have supplied the primary text. Fix the data, not the
   rule: load Alphabet's 8-K/10-Q/10-K into `sec_filings` by CIK and set `companies.website_url = 'https://abc.xyz'`,
   then re-queue. Expect the same cause for other large registrants whose filings are not yet linked.
2. **Anticipated fit problem for the re-run (not tested here):** the peers rule requires `passive` and
   `active_system` rows and the profit pool requires a `passive` row with a `cpo_effect`. Those are optical-industry
   layers; a hyperscaler/cloud company has no natural passive vs active split, so a re-run would have to force a
   mapping (for example own infrastructure vs cloud/model platforms) to pass G1.

---

# Re-run (after FDY-578): G1 PASS

- Start: 2026-12-02 14:08 CT · End: 2026-12-02 14:31 CT (23 minutes)
- **Result: G1 PASS on attempt 2, rendered and stored.**
- All working files are inside this folder (`raw/`: fetched texts, `get.mjs`, `velocity.py`, `evidence_build.py`,
  `spec_build.py`, `spec_text.py`, HTML chunks); no shared scratchpad was used.

## Pack
`bl4_build_pack('cmp_cafc7170ed01c2f5')` returned **status `ok`**, pack `a5b17d24-2543-4fe1-adc3-a9c1900286a4`
(`pack.json`, overwritten; the first run's thin pack 55bc7596 is superseded). Counts: 12 primary documents (Alphabet
8-K/10-Q, now matched by CIK), 1 own-domain item, 790 distinct headlines (747 current year), 1,533 raw artifacts,
130 linked. The stored `bl4_evidence_packs.pack` JSON has no `pack_id` key; I added it to `pack.json` from the
table id so the file is self-describing.

## Sources
17 sources: **15 VRF, 2 SRC**.
- Alphabet (SEC EDGAR, fetched with `fetch-doc.mjs`, plain method, none bot-walled): Q3, Q2, Q1 2026 and Q4 2025
  results releases (8-K exhibit 99.1), Q3 2026 10-Q, June 2026 equity-raise release, November euro and Canadian
  dollar notes 8-Ks.
- Peers and suppliers (each issuer's own 8-K exhibit): Microsoft, Amazon, Oracle, Broadcom, Micron, Corning.
- Evidence pack (velocity), VRF per the brief.
- SRC: Converge Digest Q3 call write-up and CNBC (both verbatim `public.artifacts.raw_content`; md5 checked
  against the database).
- `evidence.json` excerpts are verbatim; HTML entities decoded and whitespace collapsed (stated in `_note`).

## G1
| Attempt | Result | Blockers |
|---|---|---|
| 1 | FAIL | `number_mismatch` ×8: three derived values rounded beyond the 1% tolerance (2.5% vs 2.53%, $3.3B vs 3.34, $2.4B vs 2.439) and the prose using them; "30 September" without a year parsed as the number 30 |
| 2 | PASS | none |

Fixes were precision and date format only; no evidence was changed and no number was invented. Body 2,157 words;
thesis 75; punchline 36; Take position 54; personas 59/70/63 words; 7 figures (agreements timeline, financials,
unit economics bridge, where they play, profit pool, peers, signal velocity); 51 derived entries; 4 forward watch items.
I did not pre-run the validator or `extractNumbers`; attempt 1 was the first check.

## How the optical-shaped rules were mapped (hyperscaler)
- **Peers** (`passive` / `active_system`): active / system = cloud platforms selling AI capacity (Google Cloud,
  Azure, AWS, Oracle cloud infrastructure); passive = Alphabet's supply chain (Broadcom AI semiconductor, Micron
  Cloud Memory, Corning Optical Communications). Stated in the caption and in section 04. Microsoft publishes Azure
  growth but no Azure dollar revenue, so that row has no revenue.
- **Profit pool**: same mapping plus `compute` for custom accelerator silicon; Alphabet's $924.4 billion purchase
  commitments as a cell; Alphabet spend per gigawatt and by supplier left `unsized`. `cpo_effect` texts are
  qualitative (no source quantifies co-packaged optics for Alphabet).
- **Financials**: charts Google Cloud revenue and *segment operating income* in the `net_income` field, because
  Alphabet's net income swings with equity-security gains ($98.0 billion gain in Q2, $8.2 billion expense in Q3).
  The caption says so, but the renderer still labels the series "Net income" (legend and table header).
- **Unit economics**: incremental margins on operating income; incremental ROIC is an estimate on net PP&E added
  in nine months (no cost of capital in any source, so no accretion claim). Customer funding = deferred revenue
  inflow (2.53% of capex); outside equity and debt = 104.8% of capex is reported as `other`.

## Not-advice line
G1 does not require it (`validate-spec.mjs` has no check); the renderer appends "This is market intelligence, not
investment advice." after the basis. I kept it out of both `take.position` and `take.basis`, so the page shows it once.

## DB rows written
- `briefing_reviews` **7c678fa8-8b78-4ae1-b461-097fa4d2e310** (G1-AUTO, bl4-g1, PASS, blockers []), read back.
  Alphabet had **no** company `briefings` row, so record-g1's SQL **created** one: `briefings`
  **b0a7e546-371c-4a55-bfc9-3aa2f7fc1b3d** (title "Alphabet", status `planned`, tier `standard`, version 1). The
  review is attached to that new row.
- `bl4_briefs` **89410cb7-2543-4004-90fb-7d4bd3d47994** (standard, as_of 2026-12-02, g1_result PASS). HTML sent in
  5 chunks, each verified by md5; the final 33,958 characters (the inlined `figures.client.js`) were copied server-side
  from the NVIDIA row after checking that tail's md5 equals this render's. `md5(html)` =
  f7475017cd323eee6ae19b40f7c92658 = local `briefing.html`. `spec` set from the JSON embedded in that HTML
  (identical to `spec.json`).
- `bl4_company_queue`: status `g1_pass`, attempts 2, last_run set, note appended.
- No `bl4_logos` row, so `logo` is null.
- Notion: four gate lines (PACK, SPEC, G1-AUTO, RENDER, all PASS) appended to page 41389a0c1680803dbb99e929c19d402d.

## Rule and pipeline observations
1. **Rounding tolerance bites small numbers.** The 1% derived-value tolerance means "2.5%" cannot stand for 2.53%
   or "$2.4 billion" for $2,439 million. Writers must quote two decimals on small values, which reads worse than
   the honest rounding. Large numbers round freely ($132.0 billion for 131,953 passes). Consider an absolute
   tolerance of half the last printed digit.
2. **Bare day-month dates are numbers.** "30 September" fails as the figure 30 unless the year is attached; the
   date regexes need a year. Harmless once known, but every writer will hit it.
3. **Unit-blind table numbers (same as NVIDIA).** Releases print millions bare, so "$42,870 million" fails against
   "42,870"; I added 14 no-op `x / 1000` derived entries.
4. **Optical-shaped rules force a mapping for a hyperscaler** (see mapping above). The renderer labels still say
   "Passive layer" / "Active / system layer" and the financials chart says "Net income" for operating income.
5. **record-g1 creates a briefing row when none exists.** For Alphabet that meant a new `planned` standard row,
   which puts Alphabet on the shelf as Coming Soon. That is by design (g1-rules.md), but worth knowing for a pilot.
6. **Velocity is nearly all secondary.** Only 2 of 747 headlines came from Alphabet domains (weight 1.0); 586 were
   weighted 0.25. The pack's 12 primary filings are listed under `primary`, not `items`, so they never enter the
   weighted series. Publisher tiers and themes are keyword heuristics; 13% of weighted volume is "other".
7. **The HTML insert is the costliest step.** A 153 KB page has to travel through the SQL connector in chunks;
   the inlined `figures.client.js` is identical for every briefing (same md5 across the three other stored
   rows), so storing it once and referencing it would cut each insert by a fifth.
