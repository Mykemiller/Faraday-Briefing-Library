# JLL (Jones Lang LaSalle) — BL4-10 Lane A run (FDY-581), 2026-12-03

- **Subject:** JLL · queue rank 37 · SEC CIK 1037976 (10-K/10-Q/8-K; calendar fiscal year)
- **Start:** 2026-12-03 07:31 CT (pack built ~07:33 CT) · **G1 PASS:** 07:46 CT · **Albert:** 07:49 CT · **Render:** 07:50 CT · **Close:** 07:52 CT (~21 minutes after the pack was in hand; ~21 minutes elapsed overall)
- **Result:** G1 PASS on attempt 1 (0 blockers) · Albert 97 in round 1 (1 round) · body 2,344 words · 7 figures · 15 sources (13 VRF, 2 SRC)

## PACK
Evidence pack `6d5240cc-f260-46ba-80ee-9e28c474fddb`, status ok, window 2025-12-03 to 2026-12-03: fts 1,034 · raw 1,039 (web news 909, academic 106, regulatory 13, financial 7, permit/utility 2, SEC filing 1, social 1) · linked 936 · own-domain 62 · primary 12 · distinct headlines 523 (520 current year).

## Primary text (raw/)
| Id | Source | File |
|---|---|---|
| S1 | Q3 2026 results release, 8-K ex. 99.1 (2026-10-28) | raw/s1-q3-2026-release.txt |
| S2 | Q2 2026 results release (2026-07-30) | raw/s2-q2-2026-release.txt |
| S3 | Q1 2026 results release (2026-04-30), incl. the segment change | raw/s3-q1-2026-release.txt |
| S4 | Q4 and FY2025 results release (2026-02-18) | raw/s4-q4-2025-release.txt |
| S5 | Accelerate 2030 investor briefing release, 8-K ex. 99.2 (2026-03-12) | raw/s5-investor-briefing-2026-03-12.txt |
| S6 | Board additions release, 8-K ex. 99.1 (2026-11-04) | raw/s6-board-2026-11-04.txt |
| S7 | JLL Research, North America Data Center Report midyear 2026 (jll.com newsroom, 2026-08-11) | raw/s7-jll-research-na-midyear-2026.txt |
| S8 | VIPA Digital acquisition release (jll.com, 2026-10-29) | raw/s8-vipa-acquisition-2026-10-29.txt |
| S9 | JLL Research, 2026 Global Data Center Outlook (jll.com, 2026-01-05) | raw/s9-jll-research-global-outlook-2026.txt |
| S10 | CBRE Q3 2026 release, 8-K ex. 99.1 (first 30,000 chars) | raw/peer-cbre-q3-2026.txt |
| S11 | Cushman & Wakefield Q3 2026 release (first 30,000 chars) | raw/peer-cwk-q3-2026.txt |
| S12 | Newmark Q3 2026 release (first 30,000 chars) | raw/peer-nmrk-q3-2026.txt |
| S13 | Weighted velocity from the pack | raw/velocity.sql, raw/velocity.json |
| S14 | CoStar, Mapletree portfolio mandate (SRC; stored artifact raw_content, headline only) | raw/src-costar-mapletree.txt |
| S15 | Bisnow, Matt Landek to L5 Mission Critical (SRC; stored artifact raw_content, headline only) | raw/src-bisnow-landek.txt |

SEC documents via `artifact_body_sec_http_get` with the SQL regex strip. jll.com pages render in the browser (rb_fetch_text returned only titles), so S7–S9 came through the r.jina.ai reader via `abf_http_get`. Builders: `raw/jll-evidence-build.py` → evidence.json; `raw/jll-spec-build.py` → spec.json (auto identity entries for bare table millions, 82 derived entries). Every number, including thesis, punchline, kickers, captions and change-view, was pre-checked with the validator's `extractNumbers` (`raw/jll-precheck.mjs`) before G1 — two fixes (a 2.6% that was 2.557%, written 2.56%; "$7.7 million" where S9 prints "$7.7 to $10.7 million"), then clean.

## Research vs results
JLL Research figures (S7, S9: absorption, vacancy, construction cost, debt needs) are labelled as market statistics everywhere they appear (tile 4, section 04 last paragraph, section 07 opening sentence, personas). JLL's own results come only from S1–S4.

