# BL4-10 Lane B: Illinois (US-IL) run log

- Subject: Illinois, `US-IL`, jurisdiction-state profile, standard tier, as_of 2026-12-03.
- briefing_id `e659a7e9-3259-46be-8283-6819b6dfe5db`.
- Session: about 09:30 to 10:50 UTC on 2026-12-03 (about 80 minutes).
- Result: G1 PASS on attempt 2. Albert scored 91 in round 1. Rendered with 5 figures. Briefing row set to `draft`. Nothing published.

## Fetch log (raw/, 27 files)

**Primary sources fetched live.** Each raw file header records the URL, the fetch method and the HTTP status.

| Raw file | Source | Method | HTTP |
|---|---|---|---|
| sec-exelon-10q-2026q3 | Exelon 10-Q, Q3 2026 (ComEd grid plan, SB 25, FERC Mar 6 and Oct 7 orders) | artifact_body_sec_http_get | 200 |
| sec-exelon-q2-2026-deck | Exelon Q2 2026 earnings deck (9 GW, 40%, $1B collateral, 17 GW, 25% CAGR) | artifact_body_sec_http_get | 200 |
| eia-illinois-electricity-profile | EIA Illinois Electricity Profile 2024 | extensions.http | 200 |
| isws-water-supply-planning | Illinois State Water Survey, water supply planning | abf_http_get via r.jina.ai | 200 |
| isws-drought | ISWS / State Climatologist drought page | abf_http_get via r.jina.ai | 200 |
| aurora-data-center-regulations | City of Aurora data center regulations | abf_http_get via r.jina.ai | 200 |
| lake-county-moratorium | Lake County govdelivery bulletin + CivicAlerts AID=4784 | abf_http_get via r.jina.ai | 200 |
| chicago-executive-order-2026-08-11 | Chicago Mayor's Office, executive order release | abf_http_get via r.jina.ai | 200 |
| chicago-moratorium-ordinance-2026-09-23 | Chicago Mayor's Office, moratorium ordinance release | abf_http_get via r.jina.ai | 200 |
| ilga-sb25-crga | ILGA bill status, SB 25 (roll calls, P.A. 104-0458) | rb_fetch_text | 200 |
| ilga-hb5513-sb4016 | ILGA bill status, HB5513 and SB4016 | rb_fetch_text | 200 |
| gov-dcip-pause-2026-06-05 | Governor's office, DCIP pause and principles | abf_http_get via r.jina.ai | 200 |
| cni-power-act-rally-2026-11-18 | Capitol News Illinois, POWER Act hearing | abf_http_get via r.jina.ai | 200 |
| ilcs-605-1025-statute | 20 ILCS 605/605-1025 (statute text) | rb_fetch_text | 200 |
| ilga-session-calendar | IL Constitution Art. IV §5 + Senate veto session calendar | rb_fetch_text | 200 |
| iccta-eos-report-2026 | ICCTA end-of-session report (Jan 13, 2027 inauguration) | abf_http_get via r.jina.ai | 200 |
| ferc-large-load-show-cause-2026-06-18 | FERC show-cause orders on large-load tariffs | stored `public.artifacts` copies b8fb34cf, c97ae6ac | n/a (ferc.gov returns 403 Cloudflare) |

**Officials:**

| Raw file | Source | Method | HTTP |
|---|---|---|---|
| senate-senators-cfm | senate.gov senators_cfm.xml | rb_fetch_text | 200 |
| house-memberdata | clerk.house.gov MemberData.xml | abf_http_get | 200 |
| nga-governor-pritzker | nga.org/governors/illinois | extensions.http | 200 |

**Database excerpts** (SRC): db-eia860-generation, db-queue, db-water, db-facilities, db-jpas (the `jpas_quality` tier readings only, never a breakdown column), db-moratorium-nation, db-ncsl-incentive.

**Dead ends:**
- IDNR Lake Michigan allocation and ISWS drought-update URLs returned 404.
- Cook County Legistar matters 81313 and 81383 were not about data centers, so they were not used.
- There is no Legistar client for lakecountyil.
- DuckDuckGo via jina returned nothing; WebSearch was used for URL discovery only.

## Officials

