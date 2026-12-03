# Georgia (US-GA) · BL4-10 Lane B run notes

- Ticket: FDY-581 (BL4-10), Lane B, state briefing.
- Briefing: `c76af9f3-2767-40e1-ae51-594a06395f4e`, version 1, tier standard, as_of 2026-12-03.
- Start: 2026-12-02 23:39 CT (05:39 UTC). Close: 2026-12-03 00:17 CT (06:17 UTC), about 38 minutes of wall
  clock in the final stretch. The session spanned a context reset, so this is a lower bound.
- Result: G1-AUTO PASS on attempt 2. Albert scored 89 in round 1 (target 85), so no further rounds were run.
- Body: 2,146 words by the validator count (2,142 when G1 first passed). 5 figures. 31 sources cited, 24 VRF
  and 7 SRC.
- Section shares of body words: energy 29.8%, water 12.2%, footprint 11.8%, legislative 31.4%, tax 5.6%.
- Status: the briefings row is `draft`. Nothing is published.

## Pack
`pack.json` holds 164 items. Momentum items: local 206, state 98, federal 24.

## Fetch log (primary text, all fetched 2026-12-03)
Each excerpt is in `raw/<name>.txt`, with a header giving the source, URL and fetch method.
`evidence.json` asserts that every excerpt is a substring of its raw body.

| Ref | Source | Method | Status |
|---|---|---|---|
| S1 | Southern Company / Georgia Power 10-Q, Q3 2026 (filed 2026-11-05) | `artifact_body_sec_http_get` | 200 |
| S2 | Southern Company / Georgia Power 10-K, FY2025 (filed 2026-02-19) | `artifact_body_sec_http_get` | 200 |
| S3 | PSC Docket 56310 order (document 224953) | r.jina.ai via `abf_http_get` (docket filings list) | 200 |
| S4 | PSC Docket 56002 Plant Hatch uprate order (document 229080) | r.jina.ai (docket orders list) | 200 |
| S5 | PSC Docket 57243 VoltaGrid petition (document 227215) | r.jina.ai (docket filings list) | 200 |
| S6 | PSC Commission Calendar event pages | `extensions.http_get` / r.jina.ai | 200 |
| S7 | PSC electric utilities page | `extensions.http_get` | 200 |
| S8 | EIA Georgia Electricity Profile 2024 | `extensions.http_get` | 200 |
| S9 | EIA-860 generator inventory, Georgia | Faraday database aggregate (pack.generation) | n/a |
| S10 | Georgia EPD drought management page | `extensions.http_get` | 200 |
| S11 | WRI Aqueduct 4.0 county overlay, USGS groundwater, SDWIS, with dc_facilities | Faraday database query | n/a |
| S12 | Jurisdiction Watch facility capacity, Georgia | Faraday database query (`jw_facilities`) | n/a |
| S13–S19 | legis.ga.gov: SB 410, HB 1063, SB 34, SR 482, HB 1012, SB 408, SB 421 | r.jina.ai (the pages render client-side) | 200 |
| S20 | Fulton County Legistar matter 26-0461 | Legistar web API via r.jina.ai | 200 |
| S21 | Engage DeKalb, Data Center Text Amendment | r.jina.ai | 200 |
| S22 | Warnock press release, 2026-08-28 | r.jina.ai (body) + `extensions.http_get` (`<time>` element for the date) | 200 |
| S23 | Warnock and Johnson press release, 2026-10-27 | r.jina.ai (body) + `extensions.http_get` (date) | 200 |
| S27 | JPAS tier readings and state medians | two read-only SQL queries on `v_jw_brief_tier_readings` and `jurisdictions`. No `jpas_breakdown` or `jpas_quality_breakdown` was selected | n/a |
| S28 | Georgia DOR data center exemption page | `extensions.http_get` | 200 |
| S29 | NCSL "Subsidizing Servers" staged row | Faraday database (`ncsl_incentive_programs`) | n/a |
| S30 | Moratorium Nation inventory, Georgia rows (CC-BY-4.0) | Faraday database via the pack | n/a |
| S31 | Grist/WABE on the PSC change of control, 2026-11-06 | `extensions.http_get` | 200 |

## Officials sources (all HTTP 200, fetched 2026-12-03)
- S24 `https://www.senate.gov/general/contact_information/senators_cfm.xml`: Jon Ossoff and Raphael Warnock (GA).
- S25 `https://clerk.house.gov/xml/lists/MemberData.xml`: GA01 Buddy Carter (district containing the Effingham
  OpenAI site) and GA04 Hank Johnson (co-signer of the EPA letter, S23).
- S26 `https://www.nga.org/governors/georgia/`: Governor Brian Kemp.

## G1 attempts
1. FAIL. Blockers:
   - `source_unusable` on S3, S4 and S5, which pointed at PSC `/search/facts-docket` URLs, and on S12, which
     pointed at a site home page. Fixed by citing the PSC services document-download URLs for the actual
     order and petition documents, and the `/jurisdiction/georgia` page for S12.
   - `number_mismatch` on 949 ("$ 949 million" in the 10-Q). Fixed with a derived entry (949000000/1000000).
   - `future_dated`: long-form dates after as_of in prose (moratorium expiries). Reworded to "mid-February 2027"
     and "mid-December 2026".
