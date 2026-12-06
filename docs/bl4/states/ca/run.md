# California (US-CA) · BL4-10 Lane B run notes

- Ticket: FDY-581 (BL4-10), Lane B, state briefing.
- Briefing: `0f132f75-637b-43d6-80cb-8af1beaf1227`, version 1, tier standard, as_of 2026-12-03.
- Close: 2026-12-03 09:50 CT (15:50 UTC). The session spanned a context reset, so no reliable start time
  is recorded; the raw excerpts were fetched from about 09:20 CT (15:20 UTC).
- Result: G1-AUTO PASS on attempt 1 (the local validator passed before the SQL was run). Albert scored 87
  in round 1 (target 85), so no further rounds were run.
- Body: 2,549 words by the validator count. 5 figures. 31 sources cited, 21 VRF and 10 SRC.
- Section shares of body words: energy 28.3%, water 13.8%, footprint 10.8%, legislative 33.1%, tax 4.5%.
- Status: the briefings row is `draft`. Nothing is published.

## Pack
`pack.json` (status ok) holds 166 items. Momentum items: local 123, state 187, federal 14. Not thin under the
pack's rule.

## Fetch log (primary text, all fetched 2026-12-03)
Each excerpt is in `raw/<name>.txt` with a header giving the source, URL and fetch method. Each
`evidence.json` excerpt is the body of its raw file (the editor note in the Santa Clara file is stripped).

| Ref | Source | Method | Status |
|---|---|---|---|
| S1 | PG&E Corporation 8-K (filed 2026-10-22): Q3 2026 press release + earnings presentation | `artifact_body_sec_http_get` | 200 |
| S2 | EIA-860 generator inventory, California | Faraday database (pack generation block) | n/a |
| S3 | CAISO generator queue, California rows | Faraday database (`ref_ferc_queue`) | n/a |
| S4–S11 | Chaptered text: SB 1168 (Ch. 440), SB 886 (Ch. 438), AB 2383 (Ch. 435), SB 57 (Ch. 647, 2025), AB 2469 (Ch. 436), AB 2619 (Ch. 437), AB 1577 (Ch. 434), SB 887 (Ch. 439) | `abf_http_get` on Wayback `id_` captures of leginfo | 200 |
| S12 | Governor's release, 2026-09-21 (seven bills signed) | gov.ca.gov WP REST API, post 112822 | 200 |
| S13 | AB 93 bill history (veto, stricken from file) | Wayback capture of leginfo | 200 |
| S14 | NOAA drought.gov California page | `abf_http_get` via r.jina.ai | 200 |
| S15 | Aqueduct 4.0 county bands, SDWIS, USGS, sites by band | Faraday database query | n/a |
| S16 | Facility capacity (`jw_facilities`) and `dc_facilities` counts | Faraday database query | n/a |
| S17 | Hayward Legistar matters 11059, 11131 | Legistar Web API | 200 |
| S18 | Santa Clara Legistar matters 26641, 26904, 26973 (+ 26-775) | Legistar Web API | 200 |
| S19 | Moratorium Nation inventory, California rows | Faraday database query | n/a |
| S20, S21 | EO 14318; Proclamation 11014 | Federal Register document API | 200 |
| S22 | Senate senators list (XML) | `abf_http_get` | 200 |
| S23 | House Clerk MemberData.xml (CA17) | `abf_http_get` | 200 |
| S24 | NGA governor profile | `abf_http_get` | 200 |
| S25 | JPAS state readings (two queries, no breakdown columns) | Supabase MCP read-only SQL | n/a |
| S26 | NCSL "Subsidizing Servers" staged row | Faraday database (NCSL page is Cloudflare-blocked) | n/a |
| S27 | Senate 2027 legislative deadlines | `abf_http_get` | 200 |
| S28, S29 | RTO Insider: CPUC Google vote delay (2026-10-15); CEC forecast +50% (2026-11-17) | `public.artifacts` feed summaries (paywalled) | n/a |
| S30 | CalMatters, 2026-10-22, local data center actions | `public.artifacts` summary | n/a |
| S31 | California Constitution Art. IV, Sec. 3 | Wayback capture of leginfo | 200 |

leginfo.legislature.ca.gov itself returns a Cloudflare challenge (HTTP 403) to automated clients; every
bill and constitution excerpt comes from an Internet Archive `id_` capture of the leginfo page, named in
the raw header. SEC EDGAR full-text search returned 403. An `artifacts` text search for "Electric Rule 30"
timed out after 60 s.

### Officials sources
- Governor Gavin Newsom: NGA profile (HTTP 200) + Governor's release (WP REST API, HTTP 200).
- U.S. Senators Alex Padilla and Adam B. Schiff: senate.gov senators XML (HTTP 200).
- U.S. Representative Ro Khanna (CA17, Santa Clara/San Jose district): House Clerk MemberData.xml (HTTP 200).

