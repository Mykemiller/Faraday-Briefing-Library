# BL4-10 run: Applied Digital

- Company: Applied Digital · queue rank 26 · SEC CIK 1144879 · public (Nasdaq: APLD) · fiscal year ends 31 May
- Start: 2026-12-03 00:00 CT · End: 2026-12-03 00:26 CT (about 26 minutes, including a context compaction mid-run)
- **Result: G1 PASS on attempt 3. Albert scored 96 in round 1. Rendered; load.json written (no `bl4_briefs` insert, per the cloud brief).**

## Pack
`bl4_build_pack` returned pack `22a8f5d3-93ff-40e9-9b4d-9691bcc4c5de`, status `ok` (not thin), window 2025-12-03 to 2026-12-03.
- Counts: 701 distinct headlines (693 in the current year), 1,106 raw artifacts (fts 1,062), 997 linked, 9 own-domain items, 12 primary documents.
- `pack.json` was not saved locally (about 520 KB). Read it from the `bl4_evidence_packs` row instead.
- Weighted velocity was computed in SQL (`raw/velocity.sql` → `raw/velocity.json`, adapted from the Equinix batch: issuer host applieddigital.com, ticker apld). January to November: 670 headlines, of which 43 at tier 1.0, 378 at 0.6 and 249 at 0.25.

## Sources: 17 (13 VRF, 4 SRC)
- **VRF, Applied Digital (S1–S7):** results releases (8-K exhibit 99.1) for fiscal Q1 2027, Q4/FY 2026, Q3 2026 and Q2 2026; the 10-Q for the quarter ended 31 August 2026 (lease note, segment table, liquidity); the 23 November 2026 8-K exhibits 99.1 (150 MW, 18-year lease) and 99.2 ($300 million bridge).
- **VRF, peer releases (S8–S12):** Equinix, Digital Realty, CoreWeave, American Tower (passages reused verbatim from `equinix/evidence.json`) and Nebius (from `nebius/evidence.json`).
- **VRF, pack (S13):** counts only.
- **SRC (S14–S17):** DCD (Delta Forge 2), W.Media (Polaris Forge 2 commissioning), Converge Digest (30 October sell-off), DCD (Harwood headline and standfirst only).
- sec.gov documents were fetched through the database (`artifact_body_sec_http_get`). `rb_fetch_text` returned only page titles for DCD and W.Media, so those pages were fetched with `extensions.http_get` (CURLOPT_TIMEOUT 25). HTML was stripped with SQL regex and entities decoded with Python `html.unescape`. S1's first part is the Equinix batch's verbatim copy of the same exhibit. `raw/evidence_build.py` builds `evidence.json`; `raw/spec_build.py` writes `spec.json`.

## G1 attempts
1. 00:19 CT · **FAIL** · 13 `number_mismatch`: derived inputs written as bare "26.2", "203.0" and "65.8", which the releases print as "$26.2 million" (the extractor scales them); text written as "$2,022 thousand"; and the knock-on derived values (12.9%, 1.6%, 2.44%, $263.2 million).
2. 00:20 CT · **FAIL** · 1 `number_mismatch`: an identity entry "$2.0 million" = 2022 / 1000 = 2.022 fell outside the 1% tolerance. It was removed. The figure is still covered by the per-megawatt-year derived value of the same key, and $2,022 thousand does round to $2.0 million.
3. 00:21 CT · **PASS** · 0 blockers · body 2,862 words · thesis 75 · punchline 35 · position 54 · 7 figures · 5 forward watch items · 64 derived entries.

## Albert
- Round 1 (`albert-r1.json`): **96** (insight 23 · evidence 19 · structure 15 · actionability 15 · balance 10 · clarity 9 · figures 5). No further rounds needed.
- Albert's three minor fixes (rephrase the basis-change paragraph, "cheaply enough" → "profitably enough", add a 12.7% blended-margin tile) were not applied, so the spec stays exactly as scored.
- The user message was "BRIEFING TYPE: company" plus the verbatim `albert-text.mjs` output.

