# NTT (NTT, Inc.) — BL4-10 Lane A run

- company_uid `cmp_ccb3669c87b2d028` · queue rank 28 · tier standard · as_of 2026-12-03 · started 2026-12-03 04:16 CT
- Not an SEC registrant: evidence is NTT investor-relations results (group.ntt/en/ir, yen as printed) and an NTT DATA release.

## Steps
1. PACK: `bl4_build_pack` → ceffa9fe (thin: 999 distinct, 0 primary, 0 own-domain). Ingested 6 NTT IR documents into
   `public.artifacts` (crawler `bl4-issuer-release-ingest_v1.0`, auto_id `MANUAL-FDY-581`; ids 2095ccb5, 0a6ba11d,
   12fecfe6, ab5b92de, 214597c3, d6bdc557) and rebuilt → **c612ed36-d8c9-41fb-9a73-5884dcfef41a**, still `thin`
   (1,005 distinct). **Structural:** the thin rule needs primary_documents or own_domain_items; NTT files no
   8-K/10-Q/10-K and `companies.domain` is NULL, so own_domain_items is always 0. Proceeded (NTT publishes full
   financials); `companies` not edited. See raw/pack.json.
2. Fetch: `rb_fetch_text` returned empty bodies for group.ntt; used `public.abf_http_get` through the r.jina.ai reader
   (PDF/XLSX → text). Every excerpt verified verbatim (whitespace-collapsed) by SQL `position()`; two mismatches fixed.
3. SPEC: raw/evidence_build.py + raw/spec_build.py → evidence.json (15 sources: 13 VRF, 2 SRC) and spec.json
   (2,560 body words, 7 figures). Peers S7–S12 reused verbatim from docs/bl4/batches/equinix/evidence.json.
4. G1 local: attempt 1 FAIL (5 derived rounding values outside the 1% tolerance, 2 missing identity entries);
   attempt 2 PASS.
5. Albert r1: **94** (insight 23, evidence 19, structure 14, actionability 15, balance 10, clarity 8, figures 5) →
   albert-r1.json. Input = albert-text.mjs output with figure rows condensed to one line per figure (same values).
   No further rounds needed.
6. record-g1 executed once → briefing_reviews **f89e9a9d-a749-4f8a-922f-154f217e32ab** on a newly created
   `briefings` row **21b9226f-6292-427a-939b-acf92fb345b0** (status planned, tier standard; no prior row, so no P8).
7. LOGO: no `bl4_logos` row → spec.logo null (PARKED).
8. RENDER: briefing.html (7 figures); load.json with md5s. Queue → `g1_pass`, attempts 2.

## Findings
- Data center unit economics come from NTT's own supplementary workbook (Sheet 10, internal management figures,
  unaudited). The year-ago Q2 includes the NTT DC REIT sale (¥129,451 million gain), so increments are measured
  H1 FY2026 vs H2 FY2025: incremental operating margin 2.17%, capex/revenue 84.9%, debt 12.3x annualized EBITDA.
- FY2026 data center EBITDA forecast (¥226.0 billion) implies ¥146.6 billion in H2 vs ¥79.4 billion in H1;
  assets held for sale rose to ¥127,001 million (class not stated — any link to a sale is flagged as inference).
- Anthropic Osaka (¥1 trillion) is SRC-only (W.Media citing Nikkei Asia), treated as pipeline.

## Notion lines
2026-12-03 04:24 CT · NTT · companies · standard · PACK · PASS · Six NTT IR results documents ingested and the pack rebuilt as c612ed36 (1,005 distinct headlines); still marked thin because NTT has no SEC filings and no domain on record.
2026-12-03 04:35 CT · NTT · companies · standard · SPEC · PASS · Spec written from 15 sources (13 VRF), 2,560 body words, 7 figures, unit economics from NTT's own data center segment figures.
2026-12-03 04:38 CT · NTT · companies · standard · G1-AUTO · PASS · Passed on attempt 2 after rounding and identity fixes; Albert 94 in round 1; briefing_reviews f89e9a9d on new briefing 21b9226f.
2026-12-03 04:38 CT · NTT · companies · standard · LOGO · PARKED · No bl4_logos row for the company; spec.logo null.
2026-12-03 04:39 CT · NTT · companies · standard · RENDER · PASS · briefing.html rendered (7 figures) and load.json written with md5s.
