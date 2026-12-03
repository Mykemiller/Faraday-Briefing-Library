# Evidence pack — US state jurisdiction (`bl4-jurisdiction-1`)

Built by `public.bl4_build_jurisdiction_pack(p_jurisdiction_id text, p_persist boolean default true) returns jsonb`
(migration `supabase/migrations/20261203052308_bl4_10_jurisdiction_pack.sql`). Input is
`briefings.jurisdiction_id` for a state, `'US-XX'`. Until the migration is applied, rebuild a pack with
`docs/bl4/profiles/pack-rebuild.sql` (pg_temp, writes nothing). Packs for the 25 BL4-10 states are at
`docs/bl4/states/<xx>/pack.json`; `docs/bl4/states/manifest.json` lists status, counts and md5 for each.

## The one rule

**The pack is VRF for counts, scores and velocity only.** A figure built straight from a pack aggregate (a
facilities count, a queue MW total, a JPAS reading, a monthly headline count) may cite the pack's
`data_sources` entry. **Every factual sentence in prose must be cited to the primary text** at an item `url`
or a `data_sources` url, fetched and saved as an excerpt. An item in the pack is a lead, not a citation:
a headline, a bill title or a moratorium row tells you where to look, not what to say.

## Status (thin rule)

`status = 'thin'` when **either**:
- `counts.usable_sources < 15` (distinct URLs of items that carry a title), **or**
- any momentum tier (`momentum_tiers.local`, `.state`, `.federal`) is 0.

A thin pack parks the briefing (`PACK · PARKED`). Do not pad it with weak sources. All 25 packs built on
2026-12-03 are `ok`.

## Top-level fields

