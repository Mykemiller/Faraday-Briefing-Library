# Washington (US-WA) · BL4-10 Lane B run notes

- Ticket: FDY-581 (BL4-10), Lane B, state briefing.
- Briefing: `7540e187-c1fb-4691-ac57-e00da1dcb45a`, version 1, tier standard, as_of 2026-12-03.
- Start: 2026-12-03 08:46 CT (14:46 UTC). Close: 2026-12-03 09:10 CT (15:10 UTC). The session spanned a
  context reset, so these times are a lower bound on the work.
- Result: G1-AUTO PASS on attempt 2 (attempt 1 failed on one number check). Albert scored 97 in round 1
  (target 85), so no further rounds were run.
- Body: 2,350 words by the validator count. 5 figures. 25 sources cited, 18 VRF and 7 SRC.
- Section shares of body words (validator denominator): energy 27.9%, water 14.4%, footprint 12.7%,
  legislative 31.2%, tax 5.9%.
- Status: the briefings row is `draft`. Nothing is published.

## Pack
`pack.json` (status ok, over 200 KB) holds 161 items, 117 usable sources. Momentum items: local 145, state 105,
federal 19. Not thin under the pack's rule. `queue` iso_rows is 0 and `noniso.available` is false: see the queue
note below.

## Fetch log (primary text, all fetched 2026-12-03)
Each excerpt is in `raw/<name>.txt` with a header giving source, URL and fetch method; each `evidence.json`
excerpt is exactly the body of its raw file.

| Ref | Source | Method | Status |
|---|---|---|---|
| S1 | Avista 10-Q, Q3 2026 (filed 2026-11-04) | `artifact_body_sec_http_get` | 200 |
| S2 | EIA Washington Electricity Profile 2024 | `abf_http_get` | 200 |
| S3 | EIA-860 generator inventory, Washington (pack aggregate) | Faraday database | n/a |
| S4 | ISO/RTO queue rows, Washington (`ref_ferc_queue`) — 0 of 22,636 | Faraday database query | n/a |
| S5 | Grant County PUD, 2027 Rates page | `abf_http_get` | 200 |
| S6 | RCW 19.405.040 and .050 (Clean Energy Transformation Act) | `abf_http_get` | 200 |
| S7 | Ecology news release, statewide drought, 2026-04-08 | `abf_http_get` | 200 |
| S8 | WRI Aqueduct WTR-03 county scores, WTR-09/10, SDWIS | Faraday database (pack + query) | n/a |
| S9 | Jurisdiction Watch facility capacity (`jw_facilities`) | Faraday database query | n/a |
| S10 | ESSB 6231 session law (Ch. 266, Laws of 2026), status history, roll calls | `abf_http_get` (lawfilesext + wslwebservices) | 200 |
| S11 | E2SHB 2515 engrossed text and status history | `abf_http_get` (lawfilesext + wslwebservices) | 200 |
| S12 | Governor's release, 2026-11-30 | `abf_http_get` | 200 |
| S13 | Washington State Standard, 2026-12-01 | `abf_http_get` | 200 |
| S14 | Seattle City Council release, 2026-06-09 | `abf_http_get` | 200 |
| S15 | City of Spokane release, 2026-06-23 | `abf_http_get` | 200 |
| S16 | Spokane County Code Amendments page (ZTA-0001-2026) | `abf_http_get` | 200 |
| S17 | Moratorium Nation inventory, WA rows (44; 27 dated 2026) | Faraday database query | n/a |
| S18 | Federal Register API + body: EO 14318 | `abf_http_get` | 200 |
| S19 | Federal Register API + body: Proclamation 11014 | `abf_http_get` | 200 |
| S20 | RCW 44.04.010 (session date) | `abf_http_get` | 200 |
| S21 | RCW 43.88.060 (budget due date) | `abf_http_get` | 200 |
| S25 | JPAS tier readings and state medians | the two canonical read-only queries; no `jpas_breakdown` / `jpas_quality_breakdown` selected | n/a |

Failed or unusable: the Seattle City Clerk ordinance page (127447) is behind a bot challenge (also via
r.jina.ai), and the Legistar web API returned empty or SSL errors for Seattle and "not set up" for Pierce and
Spokane County, so council releases and the county planning page were used instead. Ecology's drought
declarations page 404'd; the dated news release was used. `rb_fetch_text` was not relied on; `abf_http_get`
worked for every host above. The PSE 10-Q was checked and not used (generic load language only).
Grant/Chelan/Douglas PUD: only Grant County PUD's 2027 rates page carried a data center policy (two new data
center rate classes); Chelan and Douglas PUD pages surfaced no fetchable large-load policy document.

## Officials sources (fetched 2026-12-03)
- S22 `https://www.senate.gov/general/contact_information/senators_cfm.xml` (`abf_http_get`, 200): Maria
  Cantwell, Patty Murray.
- S23 `https://clerk.house.gov/xml/lists/MemberData.xml` (`abf_http_get`, 200): WA-4 Dan Newhouse, WA-1 Suzan
  K. DelBene (listed without a district-to-campus claim, which the XML does not support).
- S24 `https://www.nga.org/governors/washington/` (`abf_http_get`, 200): Governor Bob Ferguson (term from
  January 15, 2025).
- Beth Doglio (state representative) is listed from S11/S12/S13. Not named in prose, to stay inside
  official_unsourced: Seattle and Spokane councilmembers and mayor, Senator Victoria Hunt and Senator Noel Frame,
  the Ecology director.

## G1 attempts
1. FAIL, 1 blocker (number_mismatch): the tax paragraph wrote "35 family wage positions", but the session law
   prints "Thirty-five". Fixed by writing "thirty-five".
