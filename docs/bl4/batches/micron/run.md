# Micron Technology — BL4-10 Lane A run (FDY-581), 2026-12-03

- **Subject:** Micron Technology · queue rank 35 · SEC CIK 723125 (10-K/10-Q/8-K; fiscal year ended 3 September 2026)
- **Start:** 2026-12-03 05:02 CT (pack built 11:02:51 UTC) · **G1 PASS:** 05:22 CT · **Render:** 05:25 CT · **Close:** 05:26 CT (~24 minutes)
- **Result:** G1 PASS on attempt 1 (0 blockers) · Albert 97 in round 1 (1 round) · body 2,639 words · 7 figures · 12 sources (11 VRF, 1 SRC)

## PACK
Evidence pack `87947fe8-9a93-4dd9-bb21-a3877a6dd887`, status ok, window 2025-12-03 to 2026-12-03: fts 161 · raw 973 (web news 965, SEC filing 6, social 2) · linked 897 · own-domain 0 · primary 12 · distinct headlines 542 (538 current year).
The pack carried no prepared remarks, so the fourth- and third-quarter fiscal 2026 prepared-remarks PDFs (investors.micron.com, s25.q4cdn.com) were ingested into `public.artifacts` server-side through the r.jina.ai reader (crawler `bl4-issuer-release-ingest_v1.0`, auto_id `MANUAL-FDY-581`, source_type `financial`): artifacts `b78d526d-8e81-4a8a-8716-475d93e2cb66` (Q4, 25,761 chars) and `49da8120-43ed-4193-8ce3-322b5c510611` (Q3).

## Primary text (raw/)
| Id | Source | File |
|---|---|---|
| S1 | Q4 FY26 results release, 8-K ex. 99.1 (2026-09-30) | raw/q4-fy26-release.txt |
| S2 | Q4 FY26 prepared remarks (2026-09-30) | raw/q4-fy26-prepared-remarks.txt |
| S3 | FY26 Form 10-K (filed 2026-10-09), business/properties/MD&A/liquidity excerpts | raw/10k-fy26.txt |
| S4 | Q3 FY26 results release (2026-06-24) | raw/q3-fy26-release.txt |
| S5 | Q2 FY26 results release (2026-03-18) | raw/q2-fy26-release.txt |
| S6 | Q3 FY26 prepared remarks, excerpts (2026-06-24) | raw/q3-fy26-prepared-remarks.txt |
| S7 | Sandisk FQ1 2027 release (reused from batches/samsung S7) | raw/peer-sandisk-q1fy27.txt |
| S8 | Western Digital FQ1 2027 release, 8-K ex. 99.1 (2026-10-22) | raw/peer-wdc-q1fy27.txt |
| S9 | Samsung Q3 2026 release (reused from topics/chips-density) | raw/peer-samsung-q3-2026.txt |
| S10 | NVIDIA Q3 FY27 release (reused from batches/samsung S11) | raw/peer-nvidia-q3fy27.txt |
| S11 | Weighted velocity from the pack | raw/velocity.sql, raw/velocity.json |
| S12 | TechTimes HBM4 allocation report (SRC; stored artifact raw_content) | raw/src-techtimes-hbm4.txt |

Builders: `raw/evidence_build.py` → evidence.json; `raw/spec_build.py` → spec.json (HPE pattern, auto identity entries for bare table millions). Every number was pre-checked with the validator's exported `extractNumbers` (scratch `micron-precheck.mjs`) before G1 — clean.

## Unit economics (all from Micron's filed business-unit numbers)
Cloud Memory incremental operating margin 84.9% ((31,225 − 6,129)/(43,085 − 13,524), 10-K); Core Data Center 90.1%; company GAAP 93.5%; Q4 Cloud Memory ~86.8% (estimate, rounded printed margins). Net capex/revenue 20.5% (36.9% FY25); gross 23.1%. Incremental after-tax return on added equity plus debt ~101.6% (estimate, flagged as inflated by retained profit; no cost-of-capital claim). Deposits $12.75B = 46.6% of net capex. Absorption: Cloud Memory −10% / −20% at the 84.9% increment, and reversion to the FY25 45% margin.

## G1
| Attempt | Time | Result | Blockers |
|---|---|---|---|
| 1 | 05:22 CT | PASS | none |

(A second local validation at 05:23 CT after two wording fixes — "largest competitor" → "a leading competitor", and a Singapore watch trigger reworded to what S6 says — also PASS; that is the recorded spec.)

## Albert
| Round | Score | Sub-scores | Notes |
|---|---|---|---|
| 1 | 97 | insight 24 · evidence 20 · structure 14 · actionability 15 · balance 10 · clarity 9 · figures 5 | Fixes were optional (sentence length, unit-economics placement is a template artefact); none applied, target met. `albert-r1.json` |

## Database rows written
- `briefing_reviews` id `0c967cf0-f4d0-4d86-bc7d-09085024f8da` · briefing `e648ea4d-f6a2-439b-b40e-eaad7d0078ae` · version 1 · G1-AUTO · bl4-g1 · PASS · blockers [] (read back 2026-12-03 11:25:35 UTC).
- **Known P8:** record-g1 attached the review to the existing briefings row of **tier `profile`** (created 2026-11-09, status planned, title "Micron Technology"); no standard-tier row exists. Tier not changed.
- `bl4_company_queue` cmp row: status `g1_pass`, attempts 1, note appended " | BL4-10 2026-12-03: G1 PASS".
- No `bl4_briefs` insert (load.json written); `briefings.status` untouched.

## LOGO
`bl4_logos` has no row for this company → `spec.logo = null`, LOGO PARKED.

## Findings
- Micron discloses no HBM market share. The only share figures found are analyst estimates relayed by TechTimes (SK Hynix ~60–70%, Samsung ~25–30%, Micron the remainder); used once, labelled as an estimate, tier SRC.
- Business-unit operating income in dollars is disclosed only annually (10-K); quarterly BU operating income is estimated from revenue × printed rounded margins and labelled (est.).
- Samsung discloses only quarter-on-quarter DS growth in its Q3 release, so it is in the profit pool (KRW) but not the peers growth table.

## Rule / tooling problems
- Supabase connector returned "Service Unavailable: this session could not be loaded" twice in a row on one query (~05:14 CT); recovered after a 20 s pause, no data effect.
- Seagate's 8-K folder index listed no exhibit 99.1; Western Digital used as the hard-drive peer instead.
- record-g1 P8 (profile-tier row) as above.

## Notion lines
- 2026-12-03 05:02 CT · Micron Technology · companies · standard · PACK · PASS · Evidence pack 87947fe8 built: 973 raw artifacts, 542 distinct headlines, 12 primary documents; Q3 and Q4 prepared remarks ingested server-side.
- 2026-12-03 05:22 CT · Micron Technology · companies · standard · SPEC · PASS · Spec written from the FY26 10-K, three quarterly 8-K releases, two prepared-remarks PDFs and four peer releases; 2,639 body words, 7 figures, 12 sources.
- 2026-12-03 05:22 CT · Micron Technology · companies · standard · G1-AUTO · PASS · Passed on the first attempt with 0 blockers; Albert scored 97 in round 1; review 0c967cf0 attached to the existing profile-tier briefings row (P8).
- 2026-12-03 05:22 CT · Micron Technology · companies · standard · LOGO · PARKED · No bl4_logos row for the company; spec.logo set to null.
- 2026-12-03 05:25 CT · Micron Technology · companies · standard · RENDER · PASS · briefing.html rendered (165,954 bytes, md5 2bb9677c), load.json written for the orchestrator.
