# BL4-06 run: Dominion Energy

- Company: Dominion Energy · queue rank 48 · SEC CIK 715957 · public (NYSE: D)
- Start: 2026-12-05 19:16 CT · End: 2026-12-05 19:32 CT (about 16 minutes)
- **Result: G1 PASS on attempt 1. Rendered; load.json written (no `bl4_briefs` insert, per the env brief).**

## Pack
`bl4_build_pack('cmp_b5a9d868ced8db17', 12)` returned pack `955835cc-3c06-43ca-8fdf-034a19015dd9`, status `ok`, window 2025-12-06 to 2026-12-06.
- Counts: 415 distinct headlines (413 in the current year), 620 raw artifacts, 546 linked, 340 full-text matches, 0 own-domain items, 12 primary documents (all SEC filings).
- `pack.json` was not saved locally (the env brief says not to pull the whole JSON). Read it from the `bl4_evidence_packs` row.
- Weighted velocity computed in SQL (`raw/velocity.sql` → `raw/velocity.json`). January to November 2026: 401 distinct headlines, of which 23 at tier 1.0, 310 at 0.6 and 68 at 0.25. Tier 1.0 here also includes the pack's `regulatory` and `state_puc_filing` items (regulator documents are primary).

## Sources: 21 (17 VRF, 4 SRC)
- **VRF, Dominion (S1–S10):** results releases (8-K exhibit 99) for Q3, Q2, Q1 2026 and Q4/FY 2025; Q3 2026 10-Q (nine verbatim passages); FY2025 10-K (five verbatim passages); the NextEra combination release (8-K ex. 99.1, 18 May 2026); the Virginia benefits package release (8-K ex. 99.1, 14 Sept 2026); the special-meeting vote 8-K (Item 5.07); the HSR expiry 8-K (Item 8.01).
- **VRF, peers (S11–S16):** Q3 2026 releases of NextEra, Southern, Duke, AEP, Entergy, Exelon (full stripped text).
- **VRF, pack (S17):** counts only.
- **SRC (S18–S21):** DCD (large-load queue plan), Utility Dive twice (PJM RTEP, SCC cost allocation), EnkiAI (contracted capacity, October 2025); verbatim `artifacts.raw_content`, md5 checked against the database.
- All sec.gov documents fetched through `public.artifact_body_sec_http_get`; HTML stripped by SQL regex; entities decoded with Python `html.unescape`. `raw/evidence_build.py` builds `evidence.json`; `raw/spec_build.py` writes `spec.json`.
- Not used: the 54.9 GW contracted-capacity figure reported by DCD in November 2026. Every pack artifact carrying it points at a DCD index URL (`/en/news/?term=north-america`, `/en/news/`), which is an index page under the brief's rules, even though G1's URL check would not catch the `?term=` form.

## G1 attempts
1. 19:31 CT · **PASS** · 0 blockers · body 2,465 words · thesis 74 · punchline 38 · position 53 · personas 53/64/55 · 7 figures · 4 forward watch items · 91 derived entries.
   Before running G1 I checked the numbers with my own script, which reimplements the documented normalisation; it is not the validator. It caught three derived problems that never reached G1: a billion-scaled input, an unused ratio, and NextEra's 1.6% rounding outside the 1% tolerance (now 1.56%).

## DB rows (all read back)
- **`briefing_reviews` `bdeb0c0e-d627-4589-88e7-a9d4a5c96485`:** G1-AUTO, bl4-g1, PASS, blockers `[]`, briefing `5dc6ef6e-db50-487b-bf1d-7d26d46c259d`, v1. The briefing row already existed with status `planned`, tier **`deep`**, not standard (P8 is still live). It is the only review on that briefing.
- **`bl4_company_queue`:** `g1_pass`, attempts 1, last_run 2026-12-06 01:32 UTC; note appended.
- **Logo:** `bl4_logos` has no row, so `spec.logo` is null (LOGO PARKED).
- **load.json:** html md5 `e8f4567e96c9d9e69c87d96aa925b941`, spec md5 `f17ab1417229d821087a796e8e5aec73`.

## Findings worth noting
- The data-center proxy is the 10-Q's **high-load** revenue class (Virginia customers with forecast demand of 25 MW or more and a load factor of at least 75%). It was $2,156 million in nine months, up 64.8%: 19.0% of Virginia Power revenue and 14.3% of Dominion's. Data centers were 28% of Virginia Power's 2025 electricity sales.
- The large-load queue held roughly 70 GW, against a 24.7 GW system peak; about 25 GW had connection dates through 2031 (DCD, SRC). No source gives a minimum purchase. From January 2027 a new high-load connection needs a 14-year contract with collateral and demand minimums.
- The NextEra all-stock combination (0.8138 shares, Dominion holders about 25.5%) has shareholder approval (98.4% of votes cast) and HSR clearance. FERC, NRC and three state approvals remain; closing is expected in the second half of 2027.
- Unit economics: the incremental operating-earnings margin is 12.0% on reported revenue but 26.7% net of fuel and purchased energy. Capex is 56.7% of revenue, and operating cash after dividends covers 34.1% of it. The nine-month return on spending is about 3.8%, or 5.1% annualised (estimates), against a 9.80% allowed ROE. No accretion claim is made.

## Rule and tooling observations
1. **P8 still live:** the standard-tier PASS attached to an existing `deep` briefings row.
2. **Units (P3):** 49 identity `derived` entries, because release, 10-Q and 10-K tables print bare millions or billions. One input failed in my pre-check because the 10-K writes "$64.7 billion" in prose but the table writes bare numbers.
3. **"Corning" in every render:** the renderer inlines its figure library, whose JS header comment says "Ported from the approved Corning Optical template". The name appears once in `briefing.html` as a code comment. It is not visible on the page and not in the spec. The Equinix render has the same comment. The fix belongs to the renderer owner (shared file, not edited here).
4. **Index-URL gap:** `sourceUnusableReason` does not reject query-string index pages like `?term=` (only `s|q|query|search`). I excluded such a source by hand.
5. **Peer rule update:** the spec uses 6 other peers plus Dominion. Every row carries `revenue`. Growth is Q3 revenue growth in reporting currency. Revenue includes fuel pass-through, as the caption says. No source states market shares, so none are cited.
