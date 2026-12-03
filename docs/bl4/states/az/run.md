# Arizona (US-AZ) · BL4-10 Lane B run notes

- Ticket: FDY-581 (BL4-10), Lane B, state briefing.
- Briefing: `90ad95a5-e30e-4486-858c-4a965c3d6261`, version 1, tier standard, as_of 2026-12-03.
- Start: 2026-12-03 04:16 CT (10:16 UTC). Close: 2026-12-03 04:43 CT (10:43 UTC). The session spanned a
  context reset, so these times are a lower bound on the work.
- Result: G1-AUTO PASS on attempt 1. Albert scored 95 in round 1 (target 85), so no further rounds were run.
- Body: 2,289 words by the validator count. 5 figures. 35 sources cited, 29 VRF and 6 SRC.
- Section shares of body words (validator denominator): energy 29.1%, water 14.7%, footprint 11.6%,
  legislative 31.4%, tax 5.3%.
- Status: the briefings row is `draft`. Nothing is published.

## Pack
`pack.json` (status ok) holds 122 items, 114 usable sources. Momentum items: local 110, state 125, federal 13.
Not thin under the pack's rule (usable sources ≥ 15 and no tier at 0).

## Fetch log (primary text, all fetched 2026-12-03)
Each excerpt is in `raw/<name>.txt`, with a header giving the source, URL and fetch method. Each
`evidence.json` excerpt is exactly the body of its raw file.

| Ref | Source | Method | Status |
|---|---|---|---|
| S1 | Pinnacle West / APS 10-Q, Q3 2026 (filed 2026-11-03) | `artifact_body_sec_http_get` | 200 |
| S2 | EIA Arizona Electricity Profile 2024 | `abf_http_get` | 200 |
| S3 | EIA-860 generator inventory, Arizona | Faraday database (pack generation block) | n/a |
| S4 | CAISO queue, Arizona rows | Faraday database (`ref_ferc_queue`, pack queue block) | n/a |
| S5 | ACC news release, large-load workshop (2026-04-20) | `abf_http_get` | 200 |
| S6–S8 | ADWR pages: AMAs, drought, Colorado River shortage preparedness | `abf_http_get` | 200 |
| S9 | WRI Aqueduct 4.0 county overlay, SDWIS, USGS groundwater bands | Faraday database query | n/a |
| S10 | Jurisdiction Watch facility capacity (`jw_facilities`) | Faraday database query | n/a |
| S11 | Laws 2026, Chapter 140, Sec. 31 | `abf_http_get` | 200 |
| S12 | HB 4168 bill record and House floor vote | azleg Bill + BillStatusFloorAction JSON API | 200 |
| S13 | SB 1380 text and status | `abf_http_get` (text); azleg Bill API (status) | 200 |
| S14 | HB 4009 text and floor vote | `abf_http_get`; azleg APIs | 200 |
| S15, S16 | HB 2820, SB 1467 bill records | azleg Bill API | 200 |
| S17 | ARS 41-1519 | `abf_http_get` | 200 |
| S18 | Good Jobs First, 2026-10-13 | `abf_http_get` | 200 |
| S19–S22 | Pima County Legistar matters 21867, 21703, 22146, 20735 | Legistar Web API | 200 |
| S23–S25 | Phoenix Legistar matters 32948, 34523, 35495 | Legistar Web API | 200 |
| S26–S28 | Attorney General releases, 2026-08-31, 2026-10-09, 2026-11-19 | `abf_http_get` (date from `datetime` attribute) | 200 |
| S29 | Stanton press release, 2026-09-23 | `abf_http_get` | 200 |
| S30, S31 | Federal Register API: EO 14318, Proclamation 11014 | Federal Register JSON API (HTML pages are captcha-gated) | 200 |
| S35 | JPAS tier readings and state medians | two read-only SQL queries on `v_jw_brief_tier_readings` and `jurisdictions`. No `jpas_breakdown` or `jpas_quality_breakdown` was selected | n/a |

## Officials sources (all HTTP 200, fetched 2026-12-03)
- S32 `https://www.senate.gov/general/contact_information/senators_cfm.xml` (`rb_fetch_text`): Mark Kelly and
  Ruben Gallego (AZ).
- S33 `https://clerk.house.gov/xml/lists/MemberData.xml`: AZ04 Greg Stanton (district holding much of the
  Phoenix/Tempe/Mesa base; led the federal-land letter, S29) and AZ06 Juan Ciscomani (district holding the
  Cochise County SpaceX proposal). An Arizona Mirror artifact of 2026-11-05 reports Ciscomani lost re-election;
  he remains the member until January 2027, so he is listed as the current member.
- S34 `https://www.nga.org/governors/arizona/` (`abf_http_get`; `rb_fetch_text` returned an empty body):
  Governor Katie Hobbs.
- Kris Mayes (Attorney General, state_official) is listed from her own releases S26–S28.

## G1 attempts
1. PASS, 0 blockers.
2. Re-validated after wording-only fixes found on a hand check (kicker and figure title "nearly doubled" →
   "doubled", since 2,982 MW → 6,017 MW is 2.02x; dropped an unsourced "battery share few states match";
   removed an unsourced claim that much generation is "committed"). PASS.
3. Re-validated after shortening figure labels for the renderer (water-band area names, drought status,
   queue and metric labels; no prose change, body words unchanged at 2,289). PASS.

G1 is recorded as `briefing_reviews` id `e5c88aac-b6e6-4297-86e0-0bbd901419d0` (G1-AUTO, PASS, version 1,
reviewer bl4-g1-profile, created 2026-12-03 10:41:00 UTC). I read it back. The figure-label change in step 3
came after the record; it left the verdict, blockers (none) and body-word count in the record unchanged.
`load.json` carries the md5 of the final spec and HTML.