| Field | Meaning |
|---|---|
| `pack_version` | `bl4-jurisdiction-1`. |
| `subject_type`, `subject_key` | `jurisdiction`, `US-XX`. |
| `briefing_id`, `briefing_title` | The existing `briefings` row (`briefing_type='jurisdiction'`, `jurisdiction_id='US-XX'`). |
| `jurisdiction` | `jurisdictions` row with `level='state'`: id, name, state_abbr, fips_code. |
| `window` | Evidence window: 180 days back from build date; velocity covers 12 calendar months. |
| `built_at`, `status`, `thin_rule` | Build time, `ok`/`thin`, and the rule above in words. |
| `counts` | Totals before caps, items kept after caps, and `caps` (the limits applied). |
| `momentum_tiers` | `local` / `state` / `federal` totals and `detail` (where each number comes from — see below). |
| `scores` | JW state row: JPS (`jps_score`, tier, trend), JPAS `jpas_quality` and `jpas_completeness`, JDS, ISO/RTO, utility type, and `tiers[]` from `v_jw_brief_tier_readings` (`tier_code`, `tier_name`, `reading` 0–100, `imputed`, `best_confidence`, `attribute_codes`). **No tier weights and no JPS formula** (JW invariant #2: `jpas_breakdown` / `jpas_quality_breakdown` are never read). `page_url` is the public Jurisdiction Watch page. |
| `facilities` | `dc_facilities` resolved to any jurisdiction in the state (state, county, place, cousub; `subdivision_code` is not used). Counts by status, grain and resolution level, `first_seen_by_year` (earliest non-retracted observation, else `discovered_at`), `commissioned_by_year_publishable`, and `list[]` of up to 60 **publishable** rows (construction, permitted, announced, then operational) with the best observation's `source_url`. |
| `queue` | ISO generator-interconnection queue (`ref_ferc_queue`: PJM, MISO, ERCOT): current vs dropped-from-feed rows, `by_iso_status`, `active_by_fuel`, `active_queued_by_year`, `top_active_projects` (10). `queue.noniso.available=false` means the LBNL non-ISO table (FDY-241) is not applied — states outside the three ISOs (GA, OR, UT, WA, most of TN) show **0** ISO rows, which is a coverage gap, not an empty queue. Say so in the briefing. |
| `generation` | EIA-860, latest report year for the state: generators, plants, operating MW, `by_status`, `operating_by_energy_source` (top 12), `planned_retirements` by year, `top_utilities_mw`. |
| `water` | SDWIS active systems / community water systems / population served; county distributions of WTR-03 (WRI Aqueduct baseline water stress band) and USGS WTR-09 / WTR-10 bands (direct gauges only). Bands 1–5, higher = more headroom. `drought_monitor` states plainly that no U.S. Drought Monitor feed exists — never invent one. |
| `policy` | `legiscan_bills_total` and `legiscan_by_stance` (deterministic keyword stance), `ncsl_moratorium_bills`, `puc_dc_dockets`, and `state_attributes[]` — the state row's WTR/PWR/REG/COM/INC JPAS attribute values (values only; a value over 4,000 bytes is cut into `value_truncated`). |
| `velocity` | 12 months of `distinct_headlines`: artifacts naming the state and "data center", de-duplicated by `bl4_headline_key`. |
| `data_sources[]` | `jw_data_source_registry` rows behind the aggregates (source_key, name, provider, url, licence). Cite these for figures built from aggregates. |
| `items[]` | Candidate records (below). |
| `use` | The VRF rule, in the pack itself. |
| `pack_id`, `persisted`, `persist_note` | Set when `p_persist = true` and the subject columns exist; else `persisted=false` with a note. |

## `items[]`

Every item has `kind`, `title`, `url`, `date`, `publisher`; most add `momentum` (`local`/`state`/`federal`).

| `kind` | Source | Cap | Extra fields |
|---|---|---|---|
| `governor` | `stg_governor_roster` (NGA page) | 1 | name, party, term_start |
| `artifact` | `artifacts` naming the state and "data center", last 180 days, de-duplicated by headline (direct URL preferred over news.google.com) | 30 per momentum tier + 30 most recent | summary (≤400 chars), `names_governor`, artifact_id, signal_id |
| `legiscan_bill` | `ref_legiscan_bills` (state URL preferred, LegiScan URL kept) | 40 newest | bill_number, session, status, last_action, stance |
| `ncsl_bill` | `ncsl_moratorium_bills` | all | status, details |
| `ncsl_incentive` | `ncsl_incentive_programs` (statute URL when present) | all | program flags, statute, sunset, requirements |
| `puc_docket` | `puc_dockets` where `dc_relevant` | 25 newest | docket_type, utility, status, hearing / decision dates |
| `moratorium` | `moratorium_nation_inventory` (CC-BY-4.0) | 40 newest | jurisdiction, status, outcome, trigger |
| `opposition_signal` | `opposition_signals` (relevance ≠ irrelevant) in the state's counties/places | 25 | event_class, vote_outcome, court, case_number |
| `agenda_item` | `jurisdiction_agenda_items` where `dc_relevant` | 25 newest | jurisdiction, meeting date |

**Momentum tiers are regex classifications of headline + summary**, not a roster match: `federal` = Congress,
FERC, DOE, EPA, NRC, White House, "federal", executive order; `state` = governor (or the governor's name),
legislature, bills, PUC/PSC/SCC, attorney general, or any LegiScan / NCSL / PUC row; `local` = county,
supervisors, council, zoning, planning, moratorium, residents, or any moratorium / opposition / agenda row.
No federal-delegation roster exists in the database, so a federal-tier artifact is a lead to the member's
own statement or vote record, never a citation of one.

## How generation agents use it

1. Read `status`. Thin → park. Otherwise log `PACK · PASS` with `usable_sources` and the three tier counts.
2. Use `scores`, `facilities`, `queue`, `generation`, `water`, `velocity` for figures (cite `data_sources`).
3. Pick items as leads, fetch each primary record (`rb_fetch_text`; stored `artifacts.raw_content` for
   blocked hosts), save excerpts, and cite only what the excerpt says, dated on or before `as_of`.
4. Never cite `framing` / summaries as fact; never quote a score weight (there are none in the pack).
