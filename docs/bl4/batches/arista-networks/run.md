# Arista Networks — BL4-06 run (FDY-574), batch 2026-12-05

- Subject: Arista Networks (company_uid cmp_f079794faabdcde0, queue rank 42, CIK 1596532, NYSE: ANET, public — checked on EDGAR)
- Start: 2026-12-05 18:55 CT · End: 2026-12-05 19:10 CT
- Angle: Arista as the independent Ethernet supplier to AI fabrics; unit economics from its own filed numbers (incremental margin, capex, working capital funded by deferred revenue, purchase commitments).
- **Result: G1 PASS (attempt 3 recorded; attempts 2 and 3 both PASS). Rendered; load.json written (no `bl4_briefs` insert, per the env brief).**

## PACK
- `bl4_build_pack('cmp_f079794faabdcde0', 12)` → pack `d0497c36-3f26-46ec-b9a4-3e67d7eb6387`, status **ok**.
- Counts: fts 567 · raw 779 (web_news 773, financial 5, sec_filing 1) · linked 633 · own-domain 2 · primary 12 · distinct headlines 526 (522 current year).
- `pack.json` not saved locally (read from the `bl4_evidence_packs` row). Weighted velocity computed in SQL (`raw/velocity.sql` → `raw/velocity.json`): January–November 2026, 510 distinct headlines (12 at 1.0, 255 at 0.6, 243 at 0.25); weighted 3.5 (Jan) → 42.9 (Nov); market commentary 57.8% of the weight, operating 35.3%.

## Sources: 17 (13 VRF, 4 SRC)
- **VRF, Arista (S1–S6):** 8-K exhibit 99.1 releases for Q3, Q2, Q1 2026 and Q4/FY2025; eleven passages of the Q3 2026 10-Q (deferred revenue and RPO, purchase commitments, geography, customer concentration, acceptance terms, gross margin, R&D, liquidity, cash flow, Broadcom reliance); the 7 Oct 2026 rack-scale press release (stored artifact copy of arista.com).
- **VRF, peers (S7–S11, S17):** Cisco Q1 FY27, HPE Q4 FY26, Broadcom Q3 FY26, Celestica Q3 2026, NVIDIA Q3 FY27 CFO commentary and results release.
- **VRF, pack (S12):** computed velocity table and counts.
- **SRC (S13–S16):** Converge Digest on the Q3 call (2026/2027 outlook, AI fabric and campus targets, prior-quarter commitments), on Dell'Oro's Q3 AI back-end Ethernet ranking, on Meta's Prometheus (Arista 7800 in the aggregation layer), and on Etherlink SU-144. Stored `public.artifacts.raw_content`, verbatim.
- SEC text fetched via `artifact_body_sec_http_get`; scripts stripped with `<script[^<]*</script>` (the brief's `(?is)<script.*?</script>|<style.*?</style>` stripped the whole Arista exhibit to its header — see findings), tags removed, entities decoded in SQL. Large MCP results overflowed to files and were split into `raw/*.txt` by `raw/extract.py` (no retyping). `raw/evidence_build.py` → evidence.json; `raw/spec_build.py` → spec.json (68 derived entries incl. auto identity entries for "$N million" against bare table figures).

## Peers (Myke's 18:48 CT rule applied)
Five other companies plus Arista, every row carries `revenue`: branded systems — Arista, Cisco (Networking product revenue), HPE (Networking, Juniper-based); silicon and white boxes — Broadcom (AI semiconductor revenue), Celestica (Hardware Platform Solutions), NVIDIA (Compute & Networking segment; networking not reported separately). Market share cited in prose only from Dell'Oro via Converge Digest (Arista third, +two percentage points). No Corning anywhere.

## G1
1. 19:07 CT · **FAIL** · `number_mismatch` ×5: 33.5% (opex growth sat outside the 10-Q passages kept) and NVIDIA's $107.6 billion / $106.0 billion (S11's table prints bare billions). Fixed with derived entries (683.3 / 512.0 − 1; identity entries from "$107.6" and "$106.0").
2. 19:07 CT · **PASS** · 0 blockers.
3. 19:08 CT · **PASS** · 0 blockers, after wording-only edits with no new numbers (removed an unsupported comparison with "most equipment makers", corrected "two of the three vendors ahead" to "both vendors ranked ahead", clarified the deferred-revenue composition and a peers note). Recorded version.
- Final stats: body 2,444 words · thesis 74 · punchline 36 · Take position 54 · personas 46/46/50 · 6 figures · 5 forward watch items. Thesis, punchline, subtitle, kickers and change-view numbers pre-checked with the validator's `extractNumbers` (all sourced or derived).
- `record-g1.mjs` SQL run once: `briefing_reviews` **98cca7e6-175d-42c8-9a1c-4557b48d0796** (briefing 89cadf17-d8b6-4b13-8b4b-7cdeb456a096, version 1, G1-AUTO, PASS, blockers []), read back; the briefings row is tier standard, status planned.

