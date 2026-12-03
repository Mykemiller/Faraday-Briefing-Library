# Eaton — BL4-10 Lane A run (FDY-581), 2026-12-03

- **Subject:** Eaton Corporation plc · queue rank 36 · SEC CIK 1551182 (10-K/10-Q/8-K; calendar fiscal year)
- **Start:** ~2026-12-03 07:29 CT (pack built 13:31:24 UTC) · **G1 PASS:** 07:55 CT · **Render:** 07:56 CT · **Close:** 07:57 CT (~30 minutes)
- **Result:** G1 PASS on attempt 2 (attempt 1: 7 number_mismatch) · Albert 96 in round 1 (1 round) · body 2,632 words · 7 figures · 16 sources (14 VRF, 2 SRC)

## PACK
Evidence pack `9f03dab5-c56a-4d7e-a983-55a171fb1fa7`, status ok, window 2025-12-03 to 2026-12-03: fts 1,080 · raw 1,097 (web news 1,014, social 53, academic 21, financial 6, SEC filing 3) · linked 946 · own-domain 12 · primary 12 · distinct headlines 559 (559 current year). Summary in `pack.json`.
"Eaton" collides with many namesakes (Eaton Fire, Eaton County, Eaton Vance, Eaton Rapids, Eaton Canyon …); `raw/velocity.sql` excludes them by title regex (12 headlines removed), leaving 507 distinct headlines January–November 2026.

## Primary text (raw/)
| Id | Source | File |
|---|---|---|
| S1 | Q3 2026 results release, 8-K ex. 99 (2026-11-03) | raw/s1-q3-2026-release.txt |
| S2 | Q3 2026 Form 10-Q (2026-11-03): segment metrics, margin bridges, revenue disaggregation, deferred revenue, capex by segment, acquisitions, segment descriptions | raw/s2-q3-2026-10q.txt |
| S3 | Q2 2026 results release (2026-07-31) | raw/s3-q2-2026-release.txt |
| S4 | Q1 2026 results release (2026-05-05) | raw/s4-q1-2026-release.txt |
| S5 | Q4 2025 results release (filed 2026-02-03) | raw/s5-q4-2025-release.txt |
| S6 | 2025 Form 10-K (filed 2026-02-26) | raw/s6-10k-2025.txt |
| S7, S9–S13, S16 | Schneider Q3 revenues, Hubbell, GE Vernova, Vertiv, Modine, Johnson Controls, Converge Digest 800 VDC — copied verbatim from batches/schneider-electric/evidence.json (same URLs) | evidence.json |
| S8 | Siemens Q4 FY26 earnings release — copied verbatim from batches/siemens/evidence.json | evidence.json |
| S14 | Weighted velocity from the pack | raw/velocity.sql, raw/velocity.json |
| S15 | Utility Dive, Eaton CEO on AC-to-DC (SRC; site returned 403, stored artifact text used) | raw/src-utilitydive-ac-dc.txt |

All SEC text fetched with `artifact_body_sec_http_get` and stripped by SQL regex. Builders: `raw/eaton-evidence-build.py` → evidence.json; `raw/eaton-build-spec.py` → spec.json (micron pattern, auto identity entries for bare table millions).

## Unit economics (all from Eaton's filed segment numbers)
Electrical Americas incremental operating margin Q3 27.4% ((1,243 − 1,034)/(4,172 − 3,410)) against a 30.3% base; 9M 16.7%. Electrical Global Q3 24.5%, 9M 22.2%; both segments 9M 19.6%. Capex/sales 9M 2.9% (2.6%); EG 3.6%, EA 2.3%; 2026 plan ~$1.15B = +25.1% on 2025's $919M. Customer funding: deferred revenue +$274M = 38% of capex, but unbilled receivables +$399M. Incremental after-tax segment return ~13.8% (estimate, flagged as flattering). Boyd Thermal ~4.8% annualized pre-tax on its $9.55B price (estimate). No cost-of-capital claim. Absorption: EA trailing-four-quarter sales −10% / −20% at the margin leverage implied by the 10-Q bridge (300 bp on 22% growth), and flat sales at Q1's 25.6% margin.

