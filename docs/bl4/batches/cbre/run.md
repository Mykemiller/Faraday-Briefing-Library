# CBRE Group — BL4-10 Lane A run (FDY-581), 2026-12-03

- **Subject:** CBRE Group · company_uid `cmp_dfa5d29213d57663` · queue rank 38 · SEC CIK 1138118 (10-K/10-Q/8-K; calendar fiscal year)
- **Start:** 2026-12-03 07:30 CT · **G1 PASS:** 07:54 CT · **Record + render:** 07:57 CT · **Close:** 07:59 CT (~29 minutes; a context reset mid-run meant every source was fetched a second time)
- **Result:** G1 PASS on attempt 1 (0 blockers) · Albert 90 in round 1 (1 round) · body 2,337 words · 7 figures · 14 sources (12 VRF, 2 SRC) · 60 derived entries

## PACK
Evidence pack `9a996dc0-6880-41fc-be41-ba396f2b5621`, status ok, window 2025-12-03 to 2026-12-03: fts 1,067 · raw 1,085 (web news 1,024, academic 32, regulatory 13, financial 6, permit/utility 6, SEC filing 3, social 1) · linked 1,016 · own-domain 50 · primary 12 (8-K and 10-Q index entries without URLs) · distinct headlines 480 (476 current year). Summary in `pack.json`. No artifacts were inserted; every primary text came straight from EDGAR or the issuer site.

## Primary text (raw/)
| Id | Source | File |
|---|---|---|
| S1 | Q3 2026 results release, 8-K ex. 99.1 (2026-10-22) | raw/q3-2026-release.txt |
| S2 | Q2 2026 results release (2026-07-29) | raw/q2-2026-release.txt |
| S3 | Q1 2026 results release (2026-04-23) | raw/q1-2026-release.txt |
| S4 | Q4/FY2025 results release (2026-02-12) | raw/q4-2025-release.txt |
| S5 | 10-Q, quarter ended 2026-09-30 (filed 2026-10-22): revenue-by-line table, segment transfer, Pearce, Turner & Townsend, Onnec subsequent event, REI table | raw/10q-q3-2026.txt |
| S6 | Onnec acquisition release, 8-K ex. 99.1 (2026-10-20) | raw/onnec-release.txt |
| S7 | Meta and CBRE LevelUp release, ir.cbre.com (2026-04-20), via r.jina.ai | raw/meta-levelup.txt |
| S8 | JLL Q3 2026 release, 8-K ex. 99.1 (peer; read from EDGAR only, the parallel JLL folder was not touched) | raw/peer-jll-q3.txt |
| S9 | Cushman & Wakefield Q3 2026 release | raw/peer-cwk-q3.txt |
| S10 | EMCOR Q3 2026 release | raw/peer-emcor-q3.txt |
| S11 | Jacobs fiscal Q4 2026 release | raw/peer-jacobs-q4fy26.txt |
| S12 | DatacenterDynamics, CBRE European data center research (SRC), via r.jina.ai | raw/src-dcd-milan.txt |
| S13 | Business Record, Woodward, Iowa land sale to Microsoft by a Trammell Crow entity (SRC), via r.jina.ai | raw/src-businessrecord-trammell.txt |
| S14 | Weighted velocity from the pack | raw/velocity.sql, raw/velocity.json |

Builders: `raw/evidence_build.py` → evidence.json (the one-line provenance header of each raw file is dropped, so evidence is source text only); `raw/spec_build.py` → spec.json (Micron pattern, auto identity entries for "$N million" where a release prints the bare table figure). Every number, including thesis, punchline, kickers, headings, captions and change_view, was pre-checked with the validator's exported `extractNumbers` (scratch `cbre-precheck.mjs`) before G1: clean.

Weighted velocity (Jan–Nov 2026): 468 distinct headlines (64 at 1.0, 348 at 0.6, 56 at 0.25), weighted 286.8 (operating 166.95, market 29.45, other 90.4); peak October 74.05 (Onnec + Q3 results). Tier-1 hosts: cbre.com, trammellcrow.com, turnerandtownsend.com, sec.gov; cbre.com `/insights/` and research-style titles classed "other" so CBRE's market research is not counted as operating news.

## Unit economics (all from CBRE's filed segment numbers, as printed)
BOE Q3 2026 vs Q3 2025: incremental segment operating margin 12.2% on net revenue ((349 − 289)/((6,856 − 3,641) − (5,842 − 3,118))), 5.9% on gross; pass-through = 53.1% of BOE revenue (reimbursable by clients, footnote 3). Group incremental Core EBITDA margin 27.2% net / 17.1% gross (includes land gains). Capex 0.96% of nine-month revenue (321/33,270); 2.26% with real estate development (432). Incremental return: Onnec >£50 million expected 2027 core EBITDA / £460 million = ~10.9% pre-tax (~6.6% with the £300 million earnout), labelled not an after-tax ROIC. Absorption (estimates): revenue −10% at the 17.1% increment → Core EBITDA $803.7 million; development profit to zero → $873 million (7.6%); halved → $937 million (8.1%). CBRE market research (DCD: European vacancy 10.3%, 1.34GW take-up vs 1.26GW supply, Milan 255MW) is kept in its own paragraph and labelled as research, not results.

