# GE Vernova — BL4-06 batch run (FDY-574), 2026-12-05

- **Subject:** GE Vernova Inc. · company_uid `cmp_2139839d8a759c4d` · queue rank 45 · SEC CIK 1996810 (NYSE: GEV; 10-K/10-Q/8-K, calendar fiscal year)
- **Start:** 2026-12-05 19:16 CT · **G1 PASS:** 19:28 CT · **Render:** 19:28 CT · **Close:** 19:31 CT
- **Result:** G1 PASS on attempt 2 of 3 (attempt 1: 14 number_mismatch) · body 2,620 words · 7 figures · 21 sources (13 VRF, 8 SRC) · 61 derived entries
- **Angle:** GE Vernova as supplier of gas turbines, grid equipment and power to data-center-driven load growth: orders, backlog, slot reservations, pricing, customer down payments.

## PACK
`bl4_build_pack('cmp_2139839d8a759c4d', 12)` → pack `7a54448a-8b2c-49ce-9976-0712a3af2ea5`, status **ok**, window 2025-12-06 to 2026-12-06:
fts 1,059 · raw 1,073 (web news 1,069, regulatory 2, SEC filing 1, social 1) · linked 795 · own-domain 18 · primary 12 · distinct headlines 619 (605 current year). Summary in `pack.json`.
Weighted velocity (`raw/velocity.sql` → `raw/velocity.json`), January–November 2026: 596 distinct headlines (41 at tier 1.0, 411 at 0.6, 144 at 0.25); weighted 323.6 (operating 192.6, market 101.8, other 29.2); 8.05 in January, peak 60.5 in August. No namesake filter was needed.

## Primary text (raw/)
| Id | Source | File |
|---|---|---|
| S1 | Q3 2026 results release, 8-K ex. 99 (2026-10-28) | raw/s1-q3-2026-release.txt |
| S2 | Q3 2026 Form 10-Q (2026-10-28): income statement, balance sheet, cash flows, note 9 (contract assets/liabilities, RPO), Prolec GE/Trench Group, RPO summary, Power and Electrification segment tables, liquidity | raw/s2-q3-2026-10q.txt (full strip: raw/full-10q3.txt) |
| S3 | Q2 2026 results release (2026-07-22) | raw/s3-q2-2026-release.txt |
| S4 | Q1 2026 results release (2026-04-22) | raw/s4-q1-2026-release.txt |
| S5 | Q4/FY2025 results release (2026-01-28) | raw/s5-q4-2025-release.txt |
| S6 | Chevron Q2 2026 results release, 8-K ex. 99.1 (counterparty: Microsoft 2.67 GW PPA) | raw/s6-chevron-q2-2026-release.txt |
| S7–S12 | Siemens Q4 FY26, Schneider Q3 revenues, Eaton Q3, Caterpillar Q3, Cummins Q3, Bloom Energy Q3 — copied verbatim from the siemens, schneider-electric, eaton and bloom-energy batch evidence (same URLs) | evidence.json |
| S13 | Weighted velocity from the pack | raw/velocity.sql, raw/velocity.json |
| S14–S21 | CNBC, JPT, DCD, Power Engineering, Gas Turbine World, Silicon Report, Transformer Magazine, Chevron newsroom (stored summary) — `artifacts.raw_content`, verbatim, all SRC | raw/src-*.txt |

SEC text fetched with `public.artifact_body_sec_http_get` (no container internet), HTML stripped by SQL regex, entities decoded in Python (`raw/extract.py`). Releases trimmed at the forward-looking-statements caution. Builders: `raw/evidence_build.py` → evidence.json; `raw/spec_build.py` → spec.json (Eaton pattern, auto identity entries for bare table millions).
The Chevron newsroom URL is the counterparty's own page, but the stored text is a crawler summary, so it is tiered SRC; the VRF counterparty fact (2.67 GW, 20-year PPA with Microsoft) comes from Chevron's 8-K (S6). The GE Vernova 7HA link to that plant rests on SRC only and is labelled "trade reports say".

## Unit economics (from GE Vernova's filed numbers)
Power incremental segment EBITDA margin Q3 53.7% ((1,297 − 651)/(6,067 − 4,863)) against a 13.4% base; 9M 49.0%. Electrification organic incremental 47.7%; company adjusted EBITDA incremental 42.3%. Capex/revenue 9M 4.3% (2.24% a year earlier), FY2025 3.35%; $6B 2025–2028 commitment ≈ 2.7% of the 2028 revenue outlook (estimate). Customer funding: contract liabilities inflow $19,511M = 13.6× capex; Power equipment/service agreement liabilities +$16,623M. Incremental after-tax operating return on capex plus net cash paid for businesses ~47.2% (estimate); on net capital it is not computable (negative). No cost-of-capital claim. Absorption: trailing four-quarter revenue −10% / −20% at the 42.3% decremental, and flat revenue at the 2025 adjusted EBITDA margin of 8.4%.

