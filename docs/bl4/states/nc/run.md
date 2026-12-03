# North Carolina (US-NC) · BL4-10 Lane B run notes

- Ticket: FDY-581 (BL4-10), Lane B, state briefing.
- Briefing: `7cd6dc6b-a4cd-41e5-ad89-c42ecea54a99`, version 1, tier standard, as_of 2026-12-03.
- Start: 2026-12-03 07:32 CT (13:32 UTC). Close: 2026-12-03 08:07 CT (14:07 UTC), about 35 minutes of wall
  clock. The session spanned a context reset.
- Result: G1-AUTO PASS on attempt 2. Albert scored 91 in round 1 and 99 in round 2 (target 85). Round 2 is the
  score of record (see the Albert section).
- Body: 2,532 words by the validator count. 5 figures. 28 sources, 20 VRF and 8 SRC.
- Section shares (simple whitespace count of thesis + sections + change_view): energy 31.9%, water 11.8%,
  footprint 11.1%, legislative 31.8%, tax 4.2%. Energy sits just under its 32% ceiling.
- Status: the briefings row was `planned` and is now `draft`. Nothing is published.

## Pack
`pack.json` holds 124 items. Momentum items: local 129, state 40, federal 13. PACK · PASS (not thin).

## Fetch log (primary text, all fetched 2026-12-03)
Each excerpt is in `raw/<name>.txt` with a header giving source, URL and fetch method. `evidence.json` excerpts
are the raw file bodies (headers stripped); entities decoded, vote counts re-rendered as "(yeas N, nays N)",
non-adjacent passages joined with " … ".

| Ref | Source | Method | Status |
|---|---|---|---|
| S1 | Duke Energy 8-K (event 2026-11-16, filed 2026-11-17) + Ex 99.1, NCUC orders and DC Schedule | `artifact_body_sec_http_get` | 200 |
| S2 | Duke Energy 10-Q, Q3 2026 (filed 2026-11-05) | `artifact_body_sec_http_get` | 200 |
| S3 | EIA-860 generator inventory, NC | Faraday database aggregate (pack.generation) | n/a |
| S4 | PJM queue, NC entries | Faraday database aggregate (pack.queue) | n/a |
| S5 | NC DEQ release, Richmond County air permits hearing (2026-06-26) | `abf_http_get` | 200 |
| S6 | Governor Stein, NC Strong update (2026-10-27) | `abf_http_get` | 200 |
| S7 | Aqueduct 4.0 county overlay, USGS, SDWIS, with dc_facilities | Faraday database query | n/a |
| S8 | NOAA drought.gov, NC state page | r.jina.ai via `abf_http_get` | 200 |
| S9 | Jurisdiction Watch facility capacity, NC (`jw_facilities`, `dc_facilities` counts) | Faraday database query | n/a |
| S10 | NCGA Bill Lookup, Senate Bill 266 (SL 2025-78) | `abf_http_get` | 200 |
| S11 | NCGA Bill Lookup, Senate Bill 257 | `abf_http_get` | 200 |
| S12 | Session Law 2026-41, Section 44.4 | `abf_http_get` | 200 |
| S13 | Governor Stein, budget signing (2026-07-07) | `abf_http_get` | 200 |
| S14 | NCGA Bill Lookup + fifth edition text, Senate Bill 730 | `abf_http_get` | 200 |
| S15 | NCGA Bill Lookup, Senate Bill 1026 and House Bill 1189 | `abf_http_get` | 200 each |
| S16 | Pitt County hearing notice (posted 2026-10-31) | `abf_http_get` | 200 |
| S17 | Durham County Legistar matters 26-0404 and 26-0437 | Legistar web API via `abf_http_get` | 200 |
| S18 | Moratorium Nation inventory, NC rows (CC-BY-4.0) | Faraday database | n/a |
| S19 | Federal Register, EO 14318 | Federal Register JSON API via `abf_http_get` | 200 |
| S20 | Federal Register, Proclamation 11014 | Federal Register JSON API via `abf_http_get` | 200 |
| S21 | NC Newsline, pledge story (2026-07-23) | `abf_http_get` | 200 |
| S22–S24 | Officials (below) | `abf_http_get` | 200 |
| S25 | JPAS tier readings and state medians | two read-only SQL queries on `v_jw_brief_tier_readings` + `jurisdictions`; no `jpas_breakdown` / `jpas_quality_breakdown` selected | n/a |
| S26 | NCSL "Subsidizing Servers" staged row | Faraday database (`ncsl_incentive_programs`) | n/a |
| S27 | G.S. 105-164.3(201) | `abf_http_get` | 200 |
| S28 | G.S. 120-11.1 | `abf_http_get` | 200 |

