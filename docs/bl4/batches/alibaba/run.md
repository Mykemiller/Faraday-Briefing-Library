# Alibaba Group — BL4-10 Lane A run (FDY-581)

- Subject: Alibaba Group · company_uid `cmp_ffccc52b393d6a9b` · SEC CIK 1577552 · queue rank 41 · Standard tier · as_of 2026-12-04
- Start 2026-12-03 22:55 CT · end 2026-12-03 23:22 CT (UTC date 2026-12-04, hence as_of)

## Pack
- First build `d484f8e2-…`: **thin** (primary 0, own-domain 0). Alibaba files 6-K/20-F, which the pack's primary count (8-K/10-Q/10-K only) never counts.
- Ingested 5 issuer documents into `public.artifacts` (crawler `bl4-issuer-release-ingest_v1.0`, auto_id `MANUAL-FDY-581`, source_type `financial`, content_hash = sha256(raw_content), each URL checked absent first):
  `e81aa2d1-3dc5-4be2-af3f-4723ce608b71` (Sep Q 2026 6-K ex99.1), `9f4d278e-e94c-4e17-8ba4-7537c5f48763` (Jun Q 2026), `1de57624-c1a7-4fb3-8353-5840c89755b2` (Mar Q 2026 + FY26), `f8915b24-45f6-475b-a1a5-3f369db9d94f` (Sep Q 2025), `6455ae61-a77e-44c3-8582-0fa198467928` (own-domain Sep Q 2026 PDF from data.alibabagroup.com via r.jina.ai).
- Rebuilt pack `561872c8-ef7b-4496-a8c7-d2e794f6a97e`: **ok** — distinct 432 (431 current year), raw 653, linked 638, own-domain 1, primary 0.

## Sources
17 sources: 12 VRF (Alibaba 6-K ×4 incl. placing, 20-F, evidence pack, 5 peer releases reused from coreweave/nebius folders) and 5 SRC (DatacenterDynamics ×2 via r.jina.ai; W.Media ×3 from stored artifact text). Builders: `raw/evidence_build.py`, `raw/spec_build.py`.

## G1
- Precheck (`alibaba-precheck.mjs`, validator `extractNumbers` over every field incl. thesis/punchline/kickers/change_view/captions) caught one unsourced "21%"; fixed before G1.
- **Attempt 1: PASS**, 0 blockers. Body 2,429 words, thesis 75, punchline 37, 7 figures, 4 watch items.
- `record-g1.mjs` SQL run once → `briefing_reviews` **d3d44c70-41ef-4baa-8fd2-88ea3a513c8c** (G1-AUTO, PASS, 2026-12-04 05:20 UTC), read back.
- **P8:** the only `briefings` row for this company is `c66b6464-5c64-4a8e-98f6-d9f5ada4d619` with tier **profile** (v1, planned); record-g1 attached the Standard review to it. `briefings.tier` not changed.

## Albert
- Round 1: **98** (insight 24, evidence 20, structure 15, actionability 15, balance 10, clarity 9, figures 5). >= 85, so one round. Minor fixes (rephrase "Faraday arithmetic", cost-of-capital note for investors) not applied. `albert-r1.json`.

## DB rows written
- `public.artifacts` ×5 (above); pack rebuilt; `briefing_reviews` d3d44c70-…; `bl4_company_queue` → `g1_pass`, attempts 1, note appended. No `bl4_briefs` insert (load.json for orchestrator).
- Render: `briefing.html` (logo null: no `bl4_logos` row → LOGO PARKED). load.json written.

## Observations
- Unit economics use Alibaba's new segment (AI Cloud and Compute Services = Cloud Intelligence Group + T-Head, from the June quarter; prior-year quarters recast). March-quarter 2026 cloud figures are on the old basis and are not mixed into the series.
- `extractNumbers` does not read RMB-glued figures ("RMB60,973 million"), so RMB amounts in prose are not machine-checked; percentages and bare table figures are. RMB inputs to derived entries are written as printed. Rule gap worth noting: a briefing in RMB gets weaker G1 number coverage than one in USD.
- The announced three-year plan (380 billion yuan, early 2025; reported possible rise to 480 billion yuan) appears only in secondary press; the filings say only "recently announced our plan". Kept separate from reported capex; the 64.3% comparison is labelled as Faraday arithmetic. The 20GW-by-2032 target is SRC and presented as an ambition, not spending.
- No December-quarter 2025 results 6-K was found on EDGAR for this pack window.
- Pack primary count ignores 6-K/20-F, so foreign private issuers look thin until issuer documents are ingested.

## Notion lines
(PACK time is approximate: the rebuild happened between 22:55 and 23:16 CT and was not timestamped at the time.)
2026-12-03 23:02 CT · Alibaba Group · companies · standard · PACK · PASS · Pack 561872c8 ok after ingesting five issuer documents (432 distinct headlines, one own-domain item); first build was thin.
2026-12-03 23:16 CT · Alibaba Group · companies · standard · SPEC · PASS · Spec written from four 6-K exhibits, the 20-F and trade press, with cloud unit economics from Alibaba's own segment numbers.
2026-12-03 23:20 CT · Alibaba Group · companies · standard · G1-AUTO · PASS · G1 passed on the first attempt with 0 blockers and Albert scored 98; review d3d44c70 attached to the profile-tier briefings row (P8).
2026-12-03 23:20 CT · Alibaba Group · companies · standard · LOGO · PARKED · No bl4_logos row for Alibaba, so the page renders without a logo.
2026-12-03 23:21 CT · Alibaba Group · companies · standard · RENDER · PASS · briefing.html rendered (7 figures) and load.json written for the orchestrator.