## G1
- Attempt 1: PASS, 0 blockers (dropped codes are profile-inapplicable: figures_short/signal_velocity,
  persona_take_missing for company personas, unit_economics_missing, profit_pool_missing).
- `briefing_reviews` row `353ba1ee-2a65-4b55-bb02-6f677c56c0cb` (gate G1-AUTO, reviewer bl4-g1-profile,
  result PASS, created 2026-12-03 15:48:58 UTC), read back.
- After the G1 insert, figure labels were shortened for the render (no number, text or citation change;
  body word count unchanged at 2,549); the validator was re-run and still PASSes with 0 blockers.
  `spec_md5` in load.json is the final file.

## Albert
- Round 1: **87** (insight 22, evidence 19, structure 11, actionability 14, balance 9, clarity 7,
  figures 5). Verdict: client-ready with minor edits. Saved as `albert-r1.json`. Input = the exact
  `albert-text.mjs` output (31,499 chars). Target met, so no edits were made for Albert. Its top fixes
  (sharpen the footprint section's "so what"; trim repetition of bill provisions across sections; shorter
  sentences) are left for an editor.

## Momentum calls
- Local: **headwind**. Hayward's urgency moratorium (2026-10-20) and its extension (2026-12-01) from the
  city's Legistar records; 35 inventory entries, 27 dated 2026 (SRC inventory, worded as such).
- State: **mixed**. The 2026 laws add transmission, generation and water cost conditions and end
  categorical CEQA exemptions, but set a defined tariff path and a streamlining route; the 2025 AB 93
  water bill was vetoed.
- Federal: **mixed**. EO 14318 speeds federal permitting; Proclamation 11014 expects large loads to pay the
  full cost of their power.

## Deviations and gaps
- PG&E Electric Rule 30: the CPUC decision text was not retrieved (the CPUC docket site was not reachable
  and the artifacts search timed out). Rule 30 is described only by its procedural milestones as listed in
  PG&E's 8-K (filed November 2024; interim-implementation decision July 2025; partial settlement May 2026;
  motion to stay October 2026). Nothing is claimed about its terms.
- The CEC forecast (+50%) and the CPUC postponement of the Google San Jose exceptional-case vote rest on
  RTO Insider feed summaries (SRC), and are worded as trade press reports.
- Drought: the database holds no Drought Monitor feed, so NOAA's drought.gov state page is used.
- Queue: CAISO generators only; data center load applications and non-CAISO utility queues (LADWP, SMUD,
  IID and others) are not covered, and the text says so.
- Silicon Valley Power (Santa Clara's municipal utility) is not described: no primary record of its
  large-load rules was fetched.
- Bill authors and "Mayor" titles are not named, to keep every titled person in `officials`.

## Render
- `ca.html` 174,665 bytes; figures jpas_profile, energy_posture, water_stress, footprint_timeline,
  momentum_matrix. Cover shows "CA / CALIFORNIA". All six screenshots read.
- First render truncated energy labels, water area/drought lines and every momentum card. Fixed by
  shortening the labels in the data (e.g. "Active, storage", "Low-medium (13 counties)", "SB 886"); the
  drawer was not changed.
- Known renderer quirks (not fixed): the energy figure labels capacity shares "share of in-state output";
  the water figure's "Share of state data center MW" column renders empty and its legend omits the
  low-medium swatch; the footprint shows 0 for construction/announced in years before 2026; the
  momentum-call block renders after the momentum matrix at the end of section 04, before the section 05
  heading (same as NC and AZ).

## DB rows
- `briefing_reviews` insert: `353ba1ee-2a65-4b55-bb02-6f677c56c0cb` (G1-AUTO PASS).
- `briefings` `0f132f75-637b-43d6-80cb-8af1beaf1227`: planned → **draft** (briefing_type jurisdiction,
  jurisdiction_id US-CA, tier standard, version 1). Not published.
- `bl4_briefs`: not inserted; `load.json` written.

## Notion lines
- 2026-12-03 09:23 CT · California (US-CA) · jurisdiction · standard · PACK · PASS · 166 items, momentum local/state/federal 123/187/14; not thin.
- 2026-12-03 09:44 CT · California (US-CA) · jurisdiction · standard · SPEC · PASS · 2,549 words, 5 figures, 31 sources (21 VRF) with chaptered SB 886/AB 2383/SB 1168/SB 57/AB 2469/AB 2619/AB 1577/SB 887 text.
- 2026-12-03 09:47 CT · California (US-CA) · jurisdiction · standard · ALBERT · PASS · Round 1 scored 87; no further rounds.
- 2026-12-03 09:48 CT · California (US-CA) · jurisdiction · standard · G1-AUTO · PASS · 1 attempt; blockers none.
- 2026-12-03 09:50 CT · California (US-CA) · jurisdiction · standard · RENDER · PASS · 174,665 bytes, figures jpas_profile, energy_posture, water_stress, footprint_timeline, momentum_matrix.