Not reachable / not used: Greensboro and Cary city sites (403), DuckDuckGo search (202), Raleigh site search
(JavaScript only), Charlotte Legistar histories (null bodies); Cary is not a Legistar client. A UtilityDive
report of a September NCUC turbine denial conflicts with Duke's November 10-Q and was not used; a WUNC report of
a June exemption phase-out had no governor or NCGA primary behind it and was not used.

## Officials sources (all HTTP 200, fetched 2026-12-03 via abf_http_get)
- S22 `https://www.senate.gov/general/contact_information/senators_cfm.xml`: Thom Tillis and Ted Budd (NC).
- S23 `https://clerk.house.gov/xml/lists/MemberData.xml`: NC04 Valerie P. Foushee (district office
  Hillsborough). The file names no counties, so the text does not claim which campus sits in her district.
  (NC12 Alma S. Adams was captured in raw but is not used.)
- S24 `https://www.nga.org/governors/north-carolina/`: Governor Josh Stein (term from January 1, 2025).
- Attorney General Jeff Jackson rests on S6 (governor's release quoting him); S21 corroborates.

## G1 attempts
1. FAIL. 14 × `number_mismatch` on the footprint figure: the zero under-construction/announced values for years
   before the 2026 snapshot had no "0" in S9. Fixed honestly: a read-only query showed `jw_facilities` for NC has
   no cancelled-status rows (statuses are acquisition, construction, operational, permitted only); that fact
   ("cancelled status: 0 rows") was added to `raw/db-facilities-capacity.txt` and S9. The caption already says
   earlier years show operating capacity only.
2. PASS, 0 blockers. Later honest edits (figure 4 title "sixfold in a decade" corrected to "more than sixfold
   since 2012", since 150→968 MW spans 2012–2024; Albert round-1 fixes; one energy trim to stay under 32%), each
   re-validated PASS.

G1 is recorded as `briefing_reviews` id `73219e72-9d9a-43d4-bf4e-c021262c4861` (G1-AUTO, PASS, version 1,
reviewer bl4-g1-profile, created 2026-12-03 14:04:32 UTC). Read back. The spec was not changed after recording.

## Albert
- Round 1: **91** (`albert-r1.json`; insight 22, evidence 17, structure 14, actionability 15, balance 10,
  clarity 9, figures 4). Deviation: prose was the albert-text output, but FIGURES rows, OFFICIALS and
  MOMENTUM_CALL were condensed to plain text instead of the raw JSON lines.
- Applied after round 1 (all from existing evidence): what the missing Duke queue means ("there, Duke's own terms
  govern"); the cooling advice made specific with Senate Bill 730's closed-loop/reclaimed-water provision (S14
  added to that persona's cites); the cancellations caveat's implication; the internal database note removed from
  the water section. Not applied: dropping the momentum-call paragraph (it carries the per-tier calls in the body);
  a JPAS radar chart (renderer out of scope); a confidence justification field (not in the schema).
- Round 2: **99** (`albert-r2.json`), on the albert-text output of the final spec, unedited. Score of record.
  Its one suggestion (state the political "why" behind the shift) was not applied: it asked for an unsourced
  causal claim.

## Momentum call
- Local: **headwind**. S17 (Durham County 26-0404 work session, 26-0437 moratorium hearing), S16 (Pitt County
  hearing notice), S18 (72 NC rows, 62 enacted in 2026).
- State: **mixed**. S10 (Senate Bill 266 enacted over veto: CWIP financing for baseload), S12 (Section 44.4
  repeal of the electricity exemption), S1 (DC Schedule with 15-year minimums above 100 MW).
- Federal: **mixed**. S19 (EO 14318, permitting acceleration), S20 (Proclamation 11014, Ratepayer Protection
  Pledge).

## Render
- `nc.html`: 172,923 bytes on disk (renderer reported 172,867). Figures: jpas_profile, energy_posture,
  water_stress, footprint_timeline, momentum_matrix.
- Screenshots in `screenshots/` (cover plus 5 figures), each read. The cover shows "NC / NORTH CAROLINA". The
  momentum-call block follows the momentum matrix at the end of section 04, before the section 05 heading — the
  same placement as OH/PA/NV.
- Renderer quirks, noted and not fixed (renderer out of scope):
  - Figure 2's fixed sub-heading reads "share of in-state output", but the rows are capacity shares; the
    caption states the basis.
  - Figure 3's "Share of state data center MW" column is empty (rows carry site counts in `note`), and the
    "Extremely high · 4.41" bar label runs across the column divider.
  - Figure 4 shows 0 under construction/announced for years before the 2026 snapshot, and a "Cancelled" legend
    entry with no data; the caption says so.

## Deviations and judgment calls
- **City moratorium details rest on SRC.** Charlotte, Greensboro, Cary and Raleigh details come from the
  Moratorium Nation inventory (S18); the city sites were unreachable (403/JS-only). The text says the inventory
  flags several adopted texts as unverified and that Faraday fetched primaries only for Durham County and Pitt
  County. The momentum matrix uses only those two VRF local records.
- **Durham County adoption** (nine-month, 4-1, August 24, 2026) is from S18; the Legistar record (S17) shows the
  public hearing on the agenda that day.
- **No Drought Monitor feed in the database**, so drought figures come from drought.gov (S8, via r.jina.ai).
- **Queue covers only PJM's slice of NC.** Duke's own queues are not in the data; the text and caption say so.
- **G.S. 105-164.13 statute page** was not used for the repeal; the enacted Session Law 2026-41 text (S12) is the
  source. NCSL's staged row (S26, page updated April 1, 2026) predates the repeal and still lists the electricity
  exemption; the text cites it only for "no sunset".
- **Meta Forest City and Google Lenoir** carry no MW in `jw_facilities`; the text and caption say the operating
  total understates the footprint.
- **Wording kept off scaffolding words**: the DEQ excerpt contains "draft permits"; the spec never uses the word.
- **DB rows written**: one `briefing_reviews` row (above); `briefings` row `7cd6dc6b…` status planned → draft
  (guarded `status in ('planned','draft')`, returned `jurisdiction / US-NC / standard / draft / 1`). No
  `bl4_briefs` insert (orchestrator loads from `load.json`). No DDL, no deletes.

## Notion lines
- 2026-12-03 07:32 CT · North Carolina (US-NC) · jurisdiction · standard · PACK · PASS · 124 items, momentum local/state/federal 129/40/13.
- 2026-12-03 08:02 CT · North Carolina (US-NC) · jurisdiction · standard · SPEC · PASS · 2,532 words, 5 figures, 28 sources (20 VRF).
- 2026-12-03 08:03 CT · North Carolina (US-NC) · jurisdiction · standard · ALBERT · PASS · round 1 score 91, round 2 score 99 (target 85); 2 rounds.
- 2026-12-03 08:04 CT · North Carolina (US-NC) · jurisdiction · standard · G1-AUTO · PASS · 2 attempts; attempt 1 failed on number_mismatch (zero pipeline values for pre-2026 footprint years); review 73219e72-9d9a-43d4-bf4e-c021262c4861.
- 2026-12-03 08:05 CT · North Carolina (US-NC) · jurisdiction · standard · RENDER · PASS · nc.html 172,923 bytes, 5 figures, 6 screenshots; briefings row set to draft.
