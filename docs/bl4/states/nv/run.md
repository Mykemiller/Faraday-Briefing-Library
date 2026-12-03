# Nevada (US-NV) — BL4-10 Lane B run log

- Briefing: `850476cd-6211-4851-916c-03848d37103f`, version 1, tier standard. The row is now `status='draft'`, `briefing_type='jurisdiction'` and `jurisdiction_id='US-NV'`. It was not published.
- Evidence cut-off: 2026-12-03. Session ran 04:47 to 05:17 CT on 2026-12-03 (about 30 minutes).
- G1 (validate-profile): **PASS on attempt 3**. The review row is `0ad5d417-c803-4be2-bc13-b0467a31a8a3` (G1-AUTO, reviewer bl4-g1-profile, 2026-12-03 11:14:54 UTC).
- Albert: round 1 scored **97**. No further rounds, because the target is 85 or more.
- Body: 2,121 words, 5 figures (jpas_profile, energy_posture, water_stress, footprint_timeline, momentum_matrix), 24 sources (17 VRF, 7 SRC).
- Momentum call: local mixed, state mixed, federal mixed.

## Sources fetched (all through `public.abf_http_get` from the database)

| Id | Source | Kind / tier | HTTP |
|---|---|---|---|
| S1 | BHE 10-Q, Q3 2026 (SEC EDGAR) | utility_filing VRF | 200 |
| S2 | EIA Nevada state profile | agency VRF | 200 |
| S3 | EIA-860 generation (Faraday DB) | database SRC | n/a (SQL) |
| S4 | CAISO queue (Faraday DB) | database SRC | n/a (SQL) |
| S5 | Governor EO 2026-005 (PDF, via r.jina.ai) | official_statement VRF | 200 |
| S6 | Nevada Current, 2026-09-18 (PUCN Fleet gas approval) | news SRC | 200 |
| S7 | US Drought Monitor state statistics API (aoi=32) | agency VRF | 200 |
| S8 | Water stress (Faraday DB) | database SRC | n/a (SQL) |
| S9 | Facilities capacity (Faraday DB) | database SRC | n/a (SQL) |
| S10 | NRS 360.754 | statute VRF | 200 |
| S11 | NELIS AB81 | bill VRF | 200 |
| S12 | Nye County news flash 1530 (Ordinance 631) | local_record VRF | 200 |
| S13 | Nye County news flash 1540 | local_record VRF | 200 |
| S14 | White Pine County news flash 164 (Res. 2026-18) | local_record VRF | 200 |
| S15 | Lyon County BOCC agenda, 2026-08-06 (PLZ-2026-041) | local_record VRF | 200 |
| S16 | NVBEX, 2026-08-12 (Lyon 3-1 vote) | news SRC | 200 |
| S17 | Federal Register EO 14318 (API) | regulatory_order VRF | 200 |
| S18 | BLM Townsite decision | official_statement VRF | 200 |
| S19 | Rep. Titus release (Public Lands Accountability Act) | official_statement VRF | 200 |
| S20 | Sen. Cortez Masto release, 2026-11-18 | official_statement VRF | 200 |
| S21 | senate.gov senators_cfm.xml (officials) | agency VRF | 200 |
| S22 | clerk.house.gov MemberData.xml (officials) | agency VRF | 200 |
| S23 | nga.org Governor Lombardo (officials) | agency VRF | 200 |
| S24 | JPAS state readings (Faraday DB, per-tier readings only) | database SRC | n/a (SQL) |

Fetched but not used:
- Legistar web API: reno, clarkcounty and washoe returned 500 "not set up", and cityofhenderson failed with an SSL error. Nevada has no Legistar clients.
- Lyon minutes PDF and White Pine resolution PDF: both are scanned images with no text layer.
- reno.gov moratorium pages: not found.

## Deviations and rule/tooling notes

1. **`rb_fetch_text` returned empty bodies.** `abf_http_get` was used for every fetch instead, and PDFs went through `r.jina.ai`.
2. **The brief's script-strip regex `<script[^>]*>.*?</script>` erased the BHE 10-Q body.** Postgres fixes greediness from the first quantifier, as the overnight lessons warn. It was replaced with `(?is)<script.*?</script>`. Separately, regexp repetition counts must stay at 255 or below.
3. **G1 attempts 1 and 2 failed on number_mismatch.**
   - Attempt 1: derived values rounded beyond the validator's roughly 1% tolerance (0.8 against 0.791). Also, the USDM CSV excerpt was not readable as numbers, because NUM_RE's lookbehind excludes `,`. The excerpt was re-rendered as "column value" pairs, with the values unchanged.
   - Attempt 2: 0.12 against 0.121.
   - No validator or rule was edited.
4. **Lyon County outcome.** The VRF record (S15) is the agenda, and the 3-1 approval comes only from news (S16). The matrix row says "(reported approved 3 to 1)".
5. **The Reno moratorium was omitted** because no primary source was available.
6. **The White Pine moratorium's 180-day term is not stated,** because the resolution PDF is a scan.
7. **No PUCN docket number was found** for the Fleet Data Centers gas approval. It is attributed to Nevada Current (SRC) and worded without claim words.
8. **Queue coverage is thin.** Only the CAISO queue is held; NV Energy's own queue and LBNL data are not covered. The brief says so in the figure caption and the text.
9. **Aaron Ford** appears in one news page as "incoming governor". This was not sourced to a primary record and is not used. NGA lists Lombardo as governor as of 2026-12-03.
10. **Albert round-1 suggestions were not applied.** The score was already 97, and several suggestions would have added unsourced claims.
11. **Renderer issues** (seen in the screenshots, not fixable from the spec):
    - Fig 2 labels the bar "Generation mix, share of in-state output", but the data is share of operating nameplate capacity. The caption states the basis correctly.
    - Fig 3's "Share of state data center MW" column renders empty.
    - Fig 4's 2026 bar carries an unlabelled marker dot.
    - Long row labels are ellipsised in Figs 2, 3 and 5. The full text is in the data tables.
12. The cover shows "NV / NEVADA". The momentum-call block follows section 05 (legislative momentum).

## DB rows written

- `briefing_reviews` insert `0ad5d417-c803-4be2-bc13-b0467a31a8a3` (G1-AUTO PASS).
- `briefings` `850476cd-…` updated: `status` planned → draft, `briefing_type='jurisdiction'`, `jurisdiction_id='US-NV'`.
- No `bl4_briefs` insert, no Notion calls, no DELETE/DROP/TRUNCATE/DDL.

## Notion lines

- 2026-12-03 04:47 CT · Nevada (US-NV) · jurisdiction · standard · PACK · PASS · Pack has 104 items and 94 usable sources; momentum scores are local 38, state 36, federal 43.
- 2026-12-03 05:05 CT · Nevada (US-NV) · jurisdiction · standard · SPEC · PASS · Spec has 2,121 body words, 5 figures and 24 sources (17 VRF); momentum calls are local mixed, state mixed, federal mixed.
- 2026-12-03 05:10 CT · Nevada (US-NV) · jurisdiction · standard · G1-AUTO · PASS · Passed on attempt 3; attempts 1 and 2 failed number_mismatch (derived rounding, and a CSV excerpt the validator could not read as numbers).
- 2026-12-03 05:12 CT · Nevada (US-NV) · jurisdiction · standard · ALBERT · PASS · Round 1 scored 97, so no revision rounds were needed.
- 2026-12-03 05:15 CT · Nevada (US-NV) · jurisdiction · standard · RENDER · PASS · Rendered 166,114 bytes with all five figures; the screenshots were checked and show known renderer label issues only.