## G1
| Attempt | Time | Result | Blockers |
|---|---|---|---|
| 1 | 07:54 CT | PASS | none (body 2,337, thesis 69, punchline 27, 7 figures, 5 forward watch items) |

## Albert
| Round | Score | Sub-scores | Notes |
|---|---|---|---|
| 1 | 90 | insight 22 · evidence 20 · structure 13 · actionability 15 · balance 10 · clarity 5 · figures 5 | Exact albert-text.mjs output sent (md5 f01c2cd7…). Fixes were stylistic or template-level (verdict length, "(derived)" labels, signal velocity and market dynamics are template requirements); none applied, so the spec is exactly as scored and recorded. `albert-r1.json` |

## Database rows written (all read back)
- `briefing_reviews` id `9b5cb927-2e0b-47e2-b030-aef2c24f4bb2` · briefing `c7734f32-b781-428c-b776-0357af9da9eb` · version 1 · G1-AUTO · bl4-g1 · PASS · blockers [] · 2026-12-03 13:57:42 UTC.
- **Known P8:** record-g1 attached the review to the only existing CBRE company briefings row, tier **`deep`** (title "CBRE", status planned, created 2026-11-06). Tier not changed. It is the only review on that row.
- `bl4_company_queue`: status `g1_pass`, attempts 1, last_run 13:57:59 UTC, note appended " | BL4-10 2026-12-03: G1 PASS".
- No `bl4_briefs` insert (load.json written); `briefings.status` untouched. No other writes.

## LOGO
`bl4_logos` has no row for `cmp_dfa5d29213d57663` → `spec.logo = null`, LOGO PARKED.

## Outputs
spec.json (md5 21563b36a382feae3a3ff21197e20ed8) · evidence.json · briefing.html (164,294 bytes, md5 a91b3096d4bfd0063da244791deb1c31) · load.json · albert-r1.json · pack.json · raw/

## Findings
- Critical infrastructure revenue (10-Q table): $744 million vs $414 million (+79.7%; CBRE says 80%), 6.5% of group revenue; growth 71% / 68% / 80% across 2026. CBRE expects nearly $7.0 billion of infrastructure services revenue in 2027 including Onnec (company estimate, excludes land sales).
- Real estate development operating profit: $179M (Q4 25) → $145M → $9M → $128M; $282 million in nine months; the land program is the volatile earnings piece and the briefing's central risk.
- From 2026-01-01 CBRE moved integrated data center project work from Project Management to BOE, so PM's slow Q3 growth (2.9%) partly reflects the transfer; prior-year figures were reclassified.
- Trammell Crow land economics (Woodward, Iowa: $30.7M purchase, $95.5M sale to Microsoft) are from a secondary publisher; neither company confirmed the role, and the briefing says so.

## Rule / tooling problems
- record-g1 P8 (deep-tier row) as above.
- Session context reset mid-run: all raw texts had to be re-fetched; no effect on data.
- ir.cbre.com news-release URL with a numeric id only returned 404 through the reader; the slugged `/press-releases/detail/264/...` URL worked. cbre.com itself is bot-challenged, so CBRE research is cited through DatacenterDynamics (SRC).
- Validator: "1.34GW" and "1.26GW" parse as the number 1 and "255MW" parses as nothing (unit glued to digits), so those research figures are effectively unchecked by G1; they were checked by hand against S12.
- Validator (unchanged): thesis, punchline, kickers and change_view are not number-checked by G1; covered by the pre-check.
- The identity-entry generator must not skip a figure just because some unrelated source prints the scaled form (Jacobs prints "$166 million" while CBRE's REI table prints bare 166); fixed in this run's builder.

## Notion lines
- 2026-12-03 07:30 CT · CBRE Group · companies · standard · PACK · PASS · Pack 9a996dc0 ok: 480 distinct headlines, 1,085 raw artifacts, 1,016 linked, 50 own-domain items; primary texts fetched from EDGAR and ir.cbre.com.
- 2026-12-03 07:54 CT · CBRE Group · companies · standard · SPEC · PASS · Spec written from four quarterly releases, the Q3 10-Q, the Onnec and LevelUp releases, four peer releases and two SRC articles; 2,337 body words, 7 figures, 14 sources.
- 2026-12-03 07:57 CT · CBRE Group · companies · standard · G1-AUTO · PASS · Passed on the first attempt with 0 blockers; Albert scored 90 in round 1; review 9b5cb927 attached to the existing deep-tier briefings row (P8).
- 2026-12-03 07:57 CT · CBRE Group · companies · standard · LOGO · PARKED · No bl4_logos row for CBRE; spec.logo set to null.
- 2026-12-03 07:57 CT · CBRE Group · companies · standard · RENDER · PASS · briefing.html rendered (164,294 bytes, 7 figures, md5 a91b3096); load.json written for the orchestrator.
