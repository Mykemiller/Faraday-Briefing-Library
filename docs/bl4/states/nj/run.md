# New Jersey (US-NJ) · BL4-10 Lane B run notes

- Ticket: FDY-581 (BL4-10), Lane B, state briefing.
- Briefing: `5a8f3e35-bfa5-4381-b553-2266b59c5a28`, version 1, tier standard, as_of 2026-12-03.
- Start: 2026-12-03 09:20 CT (15:20 UTC). Close: 2026-12-03 09:53 CT (15:53 UTC), about 33 minutes of wall
  clock. The session spanned a context reset.
- Result: G1-AUTO PASS on attempt 1 (0 blockers). Albert scored 95 in round 1 (target 85); no further rounds.
- Body: 2,320 words by the validator count. 5 figures. 28 sources, 18 VRF and 10 SRC.
- Section shares (whitespace count of section paragraphs only, 1,860 words): energy 29.7%, water 16.2%,
  footprint 13.3%, legislative 35.5%, tax 5.3%.
- Status: the briefings row was `planned` and is now `draft`. Nothing is published.

## Pack
`pack.json` holds 122 items. Momentum items: local 37, state 120, federal 14. PACK · PASS (not thin).

## Fetch log (primary text, all fetched 2026-12-03)
Each excerpt is in `raw/<name>.txt` with a header giving source, URL and fetch method. `evidence.json` excerpts
are the raw file bodies (headers stripped, whitespace collapsed); the news file is split into its sections.

| Ref | Source | Method |
|---|---|---|
| S1 | PSEG 10-Q, Q3 2026 (capacity prices, RBP, Salem uprates) | `artifact_body_sec_http_get` |
| S2 | PJM InsideLines, 2028/2029 BRA results (2026-07-14) | `rb_fetch_text` / `abf_http_get` |
| S3 | EIA-860 generator inventory, NJ | Faraday database aggregate |
| S4 | PJM queue, NJ entries | Faraday database aggregate |
| S5 | NJ Legislature, A796 (P.L.2026, c.32) bill record + text | `abf_http_get` |
| S6 | NJ Legislature, S3379 (P.L.2026, c.75) | `abf_http_get` |
| S7 | NJ Legislature, S4390 (P.L.2026, c.77) | `abf_http_get` |
| S8 | NJ Legislature, A4881 (P.L.2026, c.42, Power NJ Act) | `abf_http_get` |
| S9 | NJ Legislature, A5482 | `abf_http_get` |
| S10 | NJ Legislature, A3966 | `abf_http_get` |
| S11 | NJ Legislature, S4304 | `abf_http_get` |
| S12 | Governor's release, data center plan (2026-08-27) | `abf_http_get` |
| S13 | Newark Legistar, 26-1288 and 26-1273 | Legistar web API via `abf_http_get` |
| S14 | Aqueduct 4.0 county overlay, SDWIS, USGS with dc_facilities | Faraday database query |
| S15 | NOAA drought.gov, NJ state page | r.jina.ai via `abf_http_get` |
| S16 | Facility capacity (`jw_facilities`, `dc_facilities` counts) | Faraday database query |
| S17 | Moratorium Nation inventory, NJ rows (CC-BY-4.0) | Faraday database |
| S18 | NCSL "Subsidizing Servers" staged row | Faraday database (`ncsl_incentive_programs`) |
| S19 | JPAS tier readings and state medians | read-only SQL on `v_jw_brief_tier_readings` + `jurisdictions`; no `jpas_breakdown` / `jpas_quality_breakdown` selected |
| S20 | senate.gov senators_cfm.xml (Booker, Kim) | `abf_http_get` |
| S21 | clerk.house.gov MemberData.xml (NJ02 Van Drew) | `abf_http_get` |
| S22 | nga.org, Governor Sherrill | `abf_http_get` |
| S23 | PJM RPM auction schedule | `abf_http_get` |
| S24 | Nebius / Bloom fuel cells (FPJ coverage) | `public.artifacts` stored copy |
| S25 | Planetizen, Jersey City standalone ban | `public.artifacts` stored copy |
| S26 | FuelCellsWorks, Nebius block activation | `public.artifacts` stored copy |
| S27 | Federal Register, EO 14318 | Federal Register JSON API via `abf_http_get` |
| S28 | Federal Register, Proclamation 11014 | Federal Register JSON API via `abf_http_get` |

Not used: a 6abc report on a Vineland fine (its only URL was a news.google.com redirect, which the validator
treats as unusable; the raw file keeps it as section B, uncited). Legistar probes for other NJ cities returned
"not configured" or SSL errors, so Newark is the only local primary record. No exact-day FERC order text was
reachable, so FERC actions appear in prose via PSEG's 10-Q and PJM, and the federal matrix rows use the two
Federal Register documents.

