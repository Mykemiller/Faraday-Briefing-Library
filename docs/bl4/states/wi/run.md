# Wisconsin (US-WI) · BL4-10 Lane B run notes

- Ticket: FDY-581 (BL4-10), Lane B, state briefing.
- Briefing: `cbe301c6-e6a5-42bc-9f55-d9514cd234bf`, version 1, tier standard, as_of 2026-12-03.
- Start: 2026-12-03 22:10 CT (04:10 UTC on 12-04). Close: 2026-12-03 22:38 CT. The session spanned a context
  reset; sources were re-fetched after it so every raw file reflects a fetch made in this session.
- Result: G1-AUTO PASS on attempt 1 (0 blockers). Albert scored 98 in round 1 (target 85); no further rounds.
- Body: 2,152 words by the validator count. 5 figures. 26 sources, 20 VRF and 6 SRC.
- Section shares (whitespace count of thesis + section paragraphs + change-view texts, 1,901 words): energy
  31.0%, water 14.6%, footprint 11.6%, legislative 26.1%, tax 6.0%.
- Status: the briefings row was `planned` and is now `draft`. Nothing is published.

## Pack
`pack.json` holds 138 items (98 usable sources). Momentum items: local 82, state 49, federal 4. PACK · PASS (not thin).

## Fetch log (primary text, all fetched 2026-12-03)
Each excerpt is in `raw/<name>.txt` with a header giving source, URL and fetch method. `evidence.json` excerpts
are the raw file bodies (headers stripped, whitespace collapsed).

| Ref | Source | Method |
|---|---|---|
| S1 | WEC Energy Group 10-Q, Q3 2026 (load forecasts, VLC/Bespoke tariffs, Oracle collateral, generation plan, Point Beach) | `artifact_body_sec_http_get` |
| S2 | Alliant Energy 10-Q, Q3 2026 (WPL large load tariff) | `artifact_body_sec_http_get` |
| S3 | PSC case pages: 4780-CW-105, 137-CE-229, 5-CE-162 + Highlighted Cases | r.jina.ai via `abf_http_get` (direct psc.wi.gov: SSL error) |
| S4 | EIA-860 generator inventory, WI | Faraday database aggregate (state pack) |
| S5 | MISO queue, WI entries | Faraday database aggregate (state pack) |
| S6 | 2025 Assembly Bill 840 history + LRB analysis | `abf_http_get` |
| S7 | 2025 Senate Bill 1061 history | `abf_http_get` |
| S8 | 2025 Senate Bill 729 history | `abf_http_get` |
| S9 | 2025 Assembly Bill 245 history | `abf_http_get` |
| S10 | 2025 Senate Bill 969 history | `abf_http_get` |
| S11 | 2025 Assembly Bill 140 history + 2025 Wisconsin Act 16 | `abf_http_get` |
| S12 | Wis. Stat. 238.40 | `abf_http_get` |
| S13 | Wis. Stat. 77.54 (70) | `abf_http_get` |
| S14 | Wis. Stat. 281.346 (4) | `abf_http_get` |
| S15 | Milwaukee file 251924, La Crosse file 26-0749 | Legistar web API via `abf_http_get` |
| S16 | Aqueduct 4.0 county overlay, SDWIS, USGS with dc_facilities | Faraday database query |
| S17 | NOAA drought.gov, WI state page | r.jina.ai via `abf_http_get` |
| S18 | Facility capacity (`jw_facilities`, `dc_facilities` counts) | Faraday database query |
| S19 | Moratorium Nation inventory, WI rows (CC-BY-4.0) | Faraday database |
| S20 | JPAS tier readings and state medians | read-only SQL on `v_jw_brief_tier_readings` + `jurisdictions`; no `jpas_breakdown` / `jpas_quality_breakdown` selected |
| S21 | senate.gov senators_cfm.xml (Baldwin, Johnson) | `abf_http_get` |
| S22 | clerk.house.gov MemberData.xml (WI01 Steil) | `abf_http_get` |
| S23 | nga.org, Governor Evers | `abf_http_get` |
| S24 | Federal Register, EO 14318 | Federal Register JSON API via `abf_http_get` |
| S25 | Federal Register, Proclamation 11014 | Federal Register JSON API via `abf_http_get` |
| S26 | Wis. Stat. 13.02 (session calendar, for watch items) | `abf_http_get` |

Not used: the pack's PSC denial of a We Energies data-center rate request, the Oracle suit against the PSC, the
Wisconsin Rapids permit denial and the Microsoft noise suit (news.google redirects or blocked publishers; the
validator treats those URLs as unusable). PSC orders in the large-load tariff docket were not reachable as
documents, so the tariff is cited through the WEC and Alliant 10-Qs (utility_filing, VRF). Legistar: Milwaukee
and La Crosse answered; history endpoints answered earlier in the session and gave SSL errors on later
retries; the ordinance text endpoints never answered, so durations come only from the SRC inventory and are
worded as what it records. Madison is not configured in Legistar; Dane/Sheboygan/Waukesha/Oshkosh/Green Bay
gave SSL errors.

