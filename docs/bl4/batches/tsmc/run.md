# BL4-10 Lane A: TSMC (Taiwan Semiconductor Manufacturing), FDY-581

- company_uid `cmp_dbcb5386990857bf` · SEC CIK 1046179 (20-F filer; quarterly results on 6-K) · queue rank 32
- Start 2026-12-03 04:41 CT · end 2026-12-03 05:11 CT (about 30 minutes of wall time in this session, including one context compaction)
- Final: **G1 PASS on attempt 1** (0 blockers) · **Albert 95** (round 1 of 1) · body 2,477 words · 7 figures · 17 sources (15 VRF, 2 SRC)

## Pack
- First `bl4_build_pack` (`8e066325-de5c-46bb-9de5-e53a593094e8`) returned **thin**: primary 0 (only 8-K/10-Q/10-K count), own_domain 0. 680 distinct headlines, 1,450 raw, 1,237 linked.
- Fix: ingested 6 issuer documents into `public.artifacts` (crawler `bl4-issuer-release-ingest_v1.0`, auto_id `MANUAL-FDY-581`, source_type financial, sha256 content_hash, url absence checked first): the Q4'25, Q1'26, Q2'26 and Q3'26 6-K results releases (`2aed9b8c…`, `e4b65ae0…`, `a1cbce93…`, `8dea5921…`), the 10 November 2026 board-resolutions 6-K (`9b9f3f26…`), and the 3Q26 Management Report PDF from investor.tsmc.com via r.jina.ai (`4bc34f8a-7367-4114-a39f-78079e0ea3fb`, the own-domain item).
- Rebuilt pack **`7652958e-4854-4664-999e-2aaab9a6d563`: ok** — fts 1,402 · raw 1,456 (web_news 1,437, financial 12, regulatory 5, sec_filing 1, academic 1) · linked 1,237 · own_domain 1 · primary 0 · distinct 686 (676 current year) · window 2025-12-03 to 2026-12-03.
- Weighted velocity: `raw/velocity.sql` → `raw/velocity.json` (Jan–Nov 2026: 658 headlines; 16 at tier 1.0, 582 at 0.6, 60 at 0.25). December excluded (partial month).

## Sources
- VRF (15): S1–S4 6-K results releases (Q3'26, Q2'26, Q1'26, Q4'25); S5 Q3'26 consolidated financial statements 6-K (cash flow, PP&E, grants, Note 20 platform/node revenue, customer temporary receipts, subsidiaries); S6 3Q26 Management Report and S7 3Q26 call transcript (investor.tsmc.com PDFs via r.jina.ai — rb_fetch_text returned nothing usable); S8 board resolutions 6-K; S9 October 2026 revenue 6-K; S10 2025 Form 20-F; S11 pack velocity; S14 Intel, S15 GlobalFoundries, S16 NVIDIA (verbatim reuse of docs/bl4/batches/intel S1/S10 and docs/bl4/pilot/nvidia S1); S17 UMC Q3'26 6-K.
- SRC (2): S12/S13 Converge Digest (stored `artifacts.raw_content`; rb_fetch_text empty). TrendForce CoWoS price rows in the pack were inconsistent summaries, not verbatim, and were not used.
- NT$ and US$ quoted as printed; NT$-thousand statement figures are restated in billions only through `derived` entries with formulas.

## G1
- Pre-check (HPE pattern): `extractNumbers` replicated over every checked field before the formal run (scratch script, not the validator) — 9 gaps found and fixed without weakening evidence (identity/derived entries for bare-table figures; added S6/S12 cites where the number lived there; corrected two ratios: "2.6 times" → "2.64 times" and "less than a third" → "about a third").
- Attempt 1 (05:06 CT): **PASS, 0 blockers** (thesis 68, take position 60, watch forward 4, body 2,477, figures 7, punchline 28, personas 3).

## Albert
- Round 1: **95** (insight 24 · evidence 20 · structure 13 · actionability 15 · balance 10 · clarity 8 · figures 5). Fixes suggested were optional (tie market-dynamics to the thesis, shorter kickers, explain "derived"); not applied since ≥85 was reached in round 1. `albert-r1.json`.

## DB writes
- `briefing_reviews` **618d9f24-1622-4052-bd5b-5949ea512232** (G1-AUTO PASS, briefing `dadca0a2-6a83-49ee-93a3-e84cd8f68ae7`, version 1), read back.
- **P8 noted:** record-g1 attached the review to the existing TSMC `briefings` row (created 2026-11-06, `tier = 'deep'`, status planned) although this spec is standard. `briefings.tier` left unchanged per the brief; load.json carries `tier: standard`.
- `bl4_company_queue`: status `g1_pass`, attempts 1, note appended "BL4-10 2026-12-03: G1 PASS".
- 6 `artifacts` inserts (pack fix, above). No `bl4_briefs` insert (load.json written instead). No status=published anywhere.

## Render
- Logo: no `bl4_logos` row for this company_uid → `spec.logo = null` (LOGO PARKED; dashed cover slot).
- `briefing.html` 179,641 bytes, md5 `5c422ed209dde088c2818a2ed11f9c71`; spec md5 `1921e0bb7186a45c765e8b1359bf70b4`. `load.json` written.

## Rule and tooling observations
- **Cloud-brief strip regex is greedy in Postgres ARE.** The SQL in `agent-brief-cloud.md` uses `(?is)<script[^>]*>.*?</script>`; the leading greedy `[^>]*` makes the whole pattern greedy, so one match swallowed the document (Q3 release stripped to 56 characters). `(?is)<script.*?</script>` (first quantifier lazy) works; used throughout.
- **The validator cannot read "USD60 billion"** (letters glued to the digits, as the transcript prints the capital budget). The US$60/64 billion figures are carried as derived entries whose input is the verbatim "USD60 billion"/"USD64 billion" string; the number check passes such an input vacuously, so a human should spot-check it (S7 does say it).
- "4,476 thousand wafers" would be read as 4,476,000 and fail; written as "4,476 (in thousands of …)". Hyphenated node names ("3-nanometer", "12-inch", "Fab 24") are read as numbers and must be in the cited source.
- Process note: one earlier query in this session ran `create temp table if not exists _x as select 1` (session-scoped scratch, no persistent object). That is technically DDL and should not have been run; no other DDL, DELETE, DROP or TRUNCATE.
- `bl4_build_pack` counts only 8-K/10-Q/10-K as primary, so 20-F/6-K filers are always `primary 0`; TSMC passed only after an own-domain document was ingested.

## Notion lines
- 2026-12-03 04:58 CT · TSMC · companies · standard · PACK · PASS · Pack 7652958e ok after a thin first build was fixed by ingesting five 6-K documents and the 3Q26 Management Report (686 distinct headlines, own_domain 1).
- 2026-12-03 05:05 CT · TSMC · companies · standard · SPEC · PASS · Spec written from 15 primary and 2 secondary sources, 2,477 body words, 7 figures, Albert peer review 95 in round 1.
- 2026-12-03 05:06 CT · TSMC · companies · standard · G1-AUTO · PASS · G1 passed on attempt 1 with zero blockers; review 618d9f24 recorded against the existing briefing row (tier deep, P8 noted).
- 2026-12-03 05:09 CT · TSMC · companies · standard · LOGO · PARKED · No bl4_logos row for cmp_dbcb5386990857bf, so the cover shows the dashed placeholder.
- 2026-12-03 05:09 CT · TSMC · companies · standard · RENDER · PASS · briefing.html rendered (179,641 bytes, 7 figures) and load.json written for the orchestrator.