2. PASS, 0 blockers. Then hand-check wording fixes, each re-validated PASS: Avista "stopped taking" →
   "paused" large applications; Seattle's 369 MW described as following "reports" that four companies
   approached City Light; Grant County data center rate classes described as being created for 2027; the Take
   no longer says existing campuses keep "their exemptions" (replacement servers are now taxed); the federal
   momentum call names the seven technology companies rather than "developers".

After Albert (below), two clarifications were added and re-validated PASS before the record: the Moratorium
Nation inventory is glossed as "a public database of local development pauses", and the queue coverage gap
sentence says the generation pipeline cannot be sized from queue data. Body words 2,320 → 2,350.

G1 is recorded as `briefing_reviews` id `6ccb007b-4486-4153-8623-94ca6d1093b7` (G1-AUTO, PASS, version 1,
reviewer bl4-g1-profile, created 2026-12-03 15:07:25 UTC, body_words 2,350). I checked first that no review
existed for this briefing, ran the printed SQL once, and read the row back. `load.json` carries the md5 of the
final spec and HTML (no edits after the record).

Numbers in the thesis, punchline, change-view, captions, headings and official offices were checked with the
validator's `extractNumbers` against all evidence and derived values: no misses.

## Albert
Round 1 scored **97**, saved in `albert-r1.json`. Sub-scores: insight 23, evidence 20, structure 15,
actionability 15, balance 10, clarity 9, figures 5.

- Input: system prompt verbatim; user = "BRIEFING TYPE: jurisdiction-state" + the full albert-text output
  (28,999 bytes, not condensed). Albert scored the text before the two clarifications noted above.
- Applied (honest, evidence already held): Moratorium Nation gloss; queue-gap implication.
- Not applied: an AI-compute cooling/power-density sentence (no source in the evidence says it); glosses on
  each key figure (the tile slot carries a label only, and the tiles already state context).

## Momentum call
- Local: **headwind**. S14 (Seattle emergency moratorium, 2026-06-09), S15 (Spokane one-year moratorium,
  2026-06-22), S17 (20 data center moratoria dated 2026 in the inventory). Spokane County's zoning work session
  (S16, 2026-08-27) is entered as mixed.
- State: **headwind**. S10 (ESSB 6231 signed 2026-04-01), S12 (Governor's 2026-11-30 plan). E2SHB 2515's
  House passage and death (S11) are entered as mixed.
- Federal: **mixed**. S18 (EO 14318, tailwind), S19 (Proclamation 11014 ratepayer pledge, mixed).

## Render
- `wa.html`: 170,989 bytes (renderer reported 170,927 at write; final file size 170,989).
- Figures: jpas_profile, energy_posture, water_stress, footprint_timeline, momentum_matrix. Screenshots in
  `screenshots/` (cover plus 5 figures), each read and checked; the cover shows "Washington" and "WA".
- Renderer quirks, noted and not fixed: Figure 2's fixed sub-heading reads "share of in-state output" over
  capacity shares (caption is correct); Figure 2's in-bar label truncates "Natural gas 12.35%"; Figure 4 labels
  permitted capacity "Announced" (caption says permitted) and its axis reads "MW (it load)"; footprint zeros are
  the source's (construction/permitted carry no year); the 0-row queue renders as a stub labelled "0 rows".

## Deviations and judgment calls
- **Queue: coverage gap, not an empty queue.** None of the 22,636 rows from seven ISO/RTO queues is a
  Washington project; BPA, PSE, Avista and PUD queues are not in any feed we hold. Demand evidence comes from
  Avista's 10-Q instead.
- **Drought.** No drought-monitor feed; Ecology's April 2026 statewide emergency declaration is used.
- **Facilities by city.** `jw_facilities` jurisdiction links are unreliable for some rows (e.g. East
  Wenatchee tagged Chelan County), so sites are assigned to counties by city.
- **Spokane date.** The city release (Tuesday June 23, 2026) reports passage "during Monday's Legislative
  session"; the matrix uses 2026-06-22.
- **Local moratoria beyond Seattle and Spokane** (Pierce, Yakima, Kittitas, Snohomish) rest on the Moratorium
  Nation inventory (SRC) and are worded as that inventory's summary; they are not in the matrix.
- **Workgroup report.** The Governor's Data Center Workgroup preliminary report was not found at a fetchable
  primary URL; the text cites only the Governor's release describing it.
- **JPAS scores keep 2 decimals**; the renderer shows 1 decimal.
- No validator, schema, frozen file or renderer was edited. Nothing outside `docs/bl4/states/wa/` was touched.
  Scratch builders (`wa-raw.py`, `wa-build.py`, `wa-precheck.mjs`) live in the session scratchpad.

## Notion lines
- 2026-12-03 08:46 CT · Washington (US-WA) · jurisdiction · standard · PACK · PASS · 161 items, 117 usable sources, momentum local/state/federal 145/105/19.
- 2026-12-03 09:03 CT · Washington (US-WA) · jurisdiction · standard · SPEC · PASS · 2,350 words, 5 figures, 25 sources (18 VRF).
- 2026-12-03 09:07 CT · Washington (US-WA) · jurisdiction · standard · G1-AUTO · PASS · 2 attempts; attempt 1 failed on number_mismatch; review 6ccb007b-4486-4153-8623-94ca6d1093b7.
- 2026-12-03 09:06 CT · Washington (US-WA) · jurisdiction · standard · ALBERT · PASS · round 1 score 97 (target 85); 1 round.
- 2026-12-03 09:10 CT · Washington (US-WA) · jurisdiction · standard · RENDER · PASS · wa.html 170,989 bytes, 5 figures, 6 screenshots; briefings row set to draft.
