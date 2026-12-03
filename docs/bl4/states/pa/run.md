# Pennsylvania (US-PA) — BL4-10 state briefing run

- Subject: Pennsylvania, `US-PA`; briefing_id `eed97585-59e0-4eba-aeeb-1ad1d9790002`; jurisdiction id `10d07805-597b-4e81-af4e-5031e0ae19f6`.
- as_of 2026-12-03. Started 04:50 CT, finished 05:36 CT.
- Result: G1-AUTO PASS (2 attempts). Albert 93 (1 round). Rendered `pa.html`. briefings row set to `draft` (not published).

## Pack
143 items, 108 usable sources, momentum local/state/federal 129/189/72. Not thin.

## Fetch log (all 2026-12-03)
Fetched through the database, per agent-brief-cloud.md. `rb_fetch_text` returned empty bodies on palegis.us and
most state and county sites, so non-SEC pages used `public.abf_http_get` with the non-greedy
`(?is)<script.*?</script>` strip; PDF/xlsx/script-rendered pages went through `https://r.jina.ai/<url>` via
`abf_http_get`. SEC through `public.artifact_body_sec_http_get`. All HTTP 200.

| raw file | URL | via |
|---|---|---|
| sec-ppl-8k-2026-11-06-ex991.txt | sec.gov …/000092222426000050/ppl-9302026exhibit991.htm | artifact_body_sec_http_get |
| sec-ppl-8k-2026-08-07-ex991.txt | sec.gov …/000092222426000042/ppl-6302026exhibit991.htm | artifact_body_sec_http_get |
| sec-ppl-10q-2026q3.txt | sec.gov …/000092222426000052/ppl-20260930.htm | artifact_body_sec_http_get |
| sec-talen-10q-2026q3.txt | sec.gov …/000162253626000086/tln-20260930.htm | artifact_body_sec_http_get |
| sec-talen-10k-2025.txt | sec.gov …/000162253626000017/tln-20251231.htm | artifact_body_sec_http_get |
| pa-gov-eo-2026-05-release.txt | pa.gov governor newsroom, EO 2026-05 release | abf_http_get |
| ferc-2025-12-18-colocation-release.txt | ferc.gov news, EL25-49-000 order | abf_http_get |
| ferc-2026-06-18-large-load-release.txt | ferc.gov news, large-load show cause | abf_http_get |
| puc-2026-05-13-model-tariff-release.txt | puc.pa.gov press release, M-2025-3054271 | abf_http_get |
| puc-2026-06-04-ppl-rate-release.txt | puc.pa.gov press release, R-2025-3057164 | abf_http_get |
| palegis-bill-histories.txt | palegis.us/legislation/bills/2025/<id> (13 bills) | abf_http_get |
| palegis-hb2359-pn3724-text.txt | palegis.us bill text HB2359 PN3724 | abf_http_get |
| palegis-session-days-2027.txt | palegis.us house/senate session days | abf_http_get |
| pjm-rpm-auction-schedule.txt | pjm.com rpm-auction-schedule.xlsx | r.jina.ai |
| doe-statement-of-principles-pjm.txt | energy.gov Statement of Principles Regarding PJM (PDF) | r.jina.ai |
| bresnahan-2026-06-11-local-control-act.txt | bresnahan.house.gov press release | abf_http_get |
| drought-gov-pennsylvania.txt | drought.gov/states/pennsylvania | r.jina.ai |
| srbc-data-centers-water-use.txt | srbc.gov/regulatory/data-centers/ | abf_http_get |
| lycoming-county-zoning-data-center.txt | lycomingcountypa.gov zoning page | abf_http_get |
| east-whiteland-data-center-page.txt | eastwhiteland.org Sentinel/Green Fig page | abf_http_get |
| officials-senate-house-nga.txt | senate.gov XML, clerk.house.gov XML, nga.org | abf_http_get |
| db-*.txt | Faraday database (read-only SQL / pack aggregates) | execute_sql |

Not reachable or not usable: several municipal sites timed out (Montour County, Hazle and Conewago townships);
the palegis statute chapter page (Article XXIX-D) renders client-side, so the program is cited from the HB 2359
bill text; East Whiteland's enacted ordinance PDF is a scanned image (no text), so only its existence and
publication date are cited. PUC orders were cited through the Commission's own press releases, which name the
docket and link the order PDF (the release, not a search page).

## Officials sources
| official | source | status | lines used |
|---|---|---|---|
| Josh Shapiro, Governor | https://www.nga.org/governors/pennsylvania/ | 200 | "Josh Shapiro Terms January 17, 2023 - Current"; "48th Governor of the Commonwealth of Pennsylvania" |
| John Fetterman, David McCormick, U.S. Senators | https://www.senate.gov/general/contact_information/senators_cfm.xml | 200 | the two `<state>PA</state>` members |
| Rob Bresnahan Jr., U.S. Representative (PA 8th) | https://clerk.house.gov/xml/lists/MemberData.xml | 200 | PA08 entry; plus his 2026-06-11 press release (200) |

## JPAS (read-only)
Both brief queries run 2026-12-03 with 'PA'; pasted verbatim into `derived`. Composite 65.26 (median 64.315);
PWR 70.77 vs 57.29; REG 73.70 vs 86.28; COM 56.06 vs 64.585; RSC 27.74 vs 38.96. All measured. No breakdown or
weight column selected.

