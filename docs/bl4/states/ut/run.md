# Utah (US-UT) · BL4-10 Lane B run notes

- Ticket: FDY-581 (BL4-10), Lane B, state briefing.
- Briefing: `d13871d3-ce0d-462b-952b-f9cee7a5c7d2`, version 1, tier standard, as_of 2026-12-03.
- Start: 2026-12-03 08:43 CT (14:43 UTC). Close: 2026-12-03 09:12 CT (15:12 UTC), about 29 minutes. The session
  spanned a context reset, so these times are a lower bound on the work.
- Result: G1-AUTO PASS on attempt 3. Albert scored 94 in round 1 (target 85), so no further rounds were run.
- Body: 2,347 words by the validator count. 5 figures. 26 sources, 18 VRF and 8 SRC.
- Section shares of body words: energy 28.5%, water 18.2%, footprint 13.1%, legislative 25.3%, tax 4.8%.
- Status: the briefings row was `planned` and is now `draft`. Nothing is published.

## Pack
`pack.json` (status ok) holds 115 items, 106 usable sources. Momentum items: local 51, state 50, federal 13.
Not thin under the pack's rule. The queue block holds **0** Utah interconnection-queue rows.

## Fetch log (primary text, all fetched 2026-12-03)
Each excerpt is in `raw/<name>.txt` with a header giving source, URL and fetch method. Each `evidence.json`
excerpt is the body of its raw file. Raw folder total about 108 KB; largest file 2.2 KB.

| Ref | Source | Method | Status |
|---|---|---|---|
| S1 | PacifiCorp 10-Q, Q3 2026 (Rocky Mountain Power) | `artifact_body_sec_http_get` | 200 |
| S2 | EIA Utah Electricity Profile 2024 | `abf_http_get` | 200 |
| S3 | EIA-860 generator inventory, Utah | Faraday database (pack generation block) | n/a |
| S4 | ISO queue rows for Utah (0 rows — coverage gap) | Faraday database (`ref_ferc_queue`, pack queue block) | n/a |
| S5 | S.B. 132 (2025), Large Load Amendments | le.utah.gov via r.jina.ai / `abf_http_get` | 200 |
| S6 | NOAA drought.gov, Utah page | r.jina.ai via `abf_http_get` | 200 |
| S7 | Aqueduct 4.0 county overlay, SDWIS, USGS, with facilities | Faraday database query | n/a |
| S8 | H.B. 76 (2026), water reporting for large data centers | le.utah.gov via r.jina.ai | 200 |
| S9 | Jurisdiction Watch facility capacity, Utah (`jw_facilities`) | Faraday database query | n/a |
| S10 | Eagle Mountain City, data centers page | `abf_http_get` | 200 |
| S11 | Eagle Mountain City release, Meta expansion (2026-09-14) | `abf_http_get` | 200 |
| S12 | Eagle Mountain City council recap (2026-12-01) | `abf_http_get` | 200 |
| S13 | Logan City Council minutes (2026-06-30), 180-day temporary land use regulation | `abf_http_get` | 200 |
| S14 | Moratorium Nation inventory, Utah rows (CC-BY-4.0) | Faraday database | n/a |
| S15 | H.B. 585 (2026), energy-use reporting | le.utah.gov via r.jina.ai | 200 |
| S16 | Interim committee page, data center guardrails item (2026-11-18) | le.utah.gov via r.jina.ai | 200 |
| S17 | Utah News Dispatch, interim hearing story (2026-11-18) | r.jina.ai via `abf_http_get` | 200 |
| S18 | Legislature session dates | le.utah.gov via r.jina.ai | 200 |
| S19, S20 | Federal Register: EO 14318, Proclamation 11014 | Federal Register JSON API via `abf_http_get` | 200 |
| S21–S23 | Officials (below) | `abf_http_get` | 200 |
| S24 | JPAS tier readings and state medians | two read-only SQL queries on `v_jw_brief_tier_readings` + `jurisdictions`; no `jpas_breakdown` / `jpas_quality_breakdown` selected | n/a |
| S25 | NCSL "Subsidizing Servers" staged row | Faraday database (`ncsl_incentive_programs`) | n/a |
| S26 | Utah Code 59-12-104(84) | le.utah.gov via r.jina.ai | 200 |

Not reachable / not used: Salt Lake County Legistar API (timed out); Grand County AgendaCenter (lists 2022 files
only); Bing search (no usable results); curtis.senate.gov (no relevant posts); `rb_fetch_text` returned empty
bodies on le.utah.gov and utahnewsdispatch.com and no Utah rows from senate.gov, so `abf_http_get` (direct or via
r.jina.ai) was used instead.

## Officials sources (all HTTP 200, fetched 2026-12-03 via abf_http_get)
- S21 `https://www.senate.gov/general/contact_information/senators_cfm.xml`: Mike Lee and John Curtis (UT).
- S22 `https://clerk.house.gov/xml/lists/MemberData.xml`: UT03 Mike Kennedy, UT04 Burgess Owens. The file names
  no counties, so the text makes no campus-to-district claim.