## Officials (all HTTP 200, fetched 2026-12-03)
- S23 nga.org: Governor Tony Evers ("January 3, 2023 - Current").
- S21 senate.gov: Tammy Baldwin and Ron Johnson.
- S22 clerk.house.gov: WI01 Bryan Steil. The file names no municipalities, so the text does not tie any campus
  to his district. Flag for review: Mount Pleasant (Microsoft) is commonly placed in WI01, but no fetched source
  maps it; Port Washington (Vantage/Oracle) may sit in another district.
- No official is named in the prose.

## G1 attempts
1. PASS, 0 blockers (dropped-for-profile codes only: figures_short (signal_velocity), persona_take_missing,
   unit_economics_missing, profit_pool_missing). Accuracy edits before Albert (thesis "distribution facilities";
   unsupported moratorium-scope sentence removed; footprint growth sentence narrowed to the transmission and
   water dockets; JPAS figure title corrected, since INC 96.15 is below the 100 median; persona "18 counties have
   adopted pauses") and one after Albert ("the company" → "WEC Energy Group") were each re-validated PASS.

G1 is recorded as `briefing_reviews` id `166b321d-5844-460d-870f-e1c29d880edf` (G1-AUTO, PASS, version 1,
reviewer bl4-g1-profile, created 2026-12-04 04:37:02 UTC). Read back. The spec was not changed after recording.

## Albert
- Round 1: **98** (`albert-r1.json`; insight 24, evidence 20, structure 15, actionability 15, balance 10,
  clarity 9, figures 5), on the exact `albert-text.mjs` output. Score of record.
- Applied: fix 1 (ambiguous "the company" in section 01 → "WEC Energy Group"; a clarity fix that also removes a
  possible misreading that Vantage plans the gas build). Not applied: fix 2 (tile already says "in 2026") and
  fix 3 (bolding; the renderer controls emphasis).

## Momentum call
- Local: **headwind**. S15 (Milwaukee 251924 passed 2026-10-13, signed 2026-10-14; La Crosse 26-0749 adopted
  2026-08-13), S19 (41 instruments, 18 county).
- State: **mixed**. S1 (VLC/Bespoke tariffs: very large customers pay their own costs), S6/S7 (AB 840 passed the
  Assembly, SB 1061 moratorium failed; all failed 2026-03-23 under SJR 1), S11/S13 (Act 16 TIF exception and the
  77.54 (70) exemption stand).
- Federal: **mixed**. S24 (EO 14318), S25 (Proclamation 11014). The pack's federal tier is thin (4 items); the text
  says so.

## Watch (firm-dated, after as_of)
- 2027-01-04 legislature convenes and 2027-01-12 regular session begins (Wis. Stat. 13.02, S26); 2028-01-01
  Act 16 deadline for Port Washington TID 5 (S11). Estimated: WPL tariff decision (1H 2027, S2), Port Washington
  water main completion (S3), Point Beach contract expiry (S1).

## Render
- `wi.html`: 162,902 bytes on disk (renderer reported 162,846). Figures: jpas_profile, energy_posture,
  water_stress, footprint_timeline, momentum_matrix.
- Screenshots in `screenshots/` (cover plus 5 figures), each viewed. Cover shows "WI / WISCONSIN".
- Renderer quirks, noted and not fixed (renderer out of scope): Figure 2's sub-heading reads "share of in-state
  output" though rows are capacity shares (caption states the basis), and its metric rows show no peer tick;
  Figure 3's "Share of state data center MW" column is empty (site counts are in `note`); Figure 4 shows an empty
  "Cancelled" legend entry (S18: "Facilities with a cancelled status: 0 rows").

## Coverage gaps and judgment calls
- Queue covers only MISO; non-ISO utility queues are not in the data (text and caption say so).
- Port Washington, Mount Pleasant and Beaver Dam carry no MW in the tracker; the text says the footprint is
  understated and keeps utility load forecasts (S1) separate from IT load.
- Moratorium durations rest on the SRC inventory and are worded as what it records; the matrix uses only the two
  Legistar records.
- S3 is dated 2026-11-23 (the PSC page's published time); S6–S10 are dated to their last action, 2026-03-23.
- The Federal Register raw files carry the same text the NJ lane fetched for the same two documents.
- DB rows written: one `briefing_reviews` row (above); `briefings` row `cbe301c6…` status planned → draft (guarded
  `status in ('planned','draft')`, returned `jurisdiction / US-WI / standard / draft / 1`). No `bl4_briefs` insert
  (orchestrator loads from `load.json`). No DDL, no deletes. No Notion calls.

## Notion lines
- 2026-12-03 22:10 CT · Wisconsin (US-WI) · jurisdiction · standard · PACK · PASS · 138 items, momentum local/state/federal 82/49/4.
- 2026-12-03 22:34 CT · Wisconsin (US-WI) · jurisdiction · standard · SPEC · PASS · 2,152 words, 5 figures, 26 sources (20 VRF).
- 2026-12-03 22:35 CT · Wisconsin (US-WI) · jurisdiction · standard · ALBERT · PASS · round 1 score 98 (target 85); 1 round.
- 2026-12-03 22:37 CT · Wisconsin (US-WI) · jurisdiction · standard · G1-AUTO · PASS · 1 attempt, 0 blockers; review 166b321d-5844-460d-870f-e1c29d880edf.
- 2026-12-03 22:37 CT · Wisconsin (US-WI) · jurisdiction · standard · RENDER · PASS · wi.html 162,902 bytes, 5 figures, 6 screenshots; briefings row set to draft.