## Unit economics (all from JLL's filed segment tables)
Leasing Advisory incremental operating margin 32.1% in Q3 ((189.5 − 125.4)/(941.8 − 741.9)) and 28.4% over nine months; Capital Markets Services 42.2% (nine months); Real Estate Management Services 2.56% on gross revenue, ~10.0% operating margin on fee revenue after gross contract costs; company 14.1%. Net capital additions/revenue 0.83% (FY2025) and 0.82% (9M 2026). Incremental after-tax operating return on the rise in equity plus net debt, FY2025 vs FY2024, ~80.9% (estimate, flagged as flattered by a people-based balance sheet; no cost-of-capital claim). Customer funding = gross contract costs reimbursed by clients, $13,614.1 million (66.1% of 9M revenue). Absorption: Leasing Advisory −10% / −20% at the 28.4% increment, and reversion to the 9M 2025 margin of 15.9%. Advisory segments = 76.7% of Q3 segment operating income on 23.1% of revenue. Software and Technology Solutions is handled as a FY2025 standalone segment (loss of $42.9 million on $232.3 million revenue) folded into REMS from 1 January 2026.

## G1
| Attempt | Time | Result | Blockers |
|---|---|---|---|
| 1 | 07:46 CT | PASS | none |

(A second local validation at 07:47 CT after four wording fixes — capex purpose limited to this year's spending, Facilities Management note, "any data centre project work", dropped an unquantified "many citing JLL research" — also PASS; that is the recorded spec.)

## Albert
| Round | Score | Sub-scores | Notes |
|---|---|---|---|
| 1 | 97 | insight 23 · evidence 20 · structure 15 · actionability 15 · balance 10 · clarity 9 · figures 5 | Three fixes, all template/rendering artefacts (TIER header line, scenario units, explaining "derived" on first use); none applied, target met. `albert-r1.json` |

## Database rows written
- `briefing_reviews` id `2e88a2c3-4091-43c2-9180-6380a0577ad1` · briefing `85d719a8-2786-42a7-b9ea-678ca959e032` · version 1 · G1-AUTO · bl4-g1 · PASS · blockers [] (read back 2026-12-03 13:50:36 UTC).
- **Known P8:** record-g1 attached the review to the existing briefings row of **tier `deep`** (created 2026-11-06, status planned, title "JLL"); no standard-tier row exists. Tier not changed.
- `bl4_company_queue` row: status `g1_pass`, attempts 1, last_run 2026-12-03 13:50:50 UTC, note appended " | BL4-10 2026-12-03: G1 PASS".
- No `bl4_briefs` insert (load.json written); `briefings.status` untouched.

## LOGO
`bl4_logos` has no row for this company → `spec.logo = null`, LOGO PARKED.

## Findings
- JLL discloses no data center revenue line. The data center link is argued from JLL's own segment commentary (Leasing Advisory growth "most notably in the industrial, office and data center asset classes" in Q2 and Q3), the VIPA Digital and SKAE acquisitions, and press reports (Mapletree mandate, Landek departure), and the briefing says so plainly.
- Real Estate Management Services is ~85% pass-through in Q3 (gross contract costs $4,683.0 million of $5,497.4 million), so its gross margin understates its fee economics; both views are shown.
- Peers: CBRE reports critical infrastructure services (up 80%, data center services) — the only disclosed data-center-specific services line in the set.
- Velocity: tier-1.0 items fell after mid-year while tier-0.6 trade coverage grew from 11 to 102 headlines a month; many trade headlines cite JLL research rather than JLL itself. They were kept (stated in S13 text) but not quantified in the body.

## Rule / tooling problems
- jll.com newsroom/insight pages are client-rendered: `rb_fetch_text` returns titles only; the r.jina.ai route via `abf_http_get` works.
- record-g1 P8 (deep-tier row) as above.
- Inline MCP query results under ~50 KB cannot be saved to disk directly; padded queries were used to force persistence before parsing.

## Notion lines
- 2026-12-03 07:33 CT · JLL · companies · standard · PACK · PASS · Evidence pack 6d5240cc built: 1,039 raw artifacts, 523 distinct headlines, 12 primary documents, 62 own-domain items.
- 2026-12-03 07:46 CT · JLL · companies · standard · SPEC · PASS · Spec written from four quarterly 8-K releases, two other JLL 8-K releases, three jll.com research and news pages and three peer releases; 2,344 body words, 7 figures, 15 sources.
- 2026-12-03 07:46 CT · JLL · companies · standard · G1-AUTO · PASS · Passed on the first attempt with 0 blockers; Albert scored 97 in round 1; review 2e88a2c3 attached to the existing deep-tier briefings row (P8).
- 2026-12-03 07:50 CT · JLL · companies · standard · LOGO · PARKED · No bl4_logos row for the company; spec.logo set to null.
- 2026-12-03 07:50 CT · JLL · companies · standard · RENDER · PASS · briefing.html rendered (167,797 bytes, md5 ffe81e94), load.json written for the orchestrator.