## Peers (6, per the 2026-12-05 peer rule; revenue in every row)
Passive = grid and electrical equipment: Schneider Energy Management, Siemens Smart Infrastructure, Eaton Electrical Americas. Active/system = power generation: Caterpillar Power & Energy, Cummins Power Systems, Bloom Energy. GE Vernova's own segments are referenced in the caption and prose, not charted. Siemens Energy, Mitsubishi Heavy, Hitachi Energy and ABB are named in prose but not charted: no filed or released comparable figures in the DB or SEC (non-SEC issuers; artifacts hold headlines only). No market-share figures were stated because no source gives them.

## G1
| Attempt | Time | Result | Blockers |
|---|---|---|---|
| 1 | 19:27 CT | FAIL | number_mismatch ×14: two percentages rounded beyond 1% (2.2% for 2.235%, 3.4% for 3.354%); "$1.5 billion" with a formula in millions; the 10-Q excerpt lacked the income statement and MD&A earnings table (operating income 1,394/366, tax 493, pre-tax 1,782), so the ROIC and tax-rate derivations and their prose uses failed |
| 2 | 19:28 CT | PASS | none |

Fixes: displayed 2.24% and 3.35%; formula "6 / 4" for $1.5 billion; added the 10-Q income statement to S2 (verbatim). No evidence weakened, no number invented. `record-g1.mjs` SQL run once (attempt 2).

## Database rows written
- `briefing_reviews` id `e3566ff6-d24b-44ac-a4ad-62e715d3e529` · briefing `a877d876-6e69-4373-8ed3-bbcac54e254c` · version 1 · G1-AUTO · bl4-g1 · PASS · blockers [] (read back 2026-12-06 01:28:17 UTC).
- **Known P8:** record-g1 attached the review to the existing briefings row of **tier `deep`** (created 2026-11-06, status planned, title "GE Vernova"); no standard-tier row exists. Tier and status not changed.
- `bl4_company_queue`: status `g1_pass`, attempts 1, last_run 2026-12-06 01:28:34 UTC, note appended "BL4-06 2026-12-05: G1 PASS, rendered; bl4_briefs load pending (orchestrator)". (attempts counts this run; G1 itself took 2 validator runs.)
- No `bl4_briefs` insert (load.json written for the orchestrator); `briefings.status` untouched.

## LOGO
`bl4_logos` has no row for this company → `spec.logo = null`, LOGO PARKED.

## Render / load
`briefing.html` 179,420 bytes, md5 8317f11a57ed83f062a33ea546e0bde7; `spec.json` md5 1a1c17e641a72766f9c2a7ea5ca18d4f; all 7 figures placed (agreements_timeline, financials, unit_economics_bridge, where_they_play, profit_pool, peers, signal_velocity). `load.json` written.

## Findings
- The core point: Power's added revenue earns ~4× its old margin, and GE Vernova itself credits pricing first; customers prepaid 13.6× capex in nine months. The risk is price normalization as output rises from 20 GW (Q3 2026) to 24 GW (2028) and 30 GW (2030).
- New gas signings slowed: 24 → 21 → 20 → 11 GW per quarter (Q4 2025–Q3 2026), while conversions rose 6 → 10 → 13 GW; reservations fell 63 → 58 GW in Q3.
- GE Vernova discloses data center orders only for Electrification ($2.4B in Q1; over $5B by June); the ~20% data center share of the gas order book is SRC (CNBC) and is labelled as such.
- Net income is distorted by the $3,992M Prolec GE remeasurement gain (Q1 2026) and a $2.9B tax benefit (Q4 2025), so the financials figure uses adjusted EBITDA (non-GAAP, labelled).

## Rule / tool observations
- Display rounding: 2.2% for 2.235% fails the 1% relative tolerance (P6 would accept it).
- A derived value in billions must use a formula in billions ("6 / 4"), not millions — the comparison strips the suffix rather than scaling (relates to P3).
- `cmp_` appears only in `company_uid` (not in body), as expected.

## Notion lines
- 2026-12-05 19:17 CT · GE Vernova · companies · standard · PACK · PASS · Evidence pack 7a54448a built (1,073 raw artifacts, 619 distinct headlines, 12 primary); 596 January–November headlines weighted to 323.6.
- 2026-12-05 19:27 CT · GE Vernova · companies · standard · SPEC · PASS · Spec written from GE Vernova's four latest results releases, Q3 10-Q, Chevron's 8-K and six peer releases; 7 figures, 2,620 body words, 21 sources (13 VRF, 8 SRC).
- 2026-12-05 19:28 CT · GE Vernova · companies · standard · G1-AUTO · PASS · G1 PASS on attempt 2 (attempt 1: 14 number_mismatch); review recorded on the existing deep-tier briefings row (P8).
- 2026-12-05 19:28 CT · GE Vernova · companies · standard · LOGO · PARKED · No bl4_logos row for the company; spec.logo set to null.
- 2026-12-05 19:28 CT · GE Vernova · companies · standard · RENDER · PASS · briefing.html rendered (179,420 bytes, md5 8317f11a), load.json written for the orchestrator.