Numbers in the thesis, punchline and change-view were checked by hand: the thesis and punchline carry no
figures except "mid-2029"; the change-view carries only years.

## Albert
Round 1 scored **95**, saved in `albert-r1.json`. Sub-scores: insight 23, evidence 18, structure 15,
actionability 15, balance 10, clarity 9, figures 5.

- Input deviation: the system prompt and all prose, take, personas, watch and change-view text were sent
  verbatim. Figure rows were condensed (entity/basis/as_of/source_ref dropped from energy and water rows;
  footprint and momentum rows summarised in one line each) to keep the inline payload manageable.
- Fixes left unapplied (score already above target, and each needs evidence the pack does not hold):
  - utility-level queue data for APS, SRP and TEP (not published in a feed we hold; the text says so);
  - a drought-monitor feed (none in the database; the text says so);
  - a per-MW cost estimate of the proposed cost allocation (no tariff numbers in the evidence);
  - a vendor persona (the state profile fixes the three personas);
  - a JPAS score-band legend (would describe the model's thresholds, which the evidence does not give).

## Momentum call
- Local: **mixed**. Cites S24 and S25 (Phoenix binding waivers, 2026-03-25 and 2026-07-01) and S19 (Pima County
  Resolution No. 2026-56, moratorium, 2026-09-22).
- State: **headwind**. Cites S11 (Chapter 140 pause on new data center tax certifications, July 2026 to
  June 2029), S14 (HB 4009 failed 29 to 25) and S26 (Attorney General call for a statewide pause).
- Federal: **mixed**. Cites S30 (EO 14318, permitting acceleration, tailwind), S29 (delegation letter on
  fast-tracked federal-land projects, headwind) and S31 (Ratepayer Protection Pledge, mixed).

## Render
- `az.html`: 177,837 bytes.
- Figures: jpas_profile, energy_posture, water_stress, footprint_timeline, momentum_matrix.
- Screenshots in `screenshots/` (cover plus 5 figures), each read and checked. The cover shows "Arizona" and
  "AZ". First render truncated long labels in figures 2 and 3; fixed by shortening the data labels.
- Renderer quirks, noted and not fixed (renderer out of scope):
  - Figure 2's fixed sub-heading reads "share of in-state output", but the rows are capacity shares. The
    caption says so correctly (same as Georgia).
  - Figure 3's "Share of state data center MW" column is empty (the rows carry `dc_capacity_mw` and a note,
    not a share), and the "Extremely high · 4.78" label runs into the column divider.
  - Generation-mix segments below about 7% carry no in-bar label (hydro, coal, wind, other).

## Deviations and judgment calls
- **Thin queue, stated plainly.** Arizona is outside PJM/MISO/ERCOT; the only queue feed is CAISO (79 Arizona
  rows; 18 active, 9,620 MW, mostly batteries and solar). LBNL non-ISO queues are not applied in this database,
  so APS, SRP and TEP queues are absent. The energy section says so and uses APS's own 10-Q account of its
  large-load queue for the supply argument.
- **No drought-monitor feed.** Water uses WRI Aqueduct county bands, SDWIS and ADWR records; the text says so.
- **County mapping of facilities by city.** A direct `jw_facilities` → county join returned 0 rows, so sites
  were assigned to Maricopa or Pinal by city (Casa Grande, Coolidge and Eloy → Pinal; the rest → Maricopa;
  Queen Creek straddles both, both in the most-stressed band). Stated in the S10 raw file.
- **SpaceX Cochise campus** is not in the tracked facility data (checked); the text says so and sizes it only
  through the Attorney General's release.
- **SB 1380 status** comes from an azleg Bill API call made earlier on 2026-12-03 ("Held in Committees"); a
  later re-call returned an empty record. Recorded in the raw header.
- **Rate request figures differ by source:** the 10-Q gives a $579.5 million net base rate increase; the
  Attorney General cites $608.7 million. The brief uses the 10-Q figure and quotes the AG only for the
  "nearly $600 million" cost-shift claim.
- **HB 4152** (the first tax omnibus, vetoed 2026-05-05) is not cited: its data center content could not be
  confirmed from the record.
- **Generation mix "Other" share is 0.346** (not rounded to one decimal) because rounding to 0.3 or 0.35 falls
  outside the validator's 1% derived-value tolerance; the renderer shows it unlabelled.
- **JPAS scores keep 2 decimals** so the figure values match the evidence; the renderer shows 1 decimal. The
  Incentives reading is 100 even though new certifications are paused. As far as I can tell it reflects that
  the program exists, not the pause. The text reports the 2026 pause; flagged for whoever owns the JPAS
  incentive reading.
- No validator, schema, frozen file or renderer was edited. Nothing outside `docs/bl4/states/az/` was touched.

## Notion lines
- 2026-12-03 04:16 CT · Arizona (US-AZ) · jurisdiction · standard · PACK · PASS · 122 items, 114 usable sources, momentum local/state/federal 110/125/13.
- 2026-12-03 04:38 CT · Arizona (US-AZ) · jurisdiction · standard · SPEC · PASS · 2,289 words, 5 figures, 35 sources (29 VRF).
- 2026-12-03 04:41 CT · Arizona (US-AZ) · jurisdiction · standard · G1-AUTO · PASS · 1 attempt; blockers none; review e5c88aac-b6e6-4297-86e0-0bbd901419d0.
- 2026-12-03 04:40 CT · Arizona (US-AZ) · jurisdiction · standard · ALBERT · PASS · round 1 score 95 (target 85); 1 round.
- 2026-12-03 04:42 CT · Arizona (US-AZ) · jurisdiction · standard · RENDER · PASS · az.html 177,837 bytes, 5 figures, 6 screenshots; briefings row set to draft.