## Footprint decision
No year-by-year operating or pipeline series exists for Pennsylvania: `jw_facilities` has zero dated operating
capacity (2 construction 180 MW, 2 permitted 160 MW); PPL's pipeline figures exist only for 2026 quarters (its
2024/2025 10-Ks, 10-Qs and Q3 2025 / Q4 2025 / Q4 2024 releases carry no GW figure, checked). So the footprint
figure tracks one cluster on one basis (utility load): contracted MW for the two Salem Township campuses,
960 (2024, Talen–AWS PPA), 1,920 (2025, expanded PPA), about 3,920 (2026, + ~2 GW Invitium–QTS terms; kind
estimate). Operating/UC not disclosed, shown as 0 and said so in the caption.

## Water band mapping
Faraday WTR-03 readiness bands 5/4/3 were mapped to Aqueduct categories low / low_medium / medium_high (band
1 = most stressed … 5 = least, per the water layer's own definition). Stated in the caption.

## Momentum calls
- Local: **mixed** — local actions are 180-day curative pauses to write rules (26 in the inventory); East
  Whiteland enacted an ordinance and set a water precondition; Lycoming is zoning where data centers may go.
- State: **headwind** — EO 2026-05 (permits wait for local approval; exemption tied to GRID terms); House
  passed HB 2198 repeal (yeas 197, nays 5) and HB 2496 pause (yeas 201, nays 1); none passed the Senate.
  PUC model tariff and PPL settlement rated mixed.
- Federal: **mixed** — FERC co-location order (mixed), DOE/governors backstop cost principle (headwind),
  Bresnahan bill (headwind), FERC show cause on large loads (tailwind).

## G1 attempts
1. FAIL — `number_mismatch` (tile "5 of 58": the evidence says "five"; "EIA-860" read as 860),
   `future_dated` (a source `used_for` named December 17, 2026). Fixed by rewording; no claim changed.
2. PASS — 0 blockers (dropped: figures_short signal_velocity, persona_take_missing, unit_economics_missing,
   profit_pool_missing — the expected profile waivers). Body 2,352 words; 5 figures; 40 sources (34 VRF).
Post-pass edits (re-validated PASS each time): reworded two queue-point names and the Lycoming hearing row,
widened the moratorium date range to August 2025 (Dorrance Township, added to the evidence), added the
front-of-the-meter sentence to S5's excerpt; after rendering, shortened figure labels that truncated.

## Albert
- Round 1: **93** (insight 23, evidence 19, structure 14, actionability 14, balance 9, clarity 9, figures 5).
  ≥ 85, so no further rounds. Sent the exact `albert-text.mjs` output. Fixes suggested were optional
  (punchline wording, "Faraday's water layer" naming, an extra change-view scenario); not applied.

## G1 record
`briefing_reviews` id `6160271d-f6b1-4bd6-b263-7de720759c8e` (briefing eed97585…, version 1, G1-AUTO,
bl4-g1-profile, PASS, created 2026-12-03 11:33:59 UTC). Read back OK.

## Render
`pa.html` 179,976 bytes; figures jpas_profile, energy_posture, water_stress, footprint_timeline,
momentum_matrix; cover shows PA / PENNSYLVANIA; the momentum-call block follows the legislative section
(renderer numbers it 05; tax incentives renders as 06). Known renderer quirks, not fixed: the energy figure
labels capacity shares "share of in-state output"; the water figure's share column renders empty; footprint
shows 0 where the source has no value (and draws a marker above each bar). Metric and water labels were
shortened in the data to stop truncation.

## briefings row
Confirmed `jurisdiction / standard / planned`, then updated to `status = 'draft'`, `jurisdiction_id = 'US-PA'`
(returned draft, version 1). Never published.

## Rule / tooling notes
- `scaffolding_in_body` matches the lower-case word "draft" anywhere in the spec (case-insensitive DRAFT);
  avoided "draft" in prose ("prepared a zoning amendment").
- `number_mismatch` cannot see numbers inside evidence long dates (they are stripped), so "October 29" style
  day references must be avoided in prose unless the excerpt also prints the day separately.
- Bill numbers need the "House Bill NNNN" header in the excerpt (`hb2198` in a URL slug is not a number);
  headers were re-fetched and inserted into raw/palegis-bill-histories.txt (noted in its header).

## Notion lines
2026-12-03 04:50 CT · Pennsylvania (US-PA) · jurisdiction · standard · PACK · PASS · 143 items, 108 usable sources, momentum local/state/federal 129/189/72.
2026-12-03 05:20 CT · Pennsylvania (US-PA) · jurisdiction · standard · SPEC · PASS · 2,352 words, 40 sources (34 VRF).
2026-12-03 05:33 CT · Pennsylvania (US-PA) · jurisdiction · standard · G1-AUTO · PASS · 2 attempts; first failed number_mismatch and future_dated (wording only); Albert 93 in 1 round.
2026-12-03 05:35 CT · Pennsylvania (US-PA) · jurisdiction · standard · RENDER · PASS · 179,976 bytes, figures jpas_profile, energy_posture, water_stress, footprint_timeline, momentum_matrix.