## Officials (all HTTP 200, fetched 2026-12-03)
- S22 nga.org: Governor Mikie Sherrill; S12 corroborates (signing release).
- S20 senate.gov: Cory A. Booker and Andy Kim.
- S21 clerk.house.gov: NJ02 Jefferson Van Drew. The file names no townships, so the text does not tie any campus
  to his district (Piscataway is not in NJ02; Vineland, the Nebius site, is in south Jersey, but no source maps
  it). Flag for review: a central-Jersey member might be the better representative pick.

## G1 attempts
1. PASS, 0 blockers (validator first run; dropped-for-profile codes only: figures_short (signal_velocity),
   persona_take_missing, unit_economics_missing, profit_pool_missing). Later accuracy edits (nuclear capacity
   "attributed to PSEG Nuclear LLC in the inventory"; Pledge wording "hyperscalers and AI companies";
   Moratorium Nation "records" Mullica and Galloway; East Windsor raw text restored verbatim; Nebius line in the
   facilities raw file rewritten as a query-verifiable 0-rows statement) were each re-validated PASS.

G1 is recorded as `briefing_reviews` id `4763785c-767e-4f16-9510-04967b2c2063` (G1-AUTO, PASS, version 1,
reviewer bl4-g1-profile, created 2026-12-03 15:51:51 UTC). Read back. The spec was not changed after recording.

## Albert
- Round 1: **95** (`albert-r1.json`; insight 23, evidence 19, structure 14, actionability 15, balance 10,
  clarity 9, figures 5), on the exact `albert-text.mjs` output (29,130 characters). Score of record.
- Suggested fixes not applied (all optional style edits; applying them would change the text after review):
  shorter sentences in section 04; a thesis link at the end of section 03; "filings" plural; a phrase on the shift
  from incentives to cost recovery in the thesis.

## Momentum call
- Local: **headwind**. S13 (Newark Resolution 26-1288, adopted 2026-09-09), S17 (Sayreville 18-month prohibition),
  S25 (Jersey City standalone ban, press coverage).
- State: **mixed**. S5 (c.32 large-load standards and rate class), S7 (c.77 halves the Next New Jersey
  allocation), S8 (Power NJ Act, advanced nuclear path).
- Federal: **mixed**. S27 (EO 14318), S28 (Proclamation 11014).

## Render
- `nj.html`: 170,002 bytes on disk (renderer reported 169,946). Figures: jpas_profile, energy_posture,
  water_stress, footprint_timeline, momentum_matrix.
- Screenshots in `screenshots/` (cover plus 5 figures), each viewed. Cover shows "NJ / NEW JERSEY".
- Renderer quirks, noted and not fixed (renderer out of scope):
  - Figure 2's fixed sub-heading reads "share of in-state output", but the rows are capacity shares; the
    caption states the basis. Its "Posture metrics (tick = peer median)" rows carry no peer value.
  - Figure 3's "Share of state data center MW" column is empty (rows carry site counts in `note`).
  - Figure 4 shows 0 under construction/announced for years before the 2026 snapshot and an empty "Cancelled"
    legend entry; the caption says so and S16 states "cancelled status: 0 rows".

## Coverage gaps and judgment calls
- Queue covers only PJM's NJ slice; non-PJM utility queues are not in the data (text and caption say so).
- Nebius's 300 MW Vineland site is not in `jw_facilities`; the text says the footprint is understated.
- Moratorium Nation holds only five NJ instruments; Mullica/Galloway rest on that SRC inventory and are worded as
  what it records. Jersey City rests on press coverage and is worded as reported. Neither is in the matrix.
- NCSL's NJ cells are misaligned in the staged row; only the Next New Jersey description is cited.
- Wording kept off scaffolding words: the spec never uses the lowercase word that names an unfinished version.
- DB rows written: one `briefing_reviews` row (above); `briefings` row `5a8f3e35…` status planned → draft
  (guarded `status in ('planned','draft')`, returned `jurisdiction / US-NJ / standard / draft / 1`). No
  `bl4_briefs` insert (orchestrator loads from `load.json`). No DDL, no deletes. No Notion calls.

## Notion lines
- 2026-12-03 09:20 CT · New Jersey (US-NJ) · jurisdiction · standard · PACK · PASS · 122 items, momentum local/state/federal 37/120/14.
- 2026-12-03 09:49 CT · New Jersey (US-NJ) · jurisdiction · standard · SPEC · PASS · 2,320 words, 5 figures, 28 sources (18 VRF).
- 2026-12-03 09:51 CT · New Jersey (US-NJ) · jurisdiction · standard · ALBERT · PASS · round 1 score 95 (target 85); 1 round.
- 2026-12-03 09:51 CT · New Jersey (US-NJ) · jurisdiction · standard · G1-AUTO · PASS · 1 attempt, 0 blockers; review 4763785c-767e-4f16-9510-04967b2c2063.
- 2026-12-03 09:52 CT · New Jersey (US-NJ) · jurisdiction · standard · RENDER · PASS · nj.html 170,002 bytes, 5 figures, 6 screenshots; briefings row set to draft.