2. PASS, with 0 blockers. After that came one wording fix in the change-view, from "as most moratoria intend"
   to "as several were adopted to do", because the evidence supports "several", not "most". It was
   re-validated and stayed PASS.

G1 is recorded as `briefing_reviews` id `d9bcbd93-4b21-4217-97cc-3632eb4515df` (G1-AUTO, PASS, version 1,
reviewer bl4-g1-profile, created 2026-12-03 06:15:31 UTC). I read it back.

## Albert
Round 1 scored **89**, saved in `albert-r1.json`. Sub-scores: insight 22, evidence 18, structure 15,
actionability 15, balance 10, clarity 9, figures 0.

- The figures score of 0 is an artefact. Albert sees the figure rows as JSON (the albert-text input); the
  renderer draws them as charts (see the screenshots).
- The other suggestions were left unapplied because the score was already above target, and each one needed
  evidence that is not in the pack:
  - an "AI compute" framing in the thesis;
  - a price comparison against named peer states;
  - whether the "additional approximately four GWs" carry the same collateral terms. The 10-Q does not say,
    so the text does not claim it.

## Momentum call
- Local: headwind. Cites S20 (Fulton resolution against abatements), S21 (DeKalb denial) and S30 (the coastal
  and inland moratoria).
- State: mixed. Cites S3 (Docket 56310), S4 (Docket 56002), S13 (SB 410, 32 to 22) and S14 (HB 1063, 159 to 5).
- Federal: headwind. Cites S22 (Warnock moratorium call) and S23 (Warnock and Johnson, EPA letter). Both are
  statements and neither binds.

## Render
- `ga.html`: 164,172 bytes as rendered.
- Figures: jpas_profile, energy_posture, water_stress, footprint_timeline, momentum_matrix.
- Screenshots in `screenshots/` (cover plus 5 figures), each read and checked. The cover shows "Georgia" and
  "GA". The momentum-call block follows the legislative section, which the renderer numbers 05; tax is 06.
- Renderer quirks, noted and not fixed (renderer out of scope):
  - Figure 2's fixed sub-heading reads "share of in-state output", but the rows are capacity shares. The
    caption says so correctly.
  - The RFP row's `value_high` (6,000 MW) is not drawn; only 2,000 MW shows.
  - Figure 3's "Share of state data center MW" column is empty, because the rows carry site counts in `note`,
    not a share field.

## Deviations and judgment calls
- **Fetch tooling:** `rb_fetch_text` returned empty bodies. Its strip chain uses a greedy script regex.
  Pages were fetched with `extensions.http_get`, using the non-greedy `(?is)<script.*?</script>` strip, or
  through r.jina.ai via `abf_http_get`. The evidence `_note` records this.
- **PSC primary documents:** the order and petition attachments (PDF) do not come through jina (about:blank).
  Their text comes from the docket filings and orders lists, which name the documents. The cited URLs are the
  services document-download URLs.
- **Possible validator rule issue (not edited):** `source_unusable` rejects `/search/` paths. The Georgia PSC's
  canonical docket page lives at `psc.ga.gov/search/facts-docket/?docketId=…`, so a canonical docket page
  cannot be cited. The workaround was the document-download URL.
- **JPAS scores keep 2 decimals** so that the figure values match the evidence exactly. The renderer displays
  1 decimal.
- **Moratoria (Savannah, Chatham, Coweta, Dougherty) rest on S30 (database, SRC).** The primary county records
  were not reachable: Chatham and Savannah have no Legistar client, Coweta returned 429, and the Dougherty
  search is JS-rendered. That paragraph also cites S20 (VRF) to clear the claim rule.
- **Footprint figure:** operator-reported `capacity_mw` from `jw_facilities`, labelled IT load, with a caption
  caveat. Years 2010 to 2024 show operating capacity only (0 for pipeline). 2026 is a snapshot: 3,748 MW
  operating, 2,696 MW under construction, 1,218 MW permitted. Cancellations are not tracked.
- **No ISO queue:** Georgia is outside the organised markets. The queue rows are the 9,885 MW certification
  and the 2,000 to 6,000 MW RFP.
- **No drought-monitor feed** in the database. The text says so.
- **HB 1059 page was empty** through jina, so the bill is not cited.
- Effingham (OpenAI Project Camellia) has 0 rows in the tracked facility data, which I checked. The text says
  it is not in the tracked pipeline.

## Notion lines
- 2026-12-02 23:39 CT · Georgia (US-GA) · jurisdiction · standard · PACK · PASS · 164 items, momentum local/state/federal 206/98/24.
- 2026-12-03 00:11 CT · Georgia (US-GA) · jurisdiction · standard · SPEC · PASS · 2,142 words, 5 figures, 31 sources (24 VRF).
- 2026-12-03 00:11 CT · Georgia (US-GA) · jurisdiction · standard · G1-AUTO · PASS · 2 attempts; attempt 1 failed on source_unusable (PSC /search/ URLs, home page), number_mismatch (949) and future_dated; review d9bcbd93-4b21-4217-97cc-3632eb4515df.
- 2026-12-03 00:13 CT · Georgia (US-GA) · jurisdiction · standard · ALBERT · PASS · round 1 score 89 (target 85); 1 round.
- 2026-12-03 00:16 CT · Georgia (US-GA) · jurisdiction · standard · RENDER · PASS · ga.html 164,172 bytes, 5 figures, 6 screenshots; briefings row set to draft.
