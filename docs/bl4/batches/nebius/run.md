# BL4-10 run: Nebius

- Company: Nebius Group N.V. · queue rank 22 · SEC CIK 1513845 · foreign private issuer (6-K/20-F; Nasdaq: NBIS)
- Start: 2026-12-02 23:37 CT · End: 2026-12-03 00:00 CT (about 23 minutes of work; the session was continued once after a context reset)
- **Result: G1 PASS on attempt 2. Albert scored 96 in round 1. Rendered; load.json written (no `bl4_briefs` insert, per the cloud brief).**

## Pack
`bl4_build_pack` returned pack `d9c28d9c-c56a-410f-86da-d38e2970b064`, status `ok` (not thin), window 2025-12-03 to 2026-12-03.
- Counts: 925 distinct headlines (919 in the current year), fts 1,439, raw 1,485, linked 1,241, own-domain 5, **primary 0**.
- With no primary documents in the pack, the last four quarterly 6-K exhibit 99.1 releases were ingested into `public.artifacts` with INSERT…SELECT (crawler `bl4-issuer-release-ingest_v1.0`, auto_id `MANUAL-FDY-581`, source_type `financial`, sec_form_type `6-K`, url checked absent first): Q3 2026 `5c03d8ad-9ebd-449f-b0b8-24752b2209c2` · Q2 2026 `f644fd62-3436-4413-92ca-0f53bf91401c` · Q1 2026 `acd438dc-b4ef-485e-be18-6611b3b27930` · Q4 2025 `4c2e5564-d3e1-44b6-b6d9-27cd7f5406eb`. The pack was not rebuilt because it was not thin (Schneider precedent).
- Weighted velocity computed in SQL (`raw/velocity.sql` → `raw/velocity.json`): January to November 875 headlines, 34 at tier 1.0, 574 at 0.6, 267 at 0.25.

## Sources: 23 (18 VRF, 5 SRC)
- **VRF, Nebius (S1–S11):** 6-K exhibits 99.1 (results releases) and 99.2 (shareholder letters) for Q3 2026, Q2 2026, Q1 2026, Q4 2025, plus the Q3 2025 letter, the second Meta agreement release and the Citi facility release.
- **VRF, peers (S12–S17):** CoreWeave, Microsoft, Amazon, Alphabet, Oracle passages reused verbatim from `coreweave/evidence.json`; Applied Digital from `equinix/raw/`.
- **VRF, pack (S18):** counts only. **SRC (S19–S23):** 247 Wall St., TechCrunch, FuelCellsWorks, Converge Digest, St. Louis Public Radio (verbatim `artifacts.raw_content`).
- sec.gov fetched only via `artifact_body_sec_http_get`; HTML stripped by SQL regex `(?is)<script.*?</script>` then tags; entities decoded with Python `html.unescape`. `raw/evidence_build.py` → `evidence.json`; `raw/spec_build.py` → `spec.json`.

## G1 attempts
1. 2026-12-02 23:55 CT · **FAIL** · `number_mismatch` ×2: the depreciation-stress margin was written "1.5%" but the formula gives 1.522% (>1% off).
2. 2026-12-02 23:55 CT · **PASS** · 0 blockers · body 2,488 words · thesis 72 · punchline 32 · position 44 · 7 figures · 6 forward watch items · 57 derived entries (17 identity "$X million" entries for bare table millions).

## Albert
- Round 1 (`albert-r1.json`): **96** (insight 23 · evidence 20 · structure 13 · actionability 15 · balance 10 · clarity 10 · figures 5). Input = "BRIEFING TYPE: company" + the exact `albert-text.mjs` output (31,407 chars, not condensed). No further rounds; Albert's fixes (section-title wording, fold the unit-economics verdict into the Take) were not applied, so the spec stays exactly as scored.

## DB rows (all read back)
- **`briefing_reviews` `d70cc57e-dfc8-4997-8595-53f74c010688`:** G1-AUTO, bl4-g1, PASS, blockers `[]`, created 2026-12-03 05:58 UTC, on briefing `d924f066-9e2f-4353-af3c-cdc55eaf8114` v1. That row pre-existed: tier **`deep`**, status `draft`, title "Nebius — The Most Dramatic Corporate Reinvention in Tech" (P8 still live).
- **`bl4_company_queue`:** `g1_pass`, attempts 2, last_run 2026-12-03 05:58 UTC; note appended.
- **`public.artifacts`:** 4 rows inserted (above).
- **Logo:** `bl4_logos` has no row → `spec.logo` null (LOGO PARKED).
- **load.json:** html md5 `60524193c9d99049c8870509c50d7e0d`, spec md5 `8170804989ff40c7401527edae8797c1`.

## Findings worth noting
- Q3 2026 revenue $980.8 million (+571%), but ~$325 million was non-recurring asset-light revenue; underlying ~+12.6% QoQ. Operating income $50.4 million, the first positive quarter in the series.
- Capex was 786.4% of nine-month revenue; 2026 capex guide raised to ~$27 billion while revenue goes to the low end of $3.0-3.4 billion. 2027: revenue $12-13 billion on capex $40-45 billion.
- Q3 prepayments were billed, not collected: receivables +$3,761.8 million vs deferred revenue +$3,434.0 million; Q3 operating cash flow −$273.0 million (nine months +$4,231.1 million).
- Third-party colocation delays (New Jersey tranches to 2Q27); owned sites reported on time.

## Rule and tooling problems
1. **P8 still live:** record-g1 attached a standard-tier PASS to the existing `deep`/`draft` briefings row.
2. **Shared scratchpad collision:** sub-agents share one scratchpad directory. My `albert-in.txt` was overwritten by another subject's (Blackstone) text between write and read; caught before sending and regenerated under a subject-prefixed name. Use subject-prefixed scratch files.
3. **Source inconsistency:** the Q3 2026 letter's cover graphic prints "$17–20B 2027 preliminary revenue guidance" and "2027 capex $12–13B" (labels transposed vs the body text, which gives revenue $12-13 billion and prepayments "$17 20 billion" with a dropped dash). The briefing cites only the body text and avoids the 2027 prepayment range.
4. **Validator gaps (known):** thesis, punchline, kickers, subtitle and change_view are not number-checked; hand-checked. Derived-formula sign matters (a loss must be written as a positive formula, e.g. `980.8 * 0.1 - 50.4`).

## Notion lines
2026-12-02 23:44 CT · Nebius · companies · standard · PACK · PASS · Pack d9c28d9c built ok (925 distinct headlines, 0 primary in pack); four 6-K results releases ingested into artifacts.
2026-12-02 23:55 CT · Nebius · companies · standard · SPEC · PASS · Spec written from 23 sources (18 VRF), 2,488 body words, 7 figures.
2026-12-02 23:55 CT · Nebius · companies · standard · G1-AUTO · PASS · Passed on attempt 2 after one number_mismatch rounding fix; Albert 96 in round 1; briefing_reviews d70cc57e (attached to existing deep-tier row, P8).
2026-12-02 23:47 CT · Nebius · companies · standard · LOGO · PARKED · No bl4_logos row for the company; spec.logo null.
2026-12-02 23:59 CT · Nebius · companies · standard · RENDER · PASS · briefing.html rendered (7 figures) and load.json written with md5s.