## G1
| Attempt | Time | Result | Blockers |
|---|---|---|---|
| 1 | 07:53 CT | FAIL | number_mismatch ×7: derived inputs 1,158 / 759 written bare (S2 prints them as "$ 1,158 million"); 30.3% cited to S1 only (it is in S2); €9,615 / €7,239 million peer revenue without identity entries |
| 2 | 07:55 CT | PASS | none |

Attempt 1 was the in-process `validateSpec` run inside the pre-check script (scratch `eaton-precheck.mjs`); the pre-check also hand-checked thesis, punchline, kickers, headings, change_view, captions and scenario names against all sources and derived values (clean). A further wording pass (two change_view sentences, one kicker, two figure cells) re-validated PASS; `validate-spec.mjs` CLI PASS on the recorded spec.

## Albert
| Round | Score | Sub-scores | Notes |
|---|---|---|---|
| 1 | 96 | insight 23 · evidence 20 · structure 14 · actionability 15 · balance 10 · clarity 9 · figures 5 | Target met; fixes not applied (one asked for a WACC figure no source gives). `albert-r1.json` |

## Database rows written
- `briefing_reviews` id `10033f72-7266-46dd-a76e-913bfd173fbb` · briefing `4eb849c7-06e4-4c53-82c8-f618babda120` · version 1 · G1-AUTO · bl4-g1 · PASS · blockers [] (read back 2026-12-03 13:56:26 UTC).
- **Known P8:** record-g1 attached the review to the existing briefings row of **tier `deep`** (created 2026-11-06, status planned, title "Eaton"); no standard-tier row exists. Tier not changed.
- `bl4_company_queue`: status `g1_pass`, attempts 2, note appended " | BL4-10 2026-12-03: G1 PASS".
- No `bl4_briefs` insert (load.json written); `briefings.status` untouched.

## LOGO
`bl4_logos` has no row for this company → `spec.logo = null`, LOGO PARKED.

## Render / load
`briefing.html` 180,872 bytes, md5 83649005f017f0393211f4838d596bfb; `spec.json` md5 d110578f9657cf5080464f050145f1a9; all 7 figures placed. `load.json` written for the orchestrator.

## Findings
- Eaton does not disclose data center orders, sales or profit; every data center statement rests on its end-market commentary. Content per MW is left unsized.
- Electrical Americas earns less on its added sales than on its base (inflation and growth costs absorb volume leverage per the 10-Q bridge) — the core analytical point.
- The Q2 release dated the Mobility/Dana RMT close to Q1 2027; the Q3 10-Q/release says "first four months of 2027" — the later wording is used.
- The Q4 2025 release text is dated February 26 in its dateline but was filed 2026-02-03; the filing date is used.

## Notion lines
- 2026-12-03 07:31 CT · Eaton · companies · standard · PACK · PASS · Evidence pack 9f03dab5 built (1,097 raw artifacts, 559 distinct headlines, 12 primary); 507 headlines kept after removing Eaton namesakes.
- 2026-12-03 07:55 CT · Eaton · companies · standard · SPEC · PASS · Spec written from Eaton's Q1–Q3 2026 releases, Q3 10-Q and 2025 10-K plus eight peer releases; 7 figures, 2,632 body words.
- 2026-12-03 07:56 CT · Eaton · companies · standard · G1-AUTO · PASS · G1 PASS on attempt 2 (attempt 1: 7 number_mismatch) and Albert 96 in round 1; review recorded on the existing deep-tier briefings row (P8).
- 2026-12-03 07:56 CT · Eaton · companies · standard · LOGO · PARKED · No bl4_logos row for the company; spec.logo set to null.
- 2026-12-03 07:57 CT · Eaton · companies · standard · RENDER · PASS · briefing.html rendered (180,872 bytes, md5 83649005), load.json written for the orchestrator.
