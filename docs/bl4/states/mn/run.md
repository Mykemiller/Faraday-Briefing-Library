# Minnesota (US-MN) — BL4-10 state briefing run

- Subject: Minnesota, `US-MN`; briefing_id `b7cc3fd2-b749-4f9b-993b-64467ba0ab20`.
- as_of 2026-12-03. Started 08:44 CT, finished 09:11 CT.
- Result: G1-AUTO PASS on attempt 2. Albert 89 in round 1 (target 85), so no further rounds. Rendered `mn.html`
  (175,991 bytes). briefings row set to `draft` (never published). briefing_reviews row
  `5ccc71f1-28c9-4f95-af35-fc1581e219d6`.

## Pack
132 items, 99 usable sources, momentum local/state/federal 60/91/6. Not thin under the thin rule, but the
federal tier is weak (6 items). The brief says so in its federal paragraph rather than padding it: it uses
only three federal records that bear on Minnesota (FERC's June 2026 show cause orders naming MISO, House roll
call 312 and Senate vote 254 with the Minnesota delegation's votes).

## Fetch log (all 2026-12-03)
Fetched through the database, per agent-brief-cloud.md. `rb_fetch_text` returned empty or title-only bodies on
revisor.mn.gov and most state and city sites, so every non-SEC page used `public.abf_http_get` with the
non-greedy `(?is)<script.*?</script>` strip. SEC through `public.artifact_body_sec_http_get`. The Minneapolis
LIMS page renders client-side and was read through `https://r.jina.ai/`. All HTTP 200.

| raw file | URL | via |
|---|---|---|
| sec-xcel-10q-2026q3.txt | sec.gov …/72903/000007290326000181/xel-20260930.htm | artifact_body_sec_http_get |
| revisor-laws-2025-1sp-ch12-hf16.txt | revisor.mn.gov/laws/2025/1/Session+Law/Chapter/12/ | abf_http_get |
| revisor-laws-2025-1sp-ch13-hf9.txt | revisor.mn.gov/laws/2025/1/Session+Law/Chapter/13/ | abf_http_get |
| revisor-297a68-subd42.txt | revisor.mn.gov/statutes/cite/297A.68 | abf_http_get |
| revisor-hf16-2025-1sp-status.txt | revisor.mn.gov/bills/bill.php?b=House&f=HF16&ssn=1&y=2025 | abf_http_get |
| revisor-2026-bills-hf4888-hf5125-hf3793.txt | revisor.mn.gov/bills/bill.php (three 2026 bills) | abf_http_get |
| leg-mn-session-dates.txt | leg.mn.gov/leg/schedules; lrl.mn.gov/history/sessions | abf_http_get |
| hermantown-project-page.txt | hermantownmn.com/project/ | abf_http_get |
| rosemount-civicalert-654.txt | ci.rosemount.mn.us/CivicAlerts.aspx?AID=654 | abf_http_get |
| minneapolis-lims-2026-00446.txt | lims.minneapolismn.gov/file/2026-00446 | r.jina.ai via abf_http_get |
| drought-gov-minnesota.txt | drought.gov/states/minnesota | abf_http_get |
| ferc-2026-06-18-large-load-release.txt | ferc.gov news, large-load show cause orders | abf_http_get |
| house-roll-312-2026.txt | clerk.house.gov/evs/2026/roll312.xml | abf_http_get |
| senate-vote-254-2026.txt | senate.gov …/vote_119_2_00254.xml | abf_http_get |
| officials-*.txt | senate.gov XML, clerk.house.gov XML, nga.org | abf_http_get |
| db-*.txt | Faraday database (read-only SQL / pack aggregates) | execute_sql |

Not reachable or not used: Elk River city pages (data center page 404; News Flash list only), MN DNR data
center pages (404). Elk River, Wright County, Eagan and Hastings actions are therefore worded as what the
Moratorium Nation inventory records (SRC), and the momentum matrix uses only the Minneapolis, Rosemount and
Hermantown primary records for the local tier. The Xcel large-load tariff approval (June 2026) is cited to
Xcel's 10-Q, not the Commission order (eDockets not fetched); no exact day, so it is in prose, not the matrix.

## Officials (fetched 2026-12-03)
- Senators: `https://www.senate.gov/general/contact_information/senators_cfm.xml`, HTTP 200 (52,623 bytes).
  Lines used: Klobuchar, Amy (state MN, Class I); Smith, Tina (state MN, Class II).
- House: `https://clerk.house.gov/xml/lists/MemberData.xml`, HTTP 200 (publish-date November 30, 2026).
  Line used: MN06, Emmer, Tom. MN-6 was chosen because the Elk River and Becker cluster (Sherburne County),
  the largest campus group named, lies in it; the brief does not print that geographic claim (no fetched
  source states it), it names Rep. Emmer only for his recorded vote on roll call 312.
- Governor: `https://www.nga.org/governors/minnesota/`, HTTP 200, re-fetched (pack row was older than 30
  days). Lines used: "Minnesota Gov. Tim Walz Terms January 7, 2019 - January 2, 2023 January 2, 2023 - Current".

## JPAS
Both canonical queries run verbatim with 'MN'; results in `raw/db-jpas-readings.txt` (S22) and `derived[0..1]`.
No breakdown columns selected; no weights printed.

## G1 attempts
- Attempt 1 (09:06 CT): FAIL, 1 blocker, `legislative_claim_unsourced` — tile 4 ("26 local data center
  moratoria") cited only the SRC moratorium inventory. Fix: the tile now also names Minneapolis Ordinance
  2026-016 and cites the Minneapolis legislative file (S15, VRF local_record) alongside the inventory.
- Attempt 2 (09:06 CT): PASS, 0 blockers. 2,926 body words; dropped (expected): figures_short (no
  signal_velocity), persona_take_missing, unit_economics_missing, profit_pool_missing.
- Section shares (pre-check): Energy 26.3%, Water 15.7%, Footprint 11.5%, Legislative 34.1%, Tax 4.8%.
- Recorded once via `record-g1-profile.mjs` SQL: briefing_reviews `5ccc71f1-28c9-4f95-af35-fc1581e219d6`
  (G1-AUTO, bl4-g1-profile, PASS, created 2026-12-03 15:09:37 UTC), read back.

## Albert
- Round 1: 89 (insight 21, evidence 18, structure 14, actionability 14, balance 8, clarity 9, figures 5).
  Saved `albert-r1.json`. At or above target, so no further rounds; fixes were not applied. Two of them could
  not be applied honestly anyway: explaining how the $1.1 billion customer benefit accrues and listing the
  drivers of local moratoria would need sources we did not fetch.

## Momentum calls
- Local: headwind — Minneapolis Ordinance 2026-016 (June 25, 2026) and Rosemount's moratorium study, with 26
  local moratoria enacted in 2026 per the inventory, including Elk River; Hermantown's October 30, 2026
  special use permit approval is the tailwind exception.
- State: mixed — the 2025 law (Chapter 12) assigns costs, adds a fee and water review and lengthens the
  equipment exemption to 35 years; Chapter 13 deleted the electricity exemption; 2026 moratorium and repeal
  bills (H.F. 4888, H.F. 5125) were only introduced.
- Federal: mixed (thin tier) — FERC's June 18, 2026 orders to MISO and the other grid operators (tailwind);
  Ratepayer Protection Act passed the House (yeas 417, nays 3, all eight Minnesota members yea) and failed
  Senate cloture (yeas 57, nays 43; Klobuchar yea, Smith nay).

## Renderer quirks (not fixed, as instructed)
- Energy figure labels capacity shares "share of in-state output"; the smallest segment ("Other", 5.8%) has
  no label.
- Water figure: the extremely-high row's value label ("Extremely high · 4.22") runs into the share column;
  only that row carries a share (49.1% · 620 MW) because MW by band is known only for Sherburne County.
- Footprint shows 0 under-construction/announced for years before 2026 (snapshot only); zeros are backed by
  the facilities excerpt.
- Section numbering in the render is 05 Legislative momentum / 06 Tax incentives; the momentum-call block
  follows the momentum matrix at the end of Legislative momentum, before the Tax heading (same as NC).

## Deviations and notes
- `abf_http_get` used instead of `rb_fetch_text` for all non-SEC pages (stated in evidence `_note`).
- Bill-page votes re-rendered as (yeas N, nays M); XML rendered as label/value pairs; party elements omitted
  from the officials and roll-call excerpts (no party labels in the brief).
- 2026 c 128 art 3 s 1 (in the 297A.68 history line) is an unrelated admissions exemption; the electricity
  repeal is attributed to 1Sp2025 c 13 art 3 s 4, verified in the session law.
- Facility MW come from `jw_facilities`; the Meta Rosemount, Google Pine Island, Google Hermantown and
  Farmington projects carry no MW, which the brief states.
- Signal velocity figure omitted (optional; pack velocity has no theme split).

## DB writes
- briefing_reviews: 1 row, `5ccc71f1-28c9-4f95-af35-fc1581e219d6`.
- briefings `b7cc3fd2-b749-4f9b-993b-64467ba0ab20`: planned → draft (briefing_type jurisdiction,
  jurisdiction_id US-MN). Not published.
- load.json written (html_md5 b6ae1aab0106cb48d12d43b1344e0267, spec_md5 dd4d74f0e37f4e84e810cb7a4ac15c33).

## Notion lines
- 2026-12-03 08:44 CT · Minnesota (US-MN) · jurisdiction · standard · PACK · PASS · 132 items, momentum local/state/federal 60/91/6; federal tier thin and stated as such.
- 2026-12-03 09:06 CT · Minnesota (US-MN) · jurisdiction · standard · SPEC · PASS · 2,926 words, 23 sources (17 VRF).
- 2026-12-03 09:09 CT · Minnesota (US-MN) · jurisdiction · standard · G1-AUTO · PASS · 2 attempts; attempt 1 failed legislative_claim_unsourced (moratoria tile cited only the SRC inventory); Albert 89; review 5ccc71f1-28c9-4f95-af35-fc1581e219d6.
- 2026-12-03 09:10 CT · Minnesota (US-MN) · jurisdiction · standard · RENDER · PASS · 175,991 bytes, figures jpas_profile, energy_posture, water_stress, footprint_timeline, momentum_matrix.