## LOGO
`bl4_logos` has 0 rows for this company → `spec.logo = null` (PARKED).

## RENDER
briefing.html 170,584 bytes, all 6 figures rendered (financials, unit_economics_bridge, where_they_play, profit_pool, peers, signal_velocity). md5 html 7f6d8d2cf6087d1a2067b86addee53db, spec a11c5702ed80b9c27ba3e2c1a4559784. load.json written.

## DB rows
- briefing_reviews 98cca7e6-175d-42c8-9a1c-4557b48d0796 (insert).
- bl4_company_queue: status g1_pass, attempts 1, last_run 2026-12-06 01:08 UTC, note appended.
- No bl4_briefs insert; briefings.status untouched (planned).

## Findings / rule and tooling notes
- **Strip regex:** on Workiva exhibits that open with two `<script>` tags, the brief's `(?is)<script.*?</script>|<style.*?</style>` removed everything after the header (Postgres sets greediness for the whole RE from the first quantifier, and the alternation interacts badly). `<script[^<]*</script>` (case-insensitive) worked on every document here.
- **Scale mismatch again (P3):** NVIDIA's CFO commentary prints segment tables in bare billions under "($ in billions)"; "$106.0 billion" needed an identity derived entry. P3 would remove this.
- **Customer names:** the 10-Q gives the two >10% customers' shares (26% and 16% of 2025 revenue) but not their names; the brief does not name them.
- **Converge Digest R&D figure:** S13 reports Q3 R&D of $408.5M (11.2% of revenue), which does not match the GAAP $486.9 million in S1 (likely non-GAAP); not used.
- **Velocity theme mix:** Arista's weighted coverage is 57.8% market commentary, unusual against equipment peers; partly the stock-aggregator volume (243 of 510 headlines at tier 0.25).

## Notion lines
- 2026-12-05 18:57 CT · Arista Networks · companies · standard · PACK · PASS · Pack d0497c36 status ok: 779 raw artifacts, 633 linked, 12 primary documents, 526 distinct headlines.
- 2026-12-05 19:06 CT · Arista Networks · companies · standard · SPEC · PASS · Spec written from 17 sources (13 VRF, 4 SRC): four Arista releases, the Q3 10-Q, a rack-scale release, six peer filings, the pack and four trade articles; 6 figures, 68 derived entries.
- 2026-12-05 19:08 CT · Arista Networks · companies · standard · G1-AUTO · PASS · Passed on attempt 3 (attempt 1 failed on 5 number mismatches, attempts 2 and 3 clean); 2,444 body words; review 98cca7e6 on briefing 89cadf17 v1.
- 2026-12-05 19:08 CT · Arista Networks · companies · standard · LOGO · PARKED · No bl4_logos row for Arista Networks, so the cover renders without a logo.
- 2026-12-05 19:08 CT · Arista Networks · companies · standard · RENDER · PASS · briefing.html rendered (170,584 bytes, 6 figures); load.json written with md5s for the orchestrator.
