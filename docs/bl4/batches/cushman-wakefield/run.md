# Cushman & Wakefield — BL4-06 one-company run (FDY-574), 2026-12-05

- **Subject:** Cushman & Wakefield · company_uid `cmp_5ec017dfca049062` · queue rank 49 · SEC CIK 1628369 (NYSE: CWK; 2026 filings carry the name "Cushman & Wakefield Ltd."; calendar fiscal year)
- **Start:** 2026-12-05 20:12 CT · **G1 PASS:** 20:27 CT · **Record + render:** 20:27 CT · **Queue updated:** 20:29 CT · **Close:** 20:31 CT
- **Result:** G1 PASS on attempt 2 (0 blockers; attempt 1's verdict was not captured, see below) · body 2,491 words · 7 figures · 24 sources (17 VRF, 7 SRC) · 80 derived entries · thesis 67 words · punchline 29 words · Take position 71 words · 3 personas · 4 forward watch items (all estimated dates)

## PACK
Evidence pack `100acb17-d965-42ea-8f2b-0fd4e15dc1a6`, status ok, window 2025-12-06 to 2026-12-06: fts 612 · raw 723 (web news 686, social 28, regulatory 4, academic 3, financial 1, permit 1) · linked 667 · own-domain 0 · primary 12 · distinct headlines 390 (389 current year). Summary in `pack.json`. No artifacts were inserted; every SEC text came from EDGAR through `artifact_body_sec_http_get`, and the C&W research and trade items were read from the pack's artifact bodies.

## Primary text (raw/)
| Id | Tier | Source | File |
|---|---|---|---|
| S1 | VRF | Q3 2026 results release, 8-K ex. 99.1 (2026-11-04) | raw/s1-q3-2026-release.txt |
| S2 | VRF | Q2 2026 results release (2026-08-05) | raw/s2-q2-2026-release.txt |
| S3 | VRF | Q1 2026 results release (2026-05-07) | raw/s3-q1-2026-release.txt |
| S4 | VRF | Q4/FY2025 results release (2026-02-19) | raw/s4-q4-2025-release.txt |
| S5 | VRF | 10-Q, quarter ended 2026-09-30 (MD&A and cash flow excerpts) | raw/s5-10q-q3-2026.txt |
| S6 | VRF | 2028 Notes redemption release (2026-10-21) | raw/s6-notes-redemption-2026-10-21.txt |
| S7 | VRF | Term loan extension and partial notes redemption release (2026-06-15) | raw/s7-term-loan-2026-06-15.txt |
| S8–S13 | VRF (research) | C&W research: 2026 Data Center Development Cost Guide, APAC investment landscape, 2026 Global Data Center Market Comparison, U.S. Development Cost Guide 2026, H1 2026 EMEA update, H1 2026 APAC update | raw/src-cw-*.txt |
| S14 | SRC | Inbusiness Phoenix, Scottsdale data center sale | raw/src-inbusinessphx-scottsdale.txt |
| S15 | SRC | DataCenterNews Asia, Vietnam AI campus assessment | raw/src-datacenternews-vietnam.txt |
| S16 | SRC | W.Media, C&W and APTelecom feasibility study | raw/src-wmedia-vietnam.txt |
| S17 | SRC | Data Center Knowledge, Q3 2026 appointments | raw/src-dck-ikeda.txt |
| S18 | SRC | CNBC, blue-collar AI job market | raw/src-cnbc-jobs.txt |
| S19 | VRF | CBRE Q3 2026 release (peer) | raw/peer-cbre-q3-2026.txt |
| S20 | VRF | JLL Q3 2026 release (peer) | raw/peer-jll-q3-2026.txt |
| S21 | VRF | Newmark Q3 2026 release (peer) | raw/peer-newmark-q3-2026.txt |
| S22 | VRF | Colliers Q3 2026 release, 6-K ex. 99.1 (peer; CIK 913353) | raw/peer-colliers-q3-2026.txt |
| S23 | VRF | ABM fiscal Q3 2026 release (peer; CIK 771497) | raw/peer-abm-q3fy26.txt |
| S24 | VRF | Faraday evidence pack, weighted signal | raw/velocity.sql, raw/velocity.json |

Builders: `raw/evidence_build.py` → evidence.json (each raw file's one-line provenance header is dropped); `raw/spec_build.py` → spec.json (CBRE/JLL pattern; auto identity entries for "$N million" where a release prints the bare table figure). `raw/precheck.mjs` ran every number in thesis, punchline, kickers, headings, captions and change_view through the validator's exported `extractNumbers` before G1: clean (only flag: the allowed agreements end date 2029-03-18).

Weighted velocity (Jan–Nov 2026): 376 distinct headlines (223 at 1.0, 133 at 0.6, 20 at 0.25), weighted 307.8 (operating 111.9, market 12.9, other 183.0); peak July 109.15, of which 90.00 was "other" (C&W research releases). C&W `/insights` pages and MarketBeat research are classed "other" before the theme regex, so research is not counted as operating news.

## Unit economics (from C&W's filed figures, as printed)
Q3 2026 vs Q3 2025: incremental Adjusted EBITDA margin 14.0% on revenue net of client-reimbursed gross contract costs ((183.7 − 159.6)/((2,807.8 − 1,119.0) − (2,605.9 − 1,088.7))), 11.9% on gross; Americas 16.7% on gross; nine-month 12.3% net. Capex 0.72% of nine-month revenue (58.5/8,106.2). Gross contract costs 39.9% of Q3 revenue (41.1% nine months). Leasing plus capital markets 30.9% of Q3 revenue. Incremental return estimates: ~8.8% after tax at the 26% adjusted rate and ~15.5% pre-tax on nine-month capex plus the $336.0 million of working capital used, labelled not a ROIC. Absorption (estimates): revenue −10% → Adjusted EBITDA $150.2 million (5.9%); leasing −20% → $162.7 million (6.1%); leasing and capital markets −25% → $147.4 million (5.7%). No accretion claim (no cost of capital in the sources). C&W market research (for example $584,000 per MW powered land, +51%) is kept separate and labelled as research, not results.

## G1
| Attempt | Time | Result | Blockers |
|---|---|---|---|
| 1 | ~20:24 CT | not captured | output was piped to `tail -5` and the verdict line was lost; counted against the 3-run budget. The precheck run before it was clean. |
| 2 | 20:27 CT | PASS | none (body 2,491, thesis 67, punchline 29, 7 figures, 4 forward watch items, 3 personas). Small wording edits between attempts (kicker phrase, deal-flow sentence, top-weight description, balance-sheet sentence, profit-pool caption). |

## Database rows written (all read back)
- `briefing_reviews` id `2b00877c-080d-435a-be2c-f77d28615c72` · briefing `9adaab83-747c-47bb-b6a9-259a065cb701` · version 1 · G1-AUTO · bl4-g1 · PASS · blockers [] · 2026-12-06 02:27:32 UTC (record-g1 SQL run once).
- `briefings` row `9adaab83-…` created by record-g1 (no prior C&W company row existed): tier standard, status planned, title "Cushman & Wakefield". No P8 issue.
- `bl4_company_queue`: status `g1_pass`, attempts 1, last_run 2026-12-06 02:29:12 UTC, note appended " | BL4-06 2026-12-05: G1 PASS, rendered; bl4_briefs load pending (orchestrator)".
- No `bl4_briefs` insert (load.json written); no briefing set to published. No other writes.

## LOGO
`bl4_logos` has no row for `cmp_5ec017dfca049062` → `spec.logo = null`, LOGO PARKED.

## Outputs
spec.json (md5 e423cd38604480112ecc863e0f6fe22f) · evidence.json · briefing.html (180,358 bytes, md5 d8f0da57111ae296fa72434552a293e9; 7 figures) · load.json · pack.json · run.md · raw/

## Findings
- C&W reports no data center revenue line. Its exposure is transactional: Q3 2026 leasing $625.9 million (+15%), with data centers named among the drivers; capital markets $241.3 million; Services $1,821.7 million (+5%). Group Adjusted EBITDA $183.7 million (+15%).
- Eight quarters of revenue and Adjusted EBITDA (Q4 2024–Q3 2026) are in the financials figure.
- Balance sheet actions in 2026: term loan extension and partial notes redemption (June), full redemption of the 2028 Notes (October).
- Peers (Q3 2026, reported growth): JLL Leasing Advisory +27%, Newmark +12.7%, CBRE Advisory +11.0%, Colliers CRE +5%; services layer: CBRE BOE +17.4%, plus ABM. Savills was dropped (no filed or released comparable figure available in reach); ABM is used instead. No source states market share and the briefing says so.
- Advisory-to-mandate test: the Vietnam Stavian Digital Park feasibility study (campus up to 300MW by 2030, SRC) is on the watch list.

## Rule / tooling problems
- Attempt 1's G1 verdict was lost to `| tail -5`; pipe validator output to a file next time.
- Pack own_domain = 0 because the company's domain is null in the pack config, though the pack holds 183 cushmanwakefield.com items.
- C&W research items are crawler summaries in the pack but are tiered VRF (issuer's own publication); labelled as research in copy.
- S5 is 10-Q excerpts joined by " [...] ", not the full filing.
- Validator: units glued to digits ("11MW", "300MW") parse as labels, so those figures are not number-checked by G1; checked by hand against S15/S16.
- Renderer: every rendered page (this one, CBRE, JLL, Blackstone) carries one "Corning" inside a JavaScript comment of the inlined figure library ("Ported from the approved Corning Optical template"), and the embedded brief-spec JSON carries `company_uid` (`cmp_…`). Neither is reader-visible and neither is in spec.json or evidence.json, but both come from `scripts/bl4/render.mjs`, a shared file I did not edit. Worth a renderer fix given the "no Corning" and "no internal codes" rules.

## Notion lines
- 2026-12-05 20:13 CT · Cushman & Wakefield · companies · standard · PACK · PASS · Pack 100acb17 ok: 390 distinct headlines, 723 raw artifacts, 667 linked, 12 primary documents; primary texts fetched from EDGAR via SQL.
- 2026-12-05 20:27 CT · Cushman & Wakefield · companies · standard · SPEC · PASS · Spec written from four quarterly releases, the Q3 10-Q, two debt releases, six C&W research items, five SRC trade items and five peer releases; 2,491 body words, 7 figures, 24 sources.
- 2026-12-05 20:27 CT · Cushman & Wakefield · companies · standard · G1-AUTO · PASS · Passed on attempt 2 with 0 blockers (attempt 1 verdict not captured); review 2b00877c recorded on a new standard briefings row.
- 2026-12-05 20:27 CT · Cushman & Wakefield · companies · standard · LOGO · PARKED · No bl4_logos row for Cushman & Wakefield; spec.logo set to null.
- 2026-12-05 20:29 CT · Cushman & Wakefield · companies · standard · RENDER · PASS · briefing.html rendered (180,358 bytes, 7 figures, md5 d8f0da57); load.json written for the orchestrator.
