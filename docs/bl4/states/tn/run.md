# Tennessee (US-TN) · BL4-10 Lane B run notes

- Ticket: FDY-581 (BL4-10), Lane B, state briefing.
- Briefing: `1a3ac7e1-d54e-4753-80af-a7d9b2759686`, version 1, tier standard, as_of 2026-12-03.
- Start: 2026-12-03 22:11 CT. Close: 2026-12-03 22:36 CT by the container clock (the session spanned a context
  reset; the container clock appears to run slow against the work done, so treat minutes as approximate).
- Result: G1-AUTO PASS on attempt 2 (attempt 1 had 1 blocker). Albert scored 94 in round 1 (target 85); no further rounds.
- Body: 2,402 words by the validator count. 5 figures. 24 sources, 16 VRF and 8 SRC.
- Section shares (thesis + sections + change view): energy 26.2%, water 12.4%, footprint 13.7%, legislative 32.8%, tax 5.7%.
- Status: the briefings row was `planned` and is now `draft`. Nothing is published.

## Pack
`pack.json` holds 143 items, 101 usable sources. Momentum items: local 86, state 49, federal 16. PACK · PASS (not thin).

## Fetch log (primary text, all fetched 2026-12-03)
Each excerpt is in `raw/<name>.txt` with a header giving source, URL and fetch method. `evidence.json` excerpts are
the raw file bodies (headers stripped, whitespace collapsed).

| Ref | Source | Method |
|---|---|---|
| S1 | TVA 10-K, FY ended 30 Sept 2026 (rates, CCC, supply mix, gas, Clinch River, risks, board) | `artifact_body_sec_http_get` |
| S2 | EIA-860 generator inventory, TN | Faraday database (pack.generation) |
| S3 | ISO queue rows, TN (PJM only) | Faraday database (pack.queue) |
| S4 | Federal Register, TVA generator interconnection PEIS notice (2026-07-20) | `abf_http_get` (GPO text) |
| S5 | NOAA drought.gov, TN state page | r.jina.ai via `abf_http_get` |
| S6 | Aqueduct 4.0 county overlay, SDWIS, USGS with dc_facilities | Faraday database query |
| S7 | Facility capacity (`jw_facilities`, `dc_facilities` counts, Memphis rows) | Faraday database query |
| S8 | Nashville Legistar, BL2026-1448 and BL2026-1391 | Legistar web API via `abf_http_get` |
| S9 | Moratorium Nation inventory, TN rows (CC-BY-4.0) | Faraday database (`moratorium_nation_inventory`) |
| S10 | TN General Assembly, HB1847/SB2128 bill record (Pub. Ch. 961) | `abf_http_get` (rb_fetch_text empty) |
| S11 | TN Secretary of State, Public Chapter 961 enrolled text (PDF) | r.jina.ai via `abf_http_get` |
| S12 | TN General Assembly, failed/deferred bill records (HB1461, SB1682, HB2456, HB2464, HB0946, HB2392, HB2047) | `abf_http_get` |
| S13 | NCSL "Subsidizing Servers" staged row + COM-01 negative space | Faraday database (`ncsl_incentive_programs`) |
| S14 | JPAS tier readings and state medians | read-only SQL on `v_jw_brief_tier_readings` + `jurisdictions`; no `jpas_breakdown` / `jpas_quality_breakdown` selected |
| S15 | senate.gov senators_cfm.xml (Blackburn, Hagerty) | `abf_http_get` |
| S16 | clerk.house.gov MemberData.xml (TN09 Cohen) | `abf_http_get` |
| S17 | nga.org, Governor Lee | `abf_http_get` |
| S18 | Federal Register, EO 14318 | `abf_http_get` (full_text html) |
| S19 | Federal Register, Proclamation 11014 | `abf_http_get` (full_text html) |
| S20 | Federal Register, TVA Sunshine Act notice, board meeting 26-03 (2026-08-20) | `abf_http_get` |
| S21 | Federal Register, TVA Sunshine Act notice, board meeting 26-04 (2026-11-10) | `abf_http_get` |
| S22 | PJM RPM auction schedule workbook | r.jina.ai via `abf_http_get` |
| S23 | TN General Assembly, About page (convening rule) | `abf_http_get` |
| S24 | Tennessee Lookout, 2026-09-09 (tax exemptions) and 2026-11-23 (Megasite Authority) | `abf_http_get` |

Blocked or unusable: tva.com (Cloudflare 403, also via r.jina.ai); tn.gov Department of Revenue data-center page
(403/404 via reader); law.justia.com (403); Legistar for Knoxville, Knox County, Chattanooga and Memphis (SSL errors);
Shelby County / Shelby County Health Department xAI turbine permits: no primary record reached, so the Colossus air
permits are not described (the text uses the Tennessee Lookout report of the NAACP suit, worded as reported).
Pack artifacts are mostly headline-only news.google stubs and were not cited.

## Officials (all HTTP 200, fetched 2026-12-03)
- S17 nga.org: Governor Bill Lee; S11 corroborates (signature line on Public Chapter 961).
- S15 senate.gov: Marsha Blackburn and Bill Hagerty.
- S16 clerk.house.gov (publish-date November 30, 2026): TN09 Steve Cohen, townname Memphis. The file does not map
  the Colossus sites to a district, so the text does not tie them to him. Middle Tennessee members (Nashville-area
  campuses) were not added; flag for review if a Nashville-district member is the better pick.
- Not named in prose: the Nashville state representative proposing an exemption freeze, council members, mayors and
  the deputy governor (none are in officials; prose refers to them by role only).

