# Indiana (US-IN) · BL4-10 Lane B run notes

- Ticket: FDY-581 (BL4-10), Lane B, state briefing.
- Briefing: `262e7f05-12a2-4577-8a8b-3be58862f961`, version 1, tier standard, as_of 2026-12-03.
- Start: 2026-12-03 07:32 CT (13:32 UTC). Close: 2026-12-03 07:58 CT (13:58 UTC). The session spanned a
  context reset, so these times are a lower bound on the work.
- Result: G1-AUTO PASS on attempt 2 (attempt 1 failed; see below). Albert scored 95 in round 1 (target 85),
  so no further rounds were run.
- Body: 2,167 words by the validator count. 5 figures. 21 sources cited, 15 VRF and 6 SRC.
- Status: the briefings row is `draft`. Nothing is published.

## Pack
`pack.json` (status ok): 86 usable sources; momentum items local/state/federal 93/34/13. Not thin.

## Fetch log (primary text, all fetched 2026-12-03)
Each excerpt is in `raw/<name>.txt`, with a header giving the source, URL, fetch method and status. Each
`evidence.json` excerpt is exactly the body of its raw file (text after the `---` line).

| Ref | Source | Method | Status |
|---|---|---|---|
| S1 | NiSource 10-Q, Q3 2026 (filed 2026-10-28) | `artifact_body_sec_http_get` | 200 |
| S2 | AEP / I&M 10-Q, Q3 2026 (filed 2026-10-28) | `artifact_body_sec_http_get` | 200 |
| S3 | AES / AES Indiana 10-Q, Q3 2026 (filed 2026-11-03) | `artifact_body_sec_http_get` | 200 |
| S4 | EIA Indiana Electricity Profile 2024 | `abf_http_get` (`rb_fetch_text` returned only the title) | 200 |
| S5 | EIA-860 generator inventory, Indiana | Faraday database (pack generation block) | n/a |
| S6 | PJM and MISO queues, Indiana rows | Faraday database (`ref_ferc_queue`, pack queue block) | n/a |
| S7 | Indiana Finance Authority, HEA 1406 §27 data center report (published 2026-11-30, 102 pages) | `abf_http_get` via r.jina.ai | 200 |
| S8 | WRI Aqueduct county bands (WTR-03), USGS gauge bands, SDWIS | read-only SQL on `jpas_attributes` + pack | n/a |
| S9 | House Bill 1007 (2025) bill details (Public Law 217) | `abf_http_get` via r.jina.ai (enrolled PDF path returned the site 404) | 200 |
| S10 | House Enrolled Act No. 1210 (2026), enrolled text + actions (Public Law 157) | `abf_http_get` via r.jina.ai | 200 |
| S11 | Boone County release, 2026-06-15 | `abf_http_get` | 200 |
| S12 | Town of Merrillville, Data Centers page | `abf_http_get` | 200 |
| S13 | Hammond Common Council Resolution R-13 (2026) | `abf_http_get` via r.jina.ai | 200 |
| S14 | House roll call 312, H R 9340 (2026-09-16) | `abf_http_get` (clerk XML) | 200 |
| S15 | Senate vote 254, cloture on H.R. 9340 (2026-09-30) | `abf_http_get` (senate.gov XML) | 200 |
| S19 | Indiana Capital Chronicle, 2026-11-16 (2027 session start) | `abf_http_get` | 200 |
| S20 | NCSL "Subsidizing Servers" entry (INC-10) | Faraday database (pack policy block) | n/a |
| S21 | JPAS tier readings and state medians | the two canonical read-only queries on `v_jw_brief_tier_readings` and `jurisdictions`. No `jpas_breakdown` or `jpas_quality_breakdown` was selected | n/a |

## Officials sources (all HTTP 200, fetched 2026-12-03 via `abf_http_get`)
- S16 `https://www.senate.gov/general/contact_information/senators_cfm.xml`: Todd Young and Jim Banks (IN).
- S17 `https://clerk.house.gov/xml/lists/MemberData.xml` (publish-date November 30, 2026): IN02 Rudy Yakym III,
  district holding the AWS New Carlisle campus in St. Joseph County (S7). Yakym's yes vote on H.R. 9340 is
  in S14.
- S18 `https://www.nga.org/governors/indiana/`: Governor Mike Braun (term from January 13, 2025).

## G1 attempts
1. FAIL, 7 blockers: `source_unusable` (S19 cited as `?p=28047`, read as a home page) and 6 `future_dated`
   (moratorium end dates in 2027 written as long dates in prose, a matrix event and two `used_for` fields).
   Fixed by citing the article's canonical URL (taken from the page's canonical link) and rewording end
   dates ("for a year", "until the end of 2027"); the dated sunsets remain in `watch`.