## DB rows (all read back)
- **`briefing_reviews` `254614d4-4061-46c7-af92-334d71564b79`:** G1-AUTO, bl4-g1, PASS, blockers `[]`, briefing `f017da1f-4862-4759-935e-5f80fafeccbb`, v1, created 2026-12-03 06:24 UTC. It is the only review on that briefing.
- **P8 still live:** that briefing row already existed (created 2026-11-06), with status `planned` and tier **`deep`**, not standard. `briefings.tier` was not altered.
- **`bl4_company_queue`:** `g1_pass`, attempts 3, last_run 2026-12-03 06:24 UTC; note appended.
- **Logo:** `bl4_logos` has no row for this company, so `spec.logo` is null (LOGO PARKED).
- **load.json:** html md5 `8bb38fee09b871f9c348285653ee006f`, spec md5 `45d4530bf1e8148c1a1655a0d71d8124`.

## Findings worth noting
- **Order book.** Leases covered about 1.41 GW and about $36 billion of base-term revenue at 31 August 2026. After the November 150 MW, 18-year lease, contracted base-term revenue exceeds $41 billion (about $100 billion with renewals), across more than 1.6 GW. About 75% is from investment-grade tenants.
- **Lease pricing (estimates).** Per megawatt-year, the November lease is about $2.0 million, against about $1.67 million for Delta Forge 1 and Polaris Forge 3 and $1.65 million for Delta Forge 2. That is an implied rise of about 20%, consistent with the company's "higher pricing".
- **HPC margin.** The segment margin is 12.7% because fit-out (69.9% of segment revenue) earns 4.04%; rental revenue earns 44.6%. The year-over-year incremental margin is 15.0%.
- **Yield vs debt.** The revenue yield on stated project cost is about 11.1% (Polaris Forge 2) and 10.8% (Delta Forge 2); at the 89% NOI margin it is 9.9% and 9.6% (all estimates). Debt coupons are 6.750%, 7.000% and 9.25%; the bridge is SOFR + 300. No cost of equity is disclosed, so no accretion claim is made.
- **Funding.** Capital spending was 6.1 times revenue in the quarter and 4.7 times in fiscal 2026. Partner equity (redeemable NCI contributions) funded 63.7% of fiscal 2026 capital spending.

## Rule and tooling problems
1. **P8 is still live.** record-g1 attached a standard-tier PASS to the existing `deep` briefings row.
2. **Scaled inputs (P3).** A derived input must be written exactly as the source scales it. "$26.2 million" carries key 2.62e7, so a bare "26.2" input fails even though the text is in the source.
3. **1% tolerance.** "4.0%" for 4.042% and "2.2%" for 2.178% both fail. Values were written to the precision needed (4.04%, 2.44%).
4. **Collapsing velocity.sql.** The file carries a `--` comment, so collapsing newlines breaks it. It was run multi-line.
5. **Validator gap.** `checkNumbers` does not cover thesis, punchline, subtitle, kickers or change_view text. They were checked by hand.
6. **Inconsistent bases between releases.** The fiscal Q2 2026 release treats cloud as discontinued; Q3 does not; later releases exclude ChronoScale from non-GAAP only. The financials figure shows each quarter as printed and says so.
7. **Building numbering.** It differs between releases ("third" vs "fourth" 150 MW building), so it was avoided except where a single release states it.

## Notion lines
2026-12-03 00:05 CT · Applied Digital · companies · standard · PACK · PASS · Evidence pack 22a8f5d3 built with status ok: 701 distinct headlines, 997 linked, 12 primary documents (time approximate).
2026-12-03 00:21 CT · Applied Digital · companies · standard · SPEC · PASS · Spec written from 13 SEC primary documents and peer releases plus 4 trade sources, with 7 figures and 64 derived entries.
2026-12-03 00:21 CT · Applied Digital · companies · standard · G1-AUTO · PASS · G1 passed on attempt 3 after two number_mismatch rounds; Albert scored 96 in round 1; review 254614d4 recorded on the existing deep briefings row (P8).
2026-12-03 00:24 CT · Applied Digital · companies · standard · LOGO · PARKED · No bl4_logos row exists for the company, so the logo is null.
2026-12-03 00:24 CT · Applied Digital · companies · standard · RENDER · PASS · briefing.html rendered with all 7 figures and load.json written; queue set to g1_pass.