## G1 attempts
1. FAIL, 1 blocker: `number_mismatch` on figures[1].rows[10] (energy metric row value 1.5 with unit "$ million/MW";
   the source prints "$1.5 million", which the validator reads as 1,500,000). Fixed by writing the value as 1500000,
   unit "$ per MW".
2. PASS, 0 blockers (dropped-for-profile codes only: figures_short (signal_velocity), persona_take_missing,
   unit_economics_missing, profit_pool_missing). Three accuracy edits after the pass (water figure title no longer
   says "a third of residents" — 3.9 million is closer to half the state; the quorum sentence now quotes TVA's own
   risk wording; "starting up" for Cumberland) were re-validated PASS before Albert.

G1 is recorded as `briefing_reviews` id `a8b4d4f8-2882-46df-ba41-4ae17bc59d86` (G1-AUTO, PASS, version 1, reviewer
bl4-g1-profile, created 2026-12-04 04:35:10 UTC). Read back. The spec was not changed after recording.

## Albert
- Round 1: **94** (`albert-r1.json`; insight 23, evidence 19, structure 14, actionability 15, balance 9, clarity 9,
  figures 5), on the exact `albert-text.mjs` output (28,839 characters incl. the BRIEFING TYPE line). Score of record.
- Suggested fixes not applied (all optional; applying them would change the reviewed text): an energy summary
  opener; "implies" instead of "would match" for the 1,133 MW inference; a tracker-vs-register note at the top of
  the footprint section; a longer IPP clause in the developer persona; shorter momentum-call reasons.

## Momentum call
- Local: **headwind**. S8 (Nashville BL2026-1448 moratorium, 35-0, approved 2026-07-24), S9 (47 instruments, 37 active).
- State: **tailwind**. S11 (Pub. Ch. 961: no utility subsidies for hookups, but IPP direct sales), S12 (registration
  and reporting bills failed), S13 (exemption intact).
- Federal: **mixed**. S18 (EO 14318), S1 (TVA capacity charge, ~$1.5 million/MW above 5 MW), S19 (Proclamation 11014).

## Render
- `tn.html`: 166,982 bytes on disk (renderer reported 166,922). Figures: jpas_profile, energy_posture, water_stress,
  footprint_timeline, momentum_matrix. Screenshots in `screenshots/` (cover plus 5 figures); cover, figures 2, 4 and 5
  viewed. Cover shows "TN / TENNESSEE".
- Renderer quirks, noted and not fixed: figure 2's sub-heading reads "share of in-state output" over capacity shares
  (caption states the basis); its "Posture metrics (tick = peer median)" rows carry no peer value and the CCC row
  renders "1,500,000 $ per MW". Figure 3's share column is empty (rows carry site counts in `note`). Figure 4 shows 0
  under construction/announced for years before the 2026 snapshot and an empty "Cancelled" legend entry; S7 states
  "Facilities with a cancelled status (jw_facilities, TN): 0 rows".

## Coverage gaps and judgment calls
- Queue: only five PJM rows; TVA's own queue and non-ISO queues are not in the data. Stated as a coverage gap in the
  text and caption; the TVA PEIS notice is cited for growing request volume.
- Footprint: `jw_facilities` has no Memphis or xAI rows; `dc_facilities` lists Colossus (operational) and Colossus 2
  with no capacity. Memphis context rests on the Tennessee Lookout report, worded as press reports.
- Tax: no statute or Department of Revenue text was reachable; the section rests on the NCSL staged row (SRC), the
  press report and the HB2047 bill record (VRF). Worded as "NCSL's April 2026 survey describes".
- Watch: the General Assembly's home page prints "The One Hundred Fifteenth General Assembly will convene at noon
  (CST) on Tuesday, January 12, 2027", but the validator rejects home-page URLs (`source_unusable`). The watch item
  cites the About page's rule ("second Tuesday in January of each odd-numbered year") plus the HB0946 record; the
  banner is recorded in the raw file header. Two of three firm watch items are PJM auction windows (PJM covers only
  the Greene County queue rows in Tennessee); no exact-dated TVA board meeting or Megasite Authority record was
  reachable (the Megasite board's January 13 meeting is only in press coverage, so it is not a watch item).
- Moratorium Nation items (Knox County, Knoxville, Hamilton County, Wilson County, Memphis 135-day pause) are worded as
  what the inventory records and are kept out of the matrix; future end dates in the inventory are not quoted.
- JPAS rows quote the stored 2-decimal readings (as NJ/CA/AZ did) rather than the brief's 1-decimal rounding, so the
  derived inputs match the excerpt exactly.
- DB rows written: one `briefing_reviews` row (above); `briefings` row `1a3ac7e1…` status planned → draft (guarded
  `jurisdiction_id='US-TN' and status in ('planned','draft')`, returned `jurisdiction / US-TN / standard / draft / 1`).
  No `bl4_briefs` insert (orchestrator loads from `load.json`). No DDL, no deletes. No Notion calls.

## Notion lines
- 2026-12-03 22:11 CT · Tennessee (US-TN) · jurisdiction · standard · PACK · PASS · 143 items, 101 usable sources, momentum local/state/federal 86/49/16.
- 2026-12-03 22:33 CT · Tennessee (US-TN) · jurisdiction · standard · SPEC · PASS · 2,402 words, 5 figures, 24 sources (16 VRF).
- 2026-12-03 22:34 CT · Tennessee (US-TN) · jurisdiction · standard · G1-AUTO · PASS · 2 attempts (attempt 1: 1 number_mismatch); Albert 94 in round 1; review a8b4d4f8-2882-46df-ba41-4ae17bc59d86.
- 2026-12-03 22:35 CT · Tennessee (US-TN) · jurisdiction · standard · RENDER · PASS · tn.html 166,982 bytes, 5 figures, 6 screenshots; briefings row set to draft.
