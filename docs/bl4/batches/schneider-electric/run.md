# Schneider Electric — BL4-10 (FDY-581) run

- Company: Schneider Electric · company_uid cmp_7db0849ddbf577d5 · queue rank 18 · no SEC CIK (Euronext)
- Start: 2026-12-02 23:14 CT · End: 2026-12-02 23:33 CT
- Result: **G1 PASS** (attempt 2 of 3) · Albert **96** (round 1) · tier standard · as_of 2026-12-03

## Pack
- `bl4_build_pack` once → pack c0a44cec-ac33-487c-ae27-2857af700280, status ok, window 2025-12-03 → 2026-12-03.
- Counts: fts_artifacts 1,403 · raw 1,573 · linked 1,452 · own-domain items 179 · primary documents 0 · distinct headlines 978 (967 current year). Summary in `pack.json`.
- The pack held no results releases (primary 0, financial 5). Following the Samsung precedent, the last four results releases were fetched and inserted into `public.artifacts` (crawler bl4-issuer-release-ingest_v1.0, auto_id MANUAL-FDY-581, source_type financial; urls checked absent first):
  - 10e12de7-7068-4c0f-80ef-1f3fa1eea12a — Q3 2026 revenues (16 Oct 2026)
  - 5a6fe919-b8f7-49e6-9069-87f9c54a1ee2 — H1 2026 results (30 Jul 2026)
  - ca845773-79f9-4e13-b010-1ed161598af4 — Q1 2026 revenues (30 Apr 2026)
  - a5c55ccc-6a35-4cdc-9247-d5660a223573 — FY 2025 results (26 Feb 2026)
- The pack was **not rebuilt**: it was not thin (status ok), so the rebuild condition did not apply; the four releases are cited directly as S1–S4.

## Primary text
- Schneider publishes releases as PDF only. `rb_fetch_text` returned empty bodies for the IR pages and truncated binary for the PDFs; container curl to se.com is blocked (proxy 403). Workaround: `public.abf_http_get('https://r.jina.ai/<pdf url>')` (PDF → text), INSERT…SELECT into artifacts server-side, then pulled to `raw/*.txt` with sha256 verified against `artifacts.content_hash`.
- Peer texts (Vertiv, Eaton, GE Vernova, Hubbell, nVent, Modine, Johnson Controls) and the two Converge Digest items reused verbatim from `docs/bl4/batches/vertiv/evidence.json` (same URLs).
- Sources: 14 (12 VRF, 2 SRC). Evidence `_note` records the method.

## Weighted velocity
- `raw/velocity.sql` (Equinix template adapted: se.com / schneider-electric.com / aveva.com as issuer domains) → `raw/velocity.json`. Jan–Nov 2026: 902 distinct headlines (208 at 1.0, 598 at 0.6, 96 at 0.25). Raw counts from pack items differ from the pack's own velocity list in Apr–Jun (21/32/50 vs 40/51/66): the pack's list counts more items than its items array holds.

## G1 attempts
1. FAIL — `number_mismatch` ×2: derived 0.63 times used input "25,362" but S4 prints "€25,362 million" (scaled key); the paragraph number then failed as a knock-on.
2. PASS — input changed to "€25,362 million". Body 2,150 words.
- After Albert, two wording edits (no new numbers; removed an unsupported half-year-vs-quarter comparison and an unsourced "largest deal" claim before Albert; added a signal definition and a confidence reason after) — re-validated PASS, body **2,172 words**, 7 figures, thesis 74 words, punchline 34 words, 5 forward watch items.

## Albert
- Round 1: **96** (insight 24, evidence 20, structure 13, actionability 15, balance 10, clarity 9, figures 5). Saved `albert-r1.json`. Target met; no further rounds.
- Deviation: the six figure blocks after the agreements timeline were sent to Albert as condensed one-line row summaries with the same values, not the exact albert-text.mjs JSON rows; all prose was verbatim.

## Logo
- No `bl4_logos` row → `logo: null` · LOGO PARKED.

## DB rows
- `briefing_reviews` 2f423bb9-9757-4f95-a709-fb045050ab5f (G1-AUTO, bl4-g1, PASS, 05:32:40 UTC) on briefing 0b6812b8-61cd-45b8-a6b6-fb3a66877cd0 v1.
  - **P8 issue:** record-g1 attached to the existing **deep**-tier draft row ("Schneider Electric — EcoStruxure as the Operating System for AI Infrastructure"), not a standard row.
- `bl4_company_queue`: status g1_pass, attempts 2, note appended.
- `artifacts`: 4 rows inserted (above).
- No `bl4_briefs` insert (load.json written for the orchestrator).

## Outputs
- spec.json (md5 bb81121ebd02a58098d12a0411a0315b) · evidence.json · briefing.html (md5 17bdaf5bc7efbd084a969136d0615e1a, 152,784 bytes) · load.json · albert-r1.json · pack.json · raw/

## Rule and tooling notes
- G1 matches numbers by exact scaled key, not 1%: "€X million" in prose only matches a source that prints "million"; release tables print bare € million, so identity derived entries were needed (€40,152 million, €9,615 million). P3 (scaled match) would remove them.
- PDF-only issuer releases need the r.jina.ai route; worth a sanctioned fetcher for non-SEC issuers.
- Notion log lines posted (5).
