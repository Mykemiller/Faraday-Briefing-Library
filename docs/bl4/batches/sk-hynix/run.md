# SK hynix: BL4-10 Lane A run (FDY-581), 2026-12-03

- **Subject:** SK hynix · queue rank 39 · company_uid `cmp_d9a49958cd1d5ddf` · SEC CIK 2120882. A foreign private issuer since its July 2026 Nasdaq ADS listing: it files a 424B4, 6-Ks and the 20-F, and its quarterly 6-Ks carry no exhibit 99.1 earnings release.
- **Angle:** SK hynix as the leading HBM supplier to AI accelerators, plus server DRAM and eSSD (Solidigm), its fab build-out (M15X, Yongin, P&T7, M17, Indiana) and its long-term agreements. Unit economics come from SK hynix's own consolidated K-IFRS figures, in KRW as printed. Micron is used only as a peer.
- **Timeline:** pack built 07:53 CT (13:53 UTC) · G1 PASS 08:13 CT · Albert 08:16 CT · record-g1 08:16 CT · render 08:16 CT · close 08:18 CT.
- **Result:** G1 PASS on attempt 1 with 0 blockers. Albert scored 95 in round 1, so no further rounds ran. Body is 2,996 words (thesis 89, punchline 36, position 47), with 7 figures and 14 sources (13 VRF, 1 SRC).

## PACK
Evidence pack `a7853096-e692-487e-ac34-05dc021eab1f` (summary in `raw/pack.json`). Status `ok`, window 2025-12-03 to 2026-12-03.
- Counts: fts 1,053 · raw 1,093 (web news 1,090, financial 1, regulatory 1, SEC filing 1) · linked 855 · own-domain 49 · primary 0 · distinct headlines 625 (619 in the current year).

The pack held no primary documents, so five documents were ingested server-side into `public.artifacts`, each with INSERT…SELECT (crawler `bl4-issuer-release-ingest_v1.0`, auto_id `MANUAL-FDY-581`, source_type `financial`):
- `17c8690d…` Q3 release
- `380f56fd…` Q2 release
- `a3de6041…` Q1 release (all three from news.skhynix.com/en via the r.jina.ai reader through `abf_http_get`; `rb_fetch_text` returned empty bodies)
- `a620aad5…` 6-K quarterly business report, Jan–Sep 2026
- `da2fc56f…` 424B4 prospectus (both from sec.gov via `artifact_body_sec_http_get`)

A guessed Q4 2025 newsroom URL returned "Page not found". The Q4 2025 figures are quoted in the Q1 2026 release instead.

## Primary text (raw/)
| Id | Source | File |
|---|---|---|
| S1 | SK hynix 3Q26 results release (2026-10-28) | raw/q3-2026-release.txt |
| S2 | 6-K quarterly business report, Jan–Sep 2026 (2026-11-16) | raw/6k-quarterly-report-q3-2026.txt |
| S3 | 424B4 ADS prospectus (2026-07-10) | raw/424b4-prospectus.txt |
| S4 | 2Q26 results release (2026-07-29) | raw/q2-2026-release.txt |
| S5 | 1Q26 results release (2026-04-23) | raw/q1-2026-release.txt |
| S6 | 6-K, SPC2/Kioxia share acquisition (2026-11-20) | raw/6k-kioxia-spc2-2026-11-20.txt |
| S7 | 6-K, Ohio DRAM fab clarification (2026-12-01) | raw/6k-ohio-clarification-2026-12-01.txt |
| S8–S12 | Micron Q4 FY26, Samsung Q3, Sandisk, Western Digital, NVIDIA releases (reused verbatim from batches/micron/raw) | raw/peer-*.txt |
| S13 | Weighted velocity from the pack | raw/velocity.sql, raw/velocity.json |
| S14 | TechTimes HBM4 allocation report (SRC) | raw/src-techtimes-hbm4.txt |

How the evidence was checked and built:
- **Verbatim check:** all 105 excerpt chunks were compared against the stored or fetched source text by md5 in SQL. All 105 matched.
- **Builders:** `raw/evidence_build.py` produces evidence.json and `raw/spec_build.py` produces spec.json.
- **Pre-check:** every number was pre-checked with the validator's `extractNumbers`, using scratch `skhynix-precheck.mjs`. It covered thesis, punchline, kickers, change_view, captions, formulas and scenarios. It flagged three issues before G1, all fixed:
  - a "20%" not present in S2
  - two Sandisk/WDC "$… million" figures, which now have identity derived entries from "$8,780" / "$2,046"
- **KRW figures:** every rounded KRW-trillion figure taken from the 6-K's bare million-won tables has a derived entry from the printed figure.