2. PASS, 0 blockers. Two later wording/label fixes were re-validated (still PASS): "every large-load contract"
   became "all three large-load contracts that the record shows them deciding in 2026" (an Amazon
   amendment and I&M's plant cases are pending, so "every" overclaimed), and the water-band label was
   shortened for the renderer.

G1 is recorded as `briefing_reviews` id `9b1e10e1-e8ee-4a72-b5a8-2325f869099f` (G1-AUTO, PASS, version 1,
reviewer bl4-g1-profile, created 2026-12-03 13:57:09 UTC), run once on the final spec and read back.
`load.json` carries the md5 of the final spec and HTML.

Numbers in thesis, punchline and change-view were pre-checked: the thesis carries 2,700 (derived 2400 + 300);
the punchline none; the change-view only years.

## Albert
Round 1 scored **95**, saved in `albert-r1.json` (input = the exact `albert-text.mjs` output). Sub-scores:
insight 24, evidence 19, structure 14, actionability 15, balance 10, clarity 9, figures 4. Fixes left
unapplied (score above target): a stronger "so-what" line in the thesis, a summary opener for energy,
elevating the water-coefficient point, a policy recommendation for policymakers (would be advocacy, which
the neutrality rule bars), and rendered figures (Albert saw JSON rows only).

## Momentum call
- Local: **headwind**. Cites S11 (Boone County one-year moratorium, 2026-06-15), S12 (Merrillville one-year
  moratorium from 2026-06-01), S13 (Hammond resolution, tailwind counterpoint) and S7 (at least 17 county
  moratoriums and two bans as of July 2026).
- State: **tailwind**. Cites S1 and S3 (commission approvals of the Amazon, Alphabet and Monrovia contracts)
  and S10 (House Enrolled Act 1210 keeps the exemption and adds a local payment of up to 1%).
- Federal: **mixed**. Cites S14 (House passage of H.R. 9340, yeas 417, nays 3) and S15 (Senate cloture
  failed, yeas 57, nays 43).

## Render
- `in.html`: 157,055 bytes. Figures: jpas_profile, energy_posture, water_stress, footprint_timeline,
  momentum_matrix. Screenshots in `screenshots/` (cover plus 5 figures), each read and checked. The cover
  shows "IN" and "Indiana". First render truncated the high-stress water label; fixed by shortening it.
- Renderer quirks, noted and not fixed (renderer out of scope):
  - Figure 2's fixed sub-heading reads "share of in-state output", but the rows are capacity shares; the
    caption says so correctly. The "Other" segment (4.15%) carries no in-bar label.
  - Figure 3's "Share of state data center MW" column is empty (capacity by band is not tracked; the caption
    says so).
  - Figure 4 shows operating and under-construction load as 0 because it is not disclosed; the caption says so.
  - The "Network & Connectivity Infrastructure" tier label and long matrix events are truncated by the drawer.

## Deviations and judgment calls
- **Footprint on a utility-load basis.** `jw_facilities` holds thin, unsourced capacity for Indiana and none
  for the large campuses, so the timeline uses contracted utility load from the IFA report (Causes 46322 and
  46393) and NiSource's 10-Q (Microsoft, pending), as in the Pennsylvania brief. The 2025 row is IFA's ~2.4 GW
  Amazon estimate (kind estimate).
- **Local momentum sources.** Indianapolis' moratorium (MDC vote 2026-08-19) is cited in prose from the IFA
  report (agency); no indy.gov or council record could be located, so it is not a matrix row. The Hammond
  resolution's adoption date is not legible in the scanned signature block; the row uses the PDF's
  publication date (2026-06-15) and says "posted". Merrillville's page is undated; S12 uses its stated
  effective date (2026-06-01).
- **Governor's July 2026 executive order** (EO 26-18 on the in.gov list) is a scanned PDF with no text layer,
  so it is not cited. The governor's July 2026 ratepayer pledge appears only in news and is not cited.
- **HEA 1007 enrolled text** was not reachable (404); the bill header, digest and Public Law 217 action are
  cited from the bill details page, and the large-load test from the IFA report's summary.
- **Generation mix "Other" share is 4.15** (not 4.2) because 4.2 falls outside the 1% derived tolerance.
- **No drought-monitor feed;** water uses WRI Aqueduct county bands, USGS gauge bands, SDWIS and the IFA report.
- The pack's COM-01 attribute says no NCSL-listed state moratorium bill; the brief makes no state-moratorium
  claim. JPAS Incentives reads 100, consistent with the program's existence.
- No validator, schema, frozen file or renderer was edited. Nothing outside `docs/bl4/states/in/` was touched.

## Notion lines
- 2026-12-03 07:32 CT · Indiana (US-IN) · jurisdiction · standard · PACK · PASS · 86 usable sources, momentum local/state/federal 93/34/13.
- 2026-12-03 07:54 CT · Indiana (US-IN) · jurisdiction · standard · SPEC · PASS · 2,167 words, 5 figures, 21 sources (15 VRF).
- 2026-12-03 07:57 CT · Indiana (US-IN) · jurisdiction · standard · G1-AUTO · PASS · 2 attempts; first failed source_unusable (news URL read as home page) and future_dated (2027 end dates in prose); review 9b1e10e1-e8ee-4a72-b5a8-2325f869099f.
- 2026-12-03 07:55 CT · Indiana (US-IN) · jurisdiction · standard · ALBERT · PASS · round 1 score 95 (target 85); 1 round.
- 2026-12-03 07:57 CT · Indiana (US-IN) · jurisdiction · standard · RENDER · PASS · in.html 157,055 bytes, 5 figures, 6 screenshots; briefings row set to draft.