- S23 `https://www.nga.org/governors/utah/`: Governor Spencer Cox.
- Legislators Cutler and Wilson rest on the legislature's own pages (S16/S5).

## G1 attempts
1. FAIL. `schema_invalid`: `change_log` was an array; the schema wants a string. Fixed.
2. FAIL. 2 × `legislative_claim_unsourced`: watch[2] ("bill") and watch[3] ("veto") cited only S18 (agency). Added
   S16 (VRF legislative record) to both cites.
3. PASS, 0 blockers.

G1 is recorded as `briefing_reviews` id `42ce43cd-1bbe-4072-85de-298d1044994a` (G1-AUTO, PASS, version 1,
reviewer bl4-g1-profile, created 2026-12-03 15:09:50 UTC). Read back. The spec was not changed after recording;
a re-validation at close returned PASS, 0 blockers, 2,347 words.

## Albert
Round 1 scored **94** (`albert-r1.json`; insight 22, evidence 19, structure 14, actionability 15, balance 10,
clarity 9, figures 5), on the `albert-text.mjs` output. Not applied (score above target): optional sentence
splitting; the S9 source-tag suggestion (a renderer matter); a JPAS chart (figure 1 already is one).

## Momentum call
- Local: **mixed**. S13 (Logan 180-day temporary land use regulation, headwind); S11 and S12 (Eagle Mountain Meta
  expansion and transmission line, tailwind).
- State: **mixed**. S5 (S.B. 132, tailwind), S15 (H.B. 585, tailwind), S8 (H.B. 76, mixed), S16 (interim
  guardrails plan, headwind).
- Federal: **mixed**. S19 (EO 14318, tailwind), S20 (Proclamation 11014, mixed).

## Render
- `ut.html`: 166,762 bytes on disk (renderer reported 166,704). Figures: jpas_profile, energy_posture,
  water_stress, footprint_timeline, momentum_matrix.
- Screenshots in `screenshots/` (cover plus 5 figures), each read. The cover shows "UT / UTAH".
- Renderer quirks, noted and not fixed (renderer out of scope):
  - Figure 2's fixed sub-heading reads "share of in-state output", but the rows are capacity shares; the caption
    states the basis. Long metric labels truncate.
  - Figure 3's "Share of state data center MW" column is empty, and the "Extremely high · 4.61" label runs into
    the column divider.
  - Figure 4 shows 0 under construction/announced for years before the 2026 snapshot, and a "Cancelled" legend
    entry with no data; the caption says so.

## Deviations and judgment calls
- **Queue is a coverage gap, stated plainly.** Utah sits outside the PJM/MISO/ERCOT queues held, and utility
  queues (PacifiCorp) are not in the data; text and caption say 0 rows is not a measured zero.
- **Local primaries limited to Logan and Eagle Mountain.** Other Utah moratoria rest on Moratorium Nation (S14,
  SRC); the momentum matrix uses only the fetched VRF local records.
- **No Drought Monitor feed in the database**; drought figures come from drought.gov (S6).
- **No Utah PSC docket was fetched**, so S.B. 132's implementing rule outcome is not stated.
- **Operation Gigawatt and Great Salt Lake** are not covered: no primary source was fetched for either.
- **County mapping of facilities by city** (a direct facility→county join was not available); city tallies were
  corrected in the raw file (Salt Lake City 9 sites / 542 MW, West Jordan 400 MW, West Valley City 4 sites).
- **Derived shares kept unrounded** (wind 3.16%, other 3.25%) to stay within the validator's 1% tolerance.
- **Future dates** written as "through the end of 2028" / "before 2029" to stay clear of the future_dated rule.
- **DB rows written**: one `briefing_reviews` row (above); `briefings` row `d13871d3…` status planned → draft
  (guarded `status in ('planned','draft')`, returned `jurisdiction / US-UT / standard / draft / 1`). No
  `bl4_briefs` insert (orchestrator loads from `load.json`). No DDL, no deletes.
- No validator, schema, frozen file or renderer was edited. Nothing outside `docs/bl4/states/ut/` was touched.

## Notion lines
- 2026-12-03 08:43 CT · Utah (US-UT) · jurisdiction · standard · PACK · PASS · 115 items, 106 usable sources, momentum local/state/federal 51/50/13.
- 2026-12-03 09:05 CT · Utah (US-UT) · jurisdiction · standard · SPEC · PASS · 2,347 words, 5 figures, 26 sources (18 VRF).
- 2026-12-03 09:07 CT · Utah (US-UT) · jurisdiction · standard · ALBERT · PASS · round 1 score 94 (target 85); 1 round.
- 2026-12-03 09:09 CT · Utah (US-UT) · jurisdiction · standard · G1-AUTO · PASS · 3 attempts; attempt 1 schema_invalid (change_log), attempt 2 legislative_claim_unsourced ×2 (watch cites); review 42ce43cd-1bbe-4072-85de-298d1044994a.
- 2026-12-03 09:11 CT · Utah (US-UT) · jurisdiction · standard · RENDER · PASS · ut.html 166,762 bytes, 5 figures, 6 screenshots; briefings row set to draft.