## Unit economics (all from SK hynix's filed consolidated numbers, KRW)
- **Incremental operating margin:** 89.1% over nine months, ((181,486,709 − 28,036,745)/(236,510,516 − 64,320,022)). On the third quarter alone it was 89.8% year over year and 90.1% quarter on quarter.
- **Operating margin:** 76.7% in the first nine months of 2026, against 43.6% a year earlier.
- **Capex to sales (PP&E acquisitions / revenue):** 13.1% in the first nine months of 2026, against 24.3% in 2025. Capex was 21.3% of operating cash flow.
- **Incremental after-tax return:** about 64.1% on the added equity plus borrowings (estimate). It is understated because the denominator is swollen by the ADS raise and retained cash.
- **Customer funding:** none disclosed; the LTA terms are trade secrets. Government grants were KRW 13,331 million.
- **Unrecognised capex commitments:** KRW 42.7 trillion, 6.4 times the 2025 year-end figure.
- **Absorption scenarios:** third-quarter revenue −10% and −20% at the 89.8% incremental margin, and reversion to the 43.6% margin of the first nine months of 2025.

## G1
| Attempt | Time | Result | Blockers |
|---|---|---|---|
| 1 | 08:13 CT (14:13 UTC) | PASS | none |

## Albert
| Round | Score | Sub-scores | Notes |
|---|---|---|---|
| 1 | 95 | insight 23 · evidence 19 · structure 15 · actionability 15 · balance 10 · clarity 9 · figures 4 | Input: "BRIEFING TYPE: company" plus the exact `albert-text.mjs` output (md5 `76aaff11…`). Fixes asked for things the evidence does not hold (HBM moat detail, Q3 HBM share, a better source than TechTimes) or that are renderer matters (charts). None were applied; the target was met. `albert-r1.json` |

## Database rows written
- **`briefing_reviews`** id `2e2a2f2a-32ec-4a36-902c-30fa336e04a2` · briefing `fc7ebab6-cd90-4ffa-aba7-c22d447de6b3` · version 1 · G1-AUTO · bl4-g1 · PASS · blockers [] (read back 14:16:13 UTC).
- **Known P8:** record-g1 attached the review to the existing briefings row of **tier `profile`** (status planned, title "SK hynix"). No standard-tier row exists. Tier was not changed.
- **`bl4_company_queue`:** status `g1_pass`, attempts 1, last_run 14:16:26 UTC, note appended " | BL4-10 2026-12-03: G1 PASS".
- **`public.artifacts`:** the 5 ingest rows listed above.
- **Not written:** no `bl4_briefs` insert (load.json was written instead), and `briefings.status` was left untouched.

## LOGO
`bl4_logos` has no row for this company, so `spec.logo = null` and the logo is PARKED.

## Findings
- **HBM share:** SK hynix's own HBM share figure (56.4%, IDC) is for the first quarter of 2026, from the prospectus. The November 6-K gives only DRAM and NAND shares. DRAM fell to 25.6% in the three months to June 2026, from 34.8% for 2025. The Vera Rubin allocation (~60–70%) is an analyst estimate from TechTimes, labelled as such and tiered SRC.
- **Net income:** this line is distorted by finance income: Q2 net profit exceeded revenue, and Q3 finance income was a loss of KRW 20.4 trillion. The financials figure therefore plots operating profit and says so.
- **LTAs:** 14 customers, more than 50% of 2027 to 2028 capacity, price ranges undisclosed (trade secrets). This is the key unknowable, and the briefing states it.
- **Pending Kioxia stake:** the SPC2 acquisition of about 14.1% is scheduled for 4 December 2026, the day after as_of. It appears in watch only.

## Rule / tooling problems
- `rb_fetch_text` returned empty bodies for news.skhynix.com. The r.jina.ai reader via `abf_http_get` worked.
- record-g1 P8 (profile-tier row), as above.

## Notion lines
- 2026-12-03 07:53 CT · SK hynix · companies · standard · PACK · PASS · Evidence pack a7853096 built: 1,093 raw artifacts, 625 distinct headlines, 0 primary documents; Q1–Q3 2026 results releases, the Q3 quarterly-report 6-K and the 424B4 ingested server-side.
- 2026-12-03 08:13 CT · SK hynix · companies · standard · SPEC · PASS · Spec written from the 6-K quarterly report, 424B4, two further 6-Ks and three newsroom results releases, plus five peer releases; 2,996 body words, 7 figures, 14 sources.
- 2026-12-03 08:13 CT · SK hynix · companies · standard · G1-AUTO · PASS · Passed on the first attempt with 0 blockers; Albert scored 95 in round 1; review 2e2a2f2a attached to the existing profile-tier briefings row (P8).
- 2026-12-03 08:13 CT · SK hynix · companies · standard · LOGO · PARKED · No bl4_logos row for the company; spec.logo set to null.
- 2026-12-03 08:16 CT · SK hynix · companies · standard · RENDER · PASS · briefing.html rendered (172,402 bytes, md5 175ab4bc), load.json written for the orchestrator.
