# Tesla — BL4-06 batch run (FDY-574, 2026-12-05)

- Subject: Tesla (company_uid cmp_bc250e0d83c37b09, queue rank 46, CIK 1318605, Nasdaq: TSLA)
- Start: 2026-12-05 19:16 CT · End: 2026-12-05 19:31 CT
- Angle: Tesla's relevance to AI infrastructure — Energy Generation & Storage (Megapack for data centers and grids), its own AI training compute and capex, from its own filed segment numbers.

## PACK
- `bl4_build_pack('cmp_bc250e0d83c37b09', 12)` → pack `f5a47c03-bd1b-4d97-bd6c-aa53f863f7ba`, status **ok** (not thin).
- Counts: fts 1,003 · raw 1,020 (1,019 web news, 1 regulatory) · linked 490 · own-domain 0 · primary documents 12 · distinct headlines 806 (802 current year).
- Weighted velocity (raw/velocity.sql → raw/velocity.json): Jan–Nov 2026, 779 distinct headlines (3 at tier 1.0, 665 at 0.6, 111 at 0.25); weighted 12.25 (Jan) → 64.90 (Jun) → 65.90 (Nov).

## Sources
- 17 sources: **10 VRF** (Tesla Q3/Q2/Q1 2026 update decks, 8-K ex99.1; Tesla Q3 2026 10-Q; Fluence FY2026 8-K ex99.1; GE Vernova, Eaton, Vertiv, Bloom Energy Q3 releases; the Faraday evidence pack) and **7 SRC** (artifact raw_content: Data Center Dynamics ×2, Energy-Storage.news ×2, ESS News ×2, Canary Media).
- Tesla's quarterly update deck exhibit is HTML with text (not a PDF-only exhibit), so financial tables were taken verbatim from it; 10-Q passages (segment note, energy deferred revenue and performance obligations, related-party SpaceX Megapack sales, capex guidance, credit agreements, cash flow) fetched via `artifact_body_sec_http_get`, HTML stripped by SQL regex, entities decoded (raw/*.txt). Large MCP results were recovered verbatim from the session transcript (no retyping).
- Peer texts for GE Vernova, Eaton, Vertiv and Bloom reused verbatim from docs/bl4/batches/eaton and bloom-energy evidence (same URLs). Fluence fetched fresh from EDGAR.
- Evidence: raw/evidence_build.py → evidence.json (S1–S17 + `_note`). Spec: raw/spec_build.py → spec.json (69 derived entries). raw/numcheck.py = a local pre-check of the number rules (a Python port, not the validator).

## G1
- Attempt 1: **PASS**, 0 blockers (body 2,663 words, 7 figures, thesis 73, punchline 30, 5 forward watch items).
- Accuracy edits after attempt 1 (no number changes): removed an unsourced "largest listed pure-play" description of Fluence; tightened the capex attribution to the 10-Q wording; softened two inferences (Megapack "supply loosening", "bought accelerators"); described the signal's summer dip.
- Attempt 2: **PASS**, 0 blockers (body 2,660 words, thesis 79). This is the version recorded and rendered. 2 of 3 allowed validate runs used.
- `record-g1.mjs` SQL run once: `briefing_reviews` **c0712cd9-54c2-47f9-a043-5608d5dd7308** (briefing b0e924fa-100b-45cf-a8b8-31eb33dfbb51, version 1, G1-AUTO, PASS, blockers []), read back.

## LOGO
- `bl4_logos` has no row for Tesla → `spec.logo = null` (PARKED).

## RENDER
- briefing.html 176,185 bytes, all 7 figures rendered (agreements_timeline, financials, unit_economics_bridge, where_they_play, profit_pool, peers, signal_velocity). md5 html d741b5d4755f4d4f931be5b49e73b167, spec ef4a0561330427ca06b2622a7f370b4c. load.json written.

## DB rows
- briefing_reviews c0712cd9-54c2-47f9-a043-5608d5dd7308 (insert).
- bl4_company_queue: status g1_pass, attempts 1, last_run 2026-12-06 01:31 UTC, note appended.
- No bl4_briefs insert (orchestrator loads from load.json). briefings.status untouched (planned).

## Findings / rule and tooling notes
- **Tier mismatch (P8):** record-g1 attached the review to the existing briefings row b0e924fa…, whose `tier` is **profile**, while the spec and review note say standard.
- Energy segment economics: revenue -16% in Q3 while deployments rose to 13.7 GWh; segment revenue per GWh derived 210.3 vs 273.2 (). SpaceX (related party) Megapack revenue $626 million in nine months at a derived 23.6% gross margin vs 30.2% for the segment — a useful filed signal of data center demand.
- Company-level unit economics are negative by construction this year: incremental operating margin -10.2% and incremental ROIC ~-27.4% (estimate). G1 compares magnitudes only (P5), so negative derived values were entered with positive formulas and the sign stated in the label/formula text.
- 1% derived tolerance bit once in pre-check: Fluence growth 3.148% displayed as 3.1 fails (1.5% off); used 3.15 (P6 would fix).
- Peers: 5 peers + Tesla's own row (Fluence passive; Bloom, Vertiv, Eaton Electrical Americas, GE Vernova active/system), revenue in every row; no market-share claims (no source states one). BYD, Sungrow and LG Energy Solution were not used — no filed or released comparable figures in reach (non-SEC, no artifacts with results text).
- The rendered HTML's inlined figure library carries a code comment naming the Corning Optical template (renderer-wide, not page text); Corning appears nowhere in the spec or visible page.

## Notion lines
2026-12-05 19:18 CT · Tesla · companies · standard · PACK · PASS · Pack f5a47c03 status ok: 1,020 raw artifacts, 490 linked, 12 primary documents, 806 distinct headlines.
2026-12-05 19:29 CT · Tesla · companies · standard · SPEC · PASS · Spec written from 10 VRF and 7 SRC sources: 7 figures, 2,660 body words, 69 derived entries.
2026-12-05 19:30 CT · Tesla · companies · standard · G1-AUTO · PASS · G1 passed on attempt 2 of 3 with 0 blockers (attempt 1 also passed; accuracy-only edits); briefing_reviews c0712cd9 recorded against briefing b0e924fa v1.
2026-12-05 19:30 CT · Tesla · companies · standard · LOGO · PARKED · No bl4_logos row for Tesla; logo left null.
2026-12-05 19:31 CT · Tesla · companies · standard · RENDER · PASS · briefing.html rendered (176,185 bytes, 7 figures); load.json written with md5s for the orchestrator.