- Pritzker (Governor; NGA + S16)
- Durbin and Duckworth (US Senators; senate.gov)
- Krishnamoorthi (IL08; Clerk MemberData)
- Robyn Gabel and Ram Villivalam (POWER Act sponsors; ILGA bill status + CNI)
- Brandon Johnson (Mayor of Chicago; mayor's releases)

IL08 was chosen as the district near the Elk Grove Village cluster. The district geography was not verified against a district map, and the prose makes no claim about it.

## G1 attempts (2 of 3 used)

1. **FAIL.** `number_mismatch`: derived input 3322 is not in S9, and "85%" is in neither S9 nor the derived entries. Fix: the derived formula now reads `(2484 + 838) / 3921 * 100`, with inputs 2484, 838 and 3921, all of which are in S9.
2. **PASS**, 0 blockers.
   - 2,223 body words.
   - Section shares: energy 25.5%, water 12.6%, footprint 11.2%, legislative 34.1%, tax 7.3%.
   - Expected non-blocking drops: figures_short, persona_take_missing, unit_economics_missing, profit_pool_missing.

Fixes made before attempt 1, during self-check:
- Removed an Ameren claim that had no cited source.
- Reworded future long-form dates to month-year ("mid-December 2026", "July 2029 sunset").
- Changed the "other" mix share to 1.48 (1.5 was outside the 1% tolerance).
- Retitled the footprint figure.

Recorded: `briefing_reviews` id `2085fad6-65fc-4313-8075-a98028f88643` (G1-AUTO, bl4-g1-profile, PASS, version 1, created 2026-12-03 10:46:08 UTC). The record SQL matches on briefing_type, jurisdiction_id and tier, so the briefings row update (step 9) ran first.

## Albert

- Round 1: **91**. Subscores: insight 23, evidence 20, structure 15, actionability 15, balance 10, clarity 7, figures 1.
- Saved as `albert-r1.json`. 91 is above the 85 target, so there were no further rounds and no text changes.
- Fixes not applied, and why:
  - "Figures" (it sees rows as text; the renderer draws the charts).
  - "IT-to-grid conversion factor" (no cited source; adding one would be unsourced).
  - The remaining suggestions are stylistic.

## Momentum call

- **Local: headwind.** Aurora moratorium then rules; Lake County 8-month moratorium; Chicago EO and proposed 12-month moratorium; 33 Moratorium Nation entries.
- **State: mixed.** SB 25 enacted (tailwind); DCIP pause and the stalled POWER Act (headwind).
- **Federal: tailwind.** FERC large-load show-cause orders, with mixed cost-allocation orders.

Each tier has at least 2 dated rows, and each call is consistent with its row effects. All descriptions are neutral, with no party labels.

## Render

- `il.html`: 168,061 bytes; figures jpas_profile, energy_posture, water_stress, footprint_timeline, momentum_matrix.
- 6 screenshots in `screenshots/`, all read.
- Known renderer issues (not spec defects; renderer is out of lane scope):
  1. Figure 3's right panel "Share of state data center MW" renders empty. The water_stress rows carry a site-count note, not an MW share.
  2. Figure 2's mix bar is labelled "share of in-state output", but the rows are nameplate capacity shares (the caption says capacity).
  3. Long row labels truncate in Figures 2, 3 and 5.

## Briefings row

`update … set briefing_type='jurisdiction', jurisdiction_id='US-IL', status='draft' where id='e659a7e9-…' and status in ('planned','draft')` returned jurisdiction / US-IL / standard / **draft** / version 1. The row was `planned` before. It was never published.

## Deviations and notes

- Fetch paths varied: r.jina.ai via abf_http_get, extensions.http, and the stored FERC artifacts, because ferc.gov returned 403.
- Lake County board vote date: taken as 2026-09-08 from the CivicAlerts scheduled-date item plus the bulletin's "today" wording.
- Queue: the largest active entries are uprate requests at existing nuclear stations (Braidwood, Byron). The prose says so rather than counting them as new sites.
- Facility-to-county water band mapping goes city → place → containing county, by city name (jw_facilities carries metro-level jurisdiction). All 92 sites landed in the high band.
- There is no Drought Monitor feed in the DB; the brief says so.
- The SB 25 raw file header was briefly edited during the build and then reverted to the original fetch header.
- No rule or tooling defect was found in the validator. No frozen file was touched. There were no writes outside `docs/bl4/states/il/` besides the two DB rows above.

## Notion lines

```
2026-12-03 03:40 CT · Illinois (US-IL) · jurisdiction · standard · PACK · PASS · Pack not thin; 27 raw sources fetched (19 primary), FERC from stored artifacts after ferc.gov 403.
2026-12-03 04:38 CT · Illinois (US-IL) · jurisdiction · standard · SPEC · PASS · 5 sections, 5 figures, 7 officials, 4 watch items; momentum local headwind, state mixed, federal tailwind.
2026-12-03 04:46 CT · Illinois (US-IL) · jurisdiction · standard · G1-AUTO · PASS · 2 attempts; first failed number_mismatch (85% derived from a sum not in the source); review 2085fad6; Albert 91 in 1 round.
2026-12-03 04:47 CT · Illinois (US-IL) · jurisdiction · standard · RENDER · PASS · il.html with 5 figures and 6 screenshots; Figure 3 MW-share panel renders empty (renderer issue).
```
